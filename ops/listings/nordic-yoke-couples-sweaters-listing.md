# Nordic Yoke Couples Sweaters — His and Hers Knits

> SKU note (2026-12-06): DLM-NYCS-MAN-L-* now belongs to Man XL (maker 3XL); DLM-NYCS-MAN-L2XL-* belongs to Man L (maker 2XL). Map by the maker size column below, never by SKU text. Women (2026-12-06): DLM-NYCS-WMN-XL-* = Woman 2XL (maker 2XL), DLM-NYCS-WMN-2XL-* = Woman 4XL (maker 4XL), DLM-NYCS-WMN-MXL-* = Woman XL (maker XL), DLM-NYCS-WMN-M3XL-* = Woman 3XL (maker 3XL).

## Status and links
- Status: DRAFT (built by Experto Couples 2026-12-06 UTC, night queue unit 4; sent to Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609835053153
- Product GID: gid://shopify/Product/9609835053153
- Handle: nordic-yoke-couples-sweaters
- Vendor: Dress Like Mommy
- Runner: ops/scripts/create-nycs-nordic-yoke-couples-sweaters.py; photos: run_image_jobs.sh + ops/scripts/attach-nycs-photos.py; translations: ops/scripts/seed-nycs-translations.py + finalize_shopify_listing_localization.py (PASS 2026-12-06T00:34:43Z, bound to updatedAt 00:31:10Z, the last product write)

## Request resolution
| Field | Resolved value |
|---|---|
| Source | Same maker offer as nordic-yoke-family-matching-sweaters (GOOD maker in VENDOR_TRACK_RECORD: 57 units, 0 cancellations, median 64 h); no new 1688 browsing; no vendor link in repo |
| Listing mode | Couples (adult woman + adult man, one knit sweater per size) |
| Product type | Couples Sweaters |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweaters |
| Variant model | Size x Color; 8 sizes x 2 colours (Cream, Gray) = 16 |
| Sizes | Woman S, M, L, XL, 2XL, 3XL, 4XL; Man S, M, L |
| Shortcode / colour tokens | NYCS / CRM, GRY |

## Size decision (fit check against the maker's adult table)
Maker table as published on the family listing (unisex adult, garment cm, full chest / sleeve / length, weight guide kg; no adult heights): S 100/67/62 40-50, M 104/69/64 50-57.5, L 108/71/66 57.5-67.5, XL 112/73/68 67.5-75, 2XL 116/75/70 75-85, 3XL 120/77/72 85-92.5, 4XL 124/79/74 92.5-105.
Rule: at least about 7 cm of ease over the US body chest of the size (this knit runs narrower than the sweatshirts).
- Woman S = maker S (11-16 cm over bust 84-89), Woman M = maker M (10-15 over 89-94), Woman L = maker L (7-12 over 96-101), Woman XL = maker XL, Woman 2XL = maker 2XL, Woman 3XL = maker 3XL, Woman 4XL = maker 4XL since 2026-12-06 (was Woman XL = maker 2XL (7-12 over 104-109), Woman 2XL = maker 4XL (7-12 over 112-117).
- Man S = maker L (12-17 over chest 91-96), Man M = maker XL (11-16 over 96-101), Man L = maker 2XL (new 2026-12-06), Man XL = maker 3XL (9-14 over 106-111).
- Man S=L, M=XL, L=2XL, XL=3XL. Mapping fix 2026-12-06 (CEO): the old Man L variants (maker 3XL) were renamed Man XL with SKU and fulfilment unchanged; a new Man L = maker 2XL (75-85 kg, chest 116) was added; stock set to 100 + DENY on 2026-12-06 (CEO yes), availableForSale read back true. Maker 4XL is not sold to men. Before-state: ops/category-team/state/couples-men-mapping-fix-before-2026-12-06.json. The body says "Men's sizes run S to XL".
- Chart columns: Size, Weight (kg), Chest/Bust, Sleeve, Garment Length (the maker's own rows for each mapped size).

## Title and SEO
- Title (49/70): Nordic Yoke Couples Sweaters — His and Hers Knits
- SEO title (47/60): Nordic Yoke Couples Sweaters | Dress Like Mommy
- SEO description (116/155): Nordic Yoke: matching his and hers knit sweaters in cream or gray with a black and white yoke. Woman S–2XL, Man S–XL.
- Copy written for couples: intro, matching-look text, size range, chart note, men's note, closing line (hand-translated in 20 locales). Labels, fabric, print, design, care, chart heading and headers reuse the family listing's sentences and their published translations.
- Not tagged Valentine's Day (a Nordic winter knit is not an honest Valentine's piece). Seasonal label: Winter (tags Fall, Winter).

## Pricing
| Size | Price | Compare-at | Cost | Landed | Landed % | Net |
|---|---:|---:|---:|---:|---:|---:|
| All 16 | 54.99 | 64.99 | 27.50 | 25.78 | 46.9% | 46.0% |
- Unit CNY 69 (upper adult price recorded on the family listing), domestic CNY 8, services CNY 13.5, freight CNY 80.88 at 500 g (BuckyDrop public calculator, YunExpress clothing Registered Air Mail, USA, read 2026-12-06T00:24Z; this maker's knits declare 500 g), FX 6.6459. Fees 2.9% + 0.30, refunds 3.7%.
- Why 54.99 and not the family listing's 49.99: at 49.99 the landed cost is 51.6%, over the 50% cap. Note for CEO: the live family listing's adult price sits at that same 51.6% at 500 g (price changes on live listings are out of this unit's scope).
- Packet: ops/listings/nordic-yoke-couples-sweaters-activation-packet.json.

## Variant recap
| Picker label | Maker size (fulfilment) | SKUs (Cream / Gray) | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Woman S | S | DLM-NYCS-WMN-S-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 |
| Woman M | M | DLM-NYCS-WMN-M-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 |
| Woman L | L | DLM-NYCS-WMN-L-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 |
| Woman XL | XL | DLM-NYCS-WMN-MXL-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 (new 2026-12-06) |
| Woman 2XL | 2XL | DLM-NYCS-WMN-XL-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 |
| Woman 3XL | 3XL | DLM-NYCS-WMN-M3XL-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 (new 2026-12-06) |
| Woman 4XL | 4XL | DLM-NYCS-WMN-2XL-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 |
| Man S | L | DLM-NYCS-MAN-S-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 |
| Man M | XL | DLM-NYCS-MAN-M-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 |
| Man L | 2XL | DLM-NYCS-MAN-L2XL-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 (2026-12-06 CEO yes; maker 2XL also ships as Woman 2XL from the same offer) |
| Man XL | 3XL | DLM-NYCS-MAN-L-CRM / -GRY | 54.99 | 64.99 | 27.50 | 100 |
- Fulfilment note: order the maker size in the second column (Woman XL = maker XL, 2XL = maker 2XL, 3XL = maker 3XL, 4XL = maker 4XL, Man S = maker L, Man M = maker XL, Man L = maker 2XL, Man XL = maker 3XL keeps the old DLM-NYCS-MAN-L-* SKU).

## Metafields and tags
- custom: category1 Couples, subcategory Sweaters, subcategory2 Couples Sweaters, pattern Nordic Yoke, style/type Crewneck Sweater.
- mm-google-shopping: gender unisex, age_group adult, condition new, labels Couples / Nordic Yoke / Winter / Crewneck Sweater / Couples Sweaters.
- shopify: age-group adult; color-pattern and fabric = the same metaobjects as the family listing; size S/M/L/XL/2XL; target-gender Unisex.
- Tags: Couples (feeds /collections/couples), Couples Sweaters, Matching Couples, His and Hers, Women's Sweater, Men's Sweater, Sweaters, Knit Sweater, Crewneck Sweater, Nordic, Fair Isle, Long Sleeve Top, Tops, Fall, Winter, Cream, Gray, Nordic Yoke and the 8 size labels.

## Images
- 4 Codex photos (ChatGPT app, owner Pro login, first try): 1 hero (woman in cream, man in gray, head to shoes, snowy village street), 3 winter walk hand in hand, 5 product-only flat lay of a cream women's and a gray men's sweater, 6 sofa by the fire with mugs. Checked against the vendor flat fronts: black and white zigzag/diamond yoke on cream and on gray, plain body and sleeves, ribbed neck/cuffs/hem, no text or logo, no child.
- Photo per colour: the family listing's cream and gray front photos cropped to the adult sweater only (the child sweater removed); Cream variants link to the cream front, Gray variants to the gray front (16/16 linked).

## Manual follow-ups
- Dispatch promise and unit price were read on the family listing's offer in September; re-read both on the next 1688 turn before the first order.
