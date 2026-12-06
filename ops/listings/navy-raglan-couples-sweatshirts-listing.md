# Navy Raglan Couples Sweatshirts — His and Hers Crewnecks

> SKU note (2026-12-06, CEO yes on the women's-gap fix): new DLM-NRCS-WMN-M3XL = Woman 3XL (maker 3XL) and DLM-NRCS-MAN-ML = Man S (maker L). Existing SKUs unchanged. Map by the maker size column, never by SKU text.

## Status and links
- Status: DRAFT (built by Experto Couples 2026-12-05; sent to Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609692381281
- Product GID: gid://shopify/Product/9609692381281
- Handle: navy-raglan-couples-sweatshirts
- Vendor: Dress Like Mommy
- Runner: ops/scripts/create-nrcs-navy-raglan-couples-sweatshirts.py (one-product runner, same steps as the red diamond couples runner); photos: run_image_jobs.sh + ops/scripts/attach-nrcs-photos.py; translations: ops/scripts/seed-nrcs-translations.py + finalize_shopify_listing_localization.py (PASS 2026-12-05T21:18:08Z, bound to updatedAt 21:10:46Z, the last product write)

## Request resolution
| Field | Resolved value |
|---|---|
| Source | Same maker offer as navy-raglan-family-matching-sweatshirts (四喜); no new 1688 browsing; no vendor link in repo |
| Listing mode | Couples (adult woman + adult man, one sweatshirt per size) |
| Product type | Couples Sweatshirts |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweatshirts |
| Variant model | Size only (one colourway, as on the family listing); 10 sizes (8 until 2026-12-06) |
| Sizes | Woman S, M, L, XL, 2XL, 3XL; Man S, M, L, XL (2026-12-06: Woman 3XL = maker 3XL and Man S = maker L added by the weight rule, CEO yes) |
| Shortcode | NRCS |

## Size decision (fit check against the maker's adult table)
Maker table as published on the family listing (unisex adult, garment cm, full chest/length): S 109/65, M 113/67, L 117/69, XL 121/71, 2XL 125/73, 3XL 129/75; guide S 155-163 cm 40-50 kg ... 3XL 180-185 cm 90-97.5 kg. The chart has no sleeve column.
- Woman S-2XL = maker S-2XL (about 8-25 cm ease over US women's bust S 84-89 ... 2XL 112-117). Woman 3XL left out (only about 6-11 cm ease), the same rule as the red diamond couples listing.
- Man M = maker XL, Man L = maker 2XL, Man XL = maker 3XL: about 8-25 cm ease over US men's chest M 96-101, L 106-111, XL 116-121; lengths 71/73/75 cm; the maker's own height/weight rows for those sizes (170-178/70-80, 175-183/80-90, 180-185/90-97.5) fit a man's M, L, XL.
- Man S and 2XL not offered. The body says "Men's sizes run M to XL only, and each size has its own row in the chart."

## Title and SEO
- Title (56/70): Navy Raglan Couples Sweatshirts — His and Hers Crewnecks
- SEO title (50/60): Navy Raglan Couples Sweatshirts | Dress Like Mommy
- SEO description (113/155): Navy Raglan: matching his and hers colour-block sweatshirts in soft cotton-blend fleece. Woman S–2XL, Man M–XL.
- Copy written for couples (intro, matching-look text, men's sizes note, closing line); labels, fabric, care, chart heading, column headers and the chart note reuse the family listing's sentences (same garment) and their published translations. Size range and size labels reuse the red diamond couples translations.
- No Valentine's Day tag: a casual cream/navy colour-block sweatshirt does not honestly read as a Valentine's piece. Seasonal label: Winter (tags Fall, Winter).

## Pricing
| Size | Price | Compare-at | Cost | Landed | Landed % | Net |
|---|---:|---:|---:|---:|---:|---:|
| All 8 | 44.99 | 54.99 | 22.50 | 17.82 | 39.6% | 53.1% |
- Unit CNY 43.90 (adult, offer read 2026-12-05), domestic CNY 8, services CNY 13.5, freight CNY 53.05 at the maker's declared 200 g (BuckyDrop public calculator, YunExpress clothing Registered Air Mail, USA, read 2026-12-05T20:47Z; same route and weight as the red diamond couples quote), FX 6.6459. Fees 2.9% + 0.30, refunds 3.7%.
- Store formula floor (43.90 + 8) / 7.11 x 4.2 = 30.66; listed at 44.99, the adult price of the same sweatshirt on the family listing. Packet: ops/listings/navy-raglan-couples-sweatshirts-activation-packet.json.

## Variant recap
| Picker label | Maker size (fulfilment) | SKU | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Woman S | S | DLM-NRCS-WMN-S | 44.99 | 54.99 | 22.50 | 100 |
| Woman M | M | DLM-NRCS-WMN-M | 44.99 | 54.99 | 22.50 | 100 |
| Woman L | L | DLM-NRCS-WMN-L | 44.99 | 54.99 | 22.50 | 100 |
| Woman XL | XL | DLM-NRCS-WMN-XL | 44.99 | 54.99 | 22.50 | 100 |
| Woman 2XL | 2XL | DLM-NRCS-WMN-2XL | 44.99 | 54.99 | 22.50 | 100 |
| Man M | XL | DLM-NRCS-MAN-M | 44.99 | 54.99 | 22.50 | 100 |
| Man L | 2XL | DLM-NRCS-MAN-L | 44.99 | 54.99 | 22.50 | 100 |
| Man XL | 3XL | DLM-NRCS-MAN-XL | 44.99 | 54.99 | 22.50 | 100 |
- Fulfilment note: order men's sizes one maker size up as in the table (Man M = maker XL, Man L = maker 2XL, Man XL = maker 3XL).

## Metafields and tags
- custom: category1 Couples, subcategory Sweatshirts, subcategory2 Couples Sweatshirts, pattern Navy Raglan, style/type Crewneck Sweatshirt.
- mm-google-shopping: gender unisex, age_group adult, condition new, labels Couples / Navy Raglan / Winter / Crewneck Sweatshirt / Couples Sweatshirts.
- shopify: age-group adult; color-pattern and fabric = the same metaobjects as the family listing (body states 65% cotton, 35% polyester); size S/M/L/XL/2XL; target-gender Unisex.
- Tags: Couples (feeds /collections/couples), Couples Sweatshirts, Matching Couples, His and Hers, Women's Sweatshirt, Men's Sweatshirt, Sweatshirts, Crewneck Sweatshirt, Raglan, Colour Block, Long Sleeve Top, Tops, Fall, Winter, Navy, Navy Raglan and the 8 size labels.

## Images
- 4 Codex photos (ChatGPT app, owner Pro login, first try): 1 hero (woman and man head to shoes on a sunny stone street, whole garment), 3 weekend walk hand in hand in a frosty park, 5 product-only flat lay of a women's and a men's sweatshirt, 6 sofa at home with mugs. Checked against the vendor flat front: cream body, navy raglan sleeves, red ribbed collar, navy ribbed cuffs, cream ribbed hem, no logo or text. Hero linked to all 8 variants.

## Manual follow-ups
- Maker UNPROVEN in our track record: watch first-order pickup.

## 2026-12-06 size fix (CEO yes)
- Added Woman 3XL = maker 3XL and Man S = maker L. Same price and compare-at, 100 + DENY, linked to the colour photo. Chart rows and option values in EN + 20 locales; only the size-range sentence, the men's-sizes sentence and the meta size fragment changed. Before-state: ops/category-team/state/receipts-couples/size-fix-3-knits-before-2026-12-06.json.
