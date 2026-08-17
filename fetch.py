"""Fetch-only stage for the Composio buildability assignment.

For each app in apps.csv: fetch the hint URL, apply the docs-likeness
heuristic, probe common docs paths as fallbacks, and save the best page's
stripped text to pages/{id}_{name}.txt (truncated to ~30K chars). Fetch
metadata goes to fetch_log.json. No API calls anywhere.

Usage:
    python fetch.py            # fetch all apps not already in fetch_log.json
    python fetch.py --refetch  # ignore the log and refetch everything
"""

import argparse
import csv
import json
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

import requests

BASE = Path(__file__).parent
APPS_CSV = BASE / "apps.csv"
PAGES_DIR = BASE / "pages"
FETCH_LOG = BASE / "fetch_log.json"

FETCH_TIMEOUT = 15
MAX_PAGE_CHARS = 30_000
WORKERS = 10
REQUEST_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
}

DOCS_KEYWORDS = (
    "api reference", "rest api", "graphql", "endpoint", "authentication",
    "oauth", "api key", "access token", "webhook", "rate limit", "sdk",
    "developer docs", "getting started with the api",
)


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip and data.strip():
            self.parts.append(data.strip())


def strip_html(html: str) -> str:
    try:
        extractor = TextExtractor()
        extractor.feed(html)
        return "\n".join(extractor.parts)
    except Exception:
        return html


def fetch_page(url: str) -> tuple[str, str | None]:
    """Return (stripped_text, error)."""
    try:
        resp = requests.get(url, headers=REQUEST_HEADERS, timeout=FETCH_TIMEOUT)
        resp.raise_for_status()
    except requests.RequestException as e:
        return "", f"{type(e).__name__}: {e}"
    return strip_html(resp.text)[:MAX_PAGE_CHARS], None


def looks_like_docs(text: str) -> bool:
    lowered = text.lower()
    return sum(kw in lowered for kw in DOCS_KEYWORDS) >= 2


def docs_url_candidates(hint_url: str) -> list[str]:
    host = urlparse(hint_url).netloc
    parts = host.split(".")
    if len(parts) > 2 and parts[0] in (
        "www", "docs", "developer", "developers", "api", "open", "help"
    ):
        parts = parts[1:]
    root = ".".join(parts)
    return [
        f"https://developers.{root}",
        f"https://developer.{root}",
        f"https://docs.{root}",
        f"https://{root}/api",
        f"https://{root}/developers",
    ]


def gather_docs(hint_url: str) -> dict:
    """Fetch the best available page for one app. Returns metadata + text."""
    text, err = fetch_page(hint_url)
    if text and looks_like_docs(text):
        return {"source_url": hint_url, "docs_like": True,
                "fetch_failed": False, "text": text}

    best_text, best_url = text, hint_url
    for candidate in docs_url_candidates(hint_url):
        if candidate.rstrip("/") == hint_url.rstrip("/"):
            continue
        cand_text, _ = fetch_page(candidate)
        if cand_text and looks_like_docs(cand_text):
            return {"source_url": candidate, "docs_like": True,
                    "fetch_failed": False, "text": cand_text}
        if cand_text and not best_text:
            best_text, best_url = cand_text, candidate

    if best_text:
        return {"source_url": best_url, "docs_like": False,
                "fetch_failed": False, "text": best_text}
    return {"source_url": hint_url, "docs_like": False,
            "fetch_failed": True, "error": err or "all fetches failed",
            "text": ""}


def page_filename(app: dict) -> str:
    safe = re.sub(r"[^A-Za-z0-9]+", "_", app["name"]).strip("_")
    return f"{app['id']}_{safe}.txt"


def process_app(app: dict) -> tuple[str, dict]:
    result = gather_docs(app["hint_url"])
    text = result.pop("text")
    if text:
        (PAGES_DIR / page_filename(app)).write_text(text)
        result["page_file"] = f"pages/{page_filename(app)}"
        result["chars"] = len(text)
    else:
        result["page_file"] = None
        result["chars"] = 0
    result["name"] = app["name"]
    result["hint_url"] = app["hint_url"]
    return app["id"], result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refetch", action="store_true")
    args = parser.parse_args()

    PAGES_DIR.mkdir(exist_ok=True)
    log = {}
    if FETCH_LOG.exists() and not args.refetch:
        log = json.loads(FETCH_LOG.read_text())

    with open(APPS_CSV, newline="") as f:
        apps = list(csv.DictReader(f))
    pending = [a for a in apps if a["id"] not in log]
    print(f"{len(apps)} apps, {len(pending)} to fetch")

    done = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futures = {pool.submit(process_app, a): a for a in pending}
        for fut in as_completed(futures):
            app = futures[fut]
            try:
                app_id, result = fut.result()
            except Exception as e:
                app_id = app["id"]
                result = {"name": app["name"], "hint_url": app["hint_url"],
                          "source_url": app["hint_url"], "docs_like": False,
                          "fetch_failed": True, "error": f"unexpected: {e}",
                          "page_file": None, "chars": 0}
            log[app_id] = result
            done += 1
            status = ("docs" if result["docs_like"]
                      else "FAILED" if result["fetch_failed"] else "non-docs")
            print(f"[{done}/{len(pending)}] {app_id} {result['name']}: "
                  f"{status} ({result['chars']} chars) {result['source_url']}",
                  flush=True)
            # save incrementally
            tmp = FETCH_LOG.with_suffix(".tmp")
            tmp.write_text(json.dumps(log, indent=2))
            tmp.replace(FETCH_LOG)

    docs = sum(1 for r in log.values() if r["docs_like"])
    failed = sum(1 for r in log.values() if r["fetch_failed"])
    print(f"\nDone: {len(log)} fetched — {docs} docs-like, "
          f"{len(log) - docs - failed} non-docs, {failed} failed")


if __name__ == "__main__":
    main()
