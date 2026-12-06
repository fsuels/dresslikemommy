# Pom-Pom Star Couples Sweaters — His and Hers Knits

## Status and links
- Status: DRAFT (built by Experto Couples 2026-12-06, CEO batch "couples versions from approved makers"; sent to Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609851404385
- Product GID: gid://shopify/Product/9609851404385
- Handle: pom-pom-star-couples-sweaters
- Family listing (same garment, same offer): pom-pom-star-family-matching-sweaters
- Runner: ops/scripts/create-couples-knit-from-family.py pom-pom-star-couples-sweaters (config ops/listings/couples-config-pom-pom-star-couples-sweaters.json); photos: run_image_jobs.sh + ops/scripts/attach-couples-knit-photos.py; translations: ops/scripts/seed-couples-translations.py + finalize_shopify_listing_localization.py

## Maker
- Maker 东莞市森大服饰 (senda, GOOD in VENDOR_TRACK_RECORD; named on the family listing, supplier read 2026-09-27). That 48 h read is older than 30 days and senda's newer knits promise 7 days, so this draft WAITS: no activation until the next 1688 turn re-reads this offer's dispatch promise.
- No new 1688 browsing for this build; no vendor link or offer id in this file.

## Request resolution
| Field | Resolved value |
|---|---|
| Listing mode | Couples (adult woman + adult man, the same knit sweater) |
| Product type | Couples Sweaters |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweaters |
| Variant model | Size x Color; 8 sizes x 1 colour (Red) = 8 |
| Sizes | Woman S, M, L, XL, 2XL; Man S, M, L |
| Shortcode / colour token | PPCS / RED |

## Size decision
- Same maker adult table as Nordic Yoke (chest S 100 to 4XL 124 in 4 cm steps): Woman S=S, M=M, L=L, XL=2XL, 2XL=4XL (7-16 cm over the US bust); Man S=L, M=XL, L=3XL (9-17 cm over the US chest). Man XL left out: maker 4XL is only 3-8 cm over a 116-121 chest.
- Chart: the maker's own adult rows for each mapped size, as published on the family listing (weight guide kg, full chest, sleeve, garment length).

## Title and SEO
- Title (50/70): Pom-Pom Star Couples Sweaters — His and Hers Knits
- SEO title (48/60): Pom-Pom Star Couples Sweaters | Dress Like Mommy
- SEO description (117/155): Pom-Pom Star: matching his and hers red knit sweaters with a fuzzy cream star and red pom-poms. Woman S–2XL, Man S–L.
- Copy written for couples: intro, matching-look text, closing line; hand-translated in 20 locales. Fabric, design, care, labels, chart heading and headers reuse the family listing's English sentences and their published translations; size range, chart note and men's note reuse nordic-yoke-couples-sweaters.
- Valentine's Day tag: no (no heart in the design).
- Tag dlm-design-repeat (TEAM.md "One card per design in New Arrivals"): the family listing is the design's New Arrivals card.

## Pricing
- All 8 variants 51.99 / compare-at 61.99 / cost 26.00 (50%).
- Max landed 49.3%, min net 43.5% at 500 g (freight CNY 80.88, BuckyDrop public calculator read 2026-12-06T00:24Z, FX 6.6459, domestic CNY 8, services CNY 13.5; fees 2.9% + 0.30, refunds 3.7%). Packet: ops/listings/pom-pom-star-couples-sweaters-activation-packet.json.

## Variant recap
| Picker label | Maker size (fulfilment) | SKU | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Woman S | S | DLM-PPCS-WMN-S-RED | 51.99 | 61.99 | 26.00 | 100 |
| Woman M | M | DLM-PPCS-WMN-M-RED | 51.99 | 61.99 | 26.00 | 100 |
| Woman L | L | DLM-PPCS-WMN-L-RED | 51.99 | 61.99 | 26.00 | 100 |
| Woman XL | 2XL | DLM-PPCS-WMN-XL-RED | 51.99 | 61.99 | 26.00 | 100 |
| Woman 2XL | 4XL | DLM-PPCS-WMN-2XL-RED | 51.99 | 61.99 | 26.00 | 100 |
| Man S | L | DLM-PPCS-MAN-S-RED | 51.99 | 61.99 | 26.00 | 100 |
| Man M | XL | DLM-PPCS-MAN-M-RED | 51.99 | 61.99 | 26.00 | 100 |
| Man L | 3XL | DLM-PPCS-MAN-L-RED | 51.99 | 61.99 | 26.00 | 100 |
- Fulfilment: order the maker size in the second column.

## Images
- 4 Codex photos (ChatGPT app, owner Pro login, first try), checked against the maker references: 1 hero (woman and man head to shoes, side by side), 3 walk, 5 product-only flat lay of a women's and a men's sweater, 6 sofa. Adults only, no logo or extra text.
- One colour: the hero is linked to all 8 variants.

## Manual follow-ups
- Next 1688 turn: re-read the dispatch promise, adult CNY and declared weight before the first order.

## 2026-12-06 ARCHIVED (CEO)
- Archived, not deleted: the source offer is delisted with no relist in senda's catalog, and Calidad FAILED the chart (weight bands skip). Do not reactivate unless a new offer of the same design is found and re-checked.
