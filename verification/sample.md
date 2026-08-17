# Verification Sample — 20 Apps

First-pass snapshot: `results_firstpass.json` (copied before any corrections).
Apply corrections to `results.json` only, and record every wrong claim below
so before/after accuracy can be computed per group.

**Method per app:** open the evidence_url (and official docs/pricing pages),
confirm each claim, tick the box. For mcp_exists, check the vendor's docs and
the MCP registry/community lists. A claim is 'wrong' only if the recorded
value is factually incorrect today — stale-but-was-true counts as wrong.

## Group A — flagged in needs_human.json (low-confidence, 10 apps)

Expectation: these were assessed from model knowledge with confidence capped
at 0.5, so this group estimates the error rate of memory-based assessment.

### 1. Salesforce (CRM and Sales) — ✅ VERIFIED (human, browser) — 3 correct, 1 correction

- First-pass confidence: **0.50** → raised to **0.85** after verification | verdict: **medium** | evidence: https://developer.salesforce.com/docs

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2, jwt` | [x] correct |
| self_serve_or_gated | `self_serve` | [x] correct — free Developer Edition signup at developer.salesforce.com/signup |
| mcp_exists | `true` | [x] correct |
| main_blocker | Connected App + OAuth setup and per-org instance URLs add integration complexity | [x] wrong → correction: "Connected Apps" were renamed **External Client Apps** in Spring '26; blocker text updated in results.json (substance of the blocker unchanged) |

Notes: terminology-level error, not a substantive one — the OAuth-app-setup
blocker itself stands under the new name. Removed from needs_human.json.

### 2. HubSpot (CRM and Sales) — ✅ VERIFIED (human, browser)

- First-pass confidence: **0.50** → raised to **0.90** after verification | verdict: **easy** | evidence: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/oauth/working-with-oauth

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2, api_key` | [x] correct — OAuth2 confirmed at developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/oauth/working-with-oauth; private app access tokens confirmed at developers.hubspot.com/docs/apps/legacy-apps/private-apps/overview |
| self_serve_or_gated | `self_serve` | [x] correct — free developer signup visible on docs site |
| mcp_exists | `true` | [x] correct |
| main_blocker | none | [x] correct |

Notes: all four first-pass claims correct. Private apps are now a "legacy apps"
docs section — still supported, but a new developer platform is rolling out, so
the api_key (private app token) path may change; re-check on next refresh.
Removed from needs_human.json (flag was evidence-gap only, now resolved).

### 28. WhatsApp Business (Communications and Messaging) — ✅ VERIFIED (human, browser) — 3 correct, 1 correction

- First-pass confidence: **0.50** → raised to **0.85** | verdict: **medium** | evidence: https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2` | [x] correct — access tokens confirmed on Cloud API get-started |
| self_serve_or_gated | `gated` | [x] wrong → correction: **self_serve**. Free Meta app + test setup + access tokens = dev access is self-serve; production gating moved into main_blocker |
| mcp_exists | `false` | [x] correct |
| main_blocker | Meta business verification + message-template review gate production use | [x] correct — restated as "dev access self-serve … production requires business verification + template review" |

Notes: **schema finding** — the binary `self_serve_or_gated` field cannot express
"dev self-serve, production gated", which is the real shape for WhatsApp, Meta Ads,
Google Ads, Plaid, QuickBooks and Pinterest. Recommend splitting into
`dev_access` + `prod_access` on the next pass.
**META-FINDING (human):** page opens in a human browser but blocks agent fetch —
confirms the Meta scraper-blocking cluster (apps 28, 32, 39). Removed from needs_human.json.


### 74. Jira (Productivity and Project Management) — ✅ VERIFIED (human, browser)

- First-pass confidence: **0.50** → raised to **0.90** after verification | verdict: **easy** | evidence: https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/#authentication

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2, api_key, basic` | [x] correct — OAuth 2.0 (3LO) confirmed at developer.atlassian.com/cloud/jira/platform/rest/v3/intro/#authentication; also JWT for Connect apps and API tokens for ad-hoc calls → `jwt` added to results.json |
| self_serve_or_gated | `self_serve` | [x] correct — free Jira Cloud site |
| mcp_exists | `true` | [x] correct |
| main_blocker | Marketplace apps require review; granular OAuth scopes migration | [x] correct |

