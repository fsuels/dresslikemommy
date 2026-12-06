# Merchant batch 38 (2026-12-06, before 19:16Z; clock times first written here were estimates, corrected): free-listing read of the Valentine collection's top 12

Read-only. No Shopify or Merchant writes.
- **List:** positions 1–12 of Siblings' Valentine collection read (`siblings-valentine-and-season-demand-2026-12-06.md`). It is on origin/main, not in the shared checkout; I read it through a temporary ceo_worktree copy, which was then removed.
- **Offers read:** one child size per listing (Couples: Woman S), en-US (feed US) and es-US (USD_544866401), on Merchant item pages. Chrome test profile, used while the rotation said WAIT. One tab, closed afterwards.

| # | Listing (owner) | Offer read | en-US | es-US | Age group (en / es) | Colour (en / es) | Issues |
|---|---|---|---|---|---|---|---|
| 1 | cream-heart cardigans (Mommy) | Child 2-3 Years / Cream | Approved | Approved | Toddler / Toddler | Cream / Crema | 0 |
| 2 | together-heart sweaters (Family) | Child 2 Years / White | Approved | Approved | Toddler / Toddler | White / Blanco | 0 |
| 3 | little-heart sweatshirts (Family) | Child 1-2 Years / Burgundy | Approved | Approved | Toddler / Toddler | Burgundy / Burdeos | 0 |
| 4 | smiley-heart sweatshirts (Family) | Child 1-2 Years / Navy Raglan | Approved | Approved | Toddler / Toddler | Navy Raglan / Raglán azul marino | 0 |
| 5 | red-heart couples sweaters | Woman S / Cream | Approved | Approved | Adult / Adult | Cream / Crema | 0 |
| 6 | red-diamond-knit couples sweaters | Woman S / Red | Approved | Approved | Adult / Adult | Red / Rojo | 0 |
| 7 | red-cable-crew couples sweaters | Woman S / Red | Approved | Approved | Adult / Adult | Red / Rojo | 0 |
| 8 | red-striped-cuff couples sweaters | Woman S / Red | Approved | Approved | Adult / Adult | Red / Rojo | 0 |
| 9 | **scribble-heart sweatshirts (Family)** | Child 2-3 Years / White | Approved | Approved | **Adult / none shown** | White / Blanco | 0 |
| 10 | **embroidered-heart cable sweaters (Family)** | Child 1 Year / **Red** | Approved | Approved | Toddler / Toddler | **Gray / Gray** | 0 |
| 11 | red-heart sweaters (Family) | Child 6-12 Months / Cream | Approved | Approved | Infant / Infant | Cream / Crema | 0 |
| 12 | burgundy-trim-crew sweaters (Daddy) | Child 6-12 Months / Burgundy | Approved | Approved | Infant / Infant | Burgundy / Burdeos | 0 |

**All 24 offers are Approved with 0 issues.** Several Spanish offers were updated 6–20 minutes before the read (little-heart, smiley-heart, scribble-heart, red-heart), so Family's Spanish writes are reaching Merchant.

## Two data errors (both Family)
1. **scribble-heart:** the child size goes to Google as **Adult** in English and with no age group in Spanish.
   - This is the batch 32 age-group gap (no variant age_group, product "adult"). It is in the staged fix that waits for Frank's yes (Family 317 sizes), and this offer is the planned readback.
   - It's the #9 Valentine listing, so it's one more reason for that yes.
2. **embroidered-heart cable sweaters:** a **Red** variant reaches Google as colour **Gray** in both languages.
   - Shopify has a Color option (Red, White, Gray, Purple) and a single product-level `shopify.color-pattern` reference. The Admin API can't resolve that metaobject now; it returns null, so it may be deleted or out of the token's scope.
   - Google seems to apply one colour to every variant. That means Red and White Valentine buyers see a "Gray" offer.
   - **Owner check (Family):** set the product colour reference to all 4 colours, or let the variant option carry it. Then read back the Red variant. Write approval is per the usual colour-write path (owner proposes, CEO decides).
   - The same pattern may exist on family-matching-red-cable-knit-cardigans (same maker family, multi-colour). Not checked.

## Not checked
- One offer per listing. Other sizes and colours of the same listing may differ, as #10 shows.
- es-US titles are translated (for example "Suéteres para parejas con corazón rojo"). Not judged here.
