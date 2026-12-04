# Price check, family sweaters and sweatshirts/hoodies, 2026-12-04 (read-only, measurement only)

- Active products in scope: 53. Checked: 5. Skipped: 48 (all "sin flete"; 14 of them also "sin coste").
- Fail under (a) 1-item order, fee charged once: 0 of 5 (landed >50% or net <35%).
- Fail under (b) 3-item order, fee spread: 0 of 5.
- Units sold in the last 60 days for failing products: none to list (no product fails). For context only, `_DATA.md` line 20 lists 60-day units for some of the passing ones (Nordic Yoke 30 etc.); those products are in the skipped group.
- Result in one line: every product that could be checked passes both tests with only 0.2 to 0.5 points of landed headroom for the worst variant under (a) (49.5% to 49.8%); the 48 skipped products could not be measured because no stored international freight exists for them.

## Collections used (Admin GraphQL, status ACTIVE only)
`family-sweaters`, `christmas-sweaters`, `matching-family-sweatshirts` (the `sweaters` collection was read but products only in it, the Mommy & Me and cardigan sets, are out of scope). 53 active products in the union; ARCHIVED and DRAFT excluded.

## Assumptions
- FX 6.6459 CNY per USD (the rate implied by the BuckyDrop quotes in the activation packets and the real rate of 2026-12-04 given in the task). Service fee CNY 13.5 per order.
- Landed = (unit cost CNY + domestic CNY + international freight CNY + service fee CNY) / 6.6459. (a) fee charged in full on a 1-item order. (b) fee/3 per item. Domestic and freight stay at the stored 1-item values in both cases (conservative for (b); a 3-item parcel would share part of them).
- Net % = 1 - landed % - payment fee - refund allowance, using the definition and numbers stored in the activation packets and `2026-09-27-buckydrop-profit-study/README.md`: payment fee 2.9% of price + USD 0.30 per order (an ESTIMATE in the source), refunds 3.7% of price, other deductions 0 (paid marketing ended). Under (b) the USD 0.30 is also spread over 3 items (0.10 each). `OPERATING_MODEL.md` itself does not state the fee numbers; the packets do.
- Shopify `inventoryItem.unitCost` is NOT the supplier cost: it is the accounting convention (50% of price; 48% on three sibling products), so it was not used. Supplier cost per variant, domestic CNY and international freight CNY come from the stored per-variant economics and freight quote in `ops/listings/<handle>-activation-packet.json` (the BuckyDrop calculator quotes of 2026-11-26 and 2026-12-01, chargeable weight by actual weight). Domestic CNY = packet domestic USD x 6.6459 (7.8; doodle 8.0). Doodle uses its two weight quotes (child 350 g CNY 65.60, adult 600 g CNY 91.06).
- Prices are the LIVE Shopify variant prices read today; each matched its packet price exactly. Every live variant of the five products was matched to a packet row (nothing missing).
- Stored quotes: the BuckyDrop quotes of 2026-11-26 expired after 72 h (2026-11-29); doodle's is from 2026-12-01. They were reused as instructed, not refreshed.
- Price needed = worst variant (by landed % under (b)) landed USD / 0.5, rounded UP to the next x4.99 or x9.99. It is the price for that single variant; a product with child and adult price groups would apply it to the group of that variant. When it equals or is below the current max price the product already passes.
- Not done: the 48 skipped products were not estimated with the old formula (45.4 + 8.2 per 100 g, fx 7.11) because the task asks to skip when no stored freight exists. Eight of them have a recipe with grams, so a freight estimate by that formula is possible if wanted, but it would be a model, not a stored quote.

## Checked products