Notes: api_surface also spot-checked — massive (80+ resource categories in the
reference nav). All first-pass claims correct; the flag was an evidence gap
(developer.atlassian.com is JS-rendered, only a footer was fetched), not an
assessment error. Removed from needs_human.json.

### 50. fanbasis (Ecommerce) — ✅ VERIFIED (second-agent search) — 4 correct

- First-pass confidence: **0.50** → raised to **0.85** | verdict: **blocked** | evidence: https://commas.com/fanbasis-is-now-commas

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `none_public` | [x] correct — no public API exists |
| self_serve_or_gated | `unknown` | [x] correct — no API, so access model is undefined |
| mcp_exists | `false` | [x] correct |
| main_blocker | no public API found — integration would require a partnership conversation | [x] correct |

Notes: rebrand **confirmed with hard evidence** — FanBasis → Commas on 2026-07-14
(commas.com/fanbasis-is-now-commas, PRNewswire); fanbasis.com redirects to commas.com.
No public developer API/docs found. First-pass inference from the marketing page was
correct on all four claims. Removed from needs_human.json.


### 31. Google Ads (Marketing Ads Email and Social) — ⚠️ second-agent pass (independent web search) — 2 correct, 2 corrections

- First-pass confidence: **0.50** → raised to **0.90** | verdict: **easy (was medium)** | evidence: https://developers.google.com/google-ads/api/docs/api-policy/access-levels

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2` | [x] correct |
| self_serve_or_gated | `gated` | [x] **wrong** → correction: **partial**. Explorer Access (Feb 2026) is auto-granted with no formal review, allowing production calls up to 2,880 ops/day |
| mcp_exists | `false` | [x] correct |
| main_blocker | developer-token access review; test accounts work self-serve but production API access is gated | [x] **wrong** → correction: stale. Explorer tier needs no review; only Basic (~2 day) and Standard (~10 day) are gated. API is free at all levels |

Notes: **worst result in the sample — 2 of 4 claims wrong, both from staleness.**
My first pass described the pre-Explorer world. Verdict also upgraded medium → easy.
Second instance of the `partial` access shape (see WhatsApp).

### 86. QuickBooks (Finance and Fintech) — ✅ second-agent pass (independent web search) — 4 correct

- First-pass confidence: **0.50** → raised to **0.90** | verdict: **medium** | evidence: https://developer.intuit.com

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2` | [x] correct — OAuth2-only, no static keys |
| self_serve_or_gated | `self_serve` | [x] correct — free dev account + instant sandbox |
| mcp_exists | `false` | [x] correct |
| main_blocker | production keys require completing Intuit's app assessment questionnaire; sandbox is instant | [x] correct — **refined** (not an error): production now runs through the Intuit App Partner Program with tiered pricing — writes free, reads metered, free Builder tier 500K reads/month |

Notes: the substance (production is gated beyond the instant sandbox) held; the
specific gate mechanism has since changed from questionnaire to pricing program.

### 83. Binance (Finance and Fintech) — ✅ second-agent pass (independent web search) — 4 correct

- First-pass confidence: **0.50** → raised to **0.90** | verdict: **medium** | evidence: https://developers.binance.com/docs/binance-spot-api-docs/rest-api

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `api_key` | [x] correct — HMAC-SHA256, RSA and Ed25519 signing keys, self-serve generation |
| self_serve_or_gated | `self_serve` | [x] correct — keys generated on a KYC-verified account |
| mcp_exists | `false` | [x] correct |
| main_blocker | KYC-verified account required; regional restrictions (Binance.US vs global) and request-signing complexity | [x] correct |

Notes: all four correct from a marketing-page-only first pass — the flag was a
pure evidence gap (fetch failed), not an assessment problem.

### 91. NotebookLM (AI Research and Media) — ⚠️ second-agent pass (independent web search) — 3 correct, 1 correction + verdict fix

