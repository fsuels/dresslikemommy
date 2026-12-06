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

## Part 4 (2026-12-06 UTC): Calidad live audit, CEO and peer requests
Every change below was read back in Admin. Before-states are in `media_changes_part4.json`.
- **First photos (Calidad batch 2+3 PASS):**
  - Moved first: palm, dino, rainbow, balloon, cartoon, midnight-palm; scribble-heart and minimalist heart in Red (Valentine).
  - Single-colour or piece listings link every variant to the new photo: palm 21, rainbow 48, midnight 10.
  - Multi-colour listings link only the colour shown: dino Pink 15, balloon White 15, cartoon Red 15, scribble Red 13, minimalist Red 15. Other colours keep their own photo.
  - The red-cable cardigan keeps its Pullover and Cardigan style photos.
  - Result: 0 variants without a photo.
- **Waiting for Calidad (appended last):**
  - together-heart winter red first photo (the beach photo failed in Valentine and Mommy & Me);
  - 12 grouped head-to-shoes first photos from Calidad's first-photo list.
  - plug-lightbulb was dropped: Codex moved the kids' back print to the front.
  - New photos are upscaled to 1200 px wide (≤1.5x).
- **Couple photos (Couples, on CEO decision):**
  - moved to position 3 on smiley-heart and together-heart;
  - little-heart red couple photo appended last.
  - 0 variant links on any of them.
  - little-heart first-photo alt corrected (burgundy and cream).
- **Merchant:**
  - shopify.fabric = Cotton on 16 listings whose English description states cotton or a cotton blend for the garment. Six rows did not qualify (linen-look, lace panel or trim, denim-style sleeves, styling pairings); they wait for a maker read.
  - shopify.fabric cleared on sky-blue-stripe and doodle-christmas-tree: unsupported text, or a contradiction with the listing file.
  - navy-raglan-family shopify.size copied from red-diamond family.
  - Two images under 500 px were removed as redundant extras (copies saved). blue-tropical's small shirt flat lay waits for a larger maker image.
- **Truth:** internal supplier notes ("the seller…", "the vendor's chart…", "to be reconfirmed") were removed from 18 body translations on 9 listings: retranslated from the English, checked (same tags, same numbers, 0 seller or vendor words), and registered. The cache was not written: Daddy & Me holds it.
- **Labels:**
  - vibrant-rainbow "Mother  L" → "Mother L", 20 translations re-registered.
  - Italian Baby sizes on 5 listings: "Bambino" → "Neonato" for months, and "Bimbi 1-2 anni" for 1-2 years.
- **To CEO/owner (frozen English body):**
  - red-diamond zigzag sentence: it is a dark-red zigzag between grey lines, not grey zigzag lines;
  - Boy/Girl "T" labels on 4 tropical sets, mapped by chart height;
  - brush-heart de meta title doubled;
  - child landed cost on together-heart, little-heart and sky-blue-stripe (58-64% at 300 g; the weight is unconfirmed).
- **For the next 1688 turn:** hat circumference; sky-blue-stripe and doodle-tree fabric; 39 + 6 fabric rows; blue-tropical larger shirt flat lay; happy-faces Brown photo; sweatsuits (first search).
- **Translations (Calidad unit 5):**
  - Rescan at about 03:30Z found body_html outdated on 19 family listings and meta_description on 5; product_type was already clean from part 2.
  - All 23 listings refreshed: 469 translations, written by ChatGPT-app Codex from the current English plus the existing wording. Each passed the offline check (same tags, same numbers) and the poller's size-chart repair before it was registered.
  - Live readback over every family listing in 20 locales: 0 outdated body_html, meta_description or product_type. 34 listings keep meta_title outdated by rule (frozen on live listings).
  - Cache seeds are saved in the job folders. They were not merged, because another expert's poller was running.
- **Colour truth for the CEO:** colorful-i-love sells "Yellow", but its 15 Yellow variants show the red photo. The only extra colour photo is pink, and the listing sells no Pink. Recommendation: make Yellow unpurchasable until a maker read.

