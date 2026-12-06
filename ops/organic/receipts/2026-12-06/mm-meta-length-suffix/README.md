# Mommy & Me: search-field length and suffix sweep (2026-12-06)

- CEO request: all active Mommy listings (no pajamas), 20 locales. Check for:
  - meta_title >65 with the brand suffix
  - meta_description >155
  - translated meta_title missing « | Dress Like Mommy» where the English has it
- Result: 87 listings read live. Only 1 listing had issues: chic-mother-daughter-matching-swimsuit-set-with-floral-cover-up-family-beachwear-collection.
  - 8 locales were missing the suffix: pt-BR, nl, sv, no, fi, cs, ru, el.
  - 2 were over length: da (68) and hi (69).
- Written: 10 meta_title fields, each core ≤46 and total ≤65. Readback 10/10. fi and pt-BR use SEO's wording.
  - The meta_descriptions were already ≤155 and matched the titles, so they were unchanged.
  - English title not touched.
- Clearances: SEO cleared all 10 (the page's only measure is es/de/fr). Merchant was told before and after.
- `writes.json`: before/after for each field.
