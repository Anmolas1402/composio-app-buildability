# App Buildability Research — 100 Apps

**Which of 100 third-party apps can you actually integrate, and what stops you?**

An agent-built research pipeline that assesses 100 apps for integration buildability —
auth model, whether a developer can self-serve credentials, whether an MCP server already
exists, and the real blocker. Every claim carries an evidence URL and a self-reported
confidence score. A 20-app verification sample puts claim accuracy at **92.5%**.

### → **[Live report: anmolas1402.github.io/composio-app-buildability](https://anmolas1402.github.io/composio-app-buildability/)**

Or open [`index.html`](index.html) locally — it's a single file with all data embedded, so it
works offline straight from disk.

Anmol Sethi · [github.com/Anmolas1402](https://github.com/Anmolas1402) ·
[linkedin.com/in/anmol-sethi-79ba03228](https://linkedin.com/in/anmol-sethi-79ba03228)

---

## Headline findings

1. **Auth is nearly solved: 94 of 100** apps use an API key, OAuth 2.0, or both (39 support
   both). Two auth paths cover the entire catalogue — auth is not where the engineering cost is.
2. **The bottleneck is paperwork, not code.** Of the 65 apps with a blocker, **30 are approval
   gates** (app review, partner programmes, sales contracts, developer registration); only 12
   are architectural. Ads platforms need a BD motion, not more engineers.
3. **40 apps ship a first-party MCP server**, concentrated in dev-infra (8/10), data & scraping
   (7/10) and productivity (6/10) — versus 1/10 each in ecommerce, comms and ads. Where the
   vendor already maintains the surface, adopt rather than rebuild.
4. **Category predicts difficulty better than anything else.** Productivity and dev-infra are
   20/20 self-serve and 18/20 easy; marketing/ads is 5/10 self-serve with 4 hard gates.
5. **35 apps are zero-friction wins** (easy + self-serve + no blocker) while **21 need outreach
   before any code** and 2 have no public API at all.

## Run it

```bash
pip install -r requirements.txt
python3 fetch.py
```

`fetch.py` is the only executable stage and needs **no API key**. It is resumable — rerunning
skips anything already in `fetch_log.json`, so an interrupted run costs nothing. Use
`python3 fetch.py --refetch` to force a full re-fetch.

Output: `pages/{id}_{name}.txt` (stripped page text, ≤30K chars) plus `fetch_log.json`
with per-app `source_url` / `docs_like` / `fetch_failed`. `pages/` is gitignored — it is
regenerable in about a minute.

## Architecture — two stages

**Stage 1 · Fetch (pure Python, no model).** Fetch each `hint_url`, strip HTML with the stdlib
parser, then score the text for *docs-likeness*: two or more hits from a keyword set
(`api reference`, `oauth`, `endpoint`, `rate limit`, `webhook`…). If the page fails or reads as
marketing, probe `developers.X`, `developer.X`, `docs.X`, `X/api`, `X/developers` and keep the
first docs-like hit. 10 parallel workers.
→ **63 docs-like · 29 non-docs · 8 failed**

**Stage 2 · Extraction (Claude, via Claude Code).** Pages are read in batches of ten and scored
against a fixed schema, merged into `results.json` by an idempotent merge script. The rule that
makes the output auditable: a docs-grounded page allows confidence 0.60–0.95, but a **marketing
page, JS-rendered shell, or failed fetch caps confidence at 0.50** and routes the app to
`needs_human.json`. Verified later: capped rows erred at 5× the rate of docs-grounded rows, so
the signal was real.

Separating the stages means pages are cached on disk, re-assessment never re-fetches, and the
evidence behind every claim stays inspectable.

### Schema (per app)

| Field | Values |
|---|---|
| `auth_methods` | `oauth2` · `api_key` · `basic` · `jwt` · `none_public` |
| `self_serve_or_gated` | `self_serve` · `partial` · `gated` · `unknown` |
| `api_surface` | free text — REST/GraphQL/SDK summary |
| `mcp` | `first_party` · `community` · `none` · `unresolved` |
| `buildability_verdict` | `easy` · `medium` · `hard` · `blocked` |
| `main_blocker` | free text, or `none` |
| `evidence_url`, `confidence` | most load-bearing source; 0–1 (<0.60 → human queue) |

## Where a human was needed

- **Meta bot-blocking** — WhatsApp, Meta Ads and Threads return errors to an agent fetch but
  open fine in a browser. Three apps only a person could confirm.
- **JS-rendered docs** — GoHighLevel (Stoplight), Gumroad, QuickBooks, Lark and Ramp served
  shells of 3–62 characters. Ramp's shell literally *tells* agents to fetch `llms.txt` instead.
- **Homepage-only hint URLs** — Salesforce, HubSpot and Zoho returned marketing pages whose
  docs sit behind paths the fallback prober didn't guess.
- **Judgment on schema shape** — two fields were the wrong shape, and no amount of fetching
  would have surfaced it. Only a human noticed that *"dev self-serve, production gated"* had
  nowhere to go.

## Verification

A **stratified** 20-app sample — 10 apps the pipeline flagged low-confidence (Group A) against
10 it was confident about (Group B) — with all four core claims checked per app, across three
independent methods:

| Method | Apps |
|---|---|
| Human browser | Salesforce, HubSpot, WhatsApp Business, Jira |
| Second-agent pass (independent web search) | Google Ads, QuickBooks, Binance, NotebookLM, Sherlock, fanbasis |
| Agent re-check (live fetch) | all 10 of Group B |

| Group | Claims | Correct | Wrong | Accuracy |
|---|---|---|---|---|
| A — flagged, memory-based | 40 | 35 | 5 | **87.5%** |
| B — high-confidence, docs-grounded | 40 | 39 | 1 | **97.5%** |
| **Total** | **80** | **74** | **6** | **92.5%** |

Per-claim: `mcp_exists` 100% · `auth_methods` 95% · `self_serve_or_gated` 90% ·
`main_blocker` **85%**. Mean confidence moved 0.50 → 0.89 (A) and 0.86 → 0.93 (B).

**Two findings matter more than the headline number.** First, **4 of the 6 errors were
staleness**, and every one ran the same direction — the platform had become *more* open than
the model remembered (Google Ads Explorer Access, the NotebookLM Enterprise API). Memory-based
assessment systematically **under-rates** buildability. Second, **low confidence did not mean
wrong**: 35 of 40 Group A claims were correct, because most flags were evidence gaps rather than
bad judgement (Binance and Sherlock both scored 4/4 from a *failed* fetch).

> **Caveat, stated plainly:** 92.5% is a **20-app sample estimate, not a guarantee about all 100
> rows.** 79 apps have never been independently checked, 21 still sit below 0.60 confidence, and
> Group B's 97.5% rests on a single error, so its interval is wide.

`results_firstpass.json` is the frozen pre-verification snapshot; `corrections.json` is the
machine-readable diff; `verification/sample.md` is the full claim-by-claim record including the
honest non-results.

## Known limitations

1. **`main_blocker` free text is the weakest field (85%).** Needs a controlled vocabulary
   (`approval_gate` / `commercial` / `architecture` / `surface_risk` / `none`) plus a mandatory
   verbatim quote from the source page. If it can't be quoted, it shouldn't be claimed.
2. **The binary access field was the wrong shape** and caused 2 of the 6 errors. Should be
   `dev_access` + `prod_access`; `partial` is only a stopgap.
3. **This data decays fast.** Two rebrands (FanBasis → Commas, Coda → Superhuman Docs) and two
   access-model changes inside ~13 months, in 100 apps. Treat it as a monitored dataset with
   scheduled re-runs and diff alerts, not a static catalogue.
4. **No headless-browser tier.** All 8 fetch failures and most "non-docs" misses were JS shells
   or bot-blocking, not absent documentation. A three-tier fetch (HTTP → `llms.txt`/OpenAPI
   probing → headless Chromium) would likely clear most of the human queue automatically.
5. **The docs-likeness heuristic false-negatives on real docs** (Telegram, LinkedIn, Snowflake,
   Harvest, Airtable, Ramp), needlessly depressing their confidence. Structural signals
   (OpenAPI links, code blocks, HTTP verbs in headings) should outweigh keyword counts.
6. **12 MCP origins remain `unresolved`** and 33 rows sit in `needs_human.json` — recorded as
   open questions rather than guesses.

## Files

| Path | What it is |
|---|---|
| `index.html` | **The deliverable.** Single-file report; all 100 records embedded as `window.APPS` |
| `apps.csv` | Input: 100 apps (`id, name, category, hint_url`) |
| `fetch.py` | Stage 1 — fetch + docs-likeness scoring + fallback probing (no model) |
| `merge_batch.py` | Helper that merges a batch of assessments into `results.json` |
| `results.json` | 100 assessments, post-verification |
| `results_firstpass.json` | Frozen snapshot before any correction |
| `corrections.json` | Machine-readable before/after diff + accuracy metrics |
| `needs_human.json` | Open review queue with a reason per row |
| `fetch_log.json` | Per-app fetch metadata |
| `verification/sample.md` | Claim-by-claim verification record |
| `pages/` | Fetched page text (gitignored — regenerate with `fetch.py`) |
