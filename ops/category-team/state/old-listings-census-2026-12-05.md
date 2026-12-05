# Old-listings census (read-only), 2026-12-05

Purpose: owner asked (2026-12-04) that old listings be checked: re-source with another maker, else archive, so orders are not cancelled. Nothing was written to the store.

## 1. Method and limits
1. Shopify Admin read-only: 338 ACTIVE products (createdAt, category1 metafield, inventory) and 130 orders of 2026-10-07 to 2026-12-05 (the token sees only ~60 days), plus the repo export of 87 orders 2025-04-28 to 2026-04-28. Units exclude cancelled/refunded orders.
2. No Shopify field records a maker or offer (vendor is the store name; only 3 products carry a BuckyDrop metafield). "Source recorded" = the repo or private notes hold a maker/offer for the handle: listing recipe in ops/listings (155 handles), private sourcing recipes/rounds, or a BuckyDrop metafield. Match is by handle text, so a few false positives or negatives are possible.
3. Creation year is the Shopify createdAt of the product; bulk re-imports mean it can be later than the real age of the design. No sales are visible for 2019-2024 or 2026-04-29 to 2026-10-06, so "zero units" means zero in the visible windows only.
4. Cancelled/refunded = orders with cancelledAt or financial status REFUNDED. Open order age is measured from now (2026-12-05).
5. Class priority is R1 > R2 > R3 > R4; R5 = the remainder (created 2026-09 or later, no source, no sales). Offer ids, URLs and order numbers are deliberately left out.

## 2. Totals (338 ACTIVE; no active product has zero stock)
| Bucket | Active | Source recorded | Source not recorded |
|---|---|---|---|
| created 2022 | 5 | 0 | 5 |
| created 2024 | 84 | 3 | 81 |
| created 2026 | 249 | 152 | 97 |
| family-matching | 144 | 99 | 45 |
| mommy-and-me | 110 | 42 | 68 |
| maternity | 30 | 7 | 23 |
| daddy-and-me | 49 | 5 | 44 |
| couples | 0 | 0 | 0 |
| siblings | 5 | 2 | 3 |
| other | 0 | 0 | 0 |
| TOTAL | 338 | 155 | 183 |
Year x category without source: 2022 mommy-and-me 5; 2024 mommy-and-me 40, family-matching 24, daddy-and-me 17; 2026 daddy-and-me 27, maternity 23, mommy-and-me 23, family-matching 21, siblings 3. Couples: 0 active listings.

## 3. Risk classes
Counts: R1 0, R2 49, R3 114, R4 155, R5 20 (sums to 338). R2 by category: mommy-and-me 17, daddy-and-me 15, family-matching 10, maternity 7. R3: mommy-and-me 51, family-matching 34, daddy-and-me 29. R4: family-matching 99, mommy-and-me 42, maternity 7, daddy-and-me 5, siblings 2.

### R1 CANCELLED (active products in a cancelled or refunded unfulfilled order): 0
All 12 products ever in a cancelled/refunded order are already ARCHIVED, so no active listing carries a cancellation. Live window: 8 orders, 7 reason INVENTORY and 1 CUSTOMER, all unfulfilled and refunded. Archived products (handle, times cancelled lines, reason):
- snowflake-reindeer-family-matching-onesie-pajamas: 3 lines, inventory, 2026-10/11
- ho-ho-santa-family-matching-sweaters: 5 lines, inventory, 2026-10/11
- fairy-tale-messenger-mommy-and-me-pajamas: 3 lines, inventory, 2026-10/11
- bamboo-garden-panda-mommy-and-me-pajamas: 2 lines, inventory, 2026-10/11
- tiered-smocked-mommy-and-me-dresses: 2 lines, inventory, 2026-10/11
- flamingo-mommy-and-me-swimsuits: 2 lines, inventory, 2026-10/11
- grapevine-mommy-and-me-pajamas: 2 lines, customer, 2026-10/11
- Export (2025-04 to 2026-04, no reason stored): 6 cancelled/refunded orders on 5 products, all archived or removed (family-matching-rainbow-striped-sweater x3 lines, mother-daughter-flag-maxi-dress x2, mommy-and-me-matching-floral-print-jumpsuits-sleeveless-and-long-sleeve-options x2, plus a rainbow-stripe jumpsuit set and a color-block one-piece swimsuit).

