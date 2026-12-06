# Maternity: default colour / first photo test for 12-26 (proposal only, 2026-12-06)

Source: Merchant batch 35 (`ops/category-team/state/merchant-batch35-family-maternity-types-2026-12-06.md`): free listings, 8 Nov to 5 Dec, all countries. Variant order and photo positions were read live from the storefront on 2026-12-06.

**Status:** proposal only, nothing applied.
- Executing it needs the CEO's yes after the 12-26 read.
- It touches the image field and variant order, so it must not overlap the cream-set test or the alt swaps in `maternity-robe-gown-word-swaps-pending.md`.

## What the data says

- **Colour CTR across our maternity offers:** Ivory White 1.72%, Dusty Rose 1.71%, Black 1.52%, Taupe Gray 1.37%, Nude Blush 0.89%, Sky Blue 0.74%.
- **Weak colours:** White 0.14% (the most impressions), and Red, Gray, Pink, Mint and Bright Blue with 0 clicks.
- **Style:** off-shoulder 0.56% beats V-neck 0.19%.

| Listing | Impr. / clicks | Opens on today | Colours with a photo (position) |
|---|---|---|---|
| deep-v-tiered-ruffle-tulle | 4,020 / 6 | Red (photo 1, variant 1) | Red 1, Dusty Blue 4, Champagne Gold 9, White 10, Black 11, Blush Pink 12, Burgundy 13 |
| dotted-tulle-off-shoulder | 3,459 / 6 | Red (photo 1, variant 1) | Red 1, Dusty Blue 4, Black 8, White 9, Champagne Gold 10, Pink 11 |
| ruffle-tulle-v-neck-tie-waist | 1,250 / 0 | Light Blue (photo 1) | Light Blue 1, Emerald Green 5 |

## Proposal: one change per listing, different colours so we learn which works

1. **deep-v-tiered: Black first (variant 1 and first photo = today's photo 11).**
   - Black is the best-clicking colour this listing offers (1.52% across our offers).
   - It also gives the strongest contrast on a white Shopping tile.
   - Red stays in the colour line, just not first.
2. **dotted-tulle: Dusty Blue first (variant 1 and first photo = today's photo 4).**
   - Dusty or soft tones click 0.7–1.7%, and Dusty Blue is the closest colour this listing offers.
   - This listing is already off-shoulder, the best style, so colour is the only lever.
3. **tie-waist: Emerald Green first (variant 1 and first photo = today's photo 5).**
   - Light Blue has had 0 clicks on 1,250 impressions; Emerald is the only other colour.
   - Second choice if the CEO prefers no colour change: keep Light Blue and move the outdoor golden-hour photo (today's photo 2) to first.

## Guards

- **English text:** no English text changes, and the colour line in the description stays as it is.
  - Red was put first in the text on tiered-ruffle and deep-v; that order stays unless the CEO asks.
- **Pinterest grouping:** keep the shared parent `item_group_id` and parent featured `image_link` across every market. Run `check_pinterest_feed_grouping.py --strict` after the change.
- **Merchant:** gets the exact change time.
  - Measure CTR 14 days later on the same window length, against the baseline above.
  - Revert if CTR falls below today's level.
- **Valentine's season:** red demand may rise in late January.
  - If the CEO wants a Valentine's red lead, do it on a listing that is not in this test.

## How Merchant will measure (Experto Google Merchant, lot 39, 2026-12-06)

- **Baseline:** the impressions/clicks in the table above, from Merchant Analytics, 8 Nov to 5 Dec, all countries, free listings. Impressions only count offers with at least 20, so they are minimums.
- **Scope:** Merchant sends each colour as its own offer. Changing the colour order changes the default variant and photo 1, not which offers appear in Shopping. So Merchant measures the whole listing and, separately, the offer for the colour moved first.
- **Window:** 14 days after the write time we send, same window length, same method.
- **Before writing:** confirm the colour field lists every real colour on the listing. One colour on a multi-colour listing makes Google show every variant in that colour.
- **ja/ko alts (swaps D):** no Korean offers in the feed, and the Japanese pages are crawled by Google on its own. These alts affect the store and Google Images, not Shopping, but still send Merchant the write time.