## Part 5 (2026-12-06T03:10Z)

1. **Together-heart:** the winter hero (Calidad PASS) is now the first photo, linked only to the 14 Red variants.
2. **Batch 4, 11 listings,** applied per Calidad's link plan:
   - all variants linked on denim, heart-patch, cat-parade and blue-plaid-reindeer pajamas;
   - White only on brushstroke, happy-flower, beautiful-rainbow and colorful-love;
   - tropical-palm-floral, seaside-blue-plaid and battery were moved first with their old links kept.
   - Readback: featured photo correct on all 12; 0 variants without a photo.
3. **colorful-i-love:** the 15 Yellow variants are set from 100 to 0 available (CEO order).
   - Readback: none for sale; the other 60 are unchanged; the default variant stays White.
   - Restore: set them back to 100.
4. **Hero fix:** the colorful-i-love hero had a neck blotch. The same photo was retouched and upscaled to 1404x2496, then uploaded last; the failed copy was deleted. It is first only after Calidad PASS (then Blue variants only).
5. **matching-family-sweatshirts:** good-luck-smile moved from manual position 20 to 24, so 3 active cards now sit between it and moon-and-star.
6. **Pom-pom-star (source delisted, paused):** moved last in 6 manual collections where it was in the first 24:
   - daddy-and-me, daddy-me, family-sweaters, christmas-sweaters, christmas-tops, thanksgiving.
   - popular-family-matching is sorted newest first, so it was not moved there.
   - SEO's receipt `ops/organic/receipts/2026-12-06/pom-pom-star-removal.json` covers the guide picks.
   - The maker incident is written in `ops/sourcing/VENDOR_TRACK_RECORD.md`, and the replacement search is first on the 1688 list.
7. **No write needed:**
   - The Couples cross-links on red-heart, vintage-argyle and nordic-half-zip family already put the couples version first.
   - The brush-heart DE meta title is already single and current.

Before-states and rollback: `media_changes_part5.json`.

## Part 6 (2026-12-06T02:40Z)

1. **colorful-i-love:** the retouched hero (Calidad PASS) is now first and linked to the 15 Blue variants.
   - White, Black and Red keep their own photos.
   - Yellow stays at 0 available, linked to the red flat lay, until it has its own photo.
2. **Merchant photo test (CEO order, compare 2026-12-19):** every variant now links to the family first photo on ivory-stripe-cargo (39), scarlet-blossom (25) and fresh-blue-plaid (25).
   - Gallery order is unchanged.
   - Before links are in `media_changes_part6.json` (`before_links`).
   - Merchant was told the handles and the time.
3. **senda:** set to WATCH by CEO ruling, because a delisted offer on an active listing counts as an incident. Couples was told.

## Part 7 (2026-12-06T03:30Z)

1. **Tropical size relabel (CEO decision b, Calidad table and rulings):** on 4 sets, the maker "T" codes are now Boy/Girl N Years, mapped from each chart row's height. A height given alone, or as "X and below", maps to the band that ends at that height; 150-160 cm maps to 13-14 Years. Father XXL is now Father 2XL.
   - What changed: option values (variant IDs kept), the matching chart cells in the English body (the rest is byte-identical, checked against the saved original), the option-value translations, and the body translations in 20 languages. 0 outdated.
   - The Japanese chart error "少年 2 年生" is corrected.
   - On the beach set, Boy 12T and Girl 11-12T repeat the 11-12 rows. They are left unrenamed; the CEO decides (my pick: 0 available).
   - Before-state and mapping: `tropical_relabel_part7.json`.
2. **Google product category** (product_type and shopify.* attributes unchanged, readback):
   - Outfit Sets: sky-blue-family-matching-set, the light-blue halter set, gradient-ombre.
   - Cardigans: the striped heart cardigans and the red cable heart cardigans.
   - Before: `category_before_part7.json`. Merchant was told.