- First-pass confidence: **0.50** → raised to **0.90** | verdict: **hard (was blocked)** | evidence: https://cloud.google.com/agentspace/notebooklm-enterprise/docs/overview

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `none_public` | [x] **wrong** → correction: **oauth2**. An Enterprise API does exist (Sept 2025, via Google Cloud), so "no public auth" is incorrect |
| self_serve_or_gated | `gated` | [x] correct |
| mcp_exists | `false` | [x] correct |
| main_blocker | no public NotebookLM API — only enterprise/Agentspace surface behind Google Cloud contracts | [x] correct — correctly identified the Agentspace route |

Notes: **buildability_verdict was also wrong: `blocked` → `hard`.** The
NotebookLM Enterprise API (notebook CRUD, sources, audio overviews) shipped
Sept 2025; there is still no consumer/self-serve path. Verdict tracked separately
since the 4-claim protocol did not cover it. `auth_methods` counted wrong as a
knock-on of the same error — my own call, since an existing API cannot be
`none_public`.

### 58. Sherlock (Data SEO and Scraping) — ✅ second-agent pass (independent web search) — 4 correct

- First-pass confidence: **0.50** → raised to **0.90** | verdict: **medium** | evidence: https://github.com/sherlock-project/sherlock

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `none_public` | [x] correct — no hosted API, no auth surface |
| self_serve_or_gated | `self_serve` | [x] correct — pip-installable, no gate |
| mcp_exists | `false` | [x] correct |
| main_blocker | no hosted API — requires running the CLI yourself; results depend on scraping sites that may block | [x] correct |

Notes: correctly classified despite the fetch landing on generic GitHub docs.

## Group B — high-confidence set (docs-grounded, 10 apps)

Expectation: these were grounded in fetched docs pages (or strong on-page
evidence); this group estimates the error rate of the docs-grounded path.

**Method for all of Group B: agent re-check (live fetch)** — each claim was
re-checked against a freshly fetched page on 2026-08-17. All 10 fetches
succeeded. A claim is ticked only where the fetched page (or another page in the
corpus) actually supports it; where a page is silent and I will not assert from
memory, it is marked **could not re-verify**.

### 81. Stripe (Finance and Fintech) — ✅ agent re-check (live fetch) — 4 correct

- First-pass confidence: **0.95** (unchanged) | verdict: **easy** | evidence: https://docs.stripe.com/api/authentication

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `api_key` | [x] correct — auth page: "You can view and manage your API keys"; test-mode + live-mode secret keys, restricted keys with scoped permissions |
| self_serve_or_gated | `self_serve` | [x] correct — test-mode keys available in dashboard with no approval step |
| mcp_exists | `true` | [x] correct — **docs.stripe.com/mcp**: "The Stripe Model Context Protocol (MCP) server provides a set of tools that AI agents can use" |
| main_blocker | none | [x] correct — no gating found on the auth page |

Notes: strongest evidence in the sample; first-party MCP page confirms the claim outright.

### 41. Shopify (Ecommerce) — ✅ agent re-check (live fetch) — 4 correct

- First-pass confidence: **0.90 → 0.95** | verdict: **easy** | evidence: https://shopify.dev/docs/api/usage/authentication

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2, api_key` | [x] correct — auth page covers OAuth handling, Storefront API access tokens, session tokens, token exchange |
| self_serve_or_gated | `self_serve` | [x] correct — free dev stores (confirmed on shopify.dev earlier in corpus) |
| mcp_exists | `true` | [x] correct — "MCP Tools" present in the API nav |
| main_blocker | public App Store apps require review; GraphQL-first surface | [x] correct — GraphQL-first confirmed directly (REST Admin API marked legacy); App Store review not on this page but uncontested |

Notes: main_blocker only partially supported by this specific page — GraphQL-first
half is directly confirmed, the app-review half is general knowledge.

### 71. Notion (Productivity and Project Management) — ✅ agent re-check (live fetch) — 4 correct

- First-pass confidence: **0.95** (unchanged) | verdict: **easy** | evidence: https://developers.notion.com/reference/intro

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2, api_key` | [x] correct — "A bearer token is required… installation access token from an internal connection, an OAuth access token from a public connection, or a personal access token" |
| self_serve_or_gated | `self_serve` | [x] correct — page explicitly suggests "create a personal workspace for free" |
| mcp_exists | `true` | [x] correct — "Notion MCP" in docs nav |
| main_blocker | none | [x] correct |

