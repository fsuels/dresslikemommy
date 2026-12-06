# Red Striped Cuff Couples Sweaters — His and Hers Knits

> SKU note (2026-12-06, CEO yes): new DLM-RSCC-WMN-M3XL-RED = Woman 3XL (maker 3XL, 85–92.5 kg) and DLM-RSCC-WMN-M4XL-RED = Woman 4XL (maker 4XL, 92.5–105 kg); the same maker sizes also ship as Man XL / Man 2XL. Map by the maker size column, never by SKU text.

## Status and links
- Status: DRAFT (built by Experto Couples 2026-12-06, CEO batch "reuse approved Daddy & Me / Family offers for couples"; sent to Calidad)
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9609874276449
- Product GID: gid://shopify/Product/9609874276449
- Handle: red-striped-cuff-couples-sweaters
- Source listing (same garment, same offer): red-striped-cuff-daddy-and-me-sweaters (ACTIVE)
- Runner: ops/scripts/create-couples-knit-from-family.py red-striped-cuff-couples-sweaters (config ops/listings/couples-config-red-striped-cuff-couples-sweaters.json; the runner now picks chart columns by name so a Daddy & Me body works); photos: Codex 4-image run + ops/scripts/attach-couples-knit-photos.py; translations: ops/scripts/seed-couples-translations.py + finalize_shopify_listing_localization.py

## Maker and activation conditions (CEO 2026-12-06)
- Maker: 东莞市森大服饰 (senda), WATCH since 2026-12-05 (one delisted offer). Existing approved offer, not a new one.
- Before activation: Calidad PASS, AND at the next 1688 turn the source offer is confirmed still listed, red in stock in the adult crew sizes, dispatch ≤48 h. If the offer is gone, this DRAFT is deleted.
- CEO cap: no further senda reuses until senda is GOOD again.

## Request resolution
| Field | Resolved value |
|---|---|
| Listing mode | Couples (adult woman + adult man, the same knit sweater) |
| Product type | Couples Sweaters |
| Variant model | Size x Color; 8 sizes x 1 colour (Red) = 8 |
| Sizes | Woman S, M, L, XL, 2XL; Man S, M, L |
| Shortcode / colour token | RSCC / RED |

## Size decision
- The maker's unisex adult crewneck table (圆领 S–4XL, weight guide in jin halved to kg; the 开衫 cardigan rows are a different garment and are not used).
- By the maker weight ranges: Woman S=S (40-50 kg, chest 96), M=M, L=L, XL=XL, 2XL=2XL (75-85 kg, chest 112). Man S=L (57.5-67.5 kg, chest 104), M=XL, L=2XL. Man XL=3XL (85-92.5 kg), Man 2XL=4XL (92.5-105 kg), added 2026-12-06 (CEO yes) with a Man S-2XL size sentence.

## Title and SEO
- Title: Red Striped Cuff Couples Sweaters — His and Hers Knits
- SEO title: Red Striped Cuff Couples Sweaters | Dress Like Mommy
- SEO description: Red Striped Cuff: matching his and hers red knit sweaters with cream striped cuffs. Woman S–2XL, Man S–2XL.
- Copy written for couples: intro, matching-look text, closing line, title and SEO, hand-translated in 20 locales. Fabric, print, design, care, labels and chart heading reuse the Daddy & Me listing's English sentences and their published translations; size range, chart note and men's note reuse nordic-yoke-couples-sweaters.
- Tags: Valentine's Day (red knit) and dlm-design-repeat (the Daddy & Me version is ACTIVE).

## Pricing
- All 8 variants 54.99 / compare-at 64.99 / cost 27.50 (50%). CEO decision 2026-12-06: keep 54.99 like the other couples knits.
- Landed 24.88 = 45.2%, net 47.6% at 500 g (maker weight attribute on these senda knits; freight CNY 80.88, BuckyDrop public calculator 2026-12-06T00:24Z, FX 6.6459, domestic CNY 8, services CNY 13.5, adult CNY 63; fees 2.9% + 0.30, refunds 3.7%). Packet: ops/listings/red-striped-cuff-couples-sweaters-activation-packet.json.