### R2 SELLING, SOURCE UNKNOWN: 49 products, 179 units (130 in the live window). Top 40 by units (category, units):
  tropical-palm-floral-family-matching-shirt-and-dress-set (fam,17), cream-heart-mommy-and-me-cardigans (mom,12),
  matching-dad-and-son-green-stripe-swim-trunks-beach-shorts (dad,9), matching-mom-child-one-shoulder-swimsuit (mom,7), tropical-meadow-family-matching-set (fam,7),
  vintage-cottage-floral-mommy-and-me-pajama-set (mom,6), autumn-woodland-bunny-mommy-and-me-pajamas (mom,6),
  father-and-son-matching-swim-trunks-classic-paisley-pattern-in-blue-and-yellow (dad,5),
  elegant-matching-family-outfits-light-blue-halter-dresses-casual-t-shirt-set-for-summer (fam,5),
  men-kids-matching-tropical-leaf-print-cotton-short-sleeve-shirt-cream-green (dad,5),
  men-s-kids-matching-tropical-floral-cotton-shirt-short-sleeve-button-up-white-holiday-resort-print-dad-son (dad,5),
  green-tropical-leaf-daddy-and-me-matching-swim-shorts-for-pool-days (dad,5), navy-sprig-mommy-and-me-dresses (mom,5), together-heart-family-matching-sweaters (fam,5),
  daddy-baby-matching-daddysaurus-and-babysaurus-t-shirt-set-fun-dinosaur-dad-and-baby-outfit (dad,4), matching-dad-son-navy-tropical-cotton-shirts (dad,4),
  matching-men-s-and-boys-100-cotton-floral-short-sleeve-button-up-shirt-navy-multi (dad,4), father-son-matching-cotton-tropical-shirts-black-white-palm-print (dad,4),
  blue-tropical-floral-family-matching-beach-dress-and-shirt-set (fam,4), sunshine-daisy-family-matching-set (fam,4), blue-paisley-mommy-and-me-swimsuits (mom,3),
  navy-orange-floral-mommy-and-me-dresses (mom,3), matching-family-denim-button-up-shirts-casual-unisex-jean-jackets-for-parents-and-kids (fam,3),
  gradient-ombre-family-matching-outfits-pink-blue-t-shirts-with-white-shorts-set (fam,3), tropical-floral-family-matching-shirt-and-dress-outfit-set (fam,3),
  color-block-mommy-and-me-swimsuits (mom,2), watercolor-stripe-mommy-and-me-maxi-dresses (mom,2),
  matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids (fam,2), black-and-white-stripe-mommy-and-me-sweaters (mom,2),
  cute-matching-mom-and-daughter-cartoon-pajama-set-fun-and-cozy-sleepwear (mom,2), vibrant-rainbow-maxi-dress-set-for-mom-and-daughter-colorful-summer-matching-outfits
  (mom,2), blue-watercolor-floral-mommy-and-me-dresses (mom,2), father-baby-mr-fix-it-mr-broke-it-matching-t-shirt-onesie-set-perfect-gift-for-handy-dads (dad,2),
  father-baby-player-1-and-player-2-matching-t-shirt-onesie-set-perfect-gamer-dad-gift (dad,2), father-and-baby-matching-pizza-slice-t-shirts-whole-pizza-slice-set
  (dad,2), daddy-and-me-matching-floral-shirts-black-rose-print-short-sleeve-button-up-set (dad,2), navy-floral-cotton-short-sleeve-button-down-shirt-for-men-boys
  (dad,2), matching-dad-son-cotton-hawaiian-shirts-palm-print-men-kids (dad,2), polar-adventure-mommy-and-me-pajamas (mom,2),
  bamboo-garden-panda-cotton-mommy-and-me-pajamas (mom,2)

