# Family Matching growth queue, 2026-12-05 (Experto Family Matching, Claude)

CEO request 2026-12-05: numbers first, then fix what is in the expert's authority on the listings with sessions and no orders, then 5 sourcing leads. No 1688, no browser. Admin token and repo data only.

## Numbers (30 days to 2026-12-05)

- Source: ShopifyQL through the Admin GraphQL `shopifyqlQuery` field (the standalone admin token lacks `read_reports`; the Shopify connector ran it).
- Sessions are **landing-page sessions** grouped by `landing_page_path` (locale prefixes merged), not product views. The query was capped at the top 1000 paths. Orders come from `FROM sales ... GROUP BY product_title`.
- 152 active family-matching listings (titles with "Family", excluding Mommy & Me, Daddy & Me, Siblings, Couples and Maternity): 2,368 landing sessions, 243 cart sessions, 20 completed checkouts. The winter subset (sweaters, sweatshirts, Christmas pajamas, 69 listings) holds 1,578 / 198 / 16.
- Top sellers (orders, gross): Nordic Yoke 7 / $1,078; Christmas Reindeer 5 / $682; Nordic Heart Reindeer 4 / $570; Santa and Friends 3 / $390; Jingle Bells Santa 3 / $234; Sky Blue Stripe 2 / $220; Reindeer Row 2 / $189; Plaid Reindeer pajamas 2 / $246.
- Most sessions and no order: Red Plaid tops 46; Nordic Reindeer 44; Let It Snow pajamas 43 (11 carts); Buffalo Plaid Tree pajamas 38; Santa Tree Topper 36; Classic Red Plaid pajamas 34 (10 carts); Christmas knit hats 30; Reindeer String Lights 29; Joyful Merry Blessed 29; We Are Family red 27.
- Search Console per product: only the 2026-09-29 striking-distance pull is in the repo (summer tees and sets, 600-6,100 impressions at 0.1-0.6% CTR). Their fix is title wording, which is frozen. No fresh product-level GSC data was pulled (no browser this turn).
- Full ranking: `family_listings_30d.json`.

## Changes (Admin API, read back)

1. **Colour photo linked to every variant** (single-colour listings whose variants had no photo; same pattern as the sister pajama listings, which link every variant to the first photo):
   - pajamas: let-it-snow, classic-red-plaid, joyful-merry-blessed, we-are-family-red, green-plaid-merry-tree, plaid-tree-trio, lights-out-reindeer, we-are-family-evergreen, evergreen-fair-isle, snowy-village-stripes;
   - sweatshirts: navy-raglan-family-matching-sweatshirts.
   - 228 variants in all: 215 pajama, 13 raglan. Readback: 0 variants without a photo on each.
2. **Striped heart cardigans** (`matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids`):
   - the first photo is now the whole family of three, head to shoes; before, it was a woman alone;
   - its 21 variants now link to the family photo; before, they linked to a shop-rail photo;
   - the rail photo's alt, "matching family striped cardigan", now describes the photo.
   - Readback: hero alt starts "Family of three wearing matching…"; every variant uses photo index 0.

Not promoted: the children's loose sleepwear hold stands. The pajama changes only attach existing photos to variants; no tags, collections or copy changed.

## Rollback

`before.json` keeps the product ids, media ids, media order and variant-media links from before the change:
- for the linked variants, use `productVariantDetachMedia`;
- for the cardigans, re-attach media 28136798126177 to the variants, move media 30601322856545 back to position 0, and restore the old alt.

## Found, not changed (outside authority or needs a photo run)

- **Cropped first photo:** nordic-reindeer, christmas-stocking, candy-cane-reindeer and santa-hat-reindeer stop at the thigh or knee, and no full-length photo exists among their media. together-heart shows the family from behind. Each needs one new hero from the ChatGPT-app Codex image run.
- **No photo per colour:**
  - happy-faces-family-matching-sweatshirts: 4 colour values, 60 variants with no photo;
  - christmas-knit-family-matching-hats: 2 styles, every photo shows both mixed.
  - Both need `sweatshirt_colors.py`-style photos.
  - happy-faces also needs maker colour references from 1688.
- **Missing Merchant attributes:**
  - `mm-google-shopping` gender, age_group and condition are missing on the summer family sets and tees: light-blue halter, palm-tree, rainbow overalls, ombre, yellow beach, cartoon, dinosaur, tropical leaf;
  - minimalist heart has no age_group.
  - The Google Merchant expert wrote these fields on 2026-12-05, so the request goes to them to avoid two writers on one feed surface.
