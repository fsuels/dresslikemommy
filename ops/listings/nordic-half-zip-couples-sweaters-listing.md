# Nordic Half-Zip Couples Sweaters — His and Hers Knits

> SKU note (2026-12-06): DLM-NHCS-MAN-L-* now belongs to Man XL (maker 3XL); DLM-NHCS-MAN-L2XL-* belongs to Man L (maker 2XL). Map by the maker size column below, never by SKU text. Women (2026-12-06): DLM-NHCS-WMN-XL-* = Woman 2XL (maker 2XL), DLM-NHCS-WMN-2XL-* = Woman 4XL (maker 4XL), DLM-NHCS-WMN-MXL-* = Woman XL (maker XL), DLM-NHCS-WMN-M3XL-* = Woman 3XL (maker 3XL).

## Status and links
- Status: DRAFT (built by Experto Couples 2026-12-06, CEO batch "couples versions from approved makers"; sent to Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609843998817
- Product GID: gid://shopify/Product/9609843998817
- Handle: nordic-half-zip-couples-sweaters
- Family listing (same garment, same offer): nordic-half-zip-family-matching-sweaters
- Runner: ops/scripts/create-couples-knit-from-family.py nordic-half-zip-couples-sweaters (config ops/listings/couples-config-nordic-half-zip-couples-sweaters.json); photos: run_image_jobs.sh + ops/scripts/attach-couples-knit-photos.py; translations: ops/scripts/seed-couples-translations.py + finalize_shopify_listing_localization.py

## Maker
- Maker 东莞市森大服饰 (senda, GOOD in VENDOR_TRACK_RECORD): the 2026-11-26 fabric check records this offer as the same supplier as the Nordic Yoke family. Re-read the 48 h promise and adult CNY on the next 1688 turn.
- No new 1688 browsing for this build; no vendor link or offer id in this file.

## Request resolution
| Field | Resolved value |
|---|---|
| Listing mode | Couples (adult woman + adult man, the same knit sweater) |
| Product type | Couples Sweaters |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweaters |
| Variant model | Size x Color; 8 sizes x 1 colour (Dark Red) = 8 |
| Sizes | Woman S, M, L, XL, 2XL, 3XL, 4XL; Man S, M, L |
| Shortcode / colour token | NHCS / DRD |

## Size decision
- Same maker adult table as Nordic Yoke (chest S 100 to 4XL 124 in 4 cm steps): Woman S=S, M=M, L=L, XL=XL, 2XL=2XL, 3XL=3XL, 4XL=4XL since 2026-12-06 (CEO, weight run with no gaps; was XL=2XL, 2XL=4XL); Man S=L, M=XL, L=2XL, XL=3XL. Mapping fix 2026-12-06 (CEO): the old Man L variants (maker 3XL) were renamed Man XL with SKU and fulfilment unchanged; a new Man L = maker 2XL (75-85 kg, chest 116) was added; stock set to 100 + DENY on 2026-12-06 (CEO yes), availableForSale read back true. Maker 4XL is not sold to men. Before-state: ops/category-team/state/couples-men-mapping-fix-before-2026-12-06.json.
- Chart: the maker's own adult rows for each mapped size, as published on the family listing (weight guide kg, full chest, sleeve, garment length).

## Title and SEO
- Title (53/70): Nordic Half-Zip Couples Sweaters — His and Hers Knits
- SEO title (51/60): Nordic Half-Zip Couples Sweaters | Dress Like Mommy
- SEO description (118/155): Nordic Half-Zip: matching his and hers dark red half-zip knit sweaters with a cream Nordic band. Woman S–2XL, Man S–XL.
- Copy written for couples: intro, matching-look text, closing line, print sentence (the family one said "whole family"); hand-translated in 20 locales. Fabric, design, care, labels, chart heading and headers reuse the family listing's English sentences and their published translations; size range, chart note and men's note reuse nordic-yoke-couples-sweaters.
- Valentine's Day tag: no (no heart in the design).
- Tag dlm-design-repeat (TEAM.md "One card per design in New Arrivals"): the family listing is the design's New Arrivals card.

## Pricing
- All 8 variants 53.99 / compare-at 63.99 / cost 27.00 (50%).
- Max landed 49.7%, min net 43.1% at 500 g (freight CNY 80.88, BuckyDrop public calculator read 2026-12-06T00:24Z, FX 6.6459, domestic CNY 8, services CNY 13.5; fees 2.9% + 0.30, refunds 3.7%). Packet: ops/listings/nordic-half-zip-couples-sweaters-activation-packet.json.

## Variant recap
| Picker label | Maker size (fulfilment) | SKU | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Woman S | S | DLM-NHCS-WMN-S-DRD | 53.99 | 63.99 | 27.00 | 100 |
| Woman M | M | DLM-NHCS-WMN-M-DRD | 53.99 | 63.99 | 27.00 | 100 |
| Woman L | L | DLM-NHCS-WMN-L-DRD | 53.99 | 63.99 | 27.00 | 100 |
| Woman XL | XL | DLM-NHCS-WMN-MXL-DRD | 53.99 | 63.99 | 27.00 | 100 (new 2026-12-06) |
| Woman 2XL | 2XL | DLM-NHCS-WMN-XL-DRD | 53.99 | 63.99 | 27.00 | 100 |
| Woman 3XL | 3XL | DLM-NHCS-WMN-M3XL-DRD | 53.99 | 63.99 | 27.00 | 100 (new 2026-12-06) |
| Woman 4XL | 4XL | DLM-NHCS-WMN-2XL-DRD | 53.99 | 63.99 | 27.00 | 100 |
| Man S | L | DLM-NHCS-MAN-S-DRD | 53.99 | 63.99 | 27.00 | 100 |
| Man M | XL | DLM-NHCS-MAN-M-DRD | 53.99 | 63.99 | 27.00 | 100 |
| Man L | 2XL | DLM-NHCS-MAN-L2XL-DRD | 53.99 | 63.99 | 27.00 | 100 (2026-12-06 CEO yes; maker 2XL also ships as Woman 2XL from the same offer) |
| Man XL | 3XL | DLM-NHCS-MAN-L-DRD | 53.99 | 63.99 | 27.00 | 100 |
- Fulfilment note: order the maker size in the second column (Man L = maker 2XL; Man XL = maker 3XL keeps the old DLM-NHCS-MAN-L-* SKU).

## Images
- 4 Codex photos (ChatGPT app, owner Pro login, first try), checked against the maker references: 1 hero (woman and man head to shoes, side by side), 3 walk, 5 product-only flat lay of a women's and a men's sweater, 6 sofa. Adults only, no logo or extra text.
- One colour: the hero is linked to all 8 variants.

## Manual follow-ups
- Next 1688 turn: re-read the dispatch promise, adult CNY and declared weight before the first order.