### R3 OLD, SOURCE UNKNOWN, NO SALES: 114 products (created 2022: 4, 2024: 63, 2026 before Sept: 47). Oldest 40:
  mom-child-matching-two-piece-swimsuit (mom,2022-01), matching-mommy-and-me-hollow-out-bikini (mom,2022-01), matching-mommy-me-orange-print-swimsuit (mom,2022-01),
  matching-mommy-me-sunflower-print-swimsuit (mom,2022-01), rainbow-trim-mommy-and-me-swimsuits (mom,2024-02), red-botanical-mommy-and-me-swimsuits (mom,2024-02),
  blue-baroque-mommy-and-me-swimsuits (mom,2024-02), leopard-ruffle-mommy-and-me-swimsuits (mom,2024-02), animal-ruffle-mommy-and-me-swimsuits (mom,2024-02),
  red-tropical-mommy-and-me-swimsuits (mom,2024-02), tropical-zip-mommy-and-me-swimsuits (mom,2024-02), leopard-mesh-mommy-and-me-swimsuits (mom,2024-02),
  pastel-mermaid-mommy-and-me-swimsuits (mom,2024-02), pink-tropical-mommy-and-me-swimsuits (mom,2024-02), cow-print-mommy-and-me-swimsuits (mom,2024-02),
  tropical-floral-mommy-and-me-swimsuits (mom,2024-02), chic-mother-daughter-two-piece-swimsuit-family-matching-swimwear-in-vibrant-colors (mom,2024-02),
  ruffle-top-mommy-and-me-swimsuits (mom,2024-02), ring-accent-mommy-and-me-swimsuits (mom,2024-02), flower-accent-mommy-and-me-swimsuits (mom,2024-02),
  chic-mother-daughter-matching-swimsuit-set-with-floral-cover-up-family-beachwear-collection (mom,2024-02), tie-shoulder-mommy-and-me-swimsuits (mom,2024-02),
  geometric-print-mommy-and-me-swimsuits (mom,2024-02), swirl-print-mommy-and-me-swimsuits (mom,2024-02), abstract-print-mommy-and-me-swimsuits (mom,2024-02),
  father-and-son-matching-swim-trunks-tropical-floral-print-family-swimwear (dad,2024-02), father-and-son-matching-swim-trunks-tropical-paradise-red-and-green-print
  (dad,2024-02), father-and-son-matching-swim-trunks-bold-cow-print-family-beachwear (dad,2024-02),
  tropical-flair-father-and-son-matching-swim-trunks-flamingo-and-foliage-print (dad,2024-02), dynamic-duo-father-and-son-matching-swim-trunks-family-beachwear-set
  (dad,2024-02), pink-halter-mommy-and-me-dresses (mom,2024-10), sunshine-yellow-mommy-and-me-maxi-dresses (mom,2024-10), sunflower-mommy-and-me-maxi-dresses
  (mom,2024-10), floral-smocked-mommy-and-me-dresses (mom,2024-10), black-floral-mommy-and-me-maxi-dresses (mom,2024-10),
  matching-family-yellow-beach-outfits-summer-vacation-dresses-shorts-set (fam,2024-10), matching-family-beach-outfits-holiday-palm-tree-print-summer-dresses-shorts-set
  (fam,2024-10), tropical-matching-family-beach-outfits-colorful-leaf-print-summer-dresses-shorts-set (fam,2024-10), cream-chiffon-mommy-and-me-maxi-dresses
  (mom,2024-10), vibrant-print-mommy-and-me-maxi-dresses (mom,2024-10)