3. **Hero alts:** 13 alts (batch 4, colorful-i-love, together-heart winter) translated into 20 languages. Print text stays in English. Source and translations: `hero_alt_translations_part7.json`.
4. **Open:** older gallery alts lack translations (for example the together-heart beach and couple photos), so a family-wide alt-translation sweep is needed. 5 Halloween pajama pages are still active in December (reported by Maternity). The beanie-ghost hero alt mentions a Christmas tree.

## Part 8 (2026-12-06T03:45Z)

1. **Beach set** (CEO ruling): Boy 12T and Girl 11-12T, which duplicate the 11-12 rows, plus Father 4XL, Mother 3XL and Mother 4XL, which have no chart row, are now at 0 available.
   - The whole product sold with inventory policy CONTINUE, so 0 alone did not stop sales. These 5 sizes are now set to DENY.
   - Readback: none of the 5 is for sale; the other 19 are unchanged.
   - Restore: quantity 1000 and policy CONTINUE. Receipt: `beach_sizes_paused_part8.json`.
   - They come back only if the maker's chart on 1688 shows real larger sizes.
2. **Red Diamond description:** the 2 corrected sentences are for Frank, in `FRANK_red_diamond_description.md` (the English body is his; nothing changed).

## Part 9 (2026-12-06T05:00Z)

1. **Calidad sweep 7** (VERIFIED 4/4 by Calidad):
   - Father 3XL has no chart row on the yellow and palm-tree beach sets, so it is now at 0 with DENY; the other sizes are still for sale.
   - Vibrant rainbow set: one chart row per selector label (48 rows) and "Boy 2 Years", in EN plus 20 locales.
   - Blue-apricot heart tops: "Adult … Mother VE" values renamed in place to Mother S-2XL and Father L-4XL (variant ids kept), with one chart row per label in EN plus 20 locales.
   - Receipt: `sweep7_receipt_part9.json`.
2. **Calidad sweep 8:**
   - family-tops now opens with 12 long-sleeve pieces that are in stock, best sellers first. The summer tees follow, and pom-pom-star is last among actives.
   - Admin and phone readbacks match; Calidad VERIFIED it live. Before and after: `family_tops_order_part9.json`.
   - family-sets has no winter or long-sleeve set, so it was not reordered. The CEO is pointing the home page link to family-sweaters.
3. **Photo depth on the top-10 Google-impression family listings** (non-pajama; Calidad PASS 15/15):
   - #2 is a full-family head-to-shoes photo: newly generated on 5 listings, an existing photo moved up on the other 5.
   - #3 is a new print close-up.
   - The hero and variant links are unchanged, and the alts are in 20 locales.
   - Receipt: `photo_depth_part9.json`.

## Part 10 (2026-12-06T07:00Z)

1. **fall-winter manual order** (CEO job, Calidad VERIFIED 24/24 live):
   - Sort order changed from BEST_SELLING to MANUAL; rules and tags are unchanged.
   - The first 24 are in-stock knits and sweatshirts, best sellers first, mixing family, mommy-and-me, daddy-and-me, couples and siblings.
   - Pajamas start at #80, and sold-out pom-pom is last.
   - Undo: set sortOrder to BEST_SELLING. Before-state: `fall_winter_manual_order_part10.json`.
2. **reindeer-string-lights #2 alt** is now "Family of four, full length: …" in EN plus 20 locales (Calidad VERIFIED). Receipt: `rsl_alt_part10.json`.
3. **Alt translations:** 80 image alts on 37 active family listings had no translation in any locale. They are now translated into 20 locales.
   - Readback: 80/80 in 20 locales; the live /es page was checked.
   - Receipt: `alt_translations_part10.json`.
   - Follow-up: older /es alts on the palm-tree HOLIDAY beach set say "navideñas" (Christmas) for the summer HOLIDAY tees.

## Part 11 (2026-12-06T08:00Z)

- **Palm-tree HOLIDAY beach set, alts #2-#5:** 17 locales had translated the summer "HOLIDAY" tees as Christmas or festive. They now keep the literal slogan (es "camisetas HOLIDAY con palmeras"); ja, ko and hi were already correct.
- **together-heart:** EN alts #1, #2, #3 and #5 now say "sweaters", matching the title, the description and the flat lays. All 20 locales use each language's sweater word, and es/no #4 were reworded.
- Readback: every changed locale matches, 0 outdated; live /es checked on both pages.
- Receipt: `alt_fixes_part11.json`.

