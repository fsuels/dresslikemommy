# Merchant batch 40 (2026-12-06, read about 19:20–19:45Z): listings activated in the last 30 days, traction and feed status

Read-only. No Shopify or Merchant writes.
- **Listings:** Shopify Admin API, active products published since 2026-11-06. 36 found; none older were republished in the window.
- **Traffic:** Merchant Analytics → daily breakdown → Date tab, filtered by Product ID (`shopify_US_<product>`). Last 28 days, all countries, free listings.
  - Merchant data ends **Dec 5**, so the Dec 5 listings have one day (day 0) and the Dec 6 listings none.
  - "<20" means Google hides a day under 20 impressions; totals below count those days as 0, so they are lower bounds.
- **Status and attributes:** one child variant per listing (Couples and Maternity: the first size), en-US item page.
- Chrome test profile, while the rotation said WAIT. One tab, closed afterwards.

## 1. Traction by cohort

| Cohort | Listings | First impression | Impressions to Dec 5 | Clicks | Click rate |
|---|---|---|---|---|---|
| **Nov 26** (Family knits + Mommy cardigan set), 9 days live | 5 | **Nov 27, day 1, all 5** | 1,567+ | 18 | **1.15%** |
| **Dec 1 Maternity gowns**, 4 days live | 7 | Dec 2–3 (day 1–2) | 1,401+ | 8 | 0.57% |
| **Dec 1 others** (doodle Christmas sweatshirt, pumpkin and cozy-fleece Siblings, puppy pajamas) | 4 | Dec 3 (day 2) | 524+ | **0** | 0% |
| Dec 5 (Valentine knits, raglans, Couples red-diamond) | 11 | only "<20" on Dec 5 (day 0), all 11 together | <20 | 0 | too early |
| Dec 6 (Couples, Siblings, Daddy raglan) | 9 | no Merchant data yet | | | too early |

**Per listing** (impressions / clicks to Dec 5; daily impressions in brackets):

| Listing | Type | Imp. | Clicks | Read |
|---|---|---|---|---|
| nordic-half-zip (Family) | everyday knit | 544 | 7 | **traction**: clicks on 6 of 9 days (28→86/day) |
| red-heart (Family) | Valentine knit | 407 | 4 | **traction** (21→71/day) |
| vintage-argyle (Family) | everyday knit | 311+ | 3 | **traction** |
| heart-button cardigan-dress set (Mommy) | knit set | 30+ (under 20 a day except Dec 4) | 4 | small exposure but clicking |
| double-heart (Family) | print sweatshirt | 275+ | **0** | no traction |
| one-shoulder-rosette (Maternity) | gown | 272+ | 2 | traction |
| ruffle-cloud-3d-bodice (Maternity) | gown | 105+ | 3 | traction |
| rose-hem-tulle (Maternity) | gown | 245+ | 1 | some |
| ruffle-collar-organza (Maternity) | gown | 222 | 1 | some |
| champagne-tulle puff-sleeve (Maternity) | gown | 116+ | 1 | some |
| boho-lace 2-piece set (Maternity) | two-piece set | 299 | **0** | none (two-piece sets were 0.24% in batch 35) |
| satin-statement puff-sleeve (Maternity) | gown (Ivory first) | 142 | 0 | none yet |
| cozy-fleece pajamas (Siblings) | pajamas | 300 | **0** | none |
| puppy-good-night fleece pajamas (Mommy) | pajamas | 111+ | 0 | none |
| doodle-christmas-tree sweatshirts (Family) | Christmas print | 57+ | 0 | none (and in the 03:30Z suffix test) |
| pumpkin-patch sweaters (Siblings) | Halloween/fall print | 56+ | 0 | none, off-season |

**Correction to batch 34:** red-diamond-knit (Mommy) "2 clicks" was a fuzzy title mismatch. Every Dec 5–6 product (IDs 9609…) together had under 20 impressions and 0 clicks on Dec 5.

## 2. Feed status and attributes (36 of 36 read)

- **All 36 are Approved.** Every one has gender and size.
- **Maternity:** each gown shows 1 "Needs attention" item, the ads-only item seen before (batch 33). Nothing on free listings.
- **Age group wrong on 8 new listings.** Child sizes go to Google as **Adult**: doodle-christmas-tree, navy-raglan (Family), red-diamond-knit (Family), puppy-good-night, red-diamond-knit (Mommy), burgundy-heart-knit (Mommy), red-diamond-knit (Daddy), navy-raglan (Daddy).
  - **All 8 are inside the staged age-group fix** waiting for Frank's yes (batch 32).
- **Siblings (5 new):** Child 1-2 / 2 Years sizes go as Kids rather than Toddler, because the product value is "kids". It's a small mismatch, not in the fix. The owner can choose whether to add variant values.
- **Colour:** correct on all except the four navy-raglan listings (Family, Siblings, Couples, Daddy), which reach Google as "beige/blue/red" rather than Navy. It's a multi-value colour from the listing's colour setup; not wrong, but vague. Owners' call.

## 3. What this says about new listings vs fixing old ones

1. **New listings get impressions fast:** day 1–2 after publishing, with no indexing request.
   - Within a week, a new everyday knit reaches **40–85 impressions a day**. That's about the same daily exposure as the store's best established knits (nordic-yoke averages ~43 a day over 28 days).
   - **There's no long ramp to wait out.**
2. **Product type decides clicks, the same pattern as batches 34–36:**
   - **Everyday and Valentine knits:** 14 clicks on 1,262 impressions in 9 days (1.1%) from the three sweaters, plus 4 clicks from the cardigan-dress set; the one print sweatshirt (double-heart) got none.
   - **Gowns:** 0.57%, the Maternity average.
   - **Pajamas, print sweatshirts, the Christmas doodle and the Halloween pumpkin:** 0 clicks on ~1,100 impressions.
3. **New vs old:**
   - A new knit listing earns about 1 click a day within its first week.
   - Of the old-listing fixes, the title change is unproven (batch 37) and photos are held until 12-26.
   - The one old-listing fix with clear value is the **age-group write**. It's one command and also corrects 8 of these new listings.

## Recommendation
1. **Keep new everyday and Valentine knit listings first.** They earn traction within days, so they're worth more than reworking old titles.
2. **Don't build more pajamas, novelty-print sweatshirts or off-season prints now.** 0 clicks from 5 of them.
3. **The age-group yes from Frank** is the cheapest old fix. It also helps new listings, since 8 of the 36 are sent as Adult.
4. **Re-read the Dec 5–6 cohort (20 listings) on Dec 9–10**, as already scheduled for Couples.