### R4 SOURCE KNOWN: 155 products (152 created 2026, 3 created 2024; 33 sold in the visible windows). Oldest 40 by creation date (re-check on 1688, oldest first; the last check date is not recorded per product):
  family-matching-cable-knit-sweaters-heart-embroidered-unisex-pullovers (fam,2024-12), family-matching-red-cable-knit-cardigans-elegant-heart-button-design
  (fam,2024-12), family-matching-oversized-heart-patch-sweaters-trendy-streetwear-style (fam,2024-12), pink-wrap-mommy-and-me-bikini-set (mom,2026-02),
  mommy-and-me-french-halter-neck-tiered-dress-white-cotton-silk-sleeveless-a-line-beach-dress (mom,2026-03),
  lavender-mommy-and-me-floral-applique-sleeveless-ruffle-dress (mom,2026-03), little-pear-mommy-and-me-pajamas (mom,2026-04), white-lace-mommy-and-me-dresses
  (mom,2026-04), powder-blue-mommy-and-me-set (mom,2026-04), pastel-bloom-mommy-and-me-dresses (mom,2026-04), pink-horizon-family-matching-set (fam,2026-04),
  ivory-ruffle-mommy-and-me-dresses (mom,2026-04), safari-caravan-family-matching-set (fam,2026-04), trail-plaid-family-matching-set (fam,2026-04),
  fresh-blue-plaid-family-matching-set (fam,2026-04), ivory-stripe-cargo-family-matching-set (fam,2026-04), summer-sky-stripe-family-matching-set (fam,2026-04),
  blush-garden-mommy-and-me-swimsuits (mom,2026-04), pink-lace-garden-mommy-and-me-dresses (mom,2026-04), green-lace-garden-mommy-and-me-dresses (mom,2026-04),
  citrus-bloom-family-matching-set (fam,2026-04), ivory-cascade-mommy-and-me-set (mom,2026-04), ivory-bow-back-mommy-and-me-dresses (mom,2026-04),
  denim-blue-family-matching-set (fam,2026-04), indigo-pocket-family-matching-set (fam,2026-04), bluebell-meadow-family-matching-set (fam,2026-04),
  washed-denim-family-matching-vests (fam,2026-04), scarlet-blossom-family-matching-set (fam,2026-04), blue-apricot-heart-family-matching-tops (fam,2026-04),
  black-white-spelling-family-matching-tops (fam,2026-04), green-palm-safari-family-matching-set (fam,2026-04), polka-dot-mommy-and-me-dresses (mom,2026-04),
  black-bow-mommy-and-me-set (mom,2026-04), skyfade-family-matching-set (fam,2026-04), ivory-linen-family-matching-set (fam,2026-04), terracotta-tile-family-matching-set
  (fam,2026-04), ocean-dot-family-matching-set (fam,2026-04), cable-horse-family-matching-tops (fam,2026-04), emerald-leaf-family-matching-set (fam,2026-04),
  ivory-dot-mommy-and-me-dresses (mom,2026-04)

### R5 (not asked): 20 products created 2026-09 or later, no source, no sales (maternity 16, siblings 3, family-matching 1). Verify after R2 to R4.

## 4. Open orders older than 72 hours, not fulfilled
16 orders (oldest 886 h partially fulfilled; then 671, 306, 301, 289, 229, 209, 202, 182, 134, 111, 111, 102, 100, 93, 76 h). 10 more open orders are under 72 h (not listed). Product handles in these 16 (source recorded Y/N):
  matching-mom-child-one-shoulder-swimsuit (N), pink-resort-ruffle-mommy-and-me-dresses (Y), watercolor-stripe-mommy-and-me-maxi-dresses (N),
  reindeer-row-family-matching-sweaters (Y), blue-paisley-mommy-and-me-swimsuits (N), christmas-reindeer-family-matching-sweaters (Y),
  nordic-heart-reindeer-family-matching-sweaters (Y), matching-dad-and-son-green-stripe-swim-trunks-beach-shorts (N), tiered-ruffle-tulle-off-shoulder-maternity-gown (N),
  cream-heart-mommy-and-me-cardigans (N), smiley-heart-family-matching-sweatshirts (Y), rainbow-hearts-mommy-and-me-pajamas (Y), nordic-yoke-family-matching-sweaters (Y)