| Product handle | Price range USD | Worst landed % (a) | Worst landed % (b) | Worst net % (a) | Worst net % (b) | Price for exactly 50% landed under (b), rounded up |
|---|---|---|---|---|---|---|
| nordic-half-zip-family-matching-sweaters | 48.99 - 53.99 | 49.7 | 47.2 | 43.2 | 46.1 | 54.99 (worst variant now 53.99) |
| vintage-argyle-family-matching-sweaters | 44.99 - 50.99 | 49.8 | 46.8 | 42.9 | 46.4 | 44.99 (worst variant now 44.99) |
| red-heart-family-matching-sweaters | 45.99 - 51.99 | 49.5 | 46.6 | 43.3 | 46.6 | 49.99 (worst variant now 51.99) |
| double-heart-family-matching-sweatshirts | 38.99 - 43.99 | 49.7 | 46.2 | 42.9 | 46.9 | 39.99 (worst variant now 38.99) |
| doodle-christmas-tree-family-matching-sweatshirts | 37.99 - 49.99 | 49.5 | 46.2 | 43.1 | 47.0 | 49.99 (worst variant now 49.99) |

## Skipped products (no stored international freight)

| Product handle | Reason |
|---|---|
| nordic-yoke-family-matching-sweaters | sin flete |
| christmas-reindeer-family-matching-sweaters | sin flete y sin coste |
| reindeer-row-family-matching-sweaters | sin flete |
| nordic-heart-reindeer-family-matching-sweaters | sin flete |
| santa-and-friends-family-matching-sweatshirts | sin flete |
| santa-tree-topper-family-matching-sweaters | sin flete |
| sky-blue-stripe-family-matching-sweatshirts | sin flete |
| little-heart-family-matching-sweatshirts | sin flete |
| jingle-bells-santa-family-matching-sweaters | sin flete |
| santa-hat-reindeer-family-matching-sweaters | sin flete |
| pom-pom-star-family-matching-sweaters | sin flete |
| santa-tree-delivery-family-matching-sweaters | sin flete y sin coste |
| candy-cane-reindeer-family-matching-sweaters | sin flete |
| nordic-reindeer-family-matching-sweaters | sin flete y sin coste |
| reindeer-string-lights-family-matching-sweaters | sin flete |
| christmas-stocking-family-matching-sweaters | sin flete y sin coste |
| polar-bear-christmas-family-matching-sweaters | sin flete y sin coste |
| together-heart-family-matching-sweaters | sin flete y sin coste |
| cable-horse-family-matching-tops | sin flete y sin coste |
| family-matching-oversized-heart-patch-sweaters-trendy-streetwear-style | sin flete y sin coste |
| family-matching-red-cable-knit-cardigans-elegant-heart-button-design | sin flete y sin coste |
| family-matching-cable-knit-sweaters-heart-embroidered-unisex-pullovers | sin flete y sin coste |
| matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids | sin flete y sin coste |
| happy-faces-family-matching-sweatshirts | sin flete |
| smiley-heart-family-matching-sweatshirts | sin flete |
| hooray-sun-family-matching-sweatshirts | sin flete |
| one-big-star-family-matching-sweatshirts | sin flete |
| san-francisco-family-matching-sweatshirts | sin flete |
| duck-parade-family-matching-sweatshirts | sin flete |
| make-life-sweet-family-matching-sweatshirts | sin flete |
| panda-family-matching-sweatshirts | sin flete |
| cute-happy-bunny-bear-family-matching-sweatshirts | sin flete |
| pure-joy-heart-family-matching-hoodies | sin flete |
| scribble-heart-family-matching-sweatshirts | sin flete |
| little-lamb-family-matching-sweatshirts | sin flete |
| starry-sky-family-matching-sweatshirts | sin flete |
| moon-and-star-family-matching-sweatshirts | sin flete |
| good-luck-smile-family-matching-sweatshirts | sin flete |
| eternal-bliss-hearts-family-matching-sweatshirts | sin flete |
| burgundy-trim-crew-daddy-and-me-sweaters | sin flete |
| burgundy-ruffle-mommy-and-me-sweaters | sin flete |
| nordic-hearts-siblings-christmas-sweaters | sin flete y sin coste |
| red-truck-siblings-christmas-sweaters | sin flete y sin coste |
| teddy-bear-siblings-christmas-sweaters | sin flete y sin coste |
| red-cable-crew-daddy-and-me-sweaters | sin flete |
| red-striped-cuff-daddy-and-me-sweaters | sin flete |
| red-cable-cardigan-mommy-and-me-sweaters | sin flete |
| red-lace-bow-mommy-and-me-sweaters | sin flete |
