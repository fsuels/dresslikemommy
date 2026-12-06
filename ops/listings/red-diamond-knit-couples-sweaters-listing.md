# Red Diamond Knit Couples Sweaters — His and Hers Knits

> SKU note (2026-12-06, CEO yes on the women's-gap fix): new DLM-RDKC-WMN-M3XL-RED = Woman 3XL (maker 3XL) and DLM-RDKC-MAN-ML-RED = Man S (maker L). Existing SKUs unchanged. Map by the maker size column, never by SKU text.

## Status and links
- Status: DRAFT (built by Experto Couples 2026-12-05; waiting for Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609671180385
- Product GID: gid://shopify/Product/9609671180385
- Handle: red-diamond-knit-couples-sweaters
- Vendor: Dress Like Mommy
- Runner: ops/scripts/create-rdkc-red-diamond-knit-couples-sweaters.py (the runner engine has no couple role, so this one-product runner repeats its steps); translations: ops/scripts/seed-rdkc-translations.py + finalize_shopify_listing_localization.py

## Request resolution
| Field | Resolved value |
|---|---|
| Source | Same maker offer as red-diamond-knit-mommy-and-me-sweaters (四喜, Autumn 2026, MOQ 1, 48h promise); no new 1688 browsing; no vendor link in repo |
| Listing mode | Couples (adult woman + adult man, one knit pullover per size) |
| Product type | Couples Sweaters |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweaters |
| Variant model | Size x Color; 10 sizes x 1 colour (Red) (8 until 2026-12-06) |
| Sizes | Woman S, M, L, XL, 2XL, 3XL; Man S, M, L, XL (2026-12-06: Woman 3XL = maker 3XL and Man S = maker L added by the weight rule, CEO yes) |
| Shortcode / colour token | RDKC / RED |

## Size decision (fit check against the maker's adult table)
Maker table (unisex adult, garment cm, half chest doubled, jin to kg): S 104/60/56, M 108/62/57, L 114/65/59, XL 120/68/61, 2XL 126/71/63, 3XL 132/74/65 (chest/length/sleeve); guide S 155-163 cm 40-50 kg ... 3XL 180-185 cm 90-97.5 kg.
- Woman S-2XL = maker S-2XL (9-20 cm ease over US women's bust S 84-89 ... 2XL 112-117). Woman 3XL left out: only 5-10 cm ease.
- Man M = maker XL, Man L = maker 2XL, Man XL = maker 3XL: 11-24 cm ease over US men's chest M 96-101, L 106-111, XL 116-121; lengths 68/71/74 cm; the maker's own height/weight rows for those sizes (170-178/70-80, 175-183/80-90, 180-185/90-97.5) fit a man's M, L, XL.
- Man S and 2XL not offered (no honest maker row). The body says "men's sizes run M to XL only; each size has its own row in the chart".

## Title and SEO
- Title (54/70): Red Diamond Knit Couples Sweaters — His and Hers Knits
- SEO title (52/60): Red Diamond Knit Couples Sweaters | Dress Like Mommy
- SEO description (104/155): Red Diamond Knit: matching his and hers knit sweaters in soft viscose-blend knit. Woman S–2XL, Man M–XL.
- Copy written for couples (fam, size range, both chart paragraphs, key features 1/4/5, closing line); fabric, pattern, design, care and the diamond/soft-knit features reuse the mommy-and-me sentences (same garment) and their published translations.

## Pricing
| Size | Price | Compare-at | Cost | Landed | Landed % | Net |
|---|---:|---:|---:|---:|---:|---:|
| All 8 | 49.99 | 59.99 | 25.00 | 20.68 | 41.4% | 51.4% |
- Unit CNY 62.90 (adult, offer read 2026-12-05), domestic CNY 8, services CNY 13.5, freight CNY 53.05 at the maker's declared 200 g (BuckyDrop public calculator, YunExpress clothing Registered Air Mail, USA, read 2026-12-05T20:47Z), FX 6.6459. Fees 2.9% + 0.30, refunds 3.7%.
- Store formula floor (62.90 + 8) / 7.11 x 4.2 = 41.88; listed at 49.99, the adult price of the same sweater on the mommy-and-me listing. Packet: ops/listings/red-diamond-knit-couples-sweaters-activation-packet.json.

## Variant recap
| Picker label | Maker size (fulfilment) | SKU | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Woman S | S | DLM-RDKC-WMN-S-RED | 49.99 | 59.99 | 25.00 | 100 |
| Woman M | M | DLM-RDKC-WMN-M-RED | 49.99 | 59.99 | 25.00 | 100 |
| Woman L | L | DLM-RDKC-WMN-L-RED | 49.99 | 59.99 | 25.00 | 100 |
| Woman XL | XL | DLM-RDKC-WMN-XL-RED | 49.99 | 59.99 | 25.00 | 100 |
| Woman 2XL | 2XL | DLM-RDKC-WMN-2XL-RED | 49.99 | 59.99 | 25.00 | 100 |
| Man M | XL | DLM-RDKC-MAN-M-RED | 49.99 | 59.99 | 25.00 | 100 |
| Man L | 2XL | DLM-RDKC-MAN-L-RED | 49.99 | 59.99 | 25.00 | 100 |
| Man XL | 3XL | DLM-RDKC-MAN-XL-RED | 49.99 | 59.99 | 25.00 | 100 |
- Fulfilment note: order men's sizes one maker size up as in the table (Man M = maker XL, Man L = maker 2XL, Man XL = maker 3XL).

## Metafields and tags
- custom: category1 Couples, subcategory Sweaters, subcategory2 Couples Sweaters, pattern Red Diamond Knit, style/type Crewneck Sweater.
- mm-google-shopping: gender unisex, age_group adult, condition new, labels Couples / Red Diamond Knit / Valentine's Day / Crewneck Sweater / Couples Sweaters.
- shopify: age-group adult, color-pattern Red + White, fabric Polyester (only verified fabric metaobject; body states 50% viscose 28% polyester 22% nylon), size S/M/L/XL/2XL, target-gender Unisex.
- Tags: Couples (feeds /collections/couples), Valentine's Day (feeds the Valentine's collection: a red knit for couples' dates), plus Couples Sweaters, Matching Couples, His and Hers, Women's Sweater, Men's Sweater, Sweaters, Knit Sweater, Crewneck, Diamond Pattern, Long Sleeve Top, Tops, Fall, Winter, Red, Red Diamond Knit and the 8 size labels.

## Images
- 2026-12-06 solo fit photos (CEO phone-read order, Calidad PASS 4/4): #2 woman alone, #3 man alone (same models as the hero, ChatGPT-app Codex, 936x1664 native, uploads/red-diamond-knit-couples-sweaters/ai-solo/), close-up moved to #4; order now hero, woman, man, close-up, Valentine evening, winter date, flat lay, home. Alts in 20 languages; size links unchanged.
- 4 Codex photos (ChatGPT app, owner Pro login): 1 hero (woman and man head to shoes, whole garment), 3 date-day street walk, 5 product-only flat lay of a women's and a men's sweater, 6 sofa at home. Reviewed against the vendor adult sweater (two rows of white diamonds, dark-red zigzag between, grey-blue framing lines, plain red ribbed neck/cuffs/hem). Image 5 regenerated once (smudged diamonds on the first try).

## Manual follow-ups
- Maker UNPROVEN in our track record: watch first-order pickup.
- Option name "Color" renders as "Color del vestido" in es from the shared cache (store-wide string, not changed here).

## 2026-12-06 size fix (CEO yes)
- Added Woman 3XL = maker 3XL and Man S = maker L. Same price and compare-at, 100 + DENY, linked to the colour photo. Chart rows and option values in EN + 20 locales; only the size-range sentence, the men's-sizes sentence, the size-count line and the meta size fragment changed. Before-state: ops/category-team/state/receipts-couples/size-fix-3-knits-before-2026-12-06.json.
