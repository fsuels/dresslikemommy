# Ready diff: shorten the main EU delivery window 19-26 → 15-22 (prepared 2026-12-06, NOT applied)

Status: **waiting for Frank.** The phrase is «sí, acorta el plazo de Europa». Nothing changes until he says it.
CEO decision (2026-12-06): main EU group yes; NO and CH stay 14-21 (outside the EU, no delivered parcel); NL/DK/BE/SE, GB, US, CA and MX unchanged.
Evidence: merchant-ga4-2026-12-06.md section 15c (14 delivered parcels; EU order → delivered median 16.5 days).

## What changes
- **One line, in one file:** `snippets/dlm-transit-map.liquid`. Every page reads its numbers from this map:
  - delivery-estimate-copy (cart drawer and PDP)
  - dlm-pdp-value-strip
  - christmas-after-note (the after-Christmas line moves with it)
  - product-faq-schema
  - jsonld-seo (Google structured-data delivery time)
- **Shown to shoppers** (transit + 5 handling days): DE, FR, IT, ES, CZ, PL, RO, FI, GR change from 19-26 to **15-22 days**. NO and CH stay 19-26.
- **Shipping policy:** no change needed. It states no EU days, only "ships within 5 business days" and "checkout estimate is not guaranteed".
- **Shipping info, Shipping and delivery and FAQ pages:** no EU days in their text; they show the same drawer estimate, so they update by themselves.
- **Locales:** no EU days in any language (the fallback `standard_delivery_window` "12-16 days" is not used for map countries). Nothing to translate.

## Decided
NO and CH stay at 14-21 (CEO, 2026-12-06): outside the EU (customs), and no delivered parcel for either.

## Diff (apply via ceo_worktree on main only after Frank's yes; replace the date placeholder)
```diff
--- a/snippets/dlm-transit-map.liquid
+++ b/snippets/dlm-transit-map.liquid
@@ -7,6 +7,9 @@
   RO, NO, DK, FI, GR, BE read 2026-11-27: ops/category-team/state/transit-evidence-2026-11-27.md.
   CH, MX read 2026-11-27: ops/category-team/state/transit-evidence-2026-11-27b.md. No clothing line is
   listed and the carrier's general lines disagree, so the slower 14-21 reading is used.
+  Main EU group (DE FR IT ES CZ PL RO FI GR) shortened 14-21 -> 10-17 on <date of Frank's yes>: our own
+  delivered parcels (YunExpress tracking, read 2026-12-06): EU order->delivered median 16.5 days, carrier leg
+  median ~8; ops/category-team/state/merchant-ga4-2026-12-06.md section 15c. NL SE DK BE NO CH GB MX unchanged.
   A country NOT in this map has no evidence: pages show no dated estimate and the structured data
   carries no delivery time for it. Add a country only with a dated evidence line.

@@ -14,7 +17,7 @@
   Prints e.g. "14-21", or nothing for a country without evidence.
 {%- endcomment -%}
 {%- liquid
-  assign dtm_map = 'US:7-14|CA:14-24|GB:7-14|DE:14-21|FR:14-21|IT:14-21|ES:14-21|CZ:14-21|NL:12-17|PL:14-21|SE:12-17|RO:14-21|NO:14-21|DK:12-17|FI:14-21|GR:14-21|BE:12-17|CH:14-21|MX:14-21'
+  assign dtm_map = 'US:7-14|CA:14-24|GB:7-14|DE:10-17|FR:10-17|IT:10-17|ES:10-17|CZ:10-17|NL:12-17|PL:10-17|SE:12-17|RO:10-17|NO:14-21|DK:12-17|FI:10-17|GR:10-17|BE:12-17|CH:14-21|MX:14-21'
   assign dtm_iso = country | append: '' | strip | upcase
   assign dtm_entries = dtm_map | split: '|'
   for dtm_entry in dtm_entries
```

## Verify after release
- Open the cart drawer on /it, /de, /fr and /cs: it should show "15-22 days".
- /nl should still show 17-22; /en-gb 12-19; US 12-19.
- Check that the after-Christmas line still shows for EU orders placed after Dec 6 (Dec 6 + 22 = Dec 28).

## Rollback
Revert the single line: DE, FR, IT, ES, CZ, PL, RO, FI, GR back to `14-21`.

## Google decision 1 changes with it
- Decision 1 (merchant-decisiones-frank-2026-12-06.md) asks to set Google's delivery times to match the store.
- Today it says Europe 14-19 business days.
- If this cut is approved, the main EU group (DE FR IT ES CZ PL RO FI GR) becomes **11-16 business days**; NO and CH stay 14-19.
- Mexico stays 14-19. NL/SE/DK/BE stay 13-16. US/UK stay 9-14. Canada stays 14-21.
