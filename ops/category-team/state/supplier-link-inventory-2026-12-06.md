# Supplier-link inventory (Experto Couples, 2026-12-06, read-only)

Scope: files on origin/main that mention a supplier domain (1688, taobao, alibaba/aliexpress, buckydrop). Counted with git grep at the tip of the day; no URL or id is copied here. "Files with ids" = the file holds at least one offer-style link (an offer page link, an offer-id URL parameter, or a buckydrop link with a number). Read-only: nothing was changed.

Totals: 895 files mention a supplier domain; 580 hold offer-style links (about 86426 links in all, most in a few big exports).

Limits: (1) bare offer ids written without a domain (maker tables, autosource_seen.json, expert logs) are not counted, because they look like 13-digit Shopify ids; a second pass needs a context rule (for example "offer" or a 1688 column header next to the number). (2) Removing a link from the current files does not remove it from git history; that needs a history rewrite and a force push, which is the owner's call and not proposed here.

## By first and second folder

| Folder | Files | Files with ids | Offer-style links |
|---|---|---|---|
| ops/sourcing | 298 | 237 | 27998 |
| dresslikemommy-growth-2026/02_AUDIT_PACKETS | 230 | 20 | 7999 |
| ops/listings | 226 | 222 | 1605 |
| (repo root) | 33 | 33 | 602 |
| ops/scripts | 31 | 13 | 14 |
| ops/feed-engineering | 23 | 23 | 16602 |
| scripts/validateFeed | 12 | 12 | 1236 |
| dresslikemommy-growth-2026/01_EXPORTS_RAW | 7 | 6 | 23244 |
| ops/tests | 5 | 1 | 13 |
| ops | 4 | 0 | 0 |
| ops/redirect_audit | 4 | 4 | 179 |
| sections | 4 | 0 | 0 |
| GPT | 3 | 3 | 1167 |
| snippets | 3 | 0 | 0 |
| assets | 2 | 0 | 0 |
| ops/content | 2 | 2 | 2 |
| ops/marketing | 2 | 0 | 0 |
| uploads | 2 | 2 | 3 |
| dresslikemommy-growth-2026/03_LOCAL_ANALYSIS | 1 | 1 | 5540 |
| ops/category-team | 1 | 0 | 0 |
| ops/prompts | 1 | 0 | 0 |
| ops/reports | 1 | 1 | 222 |

## By kind (live vs old)

| Group | Where | Files | Files with ids | Links | What it is / risk |
|---|---|---|---|---|---|
| A. Guards: theme blocklists | sections/, snippets/, assets/ (9 files) | 9 | 0 | 0 | Domain names only, no ids: the theme hides a public brand/vendor value that looks like a supplier site. KEEP; removing them would reopen leaks. |
| A. Guards: leak checks and tools | ops/scripts, ops/tests (files with domain only) | 22 | 0 | 0 | Leak guards, gate checks and 1688 tools (regex for /offer/ ids, domain blocklists). KEEP. |
| B. Frozen exports and snapshots | dresslikemommy-growth-2026/01_EXPORTS_RAW, 03_LOCAL_ANALYSIS; ops/feed-engineering (2026-03 phases); scripts/validateFeed/reports2-4; ops/redirect_audit; ops/reports; GPT/products_export*; ops/content/pdp-audit; root products_export_1 2_IMPORT_READY.csv and merchant_center_audit* | 56 | 55 | 48753 | Old Shopify/feed exports that still carry vendor URL fields. No live tool reads them (checked: translation pollers match only "resourceUrl"; feed builders read live Shopify). Safest first batch. |
| C. Old audit packets | dresslikemommy-growth-2026/02_AUDIT_PACKETS | 230 | 20 | 7999 | Mostly domain mentions in checklists (210 files, no ids); about 20 files hold ids (margin/CAC export pack, vendor-url-leak cleanup packet, an ads monitor). Historical evidence: redact values, keep text. |
| D. Sourcing run outputs | ops/sourcing/2026-04-* dated run folders, detail-enrichment, demo-shortlist | 286 | 233 | 27984 | Output of 1688_sourcing_* tools (CSV/JSON/HTML per run). The dashboard and enrich scripts read a run folder only when pointed at it; no scheduled job uses the April runs (autosource uses ops/sourcing/state/). Redact or move out once the owner agrees they are history. |
| E. Listing records | ops/listings (md/json/csv), root and uploads/ listing md + import csv, a few ops/scripts listing copies | 269 | 265 | 1661 | Each listing file names its source offer; this is how an order gets fulfilled. The private ~/.config source-index already maps handle to offer for many listings. Move the link to the private index FIRST (check every handle is there), then replace the URL with "source: private index". |
| F. Live sourcing state and maker docs | ops/sourcing/state/* (decisions, gown files, search history, autosource_seen), sample-candidates.csv, TRUSTED-SUPPLIERS.md, FOLLOWED_SUPPLIERS_FEED.md, COPILOT_PRESCREEN.md | 12 | 4 | 14 | Read by autosource.py and by experts every turn. autosource_seen.json and the maker docs hold BARE offer ids (no domain), which this scan does not count. Needs a code change (state path to ~/.config) and a reviewed move; do last. |
| G. Running notes | ops/ root docs (worklog, problem tracker, marketing logs, prompts), ops/category-team | 11 | 3 | 15 | Mostly rules text (for example "never use the BuckyDrop search box"): KEEP. 3 files here (the root master plan, GPT/listing-generator-prompt.md and one more) hold a few example links: redact those with step 2. |
| (other) | not matched above | 0 | | | |

## Safest cleanup order (proposal)

1. **Group B first, one scripted commit.** Replace each offer-style link inside a field with `[supplier link removed]`, keep the CSV columns, JSON keys and row counts. Check after: every JSON still parses, every CSV has the same header and row count, `git diff --stat` touches only group B, the leak-guard tests still pass (`ops/tests/test_vendor_url_leak_guard.py`, `test_product_tag_source_leaks.py`). Nothing reads these files, so nothing can break.
2. **Group C** with the same script: only the ~20 packet files with ids; keep prose untouched.
3. **Group D** after the owner says the April 2026 runs are history: same redaction, or move the folders to ~/.config/dresslikemommy/sourcing-private/ and leave a README stub. Check the dashboard still starts on a fresh run.
4. **Group E** only after a coverage check: for every handle in ops/listings, the private source-index must hold its offer (build the missing rows from the current files first, privately). Then replace the link line with "source: private index (handle)". Fulfilment must be tested on one real order lookup before the batch.
5. **Group F last, as a small code change:** point autosource.py state and the maker docs' offer columns to the private folder; keep shop names and numbers in the repo. Needs Calidad review because experts read these every turn.
6. **Never touch groups A and G:** they are the blocklists and rules that stop leaks.

Recommendation: run step 1 now (biggest share of links, zero readers), then decide step 4 with the CEO because listing files are the fulfilment lookup.