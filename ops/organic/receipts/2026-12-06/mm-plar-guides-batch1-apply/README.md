# pl/ar guide reading, batch 1: applied (2026-12-06)

Applied by Mommy under SEO's claim, on the CEO's order. None of these four guides is on SEO's measured list for pl or ar.

- family-matching-outfits-for-cold-weather-outings|ar: 3 rows, body_html, 23:34:21Z
- family-matching-outfits-for-cold-weather-outings|pl: 9 rows, body_html, 23:34:22Z
- daddy-and-me-christmas-outfits|pl: 4 rows, body_html, 23:34:24Z
- daddy-and-me-christmas-outfits|ar: 8 rows, body_html, 23:34:26Z
- matching-family-christmas-sweaters-guide-2026|pl: 7 rows, body_html, summary_html, 23:34:27Z
- matching-family-christmas-sweaters-guide-2026|ar: 10 rows, body_html, summary_html, 23:34:29Z
- halloween-family-matching-costume-ideas|pl: 6 rows, title, body_html, 23:34:30Z
- halloween-family-matching-costume-ideas|ar: 3 rows, body_html, summary_html, 23:34:31Z

Readback: every changed field matches the new value, and none is outdated.

Rows by severity: {('ar', 'MEDIUM'): 11, ('ar', 'LOW'): 8, ('pl', 'LOW'): 15, ('pl', 'HIGH'): 4, ('ar', 'HIGH'): 5, ('pl', 'MEDIUM'): 7}. Three rows were added while applying:
- the "UK, Canada or Australia / jumpers" paragraph, which batch 1 missed in matching-family-christmas-sweaters-guide-2026 (pl and ar);
- the ar size line «طفل سنتان» → «طفل 2 سنوات», so the digits match the English (size-line rule a).

Rows for family-christmas-photo-outfits-2026 were not applied: the full retranslation (9fecfa8) replaced them.

Checks run before writing:
- each find occurs exactly once in the live value;
- after the change, the body tag sequence, hrefs and digits equal the current English;
- relative hrefs carry the /pl/ or /ar/ prefix (/policies/ is left as it is);
- products in new card blocks are ACTIVE, and their card text and alt are the live pl/ar product titles.

Pajama sentences were not touched.

Rows: rows.json. Before and after: before_after.json.

Also in this commit: a Calidad §110 follow-up in mm-fcp-retranslation-ptbr-hi-pl-ar/cardfix_calidad110.json. Seven picks-card titles were set to the live titles (pt-BR 3, hi 2, pl 1, ar 1) at 23:32:16–19Z, with readback OK.