- **Mixed product types:** "Sets", "Sweaters", "Tops" and "Family Matching" are mixed with "Matching Family *". Smart collections (best-sellers, matching-outfits, new-arrivals, couples, family-pajamas) select by product type, so a type change moves products between collections. It needs a CEO decision; it was not changed.
- **Valentine's Day:** every family heart design is already in `valentines-day-matching-outfits-1`. Nothing to add.
- **Translations:** see `translation_audit.md`. The Christmas bodies are being refreshed by the helper; 3 summer bodies and 3 meta descriptions are outdated, and 40 "missing" slots are untranslatable feed values.

## Full-length first photos (CEO order, 2026-12-05 evening)

New photos were made with the ChatGPT-app Codex from each listing's own photos and checked against the product photos.
- Each was uploaded as the **last** photo first, then moved to first position after Calidad PASS (report `ops/category-team/state/quality-first-photo-truth-2026-12-05.md`). Admin readback: featuredMedia = new photo on all 5; the live page for nordic-reindeer serves the new image.
- Each was sent to Calidad for a photo-truth check. It moves to first position only on PASS.
- `hero_before.json` keeps the media order before the upload; rollback = delete the new media id.

| Product | New media | Status |
|---|---|---|
| together-heart (7672336646241) | 41780953186401: family of four facing the camera, parents red, kids white, small chest heart | Calidad PASS; moved to first; live |
| nordic-reindeer (9473153630305) | 41780953940065: family of three, head to shoes | Calidad PASS; moved to first; live |
| christmas-stocking (9473153269857) | 41780986249313 | Calidad PASS; moved to first; live |
| candy-cane-reindeer (9473153728609) | 41780987101281 | Calidad PASS; moved to first; live |
| santa-hat-reindeer (9473193148513) | 41780987658337 | Calidad PASS; moved to first; live |

## Product types: decision list for the CEO (nothing changed)

`typediff.json` lists the 37 active family listings with old product types, with the proposed type and the smart collections each would join or leave (computed from the live rules).
- "Family Matching" (19) and "Tops" (3) would leave `best-sellers`, whose rules are bare-type EQUALS, not sales.
- The other 15 move nothing.
- Recommendation sent to the CEO:
  - change the 15 that move nothing;
  - hold the 22 until `best-sellers` is rebuilt on real sellers;
  - tell the Merchant expert first.

## Product types changed (CEO decisions, 2026-12-05)

The Merchant expert was told before each write. Only `productType` changed. Readback OK on all 37, and no smart collection changed membership.
- C, 15 listings (`typeC_before.json`):
  - "Family Matching Sweaters" and "Sweaters" → "Matching Family Sweaters";
  - "Sets" → "Matching Family Sets".
- A and B, 22 listings (`typeAB_before.json`), done after the best-sellers rebuild:
  - "Family Matching" → "Matching Family Tops" or "Matching Family Sets";
  - "Tops" → "Matching Family Tops".
- Rollback: set each product back to its `before` value.

## best-sellers rebuilt on real sales

- Before (`bestsellers_before.json`):
  - rule: OR of TYPE EQUALS Dresses / Bottoms / Pajamas / Tops / Swimsuits / Family Matching;
  - 521 members, 70 of them active;
  - not built from sales.
- Data: ShopifyQL `FROM sales SHOW net_items_sold, orders GROUP BY product_id SINCE -90d`.
- Rule: active products, not sleepwear, with 5 or more units, or 4 units and 2 or more orders. That gives 23 products (max 24, min 12).
  - The 6 pajama lines with 4 to 9 units were left out: the owner's hold on children's loose sleepwear means no promotion.
- Change:
  - tag `dlm-best-seller-90d` added to the 23 (`bs_pick.json`);
  - best-sellers rule set to TAG EQUALS `dlm-best-seller-90d` only;
  - sort order unchanged (BEST_SELLING).
- Readback: productsCount 23, members match the pick exactly. The live page `/collections/best-sellers` shows "23 products" with Nordic Yoke first. The collection is in no menu; the theme gives it the heading "Matching Outfit Picks".
- Rollback: restore the before rule from `bestsellers_before.json` and remove the tag.
- Refresh: re-run the 90-day pull and move the tag. The tag is reserved for this use only.
- Theme copy, not changed (theme files are not mine): the intro says "dresses, pajamas, swimwear, and coordinated sets", but the collection now holds mostly sweaters and summer sets. That intro is for the SEO or Web owner.
