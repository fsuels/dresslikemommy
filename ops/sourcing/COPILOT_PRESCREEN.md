# 1688 Sourcing Copilot pre-screen (interactive sourcing only)

Owner instruction 2026-12-04: start a sourcing search with the "1688 Sourcing Copilot" Chrome extension, because it screens faster.

Scope: interactive sessions that can drive Claude in Chrome on the verified **test** profile (Profile 1). The unattended `autosource` routine keeps its own steps in `AUTOSOURCE_RUNBOOK.md`; this file does not change them. One session at a time on 1688; never parallel-scan.

## What works (tested 2026-12-04, extension 1.2.5)

1. **Result-list data, 60 offers per page.** On a 1688 search page (`s.1688.com/selloffer/offer_search.htm?keywords=<GBK-encoded keyword>`) the extension prints under every product: category, annual sales volume, monthly consignment (dropship orders), **48h collection rate**, date of release with age in days, store age in years. Read all 60 at once with `copilot_prescreen.js` (run it with the Chrome `javascript_tool`). These are the same gates the hard rules use (pickup rate, release year, store age), so most offers can be rejected without opening them.
2. **Trend panel.** The "Trend" link under a product opens a panel with yearly sales, last-30-day sales, 30-day dropship orders, repurchase rate, 48h collection rate and a 90-day sales/price chart.
3. **Offer page bar.** On `detail.1688.com/offer/<id>.html` the "1688 official purchasing assistant" bar shows time to market, monthly transactions, monthly consignment, annual volume, review counts, plus picture download, SKU copy/export and "find products by title/image".

## What does not work

- **The side-panel chat** (opened from the extension icon in the Chrome toolbar). Claude's Chrome tools act only inside web pages; they cannot press toolbar icons or see the side panel. The chat's web app stays blank when opened as a normal page.
- The older standalone chatbot page loads and accepts messages, but answered every product query with a canned "no related information" reply (3 of 3). Do not rely on it.
- The "Accio" button only offers a desktop app download. Do not download it.

## How to use it in a round

1. Verify the Chrome test profile (myaccount.google.com shows the test user).
2. Open the search page for the category keyword; run `copilot_prescreen.js`; keep only rows that pass: 48h collection >= the hard-rule threshold, release date in the current year when "new design" is required, store age per the supplier rule.
3. Open only the survivors and continue with the normal gates (offer's own size chart, supplier credit page, weight, duplicates). The pre-screen never replaces those gates: the list values are the extension's summary, so re-read the supplier page before any build.
4. Supplier and offer URLs stay out of repo files, as always.

- Note: about a quarter of the rows are sponsored cards whose link has no offer id (`id` is null); open those by title only if they pass.

## AlphaShop, the 1688 AI agent (tested 2026-12-04)

Reached from the 1688 home page card "Alphashop | Business AI" (site alphashop.cn). The owner authorised it with the 1688 account on 2026-12-04; it is a normal web page, so Claude in Chrome can type questions and read answers. Badge says free for a limited time: never pay for it.

Modes: Insight (market trends), **Sourcing** (finds 1688 products and merchants), Inquiry (contacts suppliers: NOT allowed, it is outreach), Consult (general questions; answered "queue is crowded" on the test).

How to ask (owner tip, confirmed): one short request, then one filter at a time.
- Sourcing > mode menu > "Search Merchants by Product". Smart Mode failed twice with "User intent recognition failed".
- Good: product + one style word, about 10 to 20 characters. A short maternity gown request returned 10 real maternity gowns in about 40 seconds.
- Bad: one long request with every supplier rule. It returned evening dresses and a corduroy dress, none maternity.

What each answer gives (10 rows): product, price, merchant, years on 1688, 48-hour collection rate, delivery fulfilment rate, service score, quality refund rate, 30-day orders, minimum order, place of shipment, yearly sales. Clicking a row opens the real 1688 offer (store age matched on a spot check).

Do not trust its "fully meets your needs" marks:
- "Minimum order 1 piece" follow-up: it claimed 2 matches; all 10 rows showed minimum 2 or 3.
- Family pajama request: it marked 8 as matching; most were children-only pajamas, one used a trademarked character, one shop had a 2.9 service score.
- It returned 2019 to 2022 designs; it shows no listing date.

Best use: a fast first look at merchants for a product type (their vetting numbers in one table). Then use the Copilot list above on the survivors for listing date and volume, then the normal gates. Never press "Initiate an Enquiry".

## AlphaShop is step 2 of every sourcing turn (owner, 2026-12-05: "ask the 1688 AI")

Where: the Chrome **test** profile through Claude in Chrome (verify first: myaccount.google.com shows the test user). The app browser pane is NOT logged in to AlphaShop (it opens a login dialog); do not log in there. The 1688 lock (`state/SOURCING_LOCK`) covers this too: one session at a time.

Steps (worked on 2026-12-05, about 50 seconds per answer): alphashop.cn > Sourcing > mode menu > "Search Merchants by Product" > one short request in Chinese (product + one style word + season, e.g. 情人节情侣卫衣 爱心印花) > Enter > wait 50 s > read the page text. Ten rows come back with merchant, years, source-factory mark, place of shipment, quality refund rate, 90-day return rate, service score, 30-day orders, new items in 30 days; the filter bar offers "Primary Source Factory" and sorting by service score.

Use it to choose which 2 or 3 merchants deserve a shop visit: service score 4.0 or more, 5+ years, Guangdong first, low return rate. Fulfilment and 48-hour collection often show "-": read those on the shop's own page. Its "fully meets your needs" mark is not a gate. At most 3 requests per turn. Never press Inquiry or "Initiate an Enquiry". Never pay.

First live answer (couples Valentine heart sweatshirts): mostly cross-border print sweatshirts from shops with service scores 3.1 to 4.5 and 2-piece minimum; rows with service under 4.0 are skipped without opening.

Owner, 2026-12-05: use the page `alphashop.cn/sourcing` directly (it opens in Sourcing mode; reuse the open tab in the Chrome test profile instead of opening new ones), let this AI do the work it does well, and make it part of the process wherever possible:
- finding merchants for a product type with their vetting numbers (always);
- finding the same product at another maker when a listing's source is gone ("Upload product images" in the same box) for the old-listings check;
- comparing two or three makers for one product before qualifying.
What it cannot replace: the shop's own page for 48-hour collection and fulfilment, the offer's release year and size chart, the brand look-alike check and the economics.
