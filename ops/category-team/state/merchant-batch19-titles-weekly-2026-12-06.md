# Merchant batch 2026-12-06 (late): checklist proposal, SEO titles in the feed, free-listing week over week

Read-only. No Merchant Center or Shopify writes. Sources:
- Shopify Admin: all 357 active listings.
- Today's title receipts in ops/organic/receipts/2026-12-06/.
- Merchant item pages (US English).
- Merchant Analytics → Performance: Date tab, and Products tab for Nov 29–Dec 5 vs Nov 22–28. Read in the page; nothing downloaded.

## 1. Proposal for the listing-creation checklist (for the CEO)
One line, to add to the activation checklist (ops/prompts/START-HERE.md and the listing master prompt):

> Before activation, set mm-google-shopping.age_group on every variant from its size (months = infant; Child 1–4 Years = toddler; Child 5–12 Years = kids; 13+ and adult sizes = adult), keep shopify.fabric to at most 3 materials (main first), and have Merchant read the draft back.

**Superseded 2026-12-06 late:** the materials part is wrong. Google receives Material only when shopify.fabric has exactly one entry. The corrected line is in merchant-batch21-material-uk-mx-2026-12-06.md, section 1.

Why: today all 4 new drafts had no per-size age group, and red-heart-daddy had 4 materials. Without this line, every new family listing reaches Google as "adult" or "kids" for all its sizes.

## 2. SEO titles and Google free listings
- **The Google title is the SEO title.** The Google app sends the SEO title (meta title) plus the variant ("Size / Colour"), not the product title.
  - Example: "Matching Family Outfits – Red Cable Knit Heart Cardigans | Dress Like Mommy Child 2 Years / Pullover".
  - So **every SEO-title change also changes the free-listing title.**
  - Correction: earlier today I told Family Matching that the nordic-half-zip SEO title doesn't reach the feed. That was wrong. It does: Google shows "Matching Family Half-Zip Sweaters – Nordic Knit …". The change looks fine, so nothing needs undoing.
- **Changed today and checked in Merchant: 23 listings. All 23 already show the new title. Pending sync: 0.**
  - Family Matching "Matching Family Outfits –" titles: 9 (double-heart, eternal-bliss, red-cable cardigans, navy-stripe cardigans, scribble, smiley, together-heart, plus little-heart and red-heart, which were retitled again later to "Matching Family Valentine … – …" with no brand suffix).
  - Sibling Christmas titles: 3 (nordic-hearts, red-truck, teddy-bear).
  - Mommy pajama titles: 4 (vintage-cottage, bird-chirping, song-of-the-sea, summer-puppies).
  - Daddy titles: 2 (burgundy-trim, navy-cable).
  - SEO title test: 3 (pure-joy, pink-resort, embroidered-heart).
  - Family nordic-half-zip: 1.
  - sky-blue-stripe: 1.
  - The 5-listing suffix-removal test is read separately at 2026-12-07 03:30Z.
- **Length.**
  - Google's limit is 150 characters. **0 of 357** active listings go over it, even with the longest variant added.
  - The median SEO title is 58 characters; the median full feed title is 86.
  - 33 SEO titles alone run past about 70 characters, the point where Shopping cards usually cut. 350 of 357 full titles (with size and colour) run past it, so the size and colour usually get cut on cards. That's normal and harmless.
  - Watch point: the new "Matching Family Outfits – …" pattern puts 26 generic characters before the design name. On narrow cards, the design name ("Double Heart", "Scribble Heart") is what gets squeezed.
  - I couldn't confirm the displayed card title from here. Google may rebuild titles on display, which is what tomorrow's suffix test checks.

## 3. Free listings by category, last 7 days vs the 7 before
Totals (Merchant Date tab, all traffic; paid ads are off, so this is free listings):

| Week | Impressions | Clicks | CTR | Purchases (Google-attributed) |
|---|---|---|---|---|
| Nov 8–14 | 86.5K | 221 | 0.26% | 1 |
| Nov 15–21 | 90.3K | 252 | 0.28% | 4 |
| Nov 22–28 | 100.3K | 269 | 0.27% | 4 |
| **Nov 29–Dec 5** | **177.8K** | **350** | 0.20% | 3 |

Clicks by our category: every click is counted; titles were classified by keyword in all languages, and 3–5 clicks a week stay unclassified.

| Category | Nov 22–28 | Nov 29–Dec 5 | Change |
|---|---|---|---|
| Family Matching | 111 | 148 | +33% |
| Mommy & Me | 99 | 104 | +5% |
| Daddy & Me | 23 | 48 | +109% |
| Maternity | 30 | 44 | +47% |
| Siblings | 1 | 3 | |
| Couples | 0 | 0 | |
| unclassified | 5 | 3 | |
| **Total** | **269** | **350** | **+30%** |

Impressions (top 500 offers each week, so a lower bound):
- Family Matching 21.6K → 52.9K
- Daddy & Me 3.4K → 22.9K
- Mommy & Me 5.0K → 15.2K
- Maternity 3.0K → 2.7K
- Siblings about 0.3K both weeks

Reading:
- Free listings are moving: clicks rose four weeks in a row (221 → 252 → 269 → 350).
- The last week's jump comes from Family Matching and Daddy & Me Christmas knits and pajamas.
- CTR fell to 0.20% because impressions grew faster than clicks. Much of the new exposure is Christmas items, including Spanish offers in Mexico, where we're priced high (Frank's January price review).
- Mommy & Me is flat. Couples gets no free clicks yet. Siblings is tiny.
- Purchases attributed by Google stay at 3–4 a week.

## Recommendation
1. CEO adds the one checklist line in section 1. It's cheap and stops new listings being born "adult".
2. Every SEO-title owner should now treat a title change as a Google change: send the title and description together (team rule), and have Merchant read the feed back.
3. To Frank: free-listing clicks +30% week over week and up four weeks in a row; Daddy & Me doubled; Mommy & Me flat; Couples still at zero. No new decision is needed from him.
