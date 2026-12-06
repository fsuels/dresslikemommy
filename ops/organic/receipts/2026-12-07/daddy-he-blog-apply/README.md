# Hebrew (he) blog translation fixes: receipt (Experto Daddy & Me, 2026-12-07)

**Authority:** CEO assignment, step (1): the sweep rows plus Couples batches 2–7, on guides that are free. Locale `he` only.

**Result:** 104 rows applied in 55 `translationsRegister` writes across 37 articles. All writes were read back from Admin and matched. Per-row data is in `writes.json`, with these fields:
- listing (article handle), locale, field
- before and after
- severity, batch, list, step, row

## Steps

| step | writes | rows | what |
|---|---|---|---|
| 1-high | 6 | 10 | high-severity replacements |
| 2-rest | 45 | 88 | the other replacements, including 12 rows from batch 7 and the 2 oatmeal sweep rows |
| 3-insert | 4 | 6 | missing English paragraphs or sections added; one guide link restored |

**Rows per Couples batch:** 2: 13 · 3: 24 · 4: 15 · 5: 27 · 6: 13 · 7: 12.

## Checks on every write

- **English digest:** checked right before writing; it was unchanged on every write.
- **Fresh read:** each write started from a fresh read of the live `he` value. The text being replaced had to appear exactly once.
- **Tags:** the tag sequence stayed identical. Only `alt` text was allowed to differ.
- **Figures:** no figure was added or changed.
- **Insert rows:**
  - The new HTML follows the English tag sequence.
  - Links point to the same handles under `/he/`.
  - Every figure also appears in the English.
  - No pajamas wording.
- **Product picks blocks:** `alt` is the live `he` product title, and the caption is that title before the dash, as in the English blocks. Image sources are unchanged from the English; they are masked as `[store image, same as English]` in `writes.json`.
- **Linked products:** all 11 are ACTIVE.
- **Live check:** the 4 insert pages were checked on `/he/blogs/news/<handle>`. All returned 200, with the new text and links present.

## Insert rows (step 3)

- `matching-family-christmas-sweaters-guide-2026`:
  - row 74: collection-link paragraph
  - row 75: UK/Canada/Australia «jumpers» paragraph
  - row 76: «three designs» line plus the 3-product picks block
- `daddy-and-me-christmas-outfits`, row 81: size-range paragraph plus the 3 Daddy sweater picks (burgundy-trim, red-cable, red-striped).
- `mommy-and-me-winter-sweatshirts-and-loungewear`, row 124: the «Cozy Knits» section, with an h2, an intro and 5 linked knits.
- `matching-family-christmas-sweatshirts-guide`, row 112: the sentence linking the family Christmas sweaters guide, as in the English.

## Not applied

- **Row 154** (`mothers-day-matching-outfits-mommy-and-me-guide`): a duplicate of a batch-7 summary row that had already been applied. Its text was no longer present.
- **Batch 1 (56 rows):** SEO's guides, held for re-measurement. Not touched.
- **Retranslations (11 rows):** Christmas photos 2026, summer, and mother-daughter dresses. These wait for SEO's written release.
- **Batch 8:** outside the CEO's 2–7 limit.
