# Navy Raglan Daddy and Me Sweatshirts — Matching Crewnecks

## Status and links
- Status: DRAFT (built by Experto Daddy & Me 2026-12-06; for Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609835249761
- Product GID: gid://shopify/Product/9609835249761
- Handle: navy-raglan-daddy-and-me-sweatshirts
- Vendor: Dress Like Mommy
- Runner: ops/scripts/create-nrds-navy-raglan-daddy-and-me-sweatshirts.py (one-product runner, same steps as the red diamond daddy runner); photos: run_image_jobs.sh + ops/scripts/attach-nrds-photos.py; translations: ops/scripts/seed-nrds-translations.py + finalize_shopify_listing_localization.py

## Request resolution
| Field | Resolved value |
|---|---|
| Source | Same maker offer as navy-raglan-family-matching-sweatshirts, -siblings- and -couples- (四喜, MOQ 1, 48h promise; all three Calidad PASS); no new 1688 browsing; no vendor link in repo |
| Listing mode | Daddy and Me (child + father, one sweatshirt per size) |
| Duplicate check | The family listing sells Adult S-3XL for the whole family with family photos; this one is the father-and-child landing (Father labels, father-and-son photos, /collections/daddy-and-me and /daddy-me), the same split already used for the siblings and couples versions and for the red diamond knit. No Daddy and Me sweatshirt existed. |
| Product type | Daddy and Me Sweatshirts (feeds /collections/daddy-and-me and /collections/daddy-me by rule) |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweatshirts |
| Variant model | Size only (one colourway, as on the family listing); 10 sizes |
| Sizes | Child 1-2 Years ... Child 11-12 Years (7); Father M, L, XL |
| Shortcode | NRDS |

## Size decision
- Child rows = maker child 90-150 rows, exactly as on the family listing chart.
- Father M = maker XL, Father L = maker 2XL, Father XL = maker 3XL: the men's mapping Calidad accepted on the couples listing of this sweatshirt (about 8-25 cm ease over US men's chest M 96-101, L 106-111, XL 116-121; maker guide 170-178/70-80, 175-183/80-90, 180-185/90-97.5).
- Father S and 2XL+ not offered. The body says father sizes run "Father M to Father XL only" and each size has its own chart row.

## Title and SEO
- Title (57/70): Navy Raglan Daddy and Me Sweatshirts — Matching Crewnecks
- SEO title (53/60): Navy Raglan Daddy & Me Sweatshirts | Dress Like Mommy
- SEO description: Navy Raglan: matching colour-block sweatshirts for dad and child, cream body, navy sleeves, red collar. Child 1-2 to 11-12 Years, Father M–XL.
- Copy written for father and child (intro, matching look, sizes, closing line; ops/listings/translation-new-navy-raglan-daddy-and-me-sweatshirts.json). Labels, fabric, care, chart heading, column headers, child rows and the chart note are the family listing's sentences and their published translations; Father row labels come from red-diamond-knit-daddy-and-me-sweaters.
- No Valentine's Day tag (casual colour-block sweatshirt), same call as the couples listing. Tags Fall, Winter.

## Pricing (packet: ops/listings/navy-raglan-daddy-and-me-sweatshirts-activation-packet.json)
| Audience | Price | Compare-at | Cost | Landed | Landed % | Net |
|---|---:|---:|---:|---:|---:|---:|
| Child (7 sizes) | 35.99 | 45.99 | 18.00 | 17.43 | 48.4% | 44.2% |
| Father (3 sizes) | 44.99 | 54.99 | 22.50 | 21.24 | 47.2% | 45.5% |
- Same prices and economics Calidad accepted on the family listing: unit CNY 33.90 child / 43.90 adult, domestic CNY 8, services CNY 13.5, freight at the conservative quotes (child 300 g CNY 60.51, adult 450 g CNY 75.79; the offer declares 200 g), FX 6.6459, fees 2.9% + 0.30, refunds 3.7%.

## Variant recap
| Picker label | Maker size (fulfilment) | SKU | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Child 1-2 Years | child 90 | DLM-NRDS-KID-KID12Y | 35.99 | 45.99 | 18.00 | 100 |
| Child 2-3 Years | child 100 | DLM-NRDS-KID-KID23Y | 35.99 | 45.99 | 18.00 | 100 |
| Child 4 Years | child 110 | DLM-NRDS-KID-KID4Y | 35.99 | 45.99 | 18.00 | 100 |
| Child 5-6 Years | child 120 | DLM-NRDS-KID-KID56Y | 35.99 | 45.99 | 18.00 | 100 |
| Child 7-8 Years | child 130 | DLM-NRDS-KID-KID78Y | 35.99 | 45.99 | 18.00 | 100 |
| Child 9-10 Years | child 140 | DLM-NRDS-KID-KID910Y | 35.99 | 45.99 | 18.00 | 100 |
| Child 11-12 Years | child 150 | DLM-NRDS-KID-KID1112Y | 35.99 | 45.99 | 18.00 | 100 |
| Father M | XL | DLM-NRDS-DAD-M | 44.99 | 54.99 | 22.50 | 100 |
| Father L | 2XL | DLM-NRDS-DAD-L | 44.99 | 54.99 | 22.50 | 100 |
| Father XL | 3XL | DLM-NRDS-DAD-XL | 44.99 | 54.99 | 22.50 | 100 |
- Fulfilment note: order father sizes one maker size up as in the table.

## Metafields and tags
- custom: category1 Daddy and Me, subcategory Sweatshirts, subcategory2 Family Sweatshirts, pattern Navy Raglan, style/type Crewneck Sweatshirt.
- mm-google-shopping: gender male, age_group adult, condition new, labels Daddy and Me / Navy Raglan / Winter / Crewneck Sweatshirt / Daddy and Me Sweatshirts.
- shopify: age-group kids + adult; color-pattern and fabric = the family listing's metaobjects (body states 65% cotton, 35% polyester); size child 2-3 / 4-5 / 5-6 + adult M / L / XL; target-gender as the Daddy and Me knits.

## Images
- 4 Codex photos (ChatGPT app, owner Pro login) from the couples listing's vendor references: 1 hero (father and son head to shoes, whole garment), 3 winter park walk, 5 product-only flat lay of a men's and a child sweatshirt, 6 sofa at home. Hero linked to all 10 variants.

## Manual follow-ups
- Maker UNPROVEN in our track record: watch first-order pickup.
