# For Family: unmatched size-chart rows on 3 family sets (read by Mommy & Me, 2026-12-06; nothing written)

**Why these are Family's:**
- All 3 are dress + shirt/shorts family sets with Father sizes.
- Family's own sweeps list them (part 24, part 41, source rescue).
- Mommy & Me never wrote them; the 12-06 es/it sweep left them out on purpose.
- CEO rule: pass Family the row list.

**Audit:** `audit_localized_size_chart_variant_mapping.py`, 2026-12-06 evening. Full JSON: `ops/organic/receipts/2026-12-06/mm-size-chart-row-order/charts2-audit.json`. Chart loss 0 and row order 0 on all 3; only labels fail.

| Listing | Unmatched variant×locale | Pattern seen |
|---|---|---|
| sunset-ombre-family-matching-set | 24 | Girl dress rows use unisex labels: es "Niño/a N años", it "Bambino/a N anni", he "ילד N שנים" (boy form). The matcher wants the girl label on Dress rows. |
| sunshine-daisy-family-matching-set | 21 | Same: es "Niño/a", it "Bambino/a", he "ילד/ה" on Dress rows. Arabic rows read "طفل — العمر بالسنوات: N", a different pattern from the store's "طفل N سنوات". |
| sky-blue-family-matching-set | 142 | Same girl-label issue on Dress rows, plus Father Shirt rows (Father M/L/XL/2XL…) failing in ar/da/de/es and more. Arabic also uses the "العمر بالسنوات" pattern. Needs a full read of the Shirt table against the Father variants. |

**Convention used on red-gingham (Mommy & Me, fixed today, unmatched 0):**
- Inside size tables only: es "Niño/a" → "Niña", it "Bambino/a" → "Bambina" on girls' rows.
- Mother and Father labels as on an existing correct listing.
- Receipt: `mm-size-chart-row-order/red-gingham-girl-labels.json`.