Plus one line of a father-and-son paisley swim-trunks product that is no longer active (order 301 h). Highest risk of becoming a cancellation: the 886 h, 671 h and 301 h orders (swimwear and summer dresses, off-season, makers may have stopped), and reindeer-row (2 orders, 289-306 h).

## 5. Proposed order of work (10 per category at most; R2 by units, then R3 oldest, then R4 oldest)
- family-matching (verify R2 first):
  tropical-palm-floral-family-matching-shirt-and-dress-set, tropical-meadow-family-matching-set,
  elegant-matching-family-outfits-light-blue-halter-dresses-casual-t-shirt-set-for-summer, together-heart-family-matching-sweaters,
  blue-tropical-floral-family-matching-beach-dress-and-shirt-set, sunshine-daisy-family-matching-set,
  matching-family-denim-button-up-shirts-casual-unisex-jean-jackets-for-parents-and-kids, gradient-ombre-family-matching-outfits-pink-blue-t-shirts-with-white-shorts-set,
  tropical-floral-family-matching-shirt-and-dress-outfit-set, matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids
- mommy-and-me (verify R2 first; the 2024 swimsuits (R3) are off-season, archive if no maker answers):
  cream-heart-mommy-and-me-cardigans, matching-mom-child-one-shoulder-swimsuit, vintage-cottage-floral-mommy-and-me-pajama-set,
  autumn-woodland-bunny-mommy-and-me-pajamas, navy-sprig-mommy-and-me-dresses, blue-paisley-mommy-and-me-swimsuits, navy-orange-floral-mommy-and-me-dresses,
  color-block-mommy-and-me-swimsuits, watercolor-stripe-mommy-and-me-maxi-dresses, black-and-white-stripe-mommy-and-me-sweaters
- daddy-and-me (R2 swim trunks and shirts first):
  matching-dad-and-son-green-stripe-swim-trunks-beach-shorts, father-and-son-matching-swim-trunks-classic-paisley-pattern-in-blue-and-yellow,
  men-kids-matching-tropical-leaf-print-cotton-short-sleeve-shirt-cream-green,
  men-s-kids-matching-tropical-floral-cotton-shirt-short-sleeve-button-up-white-holiday-resort-print-dad-son,
  green-tropical-leaf-daddy-and-me-matching-swim-shorts-for-pool-days, daddy-baby-matching-daddysaurus-and-babysaurus-t-shirt-set-fun-dinosaur-dad-and-baby-outfit,
  matching-dad-son-navy-tropical-cotton-shirts, matching-men-s-and-boys-100-cotton-floral-short-sleeve-button-up-shirt-navy-multi,
  father-son-matching-cotton-tropical-shirts-black-white-palm-print, father-baby-mr-fix-it-mr-broke-it-matching-t-shirt-onesie-set-perfect-gift-for-handy-dads
- maternity (R2 first; then R4 gowns; R5 after):
  dotted-tulle-off-shoulder-maternity-gown, chocolate-bandeau-draped-skirt-maternity-photoshoot-set, ivory-pleated-off-shoulder-rosette-maternity-photoshoot-dress,
  ivory-floral-lace-top-tiered-ruffle-skirt-maternity-photoshoot-set, tiered-ruffle-tulle-off-shoulder-maternity-gown, deep-v-tiered-ruffle-tulle-maternity-gown,
  pleated-ruffle-tulle-v-neck-maternity-gown, rose-hem-tulle-off-shoulder-maternity-gown, satin-statement-puff-sleeve-ruffle-train-maternity-gown,
  champagne-tulle-puff-sleeve-bow-maternity-gown
- siblings (3 unknown, 2 known):
  pumpkin-patch-siblings-matching-sweaters, cozy-fleece-siblings-matching-pajamas
- Rule per handle: find the maker offer on 1688 and confirm it is still buyable; if gone, re-source a same-design maker; if none, archive the listing (never delete). Cancel risk first: anything in section 4.

Not readable: orders before 2026-10-07 other than the export (no read_all_orders scope), 2026-04-29 to 2026-10-06 sales, per-product last 1688 check date, maker for 183 listings, fulfilment times in the export.