## Part 12 (2026-12-06T03:55Z)

- **Korean family alts:** 72 Korean alts on 49 listings said 커플룩 (couple look) where the English alt shows a family; they now say 패밀리룩. One particle was also fixed (스웨터를). Receipt: `ko_family_alts_part12.json`.
- **Heart sweatshirt size labels (CEO midpoint rule, TEAM.md):** little-heart, smiley-heart and eternal-bliss-hearts were relabelled 2→1-2, 3→2-3, 5→5-6, 6-7→7-8, 8→9-10 and 9-10→11-12; 4 is unchanged. The change covers the picker, the chart label cell and the Age cell in EN and all 20 locales; heights are kept, and the value ids and 98 variants are unchanged. scribble-heart: the 120–130 row is Child 7-8 Years, with Age 7-8 in all 21 languages.
- Readback: label and Age match the height row in 21 languages on all 4 listings; 0 body translations outdated; option translations 140/140 on each. Calidad has been asked for the live check. Receipt: `heart_size_relabel_part12.json`.

## Part 13

- **nordic-half-zip:** the "Child 6-7 Years" size (120–130 cm) is now "Child 7-8 Years". The change covers the picker, the SKU (KID78Y), the chart label and the Age cell, in EN and all 20 locales. Each locale keeps its own wording; 0 translations are outdated; 16 variants are kept. Receipt: `halfzip_relabel_part13.json`.
- **red-plaid tops:** on hold with the CEO. Two child rows come out as 2-3 under the midpoint rule; the proposal is 1-2, 2-3, 3-4, 4-5, 5-6, 7-8, 9-10, 11-12. The adult sizes (no M, Father XL sold out) wait for the next 1688 read.

## Part 14

- **red-plaid tops, children (CEO-approved exception):** Girl and Boy sizes now read 1-2, 2-3, 3-4, 4-5, 5-6, 7-8, 9-10, 11-12 Years. The change covers the picker, the SKUs, the chart label and the Age cell, in EN and all 20 locales. The rest of the body is byte-identical (checked), size translations are 280/280, 0 translations are outdated, and the 22 variants are kept. There were no open orders on these variants. Adult sizes wait for the 1688 read. Receipt: `redplaid_children_part14.json`.
- **Reindeer vs Nordic Yoke:** Nordic Yoke was already #1 in family-sweaters, family-tops and fall-winter, so nothing changed. The post-24-Dec photo and text proposal is in `reindeer_after_dec24_proposal_part14.md`.

## Part 15

- **Valentine:** red-stripe tops, colorful-i-love tees and love-grows tees (red hearts) now carry the "Valentine's Day" tag. love-grows joined the Valentine collection and sits at #34, next to the family heart tees; nothing else moved. The family heart knits and sweatshirts were already there (positions 2-7). Receipt: `valentine_part15.json`.
- **Similar-styles lists on the 10 busiest Family Matching pages:** live read; no pajamas, none sold out. Two weak spots need theme or shared-collection owners (reported to the CEO): red-plaid shows a summer cat tee as #6 (the "tops" collection is newest-first), and nordic-yoke family shows 2 children-only sibling sweaters.

## Part 16

- **nordic-heart-reindeer hero:** photo #2 (family of three on a snowy path, head to shoes, no tree) moved to #1, and the old knee-cut fireplace hero to #2. Calidad gave PASS first; the CEO approved. 6 media and every variant image link are unchanged. Live: the snowy-path photo is media[0] and featured. Receipt: `heart_reindeer_hero_part16.json`.
- red-plaid children relabel: Calidad VERIFIED it live; the adults wait for the 1688 read.

## Part 17 (CEO answers to part 15)