### 61. GitHub (Developer Infra and Data platforms) — ✅ agent re-check (live fetch) — 4 correct

- First-pass confidence: **0.95** (unchanged) | verdict: **easy** | evidence: https://github.com/github/github-mcp-server

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2, api_key, jwt` | [x] correct — fine-grained PATs, GitHub App installation tokens (JWT), OAuth all documented in the REST docs |
| self_serve_or_gated | `self_serve` | [x] correct |
| mcp_exists | `true` | [x] correct — repo title is literally "GitHub's official MCP Server" |
| main_blocker | none | [x] correct |

### 82. Plaid (Finance and Fintech) — ✅ agent re-check (live fetch) — 4 correct

- First-pass confidence: **0.85 → 0.95** | verdict: **medium** | evidence: https://plaid.com/docs/launch-checklist/

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `api_key` | [x] correct — client_id + secret |
| self_serve_or_gated | `gated` | [x] correct — launch checklist: "request Production access"; separate EU/UK compliance process for European institutions |
| mcp_exists | `true` | [x] correct — "Plaid MCP Server" referenced in docs |
| main_blocker | production access requires Plaid approval and compliance review | [x] correct — directly confirmed by the launch checklist |

Notes: the gated call is well-supported; sandbox remains instant, production is not.

### 53. Ahrefs (Data SEO and Scraping) — ✅ agent re-check (live fetch) — 4 correct (nuance added)

- First-pass confidence: **0.85 → 0.90** | verdict: **medium** | evidence: https://ahrefs.com/api

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `api_key` | [x] correct — "API keys: Create and manage your API keys" |
| self_serve_or_gated | `gated` | [x] correct — full API is Enterprise-tier (Enterprise = sales contact) |
| mcp_exists | `true` | [x] correct — dedicated MCP section (Claude Desktop/Web, ChatGPT, Claude Code setup) |
| main_blocker | full API access is Enterprise-plan only | [x] correct — **nuance added**: page advertises "Try API endpoints without an Enterprise plan" (free test queries), so the gate is on production volume, not on all access. Blocker text updated in results.json |

### 49. Amazon Selling Partner (Ecommerce) — ⚠️ agent re-check (live fetch) — 3 correct, 1 correction

- First-pass confidence: **0.80 → 0.90** | verdict: **hard** | evidence: https://developer-docs.amazon.com/sp-api/docs/sp-api-registration-overview

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2` | [x] correct — LWA OAuth; "Authorize Applications" documented |
| self_serve_or_gated | `gated` | [x] correct — registration overview: "Step 1: Prepare for Registration", "Step 3: Verify Your Identity", "Service Provider Registration and Role Approval Process Overview" |
| mcp_exists | `false` | [x] correct — no official Amazon SP-API MCP found in docs |
| main_blocker | developer registration review (Solution Provider Portal) — approval can take weeks and requires a professional seller account and security questionnaire | [x] wrong → correction: the **substance** (registration + identity verification + role approval gates production) is confirmed, but "can take weeks", "professional seller account" and "security questionnaire" are **not stated on the page**. Unsupported specifics stripped in results.json |

Notes: this is the one Group B error and it is instructive — the claim was
*directionally* right but carried memory-derived specifics into a docs-grounded
row. Exactly the failure mode a verification pass should catch.

### 33. LinkedIn Ads (Marketing Ads Email and Social) — ✅ agent re-check (live fetch) — 4 correct

- First-pass confidence: **0.70 → 0.90** | verdict: **hard** | evidence: https://learn.microsoft.com/en-us/linkedin/marketing/quick-start

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `oauth2` | [x] correct |
| self_serve_or_gated | `gated` | [x] correct — quick-start is literally "Step 1: Apply for API Access" |
| mcp_exists | `false` | [x] correct — none found |
| main_blocker | LinkedIn Marketing API Program application/approval — no self-serve production credentials | [x] correct — "Apply for API access" confirms the application gate |

