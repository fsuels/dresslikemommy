# Merchant fix packet (updated 2026-11-23). Nothing applied.

## Fix 1 (re-scoped): US Worker feed 503 `feed_manifest_invalid_or_stale`
- Cause (VERIFIED by curl + code): the deployed Worker answers `/health` with `merchant-feed-reader`, i.e. the frozen read-only host (`src/host.js`): no cron, no Shopify token, no refresh. It serves only a manifest in R2 and rejects it when `sourceCompletedAt` is older than 48h (`maxFeedAgeHours`). The last publish was a manual run in September, so it is stale. Nothing refreshes it.
- Not the token: the host never uses one. The automatic entry `src/automation.js` (cron + queue + Shopify client-credentials auth) is NOT what is deployed. Last recorded dated 503 also 2026-09-25.
- Impact on traffic: LOW. Worklog anchor 2026-09-27 (owner-approved, read back then): the US/AU custom sources that fetched this URL were deleted; Merchant uses 33 Shopify App API sources. Not live-verified today (browser not verified).
- Fix options (CEO decides): A) leave as is and document it as retired (recommended: zero risk, no spend); B) deploy `automation.js` with client-credentials secrets and re-add it as a supplemental source for the enrichment attributes (needs Frank only if new Shopify app secrets are needed; Worker deploy needs CEO authority).
- Rollback for B: redeploy frozen read-only host, keep prior R2 manifest.
- Verify: Merchant > Data sources lists only Shopify App API sources with recent updates; for B also `curl -I .../feeds/us-en.tsv` = 200 and Merchant fetch status OK.

## Next live check (needs verified test Chrome profile)
Read per-market approved/limited/not approved vs 2026-09-27 baseline (179K / 5.42K / 2.24K of 187K), top issues: currency mismatch (1,281), missing price (611), missing availability (196), missing shipping, Return window/promotions/store rating Incomplete. Classify each as Shopify data, Shopify app/Merchant setting, or feed.

## Live diagnostic 2026-11-23 (LIVE_VERIFIED, read-only)
Baseline 2026-09-27: 187K offers (179K approved / 5.42K limited / 2.24K not approved). Now 252K: 204K / 46.5K / 621 / 1 under review. Not-approved fell 2.24K -> 621. Offer count grew (more variants/markets). Worker sources confirmed gone; 33 Shopify App API sources remain.

| # | Issue | Products | Class | Exact fix | Who |
|---|---|---|---|---|---|
| 1 | Over capacity for Shopping ads (CSS) | 39.3K | Merchant setting (paid-only) | None for free traffic. Paid ads ended: this "limited" mass does not block free listings. Optionally exclude Shopping ads destination per source. Do nothing now. | CEO (skip) |
| 2 | Missing shipping in some countries | 8,032 (6 countries) | Merchant setting | Add Merchant shipping policies for those countries (as done for BG/HR/MT 2026-09-27); identify the 6 via View products filter by country. Do not add non-Shopify-market countries. | CEO after country list; Frank only if login |
| 3 | Missing price | 103 | Shopify product data / app | Find the 103 (View products), likely zero-price or unpublished-in-market variants; fix price in Shopify or unpublish. | CEO |
| 4 | Shipping currency mismatch | 43 | Merchant setting | Edit shipping cost currency to match the price currency in the affected country's policy. | CEO |
| 5 | Product page unavailable | 11 | Shopify data | Check those 11 URLs for 404/redirect/password; fix or archive. | CEO |
| 6 | Live animals policy | 7 | Shopify data | Review titles (animal-print/pet wording) and reword; check a false positive. | CEO |
| 7 | Unsupported currency 29; Korean reg. number 29 | 29 each | Shopify market/app | Remove South Korea from targeted countries for those; fix currency of sale. | CEO |
| 8 | Image too small | 5 | Shopify product data | Replace images under 500x500 before 2027-01-31. | CEO |
| 9 | 2 sources "Needs update" (CZ, El Salvador/Mexico) | - | Shopify Google app | Open each source read-only first; resync from the Shopify Google & YouTube app. | CEO |
| 10 | Missing availability | 1 | Shopify data | Find the product, check inventory/availability. | CEO |

Rollback for all: each is a single reversible policy/product edit; record before-state before applying. Verify: re-open Needs attention and confirm the count dropped after the next 24h source refresh.
Top owner-visible win: not a fix list but the 8,032 missing-shipping products (free listing eligibility). Not yet read: per-country counts, free-listings-only status per market (use marketing method Free listings filter).

## Missing shipping, 6 countries (2026-11-23, LIVE_VERIFIED read-only; nothing applied)
Merchant issue "Missing shipping info in some countries": 8,032 products (3.2%), blocks Shopping ads AND Free listings in 6 countries: Bulgaria, Croatia, India, Israel, Malta, South Korea. Per-country product counts are not shown on the issue page (needs "View products" + country filter, not done).
Shopify (read-only query): all 6 active markets are AU, CA, Eurozone (EUR; includes BG, HR, MT), International (USD), UK, US. India, Israel and South Korea are in NO active market. Shipping profile has one method: "Free Standard Shipping" 0.00 USD, for the Epacket zone and Rest of world. No delivery window is stored in Shopify's rate; the only window the store has stated is the Merchant pattern 1-3 days handling + 8-12 days transit (EU policies, 2026-09-27).

| Country | Sold by store? | Action |
|---|---|---|
| Bulgaria, Croatia, Malta | Yes (Eurozone market, EUR) | Policy "Free standard shipping - Bulgaria Croatia Malta (EUR)" was added 2026-09-27 and after it the issue fell to Israel +2 (worklog). It is flagged again now: first READ that policy (page `/mc/shipping/services` did not render today, blank after 3 loads; retry later) and confirm it still lists BG/HR/MT, EUR 0.00, handling 1-3 d, transit 8-12 d (9-15 business days). If missing/changed, re-create exactly that. Also check whether a Shopify app source change re-targeted these countries without a rate. |
| India, Israel, South Korea | No (not in any Shopify market; buyers cannot check out) | Do NOT add shipping. Remove from targeting: in Merchant Center free listings/marketing methods country list (or exclude the countries in the Shopify Google & YouTube app markets). Korea also needs a business registration number (29 products). |

Exact policy entry if re-creating: service name "Free standard shipping - Bulgaria Croatia Malta (EUR)"; countries BG, HR, MT; currency EUR; cost 0.00 (free); handling 1-3 business days; transit 8-12 business days; no other promise. Rollback: delete that one policy. Verify: after 24-72h issue count drops; Overview "missing shipping" card disappears.
Who: CEO decides; applying is a Merchant setting write (no Frank needed unless login appears).