- **Valentine:** brush-heart sweatshirts and red-diamond-knit family moved into the knit block, at #24 and #25. No other product changed its relative order.
- **"tops" collection** went from newest-first to MANUAL, winter first: the 8 Mommy & Me knits, the plaid flannel, the long-sleeve tees, together-heart, then the fall tees, with the summer family tees last. **From now on, a new product in "tops" lands at the end and must be placed by hand.**
- **Similar-styles cards (related_products metafield):**
  - nordic-yoke family now shows Nordic Yoke couples, then red-diamond-knit, nordic-half-zip, vintage-argyle, red-heart and together-heart family knits. All are family listings, in stock and not sleepwear; the children-only sibling cards are gone.
  - red-plaid tops gained red-diamond-knit family as card #6, in place of the summer cat tee.
  - The other 8 top pages already show family listings in cards 1-3, so they were left unchanged.
  - Both pages were read live after the change.
- Receipt with before-states and undo: `merch_part17.json`.

## Part 18: Nordic Yoke photo set (CEO + Calidad)

- **Hero:** the snowy-path family photo is now #1. The CEO said yes as a measured change; the swap was at 2026-12-06T04:16Z, and Merchant reads Google clicks and add-to-cart for 7 days before and after (swap back if clicks per 100 impressions fall by a third or more). Variant links are unchanged; the hero is not linked to a single colour.
- **Boardwalk** (summer light) moved after the flat lay.
- **New adults photo** (man in Gray, woman in Cream, head to hip): generated in the ChatGPT app (Codex) from the store's own product photos, 1.25x Lanczos to 1400 px. Calidad gave PASS at 100%. It is at #5 after the flat lay, with alt text in EN + 20 languages (20/20). Calidad VERIFIED it live.
- **Child-only photo:** first try FAILED (swirl texture on the body and jeans); being regenerated. **Back view:** not generated (it would invent the back); a real maker photo is on the 1688 list.
- **Alt scan:** 147 active Family Matching listings, 20 languages, 0 images with a missing or outdated alt translation.
- Receipt: `nordic_yoke_photos_part18.json`.

## Part 19: Stale image alt translations re-done (Mommy & Me scan, for the CEO)

- **Correction to part 18:** the part 18 alt scan said "0 gaps". It only checked Shopify's `outdated` flag, and Shopify does not set that flag when the English alt changes. Mommy & Me's digest-based scan found 83 Family Matching images (1,658 image × language pairs) whose translations still described the older English alt.
  - Spot check (es) before the fix: 2 of 3 were stale. The Happy flower tee lacked "black" and "shown on hangers"; the Beautiful rainbow tee lacked "black".
- **Fix:** the 83 English alts were translated into the 20 languages with the ChatGPT app's codex (text printed on the garment kept in English; max 190 characters). They were applied with `ops/scripts/translate_image_alts_patient.py apply --execute`: 1,658 planned and written, 0 rejected, 0 user errors, 0 readback mismatches. `--force` was not needed, so no other owner's image was touched.
- **After:** the queue shows 0 Family Matching rows. The 16 rows left in the store belong to other owners.
- Receipts: `image_alt_retranslation_part19.json` (summary, per-listing counts, en/es/de per image) and `image_alt_retranslation_part19_writes.json` (every write with its before value, for undo).

## Part 20: family-tops shirt-first order (SEO list, CEO-approved)