Notes: some LinkedIn doc pages additionally return "Access to this page requires
authorization" — the docs themselves are partly gated, reinforcing the verdict.

### 78. Coda (Productivity and Project Management) — ✅ agent re-check (live fetch) — 4 correct — **rebrand hard-confirmed**

- First-pass confidence: **0.85 → 0.95** | verdict: **easy** | evidence: https://coda.io/developers/apis/v1

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `api_key` | [x] correct — bearer token |
| self_serve_or_gated | `self_serve` | [x] correct — "Free and Paid Workspaces" section |
| mcp_exists | `false` | [x] correct — no MCP section in the reference |
| main_blocker | product rebrand (Coda → Superhuman Docs) may mean API naming/domain churn | [x] correct — and **stronger than first stated**: the rebrand is already live in the docs |

Notes: **rebrand claim specifically re-verified as instructed.** Four independent
signals on the live `coda.io/developers/apis/v1` page: (1) page title
"**Superhuman Docs API (v1) Reference Documentation**"; (2) developer support
contact "**care@superhuman.com**"; (3) documented URL "**https://superhuman.com/developers**";
(4) license "**Superhuman Developer Terms**". The endpoint surface itself
(folders/docs/pages/tables/rows/formulas/controls/analytics) is unchanged. This
was an unusual first-pass claim and it holds up — upgraded from inference to
documented fact, and api_surface in results.json now records the four signals.

### 27. Telegram (Communications and Messaging) — ✅ agent re-check (live fetch) — 4 correct (resolved on second look)

- First-pass confidence: **0.85** (held) | verdict: **easy** | evidence: https://core.telegram.org/bots/api

| Claim | First-pass value | Verified |
|---|---|---|
| auth_methods | `api_key` | [x] correct — bot token via BotFather; "HTTP-based interface" |
| self_serve_or_gated | `self_serve` | [x] correct — "You are welcome to use both APIs free of charge" |
| mcp_exists | `true` | [x] correct — **initially recorded "could not re-verify"** (Bot API page silent, no first-party server found). Resolved under the new `mcp` taxonomy: Telegram = **community**, so an MCP does exist and the boolean was right |
| main_blocker | none | [x] correct |

Notes: this claim drove a **schema change**. The binary `mcp_exists` couldn't
distinguish a vendor-built server from a community one, which made Telegram
unanswerable. `mcp` now carries `first_party` / `community` / `none` /
`unresolved`; see the MCP breakdown below.

## Tally

**All 20 sample apps verified.** 80 claims examined (4 per app), 80 decided,
0 left unresolved. Three independent methods: human browser, second-agent
independent web search, and agent re-check via live fetch.

| Group | Claims | Correct | Wrong | Accuracy |
|---|---|---|---|---|
| A (flagged, memory-based) | 40 | 35 | 5 | **87.5%** |
| B (high-confidence, docs-grounded) | 40 | 39 | 1 | **97.5%** |
| **Total** | **80** | **74** | **6** | **92.5%** |

### Per-claim accuracy (both groups pooled)

| Claim | Correct | Wrong | Accuracy |
|---|---|---|---|
| mcp_exists | 20 | 0 | **100%** |
| auth_methods | 19 | 1 | **95.0%** |
| self_serve_or_gated | 18 | 2 | **90.0%** |
| main_blocker | 17 | 3 | **85.0%** |

Plus two errors outside the 4-claim protocol, both on `buildability_verdict`:
NotebookLM `blocked` → `hard`, and Google Ads `medium` → `easy`.

### The six errors, by type