## Variant recap
| Picker label | Maker size (fulfilment) | SKU | Price | Compare-at | Cost | Stock |
|---|---|---|---:|---:|---:|---:|
| Woman S | S | DLM-RSCC-WMN-S-RED | 54.99 | 64.99 | 27.50 | 100 |
| Woman M | M | DLM-RSCC-WMN-M-RED | 54.99 | 64.99 | 27.50 | 100 |
| Woman L | L | DLM-RSCC-WMN-L-RED | 54.99 | 64.99 | 27.50 | 100 |
| Woman XL | XL | DLM-RSCC-WMN-XL-RED | 54.99 | 64.99 | 27.50 | 100 |
| Woman 2XL | 2XL | DLM-RSCC-WMN-2XL-RED | 54.99 | 64.99 | 27.50 | 100 |
| Man S | L | DLM-RSCC-MAN-S-RED | 54.99 | 64.99 | 27.50 | 100 |
| Man M | XL | DLM-RSCC-MAN-M-RED | 54.99 | 64.99 | 27.50 | 100 |
| Man L | 2XL | DLM-RSCC-MAN-L-RED | 54.99 | 64.99 | 27.50 | 100 |
| Man XL | 3XL | DLM-RSCC-MAN-XL-RED | 54.99 | 64.99 | 27.50 | 100 |
| Man 2XL | 4XL | DLM-RSCC-MAN-2XL-RED | 54.99 | 64.99 | 27.50 | 100 |
- Fulfilment: order the maker crewneck (圆领) size in the second column.

## Images
- 4 Codex photos (ChatGPT app, first try), checked against the Daddy & Me references (red crewneck knit with thin cream stripes at the cuffs and hem): snowy cafe-square hero, park walk, flat lay, sofa. Adults only, no logo or extra text.
- One colour: the hero is linked to all 8 variants. Alts translated into 20 locales with translate_image_alts.py.


## Larger men's sizes (2026-12-06, CEO yes)
- Added Man XL (maker 3XL, 85–92.5 kg, chest 120) and Man 2XL (maker 4XL, 92.5–105 kg, chest 124), rows from the Daddy & Me chart; both linked to the hero photo, 100 each, $54.99.
- Size range and men's note now say Man S–2XL in English and 20 locales; SEO description updated.
- Landed at an assumed 600 g: 47.6% (at 700 g: 50.0%). Confirm the per-size weight and that maker 3XL/4XL are in stock at the 1688 turn (activation condition).
- Rollback: delete the two variants and restore body/SEO/tags from the scratch receipt (before-state captured).

## Activation condition (CEO 2026-12-06, tightened)
Stays DRAFT until ALL three hold: (1) Calidad PASS (photos/text PASS 2026-12-06; the 10-size chart is with Calidad); (2) the couples 1688 turn confirms the senda offer is still listed with the red adult sizes (S-4XL) in stock and a 48 h promise; (3) senda is back to GOOD in ops/sourcing/VENDOR_TRACK_RECORD.md with 5 clean orders picked up within 48 h (median order time with us was 64 h, which fails the ship-within-48-h rule). If the offer is gone, delete this DRAFT.

## 2026-12-06 women's 3XL/4XL (CEO yes)
- Added Woman 3XL = maker 3XL and Woman 4XL = maker 4XL (same price/compare-at/cost as Man XL / Man 2XL, 100 + DENY, hero linked). 2 chart rows + option values EN + 20 locales; only the size-range sentence (Woman S through Woman 4XL) and the meta (Woman S–4XL) changed. Variants now 12. Still DRAFT: activation waits for Calidad PASS + the senda offer check at the next 1688 turn. Before-state: ops/category-team/state/receipts-couples/senda-drafts-women-4xl-before-2026-12-06.json.
