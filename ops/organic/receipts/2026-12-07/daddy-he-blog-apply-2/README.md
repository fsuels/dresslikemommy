# Hebrew (he) blog: batch 8, retranslations and word scan. Receipt (Experto Daddy & Me, 2026-12-07)

**Authority:**
- **CEO:** yes to Couples batch 8 under the same rules. The he retranslations may be applied with SEO's release.
- **SEO (written):** all he blog writing is assigned to Daddy. The Christmas photo guide, summer and mother-daughter guides are free. SEO's 3 queued inserts are superseded. 18 guides are truth-only, and none of them was touched here.

**Result:** 29 field changes, all read back from Admin and matched. Per-row data is in `writes.json`, with these fields:
- listing, locale, field
- before and after
- severity, step, readback

| step | writes | rows | what |
|---|---|---|---|
| batch8 | 5 | 12 | Couples batch 8: cruise 3, Hawaiian 5, summer dress 2, beach trips 1, August vacations 1 |
| retranslation | 3 | 15 | full he for family-christmas-photo-outfits-2026, summer-matching-family-outfits and mother-daughter-matching-dresses-guide (title, body, summary, meta title, meta description) |
| word-scan | 1 | 1 | image alt on how-to-style-cozy-mommy-and-me-looks-in-january: «מסטלים» → «לעצב» |
| batch8-aside | 1 | 1 | summer-vacation-matching-family-outfits-guide: «Sky Sky Stripe» → «Summer Sky Stripe» (4 places), now equal to the live he product title |

## Checks

- **English digest:** each matched the English the drafts were written against.
- **Tags:** the tag sequence equals the English after normalizing `/he/` and `alt`.
- **Figures:** the same figures as the English.
- **Internal links:** all are prefixed `/he/`. All linked products are ACTIVE, all collections exist, and all linked articles are published.
- **Product link text:** equals the live he product title. One link in the summer retranslation (blue-tropical-floral) was corrected to the title before writing.
- **Pajamas:** the old he Christmas photo body had 13 pajamas mentions that are no longer in the English. The retranslation follows the current English, which has 0. No pajamas text was added anywhere.
- **Batch 8:**
  - One reviewer polish: a comma in the Hawaiian sizing sentence.
  - The summer-dress insert links the same collection as the English.
- **Live check:** 9 pages on `/he/blogs/news/<handle>` returned 200, with the new text present and no unprefixed internal links.

## Word scan (all 127 published articles, he, every field)

The first column is Calidad's baseline. Step 1 (the receipt `daddy-he-blog-apply`) fixed most of them before this scan.

| word | Calidad baseline | at scan | now |
|---|---|---|---|
| «תחתונים» | 11 | 0 | 0 |
| «מסטלים» | 2 | 1 | 0 |
| «פסח» (for Easter) | 2 | 0 | 0 |

- The 2 «התחתונים» matches are «בשוליים התחתונים» ("lower hem"), which is correct usage. They are in matching-family-valentines-day-photo-outfits, a truth-only guide.

## Not changed (owner: Mommy & Me)

- **navy-gingham-bow-mommy-and-me-cardigans:** the live he product title puts the check pattern on the ruffle. The English is "Navy Gingham Bow … Ruffle-Trim Knit".
- The guide's link text equals that title, so this is a product-title fix for the owner.

## Addendum: Calidad §113 tag gaps (older, fixed after the PASS of 31acbac)

- **mommy-and-me-christmas-outfits-guide:** the English links «family Christmas sweaters guide»; the he sentence had no link. The same link is now on «המדריך שלנו לסוודרי חג המולד למשפחה».
- **maternity-christmas-family-photo-outfits:** the 3 picks had no captions. Each caption is now the live he product title, the same text as the image `alt` (these titles have no dash, so there is no short form).
- Both bodies now have the same tag sequence as the English. Both were read back, and both pages return 200 live.
