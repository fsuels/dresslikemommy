# Red Heart Couples Sweaters — His and Hers Knits

> SKU note (2026-12-06): DLM-RHCS-MAN-L-* now belongs to Man XL (maker 3XL); DLM-RHCS-MAN-L2XL-* belongs to Man L (maker 2XL). Map by the maker size column below, never by SKU text. Women (2026-12-06): DLM-RHCS-WMN-XL-* = Woman 2XL (maker 2XL), DLM-RHCS-WMN-2XL-* = Woman 4XL (maker 4XL), DLM-RHCS-WMN-MXL-* = Woman XL (maker XL), DLM-RHCS-WMN-M3XL-* = Woman 3XL (maker 3XL).

## Status and links
- Status: DRAFT (built by Experto Couples 2026-12-06, CEO batch "couples versions from approved makers"; sent to Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609843966049
- Product GID: gid://shopify/Product/9609843966049
- Handle: red-heart-couples-sweaters
- Family listing (same garment, same offer): red-heart-family-matching-sweaters
- Runner: ops/scripts/create-couples-knit-from-family.py red-heart-couples-sweaters (config ops/listings/couples-config-red-heart-couples-sweaters.json); photos: run_image_jobs.sh + ops/scripts/attach-couples-knit-photos.py; translations: ops/scripts/seed-couples-translations.py + finalize_shopify_listing_localization.py

## Maker
- Maker name NOT recorded in the repo for this offer. Its adult chart, fabric attribute pattern and 2026-09 batch match the senda (东莞市森大服饰, GOOD) knits, and the 2026-11-26 fabric note says senda makes 12 of the store's sweaters, but that is inference: re-read the maker, 48 h promise and adult CNY on the next 1688 turn before the first order.
- No new 1688 browsing for this build; no vendor link or offer id in this file.

## Request resolution
| Field | Resolved value |
|---|---|
| Listing mode | Couples (adult woman + adult man, the same knit sweater) |
| Product type | Couples Sweaters |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweaters |
| Variant model | Size x Color; 8 sizes x 1 colour (Cream) = 8 |
| Sizes | Woman S, M, L, XL, 2XL, 3XL, 4XL; Man S, M, L |
| Shortcode / colour token | RHCS / CRM |

## Size decision
- Same maker adult table as Nordic Yoke (chest S 100 to 4XL 124 in 4 cm steps): Woman S=S, M=M, L=L, XL=XL, 2XL=2XL, 3XL=3XL, 4XL=4XL since 2026-12-06 (CEO, weight run with no gaps; was XL=2XL, 2XL=4XL); Man S=L, M=XL, L=2XL, XL=3XL. Mapping fix 2026-12-06 (CEO): the old Man L variants (maker 3XL) were renamed Man XL with SKU and fulfilment unchanged; a new Man L = maker 2XL (75-85 kg, chest 116) was added; stock set to 100 + DENY on 2026-12-06 (CEO yes), availableForSale read back true. Maker 4XL is not sold to men. Before-state: ops/category-team/state/couples-men-mapping-fix-before-2026-12-06.json.
- Chart: the maker's own adult rows for each mapped size, as published on the family listing (weight guide kg, full chest, sleeve, garment length).

## Title and SEO
- Title (47/70): Red Heart Couples Sweaters — His and Hers Knits
- SEO title (45/60): Red Heart Couples Sweaters | Dress Like Mommy
- SEO description (111/155): Red Heart: matching his and hers cream knit sweaters with red trim and a small red heart. Woman S–4XL, Man S–XL.
- Copy written for couples: intro, matching-look text, closing line, print sentence (the family one said "whole family"); hand-translated in 20 locales. Fabric, design, care, labels, chart heading and headers reuse the family listing's English sentences and their published translations; size range, chart note and men's note reuse nordic-yoke-couples-sweaters.
- Valentine's Day tag: YES (heart design; feeds /collections/valentines-day-matching-outfits-1).
- Tag dlm-design-repeat (TEAM.md "One card per design in New Arrivals"): the family listing is the design's New Arrivals card.

## Pricing
- All 8 variants 51.99 / compare-at 61.99 / cost 26.00 (50%).
- Max landed 49.3%, min net 43.5% at 500 g (freight CNY 80.88, BuckyDrop public calculator read 2026-12-06T00:24Z, FX 6.6459, domestic CNY 8, services CNY 13.5; fees 2.9% + 0.30, refunds 3.7%). Packet: ops/listings/red-heart-couples-sweaters-activation-packet.json.

## Variant recap
| Picker label | Maker size (fulfilment) | SKU | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Woman S | S | DLM-RHCS-WMN-S-CRM | 51.99 | 61.99 | 26.00 | 100 |
| Woman M | M | DLM-RHCS-WMN-M-CRM | 51.99 | 61.99 | 26.00 | 100 |
| Woman L | L | DLM-RHCS-WMN-L-CRM | 51.99 | 61.99 | 26.00 | 100 |
| Woman XL | XL | DLM-RHCS-WMN-MXL-CRM | 51.99 | 61.99 | 26.00 | 100 (new 2026-12-06) |
| Woman 2XL | 2XL | DLM-RHCS-WMN-XL-CRM | 51.99 | 61.99 | 26.00 | 100 |
| Woman 3XL | 3XL | DLM-RHCS-WMN-M3XL-CRM | 51.99 | 61.99 | 26.00 | 100 (new 2026-12-06) |
| Woman 4XL | 4XL | DLM-RHCS-WMN-2XL-CRM | 51.99 | 61.99 | 26.00 | 100 |
| Man S | L | DLM-RHCS-MAN-S-CRM | 51.99 | 61.99 | 26.00 | 100 |
| Man M | XL | DLM-RHCS-MAN-M-CRM | 51.99 | 61.99 | 26.00 | 100 |
| Man L | 2XL | DLM-RHCS-MAN-L2XL-CRM | 51.99 | 61.99 | 26.00 | 100 (2026-12-06 CEO yes; maker 2XL also ships as Woman 2XL from the same offer) |
| Man XL | 3XL | DLM-RHCS-MAN-L-CRM | 51.99 | 61.99 | 26.00 | 100 |
- Fulfilment note: order the maker size in the second column (Man L = maker 2XL; Man XL = maker 3XL keeps the old DLM-RHCS-MAN-L-* SKU).

## Images
- 2026-12-06 solo fit photos (CEO phone-read order, Calidad PASS 4/4): #2 woman alone, #3 man alone (same models as the hero, ChatGPT-app Codex, 936x1664 native, uploads/red-heart-couples-sweaters/ai-solo/), close-up moved to #4; order now hero, woman, man, close-up, Valentine evening, walk, flat lay, home. Alts in 20 languages; size links unchanged.
- 4 Codex photos (ChatGPT app, owner Pro login, first try), checked against the maker references: 1 hero (woman and man head to shoes, side by side), 3 walk, 5 product-only flat lay of a women's and a men's sweater, 6 sofa. Adults only, no logo or extra text.
- One colour: the hero is linked to all 8 variants.

## Manual follow-ups
- Next 1688 turn: re-read the dispatch promise, adult CNY and declared weight before the first order.
