# Image alt translation gaps by owner (2026-12-06)

Owner: Experto Mommy & Me, for the CEO. A read-only scan of 2,275 store images (ACTIVE/DRAFT products, collection images, blog images) across 20 languages, using `translate_image_alts.py`'s own `missing_locales` rule.
The total is 171 images = 3401 image×language pairs. That is the ~3,400 the tool reports, so it counts **pairs**, not images. Mommy & Me = 0.

**Is the queue stale?** No.
- "Translated, English changed" means a translation exists, but the English alt was edited after it was written through this tool (the recorded digest ≠ the live digest).
- Shopify does not mark these translations outdated, so a check of the `outdated` flag alone reports 0 gaps.
- Spot check (6 random images, es): 4/6 describe the OLD English alt.
  - Examples: the 'love' tee is now pink with LOVE lettering, but the es text describes several colours.
  - summer-sky: the es text omits that the white lace cardigans are not included. That is a customer-truth gap.
- These need re-translation.

| Owner | Images | Pairs | Translated, English changed | No translation | Status |
|---|---|---|---|---|---|
| Family Matching | 83 | 1658 | 83 | 0 | ACTIVE 83 |
| Daddy & Me | 40 | 799 | 5 | 35 | ACTIVE 30, DRAFT 10 |
| Siblings | 16 | 320 | 0 | 16 | DRAFT 16 |
| Maternity | 11 | 204 | 1 | 10 | ACTIVE 1, DRAFT 10 |
| Couples | 8 | 160 | 0 | 8 | DRAFT 8 |
| blog (article images) | 8 | 160 | 0 | 8 | n/a 8 |
| No owner (legacy men's/boys' shirts) | 5 | 100 | 0 | 5 | ACTIVE 5 |

## How to fix (each owner, own listings only)
1. `python3 ops/scripts/translate_image_alts_patient.py queue --output /tmp/<you>_alt_queue.json` (read-only). Filter it to your handles.
2. Translate the unique English strings into all 20 locales as `{locale: {exact English alt: translation}}`.
   - Use the ChatGPT app's bundled codex, never the API or Google.
   - Keep each translation ≤200 characters.
3. `python3 ops/scripts/translate_image_alts_patient.py apply --translations <file>` (dry run). Then add `--execute --force`.
   - `--force` rewrites translations that are current in Shopify but were made from an older English alt.
4. Re-run step 1. Your rows must be 0.

`translate_image_alts_patient.py` = the unchanged tool plus a longer throttle backoff. The plain tool fails after ~20 s of throttle while other sessions drain the API bucket.

## Handles per owner
- **Couples**: puppy-pocket-couples-matching-fleece-pajamas (4), pom-pom-star-couples-sweaters (4)
- **Daddy & Me**: dynamic-duo-father-and-son-matching-swim-trunks-family-beachwear-set (1), matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids (1), daddy-me-beer-monster-milk-monster-matching-t-shirt-set (2), father-child-matching-striped-tie-t-shirt-set-dad-and-baby-toddler-outfits (2), matching-dad-son-tropical-cotton-button-up-shirts-teal-palm-print (1), daddy-and-me-matching-floral-shirts-black-rose-print-short-sleeve-button-up-set (1), matching-dad-son-navy-tropical-cotton-shirts (2), matching-dad-son-cotton-hawaiian-shirts-palm-print-men-kids (1), father-son-matching-cotton-tropical-shirts-black-white-palm-print (1), matching-dad-and-son-green-stripe-swim-trunks-beach-shorts (2), red-striped-cuff-daddy-and-me-sweaters (1), red-cable-crew-daddy-and-me-sweaters (2), navy-cable-crew-daddy-and-me-sweaters (2), charcoal-layered-daddy-and-me-sweaters (1), burgundy-trim-crew-daddy-and-me-sweaters (2), red-diamond-knit-daddy-and-me-sweaters (4), navy-raglan-daddy-and-me-sweatshirts (4), nordic-yoke-daddy-and-me-sweaters (6), nordic-half-zip-daddy-and-me-sweaters (4)
- **Family Matching**: family-matching-t-shirt-set-with-colorful-heart-brushstroke-design (7), matching-family-love-balloon-t-shirt-set-heart-love-design-in-4-colors (4), matching-family-minimalist-heart-t-shirt-set-simple-love-design-in-4-colors (5), cute-family-matching-cartoon-t-shirts-sun-cloud-plant-design-in-5-colors (5), colorful-family-matching-love-t-shirts-fun-bold-lettering-design-in-multiple-colors (5), love-grows-family-matching-t-shirts-watering-can-plant-design (5), happy-flower-family-matching-t-shirts-colorful-floral-print-for-parents-kids (4), colorful-i-love-family-matching-t-shirts-set-for-the-whole-family (4), cute-dinosaur-family-matching-t-shirts-what-are-you-doing-hug-design (5), beautiful-rainbow-family-matching-t-shirts-colorful-sunshine-design (5), eternal-love-family-matching-t-shirts-colorful-heart-design (5), family-matching-cable-knit-sweaters-heart-embroidered-unisex-pullovers (3), family-matching-red-cable-knit-cardigans-elegant-heart-button-design (2), rainbow-stripe-family-matching-set (2), summer-sky-stripe-family-matching-set (4), ivory-linen-family-matching-set (6), ocean-marble-family-matching-set (2), summer-plaid-family-matching-set (6), red-stripe-family-matching-tops (1), christmas-reindeer-family-matching-sweaters (1), reindeer-string-lights-family-matching-sweaters (1), little-heart-family-matching-sweatshirts (1)
- **Maternity**: tiered-tulle-sweetheart-sheer-waist-maternity-gown (1), fold-over-off-shoulder-knit-maternity-maxi-dress (4), off-shoulder-textured-dot-maternity-photoshoot-dress (6)
- **No owner (legacy men's/boys' shirts)**: men-s-boys-cotton-hawaiian-shirt-tropical-leaf-print-short-sleeve-button-up-green-black (1), men-kids-matching-tropical-leaf-print-cotton-short-sleeve-shirt-cream-green (1), men-s-boys-matching-tropical-floral-shirt-100-cotton-short-sleeve (1), men-s-boys-matching-hawaiian-shirt-tropical-leaf-rose-print-cotton-short-sleeve (1), men-s-short-sleeve-cotton-button-up-shirt-gray-paisley-print (1)
- **Siblings**: love-you-heart-siblings-matching-sweatsuits (7), scribble-heart-siblings-matching-sweatshirts (9)
- **blog (article images)**: 114917769313 (1), 114917802081 (1), 114994315361 (1), 114994511969 (1), 114994643041 (1), 114995134561 (1), 114995167329 (1), 114995331169 (1)
