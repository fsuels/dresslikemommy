# Couples proposals (Experto Couples, 2026-12-06)

Nothing in this file has been applied. Prices, variants and labels stay as they are until the CEO answers.

## 1. Audits on the 6 ACTIVE couples listings (run through run_with_throttle_retry.py)

- Translation completeness: 6 products, 20 locales, 3,700 slots. Missing 0, outdated 0, same-as-English 0, wrong-language body 0. PASS.
- Size-chart mapping: 68 variants x 20 locales = 1,360 checks. Unmatched 0. This includes Woman 3XL, Woman 4XL and Man L on red-heart, nordic-yoke and nordic-half-zip. PASS.
- Fixes needed: none.

## 2. Compare-at check (read live 2026-12-06)

| Listing | Price | Compare-at | Gap | Even across variants |
|---|---|---|---|---|
| red-heart-couples-sweaters | 51.99 | 61.99 | +10 | yes |
| red-diamond-knit-couples-sweaters | 49.99 | 59.99 | +10 | yes |
| nordic-yoke-couples-sweaters | 54.99 | 64.99 | +10 | yes |
| navy-raglan-couples-sweatshirts | 44.99 | 54.99 | +10 | yes |
| nordic-half-zip-couples-sweaters | 53.99 | 63.99 | +10 | yes |
| vintage-argyle-couples-sweaters | 54.99 | 64.99 | +10 | yes |

None is above price + $10, and none is uneven. No change proposed.

## 3. Women's-gap check: maker rows vs today's labels (waiting for the CEO; no change)

Rule used: the same weight rule as the approved red-heart run. Woman S/M/L/XL/2XL/3XL = 40-50 / 50-60 / 60-70 / 70-80 / 80-90 / 90-97.5 kg. Man S/M/L/XL = 60-70 / 70-80 / 80-90 / 90-97.5 kg.

### red-diamond-knit-couples-sweaters (one colour, Red)

| Maker size | Chest | Weight | Woman label today | Man label today |
|---|---|---|---|---|
| S | 104 | 40-50 kg | Woman S | - |
| M | 108 | 50-60 kg | Woman M | - |
| L | 114 | 60-70 kg | Woman L | **none (gap: men under 70 kg)** |
| XL | 120 | 70-80 kg | Woman XL | Man M |
| 2XL | 126 | 80-90 kg | Woman 2XL | Man L |
| 3XL | 132 | 90-97.5 kg | **none (gap: women 90-97.5 kg)** | Man XL |

Pick: add Woman 3XL = maker 3XL and Man S = maker L (2 new variants, 100 each, same price, DENY). Size text becomes Woman S-3XL, Man S-XL, with 2 new chart rows in 21 languages.

### navy-raglan-couples-sweatshirts (one colour)

| Maker size | Chest | Weight | Woman label today | Man label today |
|---|---|---|---|---|
| S | 109 | 40-50 kg | Woman S | - |
| M | 113 | 50-60 kg | Woman M | - |
| L | 117 | 60-70 kg | Woman L | **none (gap: men under 70 kg)** |
| XL | 121 | 70-80 kg | Woman XL | Man M |
| 2XL | 125 | 80-90 kg | Woman 2XL | Man L |
| 3XL | 129 | 90-97.5 kg | **none (gap: women 90-97.5 kg)** | Man XL |

Pick: the same as red-diamond. Add Woman 3XL = maker 3XL and Man S = maker L.

### vintage-argyle-couples-sweaters (one colour, Brown)

| Maker size | Chest | Weight | Woman label today | Man label today |
|---|---|---|---|---|
| S | 104 | 40-50 kg | Woman S | - |
| M | 108 | 50-60 kg | Woman M | - |
| L | 112 | 60-70 kg | Woman L | Man S |
| XL | 116 | 70-80 kg | Woman XL | Man M |
| 2XL | 120 | 80-90 kg | **none (gap: women 80-90 kg)** | Man L |
| 3XL | 124 | 90-97.5 kg | Woman 2XL (**mislabelled: this is a 3XL by the store rule**) | **none (gap: men 90-97.5 kg)** |

Pick:
1. Rename the option value Woman 2XL to Woman 3XL. The variant keeps its id and SKU.
2. Add Woman 2XL = maker 2XL.
3. Add Man XL = maker 3XL.

That is 2 new variants. Size text becomes Woman S-3XL, Man S-XL. The chart is honest today: the "Woman 2XL" row says 90-97.5 kg and 124 cm. But there is no size for women at 80-90 kg, and "2XL" means a different size here than on our other couples listings. This listing has the most urgent fix of the three.

Each pick follows the approved run: a receipt before the write, the closeout, and then Calidad.

## 4. SEO facts table (couples Valentine guide)

Sent to SEO on 2026-12-06. The live copy is in the message. Facts:

| Listing | Woman sizes | Man sizes | Colours | Best couple photo | Woman-only / man-only photos |
|---|---|---|---|---|---|
| red-heart-couples-sweaters | S-4XL | S-XL | Cream | #1 hero | #2 woman alone, #3 man alone |
| red-diamond-knit-couples-sweaters | S-2XL | M-XL | Red | #1 hero | #2 woman alone, #3 man alone |
| nordic-yoke-couples-sweaters | S-4XL | S-XL | Cream, Gray | #1 hero | none |
| navy-raglan-couples-sweatshirts | S-2XL | M-XL | one colour (cream/navy/red collar) | #1 hero | none |
| nordic-half-zip-couples-sweaters | S-4XL | S-XL | Dark Red | #1 hero | none |
| vintage-argyle-couples-sweaters | S-2XL | S-L | Brown | #1 hero | none |