- /collections/family-tops (MANUAL, 110 products) now opens with 15 shirts, tees and sweatshirts, from blue-stripe to black-white-spelling, at 2026-12-06T05:27:48Z. The minimalist-heart tee set is #2. The sweaters follow, in their old order.
- red-plaid tops (SEO's #1) was held back: its maker offer returns 404 (delisted), and the CEO is deciding its stock. Its position is unchanged.
- Readback: the API shows the first 15 in order, the rest in their old order, 110/110. The live phone page (theme role main) shows the same order.
- Receipt with the full before-order for undo: `family_tops_order_part20.json`.

## Part 21: red-plaid stock 0 (source delisted) and top-10 source check

- **red-plaid-family-matching-tops** (CEO yes): at 2026-12-06T05:29:36Z its stock went from 2,100 to 0 on all 22 variants. It stays ACTIVE with policy DENY, and 0 of 22 variants can be bought (re-read: 0 on hand, 0 available).
  - It moved from #1 to the last place (#30) in thanksgiving-family-outfits at 05:30:20Z; the rest of that collection keeps its order.
  - No other collection shows it in the first 16 (family-tops #25). No related list holds it.
  - Receipt: `red_plaid_stock0_part21.json`. Tracker: PROB-2026-12-06-FAMILY-SOURCE-OFFERS-DELISTED.
- **Top-10 source check:** 8 of 10 have no source re-read in 30 days. The list and order to verify are in `ops/category-team/state/family-matching-source-check-2026-12-06.md`.
- **together-heart fabric line:** proposal for Frank in `ops/category-team/state/family-matching-proposals-for-frank-2026-12-06.md` (not applied).

## Part 22: Calidad sweep 12 (CEO)

- **(a) santa-tree-topper:** the chart heading now reads "Size Chart - Sweater (adult sizes are unisex)" in EN + 20 languages (2026-12-06T05:35:50Z; EN match, 20/20 translations, 0 outdated). The "Adult S–XL" labels and SKUs are kept. Only the heading text changed. The maker gives one adult chart (chest 108-138 cm), which is why the sizes are unisex. Receipt with before-texts: `santa_tree_topper_unisex_part22.json`.
- **(b) "extra S/M/L tables" (let-it-snow, buffalo-plaid-tree, santa-tree-topper):** no change. They are not in the listing text; the theme's size guide builds them from the one chart table. On the live page each is labelled for the shopper: choosing Mother shows a "Mother" heading over the S/M/L table, and the same for Father, Child and Adult (checked live on let-it-snow). No removal proposal is needed.
  - Theme note for the CEO: the page code holds a blank-celled size-guide table marked visible. It was not seen on screen.
- **(c) santa-tree-topper close-up:** cropped from its own flat lay (1.44x Lanczos, 749x1331) and sent to Calidad. It will be added at the end of the gallery on PASS. No new photos for the pajamas (sleepwear hold).
- **(d)** Variant photo links not touched (Merchant is checking first).

## Part 23: santa-tree-topper close-up (Calidad PASS)

- A close-up of the knit motif, cropped from the listing's own flat lay, was added as photo #5 of 5 at 2026-12-06T05:40:34Z. It is not linked to any variant. Alt text in EN + 20 languages, 20/20 read back.
- The hero and the variant links are unchanged. Live readback (theme role main): 5 photos, the close-up last, Spanish alt live.
- Receipt: `santa_tree_topper_closeup_part23.json`.

## Part 24: two photo removals and Calidad sweep 14 (CEO)

- **Removed (CEO yes, reversible) at 2026-12-06T05:42:13Z:**
  - The santa-tree-topper close-up, #5, added at 05:40:34Z. Calidad and the CEO found the flat lay it was cropped from is in the store's generated-photo format and not on record as a maker photo.
  - sunlit-floral #4, a back view with no origin record, in the generated format (Calidad FAIL).
  - Neither was the main photo or linked to a variant. The other photos keep their order.
  - The files, all 21 alts and the positions are kept for undo. The image files are in the private rollback folder `2026-12-06-fm-photo-removals`.
- **Compare-at scan:** 23 ACTIVE listings have variants with a compare-at above price + $10. They are listed in `ops/category-team/state/family-matching-proposals-for-frank-2026-12-06.md`; no price was changed.
- **Proposals:**
  - vibrant-rainbow: rename the option "Color" to "Type".
  - tropical-floral: size-step gaps. Read the maker chart first; there is no source on record.
- **Seasonal order:** no change. family-sets is summer by content: of its 46 active items, only 2 are not summer (denim-blue #30, vibrant-rainbow #42). The tees in family-tops and Valentine are year-round tops in an approved order. trunks and swimsuits are summer collections, not mine. The before-order of family-sets is recorded.
- **Source-check queue:** the 5 sweep-14 listings were added. No close-ups until a real maker photo exists.
- Receipt: `sweep14_part24.json`.
