# Ready diff: give Australia a delivery estimate, "20-30 days" (prepared 2026-12-06, NOT applied)

Status: **waiting for Frank.** Phrase: «sí, pon plazo a Australia». Nothing changes until he says it.
CEO (2026-12-06): yes to AU 15-25 transit, shown 20-30; goes to Frank because a delivery window is a customer promise.
Owner: Experto SEO (theme). Coordinated with Merchant's EU packet (merchant-eu-transit-diff-2026-12-06.md): both touch
the same `dtm_map` line, so this change is written as **append `|AU:15-25` to the end of the string**. It applies
cleanly before or after the EU change.

## Why
- Australia shoppers see "Delivery times vary by country." with no dates (PDP, cart drawer, cart page). Merchant GA4 read:
  172 Australian free-listing users, 30 sessions with 7 carts on the store in the window.
- Cause: AU is not in `snippets/dlm-transit-map.liquid`. A country without a dated evidence line gets the neutral sentence.
- The store's shipping policy and Shipping info page state no Australia figure (only "ships within 5 business days").
- Only evidence: BuckyDrop public fee calculator, read 2026-11-27 (transit-evidence-2026-11-27b.md): no YunExpress
  clothing line for AU; EUB 15-25, EMS 5-11, duty-free air 17-28. EUB is the standard tracked non-express line, so 15-25.
- Shown to shoppers = transit + 5 handling days = **20-30 days**.

## Diff (apply via ceo_worktree on main only after Frank's yes; replace the date placeholder)
1. Comment block, add after the CH/MX evidence lines:
```
  AU read 2026-11-27 (transit-evidence-2026-11-27b.md): no clothing line listed; EUB 15-25 used (standard tracked
  line; EMS 5-11 is express). Added on <date of Frank's yes>.
```
2. Map line: append to the end of the `dtm_map` string, before the closing quote:
```diff
-  ...|CH:14-21|MX:14-21'
+  ...|CH:14-21|MX:14-21|AU:15-25'
```
(Only the tail changes, so it does not conflict with the EU group edit in the middle of the same line.)

## What else moves with it (no edit needed)
- delivery-estimate-copy (PDP + cart drawer + cart page), dlm-pdp-value-strip, christmas-after-note, product-faq-schema,
  jsonld-seo (structured-data delivery time for AU).
- No locale text: the window number is computed; the unit word comes from the existing locale string.
- Google: Merchant changes the AU shipping setting from 9-15 to 14-21 business days, same reading (Frank's decision-1 note).

## Optional before applying (CEO's call)
Merchant can read 4-5 Australian YunExpress parcels (orders Nov 24-30) once delivered, as was done for Europe, to test
whether 20-30 is right or too pessimistic.

## Verify after release
- Set country Australia: PDP and cart drawer show "Estimated delivery: <date range>" built from 20-30 days.
- US 12-19, NL 17-22 unchanged; NZ still shows the neutral sentence.
- Both drift checks (sync_live_theme_from_main.py, ceo_worktree.py sync-locales) without --apply first.

## Rollback
Remove `|AU:15-25` from the map line (and the comment line).
