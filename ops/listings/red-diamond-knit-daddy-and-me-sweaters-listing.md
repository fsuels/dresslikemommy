# Red Diamond Knit Daddy and Me Sweaters — Matching Knits

## Status and links
- Status: DRAFT (built by Experto Daddy & Me 2026-12-05; waiting for Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609735995489
- Product GID: gid://shopify/Product/9609735995489
- Handle: red-diamond-knit-daddy-and-me-sweaters
- Vendor: Dress Like Mommy
- Runner: ops/scripts/create-rdkd-red-diamond-knit-daddy-and-me-sweaters.py (one-product runner, same steps as the couples runner); photos: ops/scripts/attach-rdkd-photos.py; translations: ops/scripts/seed-rdkd-translations.py + finalize_shopify_listing_localization.py

## Request resolution
| Field | Resolved value |
|---|---|
| Source | Same maker offer as red-diamond-knit-mommy-and-me-sweaters and red-diamond-knit-couples-sweaters (四喜, Autumn 2026, MOQ 1, 48h promise; both Calidad PASS); no new 1688 browsing; no vendor link in repo |
| Listing mode | Daddy and Me (child + father, one knit pullover per size) |
| Product type | Daddy and Me Sweaters (feeds /collections/daddy-and-me and /collections/daddy-me by rule) |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweaters |
| Variant model | Size x Color; 10 sizes x 1 colour (Red) |
| Sizes | Child 1-2 Years ... Child 11-12 Years (7); Father M, L, XL |
| Shortcode / colour token | RDKD / RED |
| Duplicate check | Not a duplicate of the five Daddy and Me knits (red cable crew, navy cable crew, charcoal layered, red striped cuff, burgundy trim crew): none has a diamond band. |

## Size decision
- Child rows = maker child 90-150 rows, exactly as on the mommy-and-me listing (chart image ops/listings/source-size-chart-red-diamond-knit-mommy-and-me-sweaters.jpg).
- Father M = maker XL, Father L = maker 2XL, Father XL = maker 3XL: the men's mapping Calidad accepted on the couples listing (11-24 cm ease over US men's chest M 96-101, L 106-111, XL 116-121; maker guide 170-178/70-80, 175-183/80-90, 180-185/90-97.5).
- Father S and 2XL+ not offered (no honest maker row). The body says "father sizes run M to XL only; each size has its own row in the chart".

## Title and SEO
- Title (55/70): Red Diamond Knit Daddy and Me Sweaters — Matching Knits
- SEO title (55/60): Red Diamond Knit Daddy & Me Sweaters | Dress Like Mommy
- SEO description: Red Diamond Knit: matching knit sweaters for dad and child in soft viscose-blend knit. Child 1-2 to 11-12 Years, Father M–XL.
- Copy written for father and child (matching look, size range, both chart paragraphs, key features 1, 4, 5 and the closing line). Fabric, pattern, design, care, chart headers and the diamond/soft-knit features reuse the mommy-and-me sentences (same garment) and their published translations.

## Pricing (packet: ops/listings/red-diamond-knit-daddy-and-me-sweaters-activation-packet.json)
| Audience | Price | Compare-at | Cost | Landed | Landed % | Net |
|---|---:|---:|---:|---:|---:|---:|
| Child (7 sizes) | 39.99 | 49.99 | 20.00 | 17.82 | 44.6% | 48.1% |
| Father (3 sizes) | 49.99 | 59.99 | 25.00 | 20.68 | 41.4% | 51.4% |
- Unit CNY 43.90 child / 62.90 adult, domestic CNY 8, services CNY 13.5, freight CNY 53.05 at the maker's declared 200 g (BuckyDrop public calculator, YunExpress clothing Registered Air Mail, USA, 2026-12-05T20:47Z, the couples quote), FX 6.6459. Fees 2.9% + 0.30, refunds 3.7%.
- Headroom: at the heavier mommy-and-me quotes (child 300 g, adult 450 g) landed is 47.4% and 48.2%, still under 50%.
- Formula floors: child (43.90 + 8) / 7.11 x 4.2 = 30.66; adult 41.88. Listed at the prices Calidad accepted on the sister listings.

## Variant recap
| Picker label | Maker size (fulfilment) | SKU | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Child 1-2 Years | child 90 | DLM-RDKD-KID-KID12Y-RED | 39.99 | 49.99 | 20.00 | 100 |
| Child 2-3 Years | child 100 | DLM-RDKD-KID-KID23Y-RED | 39.99 | 49.99 | 20.00 | 100 |
| Child 4 Years | child 110 | DLM-RDKD-KID-KID4Y-RED | 39.99 | 49.99 | 20.00 | 100 |
| Child 5-6 Years | child 120 | DLM-RDKD-KID-KID56Y-RED | 39.99 | 49.99 | 20.00 | 100 |
| Child 7-8 Years | child 130 | DLM-RDKD-KID-KID78Y-RED | 39.99 | 49.99 | 20.00 | 100 |
| Child 9-10 Years | child 140 | DLM-RDKD-KID-KID910Y-RED | 39.99 | 49.99 | 20.00 | 100 |
| Child 11-12 Years | child 150 | DLM-RDKD-KID-KID1112Y-RED | 39.99 | 49.99 | 20.00 | 100 |
| Father M | XL | DLM-RDKD-DAD-M-RED | 49.99 | 59.99 | 25.00 | 100 |
| Father L | 2XL | DLM-RDKD-DAD-L-RED | 49.99 | 59.99 | 25.00 | 100 |
| Father XL | 3XL | DLM-RDKD-DAD-XL-RED | 49.99 | 59.99 | 25.00 | 100 |
- Fulfilment note: order father sizes one maker size up as in the table (Father M = maker XL, Father L = maker 2XL, Father XL = maker 3XL).

## Metafields and tags
- custom: category1 Daddy and Me, subcategory Sweaters, subcategory2 Family Sweaters, pattern Red Diamond Knit, style/type Crewneck Sweater (same as the Daddy and Me knits).
- mm-google-shopping: gender male, age_group adult, condition new, labels Daddy and Me / Red Diamond Knit / Valentine's Day / Crewneck Sweater / Daddy and Me Sweaters.
- shopify: age-group kids + adult, color-pattern Red + White, fabric Polyester (only verified fabric metaobject, as on the sister listings; body states 50% viscose 28% polyester 22% nylon), size child 2-3 / 4-5 / 5-6 + adult M / L / XL (honest matches only), target-gender as the Daddy and Me knits.
- Collections by rule (read back): daddy-and-me, daddy-me, new-arrivals, fall-winter, valentines-day-matching-outfits-1, family-photo-outfits, family-bundle-eligible.

## Images
- 4 Codex photos (ChatGPT app, owner Pro login), first try: 1 hero (father and son head to shoes, whole garment, outdoors in winter), 3 winter park walk holding hands, 5 product-only flat lay of a men's and a child sweater, 6 sofa at home reading a book. Reviewed against the maker's photos: two rows of white diamonds with a dark-red zigzag between, grey-blue framing lines with a small zigzag, the band continuing onto the sleeves, plain red ribbed neck, cuffs and hem; no logo or text; no other people.
- The hero photo is linked to all 10 variants (one colour).

## Manual follow-ups
- Maker UNPROVEN in our track record: watch first-order pickup.
