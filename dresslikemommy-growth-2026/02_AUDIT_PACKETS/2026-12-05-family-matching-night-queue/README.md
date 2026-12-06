# Family Matching night queue, 2026-12-05 (Experto Family Matching, Claude)

CEO night queue (owner: keep working): (1) the 30 family listings with most carts and no order and the 30 with most sessions and no cart; (2) non-Christmas winter designs in the right collections; (3) tropical shirt-and-dress sets in the vacation collection; (4) family versions of approved 四喜/牧绒 offers. No 1688. Prices, English titles and English descriptions on live listings are out of scope; the children's sleepwear hold stands.

## Targets and audit
- `targets_60.json`: 30-day landing sessions and cart sessions from the 2026-12-05 ShopifyQL pull, joined with 30-day Admin orders (non-test, not cancelled).
- `audit_60.json`: media count, variants with no photo, colours sharing a photo, alt text, size chart table, and English description gaps. English descriptions are out of scope, so the gaps are recorded only.
- `translation_outdated_60.json`: 30 of the 60 have outdated translations. meta_title is frozen on live listings; body_html and meta_description are refreshed (see below).

## Changes
1. **(2) Winter non-Christmas:** no change. All 33 non-Christmas knits and sweatshirts are already in family-sweaters and fall-winter; the sweatshirts are also in matching-family-sweatshirts.
2. **(4) Approved offers:** nothing built. The burgundy heart knit is covered for mothers and children by the active burgundy-heart-knit-mommy-and-me-sweaters; a family version would add only Father M and L. Red diamond and navy raglan family versions are live; 牧绒 has no 2026 adult knit.
3. **Knit hats:** 8 variants had no photo. Two crops of the real flat lay were appended (one per style), and each variant is linked to its style.
4. **Heroes (1):** 6 new ChatGPT-app Codex heroes (family grouped, kids in front, head to shoes) were appended as the last photo for Calidad photo-truth. On PASS they move first. A cardigan reorder candidate (an existing vendor photo of the whole family) is also with Calidad. Ids: `media_changes.json`.
5. **Tropical sets (3):** for 6 sets, 2 new photos each were appended (children head to shoes; mom and dad head to shoes), plus a hero candidate for blue-tropical. All are with Calidad. The floral dresses-and-shorts set was dropped (Codex left the tee print out). Type variants already link to their piece's photo.
6. **Translations (1):** outdated body_html and meta_description were updated by ChatGPT-app Codex from the current English and the existing translation. Each was checked offline (same HTML tags and attributes, same numbers), passed through the poller's localized size-chart repair, and registered. happy-faces: 20/20 registered, 0 outdated in a sample of 8 locales. Remaining listings: see the worklog anchor.

## Rollback
- New photos: `productDeleteMedia` on the ids in `media_changes.json`. The previous first photos are unchanged until a PASS.
- Hat links: `productVariantDetachMedia`.
- Translations: the previous (outdated) values are in the scratch job files and can be re-registered.

## Part 2 results (2026-12-06 UTC)
- **Translations:** 24 listings, 454 body_html/meta_description translations updated by ChatGPT-app Codex. Every one passed the offline check (same HTML tags and attributes, same numbers as the English). The 21 that first kept a stale size-count sentence were redone and passed. All are registered, and the shared cache is seeded (281 new keys). Readback on the 30 listings: 0 outdated body_html or meta_description; 220 outdated meta_title remain, by design (translated meta titles are frozen on live listings).
- **product_type:** the 2026-12-05 type cleanup had left product_type outdated on 36 family listings (Siblings expert flagged nordic-yoke). 720 translations were re-registered: Sweaters reuse the store's current translation; Tops and Sets use `product_type_translations_tops_sets.json`.
- **Not done:** floral dresses-and-shorts close-ups (Codex could not reproduce the exact tee print); happy-faces per-colour photos (need maker colour references).

## Part 3 (2026-12-06 UTC)
- **Calidad PASS applied** (reports quality-ceo-batch-sweep and quality-family-tropical-photos, 2026-12-06). 7 first photos moved to position 1: palm-tree beach, dinosaur, rainbow overalls, love balloon, cartoon sun/cloud, red-cable cardigan (existing family photo), blue-tropical.
  - blue-tropical: 21/21 variants now link to the new first photo, per Calidad's condition.
  - The other listings: no variant pointed at the old first photo, so each colour or piece keeps its own photo.
  - Readback: the new photo is first on all 7, and 0 variants have no photo.
  - Before-state, including each variant's earlier link: `media_changes_part3.json`.
- **Held:** minimalist heart. Its white head-to-shoes photo passed photo-truth, but Calidad wants a red or pink first photo for the Valentine collection.
- **Appended for Calidad batch 3** (ChatGPT-app Codex, checked by eye against each listing's flat lay before upload):
  - red first-photo candidates for scribble-heart and minimalist heart;
  - a grouped head-to-shoes family photo for midnight-palm-blossom (Calidad side finding: the live first photo is cropped at the knees);
  - one children photo and one parents photo each for red-plaid, sky-blue, playful-graphic and original-remix.
  - The first original-remix try printed the wrong words and was discarded. The redo copies the exact tee text.
- **Checked, no change:** vibrant-rainbow's Color option is really a piece type. T-shirt and Short link to a family photo, Overall to the overalls photo, and the flat lay shows all three pieces.
- **Rollback:** move `old_first` back to position 1 (`productReorderMedia`) and re-link `before_links` (`productVariantDetachMedia` + `productVariantAppendMedia`). New photos: `productDeleteMedia`.