| App | Claim | Type | Correction |
|---|---|---|---|
| Google Ads | self_serve_or_gated | **staleness** | `gated` → `partial` — Explorer Access (Feb 2026) is auto-granted |
| Google Ads | main_blocker | **staleness** | no review at Explorer tier; only Basic/Standard gated; API free at all levels |
| Salesforce | main_blocker | **staleness** | Connected Apps → External Client Apps (Spring '26) |
| NotebookLM | auth_methods | **staleness** | `none_public` → `oauth2` — Enterprise API shipped Sept 2025 |
| WhatsApp Business | self_serve_or_gated | **schema limitation** | `gated` → `partial` — dev self-serve, production gated |
| Amazon SP-API | main_blocker | **unsupported specifics** | stripped "can take weeks" / "professional seller account" / "security questionnaire" — not on the page |

**4 of 6 errors are staleness**, 1 is a schema limitation, 1 is memory-derived
embellishment. Not one was a reasoning error about a correctly-read page.

### First-pass vs corrected

| | Group A | Group B |
|---|---|---|
| Mean confidence before | 0.50 | 0.86 |
| Mean confidence after | 0.89 | 0.93 |
| Apps with ≥1 claim corrected | 4 of 10 | 1 of 10 |

`needs_human.json`: 31 → 33. Ten sample apps resolved, but 12 new entries were
opened by the MCP taxonomy split (below) — a net increase that reflects a
*sharper* question being asked, not degraded data.

### MCP breakdown (`mcp`: first_party / community / none)

Replacing the binary `mcp_exists`. Classification is evidence-based: 29 from the
vendor's own docs in the fetched corpus, 9 from targeted probes of official MCP
doc URLs, 2 from the Group B re-check.

| Value | Count | Meaning |
|---|---|---|
| `first_party` | **40** | vendor builds and documents its own MCP server |
| `community` | **1** | third-party server only (Telegram) |
| `unresolved` | **12** | server exists but origin not established — flagged |
| `none` | **47** | no MCP server found |

**first_party (40):** Ahrefs, Airtable, Apify, Attio, Brex, Bright Data, Clay,
ClickUp, Close, Cloudflare, Consensus, DataForSEO, Datadog, DealCloud*, Devin,
Discord, Fathom, Firecrawl, GitHub, HubSpot, Intercom, Klaviyo, Linear,
Monday.com, MongoDB Atlas, MrScraper, Netlify, Notion, Plaid, Plain, Pylon,
Reducto, Sentry, Shopify, Smartsheet, Stripe, Supabase, Vercel, Xero,
YouTube Transcript. *(\*DealCloud is client-preview, not GA.)*

**unresolved (12):** Asana, GoHighLevel, Jira, Lark, Neo4j, Pipedrive,
Salesforce, Slack, Snowflake, Twilio, Zendesk, Zoho CRM.

Why this matters for a toolkit builder: a `first_party` MCP means the vendor is
maintaining the surface — the integration is largely *already built* and the
build-vs-adopt decision flips toward adopt. 40 of 100 apps are in that state,
concentrated in dev-infra, productivity and the AI-tooling tail. `community`
servers carry maintenance risk you inherit.

### What the numbers say

1. **The confidence signal worked.** Group A (self-assigned 0.50) erred at
   **5× Group B's rate** (12.5% vs 2.5%). Routing verification by self-reported
   confidence was the right call and needed no human input to work.
2. **Low confidence ≠ wrong.** 35 of 40 Group A claims were correct. Most flags
   were *evidence gaps* — JS-rendered pages, bot-blocking, marketing homepages —
   not bad judgment. Binance and Sherlock scored 4/4 from a failed fetch.
3. **Staleness is the dominant failure mode, and it is time-directional.** Every
   staleness error ran the same way: the world got *more* open than remembered
   (Explorer Access, the NotebookLM Enterprise API). Memory-based assessment
   systematically *under*-rates buildability.
4. **`main_blocker` is the weakest field (85%)** — free text absorbs both
   staleness and unsupported specifics. Structured fields did far better
   (`mcp_exists` 100%, `auth_methods` 95%). Scaling this pipeline means a
   controlled vocabulary or mandatory quoting for blockers.
5. **Two schema fields were the wrong shape**, and verification is what exposed
   them: binary access (needed `partial`, hit 2 of 20 sample apps) and binary MCP
   (needed first-party/community, reclassified 53 apps). Both changes came from
   apps the pipeline couldn't express, not from apps it got wrong.
6. **Catalogue decay is fast.** Two rebrands (FanBasis→Commas, Coda→Superhuman
   Docs) and two access-model changes (Google Ads, QuickBooks) inside ~13 months,
   in a 100-app sample. Re-verification needs to be scheduled, not one-off.
