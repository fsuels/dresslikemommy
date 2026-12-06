# Maternity collection: Valentine order, DRY RUN for the CEO (Experto Maternity, 2026-12-06)

**Status:** nothing has been applied. /collections/maternity is a manual sort with 56 products: 31 active, 3 drafts and 22 archived. The before-order is saved in ops/category-team/receipts/maternity-2026-12-06/maternity-collection-order-before-valentine-dryrun.json.

**Rule:**
1. Valentine colour first (red, then fuchsia and pink, then burgundy and rose).
2. Within that, short make time first (5–10 days), then 15 days.
3. Ties are broken by Google sessions over 90 days.

The make days are the "about N days to make before it ships" figure on each page. The 15-day gowns also say "allow about 27–31 days for delivery". No dates are promised.

| New | Now | Listing | First colour | Make days | Google sessions, 90d |
|---|---|---|---|---|---|
| 1 | 2 | tiered-ruffle-tulle-off-shoulder | Red | 7 | 89 (69 en + 20 es) |
| 2 | 1 | dotted-tulle-off-shoulder | Red | 10 | 49 |
| 3 | 3 | deep-v-tiered-ruffle-tulle | Red | 7 | 23 |
| 4 | 5 | ruffle-slit-off-shoulder | Fuchsia Pink | 7 | 16 |
| 5 | 12 | sheer-tulle-ruffle-collar | Fuchsia Pink | 5 | 6 (+5 da/nl) |
| 6 | 11 | off-shoulder-sheer-tiered-ruffle robe gown | Burgundy | 7 | 12 |
| 7 | 9 | floral-tulle-cape-slit | Dusty Pink | 7 | 13 |
| 8 | 10 | ruffle-trim-v-neck-tiered-train | Dusty Rose | 7 | 12 |
| 9 | 13 | organza-puff-sleeve-off-shoulder | Dusty Rose | 10 | 8 |
| 10 | 4 | puff-sleeve-ruffle-cloud-high-slit | Red | 15 | n/a |
| 11 | 6 | rose-hem-tulle-off-shoulder | Blush Pink | 15 | 3 |
| 12 | 7 | one-shoulder-rosette-cape-chiffon (to US 20W only) | Dusty Rose | 15 | 5 |
| 13 | 8 | ruffled-tulle-off-shoulder | Nude Blush (not a Valentine colour) | 7 | 41 |
| 14+ | 14+ | rest unchanged, in today's order | | | |

**What moves:**
- The two short-make pinks (sheer-collar and the robe gown) go up.
- The three 15-day gowns go down to 10–12. They are still Valentine colours, but they need 27–31 days for delivery.
- Ruffled-tulle stays right after the Valentine block because it has the third-most Google sessions.

**Feather robe (Blush Pink, 10 days):** stays at 15. Its colour photos are fixed only in the 1688 turn.

**To apply** (after the CEO's yes): use collectionReorderProducts on the manual sort, moving only the first 13. Read the order back in Admin and on the live /collections/maternity page, desktop and mobile.

**Rollback:** the before-order receipt above.

## APPLIED 2026-12-06 (CEO yes)
- **What was applied:** the order in the table above, first 13 positions only, through collectionReorderProducts on the manual sort. Covers and variant photos were not touched; they are frozen until 12-26.
- **Readback:**
  - Admin: the order matches the plan and every product's cover is unchanged.
  - Live /collections/maternity on mobile (375×812): positions 1–14 match. /es matches too.
- **Receipt:** ops/category-team/receipts/maternity-2026-12-06/maternity-collection-order-valentine-applied.json. It holds the before and after order; the before order is the rollback.
