# Vintage Argyle Couples Sweaters — His and Hers Knits

> SKU note (2026-12-06, CEO yes on the women's-gap fix): DLM-VACS-WMN-2XL-BRN now belongs to Woman 3XL (maker 3XL; option value renamed, variant id and SKU unchanged, 0 orders found right before the rename). New: DLM-VACS-WMN-M2XL-BRN = Woman 2XL (maker 2XL), DLM-VACS-MAN-M3XL-BRN = Man XL (maker 3XL). Map by the maker size column, never by SKU text.

## Status and links
- Status: DRAFT (built by Experto Couples 2026-12-06, CEO batch "couples versions from approved makers"; sent to Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609851797601
- Product GID: gid://shopify/Product/9609851797601
- Handle: vintage-argyle-couples-sweaters
- Family listing (same garment, same offer): vintage-argyle-family-matching-sweaters
- Runner: ops/scripts/create-couples-knit-from-family.py vintage-argyle-couples-sweaters (config ops/listings/couples-config-vintage-argyle-couples-sweaters.json); photos: run_image_jobs.sh + ops/scripts/attach-couples-knit-photos.py; translations: ops/scripts/seed-couples-translations.py + finalize_shopify_listing_localization.py

## Maker
- Maker 东莞市四喜服饰 (sixi): UNPROVEN in VENDOR_TRACK_RECORD (0 orders), the maker of the two live couples listings (red diamond, navy raglan); shop read 2026-12-05: 12 years, 48 h pickup 100%. Not a GOOD maker yet: built 4th, after the three senda-template knits.
- No new 1688 browsing for this build; no vendor link or offer id in this file.

## Request resolution
| Field | Resolved value |
|---|---|
| Listing mode | Couples (adult woman + adult man, the same knit sweater) |
| Product type | Couples Sweaters |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweaters |
| Variant model | Size x Color; 10 sizes x 1 colour (Brown) = 10 (8 until 2026-12-06) |
| Sizes | Woman S, M, L, XL, 2XL, 3XL; Man S, M, L, XL (2026-12-06: Woman S-3XL = maker S-3XL, Man S/M/L/XL = maker L/XL/2XL/3XL, weight rule) |
| Shortcode / colour token | VACS / BRN |

## Size decision
- Woman S=S, M=M, L=L (11-16 cm over bust 96-101), XL=XL (7-12 over 104-109), 2XL=3XL (7-12 over 112-117). Man S=L (165-173 cm, 16-21 over chest 91-96), M=XL (170-178, 15-20 over 96-101), L=2XL (175-183, 9-14 over 106-111). Man XL left out: maker 3XL is only 3-8 cm over a 116-121 chest.
- Chart: the maker's own adult rows for each mapped size, as published on the family listing (weight guide kg, height cm, full chest, sleeve, garment length).

## Title and SEO
- Title (52/70): Vintage Argyle Couples Sweaters — His and Hers Knits
- SEO title (50/60): Vintage Argyle Couples Sweaters | Dress Like Mommy
- SEO description (106/155): Vintage Argyle: matching his and hers brown, mustard and cream argyle knit sweaters. Woman S–2XL, Man S–L.
- Copy written for couples: intro, matching-look text, closing line, print sentence (the family one said "whole family"); hand-translated in 20 locales. Fabric, design, care, labels, chart heading and headers reuse the family listing's English sentences and their published translations; size range, chart note and men's note reuse nordic-yoke-couples-sweaters.
- Valentine's Day tag: no (no heart in the design).
- Tag dlm-design-repeat (TEAM.md "One card per design in New Arrivals"): the family listing is the design's New Arrivals card.

## Pricing
- All 8 variants 54.99 / compare-at 64.99 / cost 27.50 (50%).
- Max landed 49.1%, min net 43.8% at 500 g (freight CNY 80.88, BuckyDrop public calculator read 2026-12-06T00:24Z, FX 6.6459, domestic CNY 8, services CNY 13.5; fees 2.9% + 0.30, refunds 3.7%). Packet: ops/listings/vintage-argyle-couples-sweaters-activation-packet.json.

## Variant recap
| Picker label | Maker size (fulfilment) | SKU | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Woman S | S | DLM-VACS-WMN-S-BRN | 54.99 | 64.99 | 27.50 | 100 |
| Woman M | M | DLM-VACS-WMN-M-BRN | 54.99 | 64.99 | 27.50 | 100 |
| Woman L | L | DLM-VACS-WMN-L-BRN | 54.99 | 64.99 | 27.50 | 100 |
| Woman XL | XL | DLM-VACS-WMN-XL-BRN | 54.99 | 64.99 | 27.50 | 100 |
| Woman 2XL | 3XL | DLM-VACS-WMN-2XL-BRN | 54.99 | 64.99 | 27.50 | 100 |
| Man S | L | DLM-VACS-MAN-S-BRN | 54.99 | 64.99 | 27.50 | 100 |
| Man M | XL | DLM-VACS-MAN-M-BRN | 54.99 | 64.99 | 27.50 | 100 |
| Man L | 2XL | DLM-VACS-MAN-L-BRN | 54.99 | 64.99 | 27.50 | 100 |
- Fulfilment: order the maker size in the second column.

## Images
- 4 Codex photos (ChatGPT app, owner Pro login, first try), checked against the maker references: 1 hero (woman and man head to shoes, side by side), 3 walk, 5 product-only flat lay of a women's and a men's sweater, 6 sofa. Adults only, no logo or extra text.
- One colour: the hero is linked to all 8 variants.

## Manual follow-ups
- Next 1688 turn: re-read the dispatch promise, adult CNY and declared weight before the first order.

## 2026-12-06 size fix (CEO yes)
- Renamed Woman 2XL to Woman 3XL (maker 3XL), then added Woman 2XL = maker 2XL and Man XL = maker 3XL. Same price and compare-at, 100 + DENY, linked to the colour photo. Chart rows and option values in EN + 20 locales; only the size-range sentence, the men's-sizes sentence and the meta size fragment changed. Before-state: ops/category-team/state/receipts-couples/size-fix-3-knits-before-2026-12-06.json.
