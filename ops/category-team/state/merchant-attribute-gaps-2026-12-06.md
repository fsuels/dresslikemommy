# Attribute gaps across active products (2026-12-06, read only)

Shopify Admin API read of 353 ACTIVE products (all in stock, all on the Google & YouTube channel). Nothing written.
Sessions are not readable: the token lacks `read_reports`. The order below uses 28-day Google free-listing clicks (Merchant scrape 2026-12-05) as a stand-in; most gap products have 0 clicks.

## (b) Count per missing attribute (353 active)

| Missing | Products |
|---|---|
| shopify size | 135 |
| shopify fabric | 111 |
| mm-google-shopping condition | 109 |
| mm-google-shopping age_group | 79 |
| mm-google-shopping gender | 70 |
| shopify color-pattern | 56 |
| shopify age-group | 31 |
| child variants sent as adult (product adult, child variants with no own age_group) | 24 |

228 of 353 have at least one gap. Almost all of the worst are old summer swimsuits and dresses from the pre-workflow import; the fall/winter listings are mostly complete.

Owners: condition/age_group/gender = the bulk fixes already waiting for Frank's yes (condition=new 109, age_group 357 variants). Shopify size/fabric/colour = the category expert of each product (swim/summer = mommy-and-me expert; family sets = family-matching expert).

## 30 products with the most gaps

| # | Handle | Gaps | Free clicks 28d | Shopify category |
|---|---|---|---|---|
| 1 | elegant-matching-family-outfits-light-blue-halter-dresses-casual-t-shirt-set-for-summer | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 5 | Dresses |
| 2 | blue-tropical-floral-family-matching-beach-dress-and-shirt-set | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 4 | Outfit Sets |
| 3 | color-block-mommy-and-me-swimsuits | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 2 | One-Piece Swimsuits |
| 4 | gradient-ombre-family-matching-outfits-pink-blue-t-shirts-with-white-shorts-set | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 1 | Clothing Tops |
| 5 | abstract-print-mommy-and-me-swimsuits | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Swim Dresses |
| 6 | chic-mother-daughter-two-piece-swimsuit-family-matching-swimwear-in-vibrant-colors | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Classic Bikinis |
| 7 | floral-smocked-mommy-and-me-dresses | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Dresses |
| 8 | geometric-print-mommy-and-me-swimsuits | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Swim Dresses |
| 9 | matching-family-beach-outfits-with-floral-dresses-and-shorts | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Outfit Sets |
| 10 | pink-halter-mommy-and-me-dresses | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Dresses |
| 11 | ruffle-top-mommy-and-me-swimsuits | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Swimwear |
| 12 | sunshine-yellow-mommy-and-me-maxi-dresses | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Dresses |
| 13 | swirl-print-mommy-and-me-swimsuits | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Swim Dresses |
| 14 | tropical-zip-mommy-and-me-swimsuits | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Classic Bikinis |
| 15 | vibrant-print-mommy-and-me-maxi-dresses | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Dresses |
| 16 | vibrant-rainbow-family-matching-outfits-striped-t-shirts-and-yellow-overalls-set-for-family-outings | color-pattern, size, fabric, gs.gender, gs.age_group, gs.condition | 0 | Outfit Sets |
| 17 | tropical-palm-floral-family-matching-shirt-and-dress-set | color-pattern, size, fabric, gs.gender, gs.age_group | 12 | Outfit Sets |
| 18 | blue-paisley-mommy-and-me-swimsuits | color-pattern, size, gs.gender, gs.age_group, gs.condition | 3 | Classic Bikinis |
| 19 | navy-orange-floral-mommy-and-me-dresses | color-pattern, fabric, gs.gender, gs.age_group, gs.condition | 3 | Dresses |
| 20 | black-and-white-stripe-mommy-and-me-sweaters | color-pattern, fabric, gs.gender, gs.age_group, gs.condition | 2 | Sweaters |
| 21 | tropical-floral-family-matching-shirt-and-dress-outfit-set | color-pattern, size, fabric, gs.gender, gs.age_group | 2 | Outfit Sets |
| 22 | watercolor-stripe-mommy-and-me-maxi-dresses | color-pattern, fabric, gs.gender, gs.age_group, gs.condition | 2 | Dresses |
| 23 | animal-ruffle-mommy-and-me-swimsuits | color-pattern, size, gs.gender, gs.age_group, gs.condition | 0 | Swimwear |
| 24 | battery-themed-matching-family-t-shirt-set-super-tired-parents-energetic-kids | size, fabric, gs.gender, gs.age_group, gs.condition | 0 | T-Shirts |
| 25 | black-floral-mommy-and-me-maxi-dresses | color-pattern, fabric, gs.gender, gs.age_group, gs.condition | 0 | Dresses |
| 26 | blue-baroque-mommy-and-me-swimsuits | color-pattern, size, gs.gender, gs.age_group, gs.condition | 0 | One-Piece Swimsuits |
| 27 | chic-mother-daughter-matching-swimsuit-set-with-floral-cover-up-family-beachwear-collection | color-pattern, size, gs.gender, gs.age_group, gs.condition | 0 | Swim Dresses |
| 28 | cow-print-mommy-and-me-swimsuits | color-pattern, size, gs.gender, gs.age_group, gs.condition | 0 | Classic Bikinis |
| 29 | cute-family-matching-cartoon-t-shirts-sun-cloud-plant-design-in-5-colors | size, fabric, gs.gender, gs.age_group, gs.condition | 0 | T-Shirts |
| 30 | family-matching-original-remix-encore-t-shirt-set-fun-family-outfits-for-all-ages | size, fabric, gs.gender, gs.age_group, gs.condition | 0 | T-Shirts |

## (c) Identifier settings, today's listings vs the catalogue

| Pattern | Products |
|---|---|
| custom_product=false, no barcode, no MPN | 230 (includes all 15 new) |
| custom_product not set, no barcode, no MPN | 75 |
| custom_product not set, barcode on SOME variants (e.g. 1 of 9), no MPN | 48 (old swimsuits) |

All 15 listings from 2026-12-05/06 match the main pattern: no difference to flag.
Catalogue-level flag (not today's listings): 48 old products carry barcodes on only some variants and no custom_product value. If those barcodes are not real GTINs, Google may flag a GTIN mismatch; worth one Merchant issue check when Chrome is free. No change made.
Item 4 table for today's listings is in merchant-free-listings-ctr-2026-12-06.md (same gaps: gown missing size/age-group, navy-raglan-family missing size, 6 family/mommy/daddy listings send 42 child sizes as adult).
