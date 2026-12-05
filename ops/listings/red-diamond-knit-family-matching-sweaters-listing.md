# Red Diamond Knit Family Matching Sweaters — Matching Knits

## Status and links
- Status: DRAFT (built by Experto Family Matching 2026-12-05 at the CEO's request). Calidad 2026-12-05: FAIL on the first photo only (family too distant); hero re-shot and swapped, sent back to Calidad.
- Translations: 20 languages, hand-written family copy seeded with `ops/scripts/seed-rdkf-translations.py` (web engine returned nothing for new strings); localization closeout PASS 2026-12-05T21:50Z, evidence `red-diamond-knit-family-matching-sweaters-localization-closeout.json`.
- Product GID: gid://shopify/Product/9609734684769
- Handle: red-diamond-knit-family-matching-sweaters
- Vendor: Dress Like Mommy
- Runner: `ops/scripts/create-rdkf-red-diamond-knit-family-matching-sweaters.py` (adapted from the couples runner, because the runner engine has no family role with separate Mother and Father sizes). Photos: `ops/scripts/attach-rdkf-photos.py`. Translations: `finalize_shopify_listing_localization.py`.

## Request resolution
| Field | Resolved value |
|---|---|
| Source | Same maker offer as red-diamond-knit-mommy-and-me-sweaters and red-diamond-knit-couples-sweaters (四喜, Autumn 2026, MOQ 1, 48h promise; both listings Calidad PASS). No new 1688 browsing; no vendor link in repo. |
| Duplicate check | No family product with this design. vintage-argyle-family-matching-sweaters is an allover brown/mustard argyle, a different design. |
| Listing mode | Family Matching (child + mother + father, one knit pullover per size) |
| Product type | Matching Family Sweaters |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweaters |
| Variant model | Size x Color; 15 sizes x 1 colour (Red) |
| Sizes | Child 1-2, 2-3, 4, 5-6, 7-8, 9-10, 11-12 Years; Mother S, M, L, XL, 2XL; Father M, L, XL |
| Shortcode / colour token | RDKF / RED |

## Size decision
- Child rows = maker kids 90-150, the same rows as the mommy-and-me listing.
- Mother S-2XL = maker S-2XL. Mother 3XL is left out, as on the couples listing: it has only 5-10 cm ease.
- Father M = maker XL, Father L = maker 2XL, Father XL = maker 3XL, the same mapping as Man M-XL on the couples listing. That gives 11-24 cm ease over a US men's chest, and the maker's own height and weight guide for those rows fits a man's M, L and XL.
- The body says: "Men's sizes run M to XL only; each size has its own row in the chart."

## Pricing (as Calidad accepted on the two sister listings)
| Group | Price | Compare-at | Cost |
|---|---:|---:|---:|
| Child (7 sizes) | 39.99 | 49.99 | 20.00 |
| Mother and Father (8 sizes) | 49.99 | 59.99 | 25.00 |
- Maker unit prices: child CNY 43.90, adult CNY 62.90. Freight at the maker's declared weight, worked out as in `red-diamond-knit-mommy-and-me-sweaters-activation-packet.json` and `red-diamond-knit-couples-sweaters-activation-packet.json`.

## Variant recap (stock 100 each)
| Picker label | Maker size (fulfilment) | SKU |
|---|---|---|
| Child 1-2 Years ... Child 11-12 Years | 90 ... 150 | DLM-RDKF-KID-KID12Y-RED ... DLM-RDKF-KID-KID1112Y-RED |
| Mother S ... Mother 2XL | S ... 2XL | DLM-RDKF-MOM-S-RED ... DLM-RDKF-MOM-2XL-RED |
| Father M | XL | DLM-RDKF-DAD-M-RED |
| Father L | 2XL | DLM-RDKF-DAD-L-RED |
| Father XL | 3XL | DLM-RDKF-DAD-XL-RED |
- Fulfilment note: order men's sizes one maker size up, as in the table.

## Metafields and tags
- custom: category1 Family Matching, subcategory Sweaters, subcategory2 Family Sweaters, pattern Red Diamond Knit, style and type Crewneck Sweater.
- mm-google-shopping: gender unisex, age_group adult, condition new; labels Family Matching / Red Diamond Knit / Valentine's Day / Crewneck Sweater / Matching Family Sweaters.
- shopify:
  - age-group kids + adult; color-pattern Red + White; target-gender Unisex;
  - fabric Polyester, the only verified fabric metaobject (the body states 50% viscose, 28% polyester, 22% nylon);
  - size: the child groups plus S-2XL.
- Tags: Family Matching, Matching Family Sweaters, Matching Family Outfits, Family Sweaters, Family Photos, Child/Mother/Father Sweater, Sweaters, Knit Sweater, Crewneck, Diamond Pattern, Long Sleeve Top, Tops, Fall, Winter, Red, Red Diamond Knit, Valentine's Day, plus the 15 size labels.

## Images
- 1 hero: the whole family head to shoes, grouped with the kids in front of the parents, filling about 90% of the frame height (re-shot after the Calidad FAIL; `ops/scripts/swap-rdkf-hero.py` removed the distant hero and linked the new one to all 15 variants);
- 3 walk by the sea;
- 6 sofa at home;
- 5 product-only flat lay: the same file as image 5 of the mommy-and-me listing (same garment, Calidad PASS).
- Images 1, 3 and 6 are new ChatGPT-app Codex photos, made in one session so it is the same family, and checked against the maker band: grey line, white diamond row, dark-red zigzag, white diamond row, grey line, across the chest and both sleeves.
- Every variant links to the hero.

## Manual follow-ups
- Maker UNPROVEN in our track record: watch first-order pickup.
- Activation packet: `red-diamond-knit-family-matching-sweaters-activation-packet.json` (child 47.4% landed at a 300 g quote, adult 48.2% at a 450 g quote, as Calidad worked them out).
- hi meta title fixed: it no longer ends with "– परिवार".
