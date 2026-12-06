# Swim landing gaps: proposal (Experto SEO, 2026-12-06, proposal only)

CEO unit: mother-daughter swimsuits (position 26) and Hebrew family swimsuits (24.5). Collection copy changes only through theme snippets or locales. No product-page template change. No English search title change on top-5 pages, so the English title and description pair is listed as an option for the CEO to decide, not as part of the release.

## Where the impressions come from (Search Console)

Mother-daughter swim queries (regex mother/mom…daughter…swim, plus "mommy and me swim"):

| Country | 90 days impr / clicks / pos | 28 days impr / pos |
|---|---|---|
| United States | 1,455 / 3 / 17.6 | 516 / 16.5 |
| United Kingdom | 472 / 0 / 25.8 | 272 / 26.5 |
| Canada | 34 / 3 / 13.4 | 19 / 11.4 |
| Australia | 20 / 2 / 18.9 | 5 / 11.6 |

- Landing (90 days): /collections/swimsuits 1,203 impr at position 25.4; product matching-mommy-me-orange-print-swimsuit 583 at 14.0.
- Top queries (90 days): "mommy and me swimsuits" 708/13.7; "mom and daughter matching swimsuits" 110/21.9; "mother daughter matching swimsuits" 110/20.2; "mother and daughter matching swimsuits" 103/30.8; "mommy and me swimwear" 74/23.4.
- UK wording (90 days, country GBR): "mother and daughter matching swimsuits" 95/32.3, "mother daughter matching swimsuits" 58/25.3, "mum and daughter matching swimwear" 37/25.5, "matching swimwear mum and daughter" 24/29.3. UK shoppers use "mum" and "swimwear".
- Seasonality: the US and UK are in winter, yet 28 days still has 516 US and 272 UK impressions. Demand peaks March–July, so copy that is indexed by February is in place for the season.

Hebrew family swim queries ("בגדי ים…"):
- Israel only: 234 impr / 0 clicks / position 23.3 (90 days). Main query "בגדי ים תואמים למשפחה" (matching swimsuits for the family) 174/20.2.
- Landing: /he/collections/swimsuits 117 at position 23.0, plus three swim products at 25–33. The Hebrew page title and H1 say mother and daughter ("בגדי ים תואמים אמא ובת"), while the query asks for the whole family.

## What the pages say today

- /collections/swimsuits (English): title "Mommy and Me Swimsuits – Matching Mother Daughter Swimwear"; H1 "Mommy and Me Swimsuits"; intro "Mommy and me swimsuits give you and your daughter the same print at the pool, the beach or on a cruise." The phrase "mother daughter matching swimsuits" and the UK "mum and daughter" wording appear nowhere in the intro.
- The English guide mother-daughter-matching-swimsuits-complete-guide-for-summer already links to /collections/swimsuits four times with good anchors, so internal links into the collection are not the gap.
- /he/collections/swimsuits: title "בגדי ים תואמים אמא ובת | Dress Like Mommy"; H1 "בגדי ים לאמא ובת"; the intro speaks only of mother and daughter.

## Proposed changes (one theme release, Calidad preview check first)

1. English intro (collection snippet, English only): after the first sentence add:
   "Mother daughter matching swimsuits come as one-pieces, bikinis and rash guards, each in its own size, and some prints have matching swim trunks for dad and son. Shopping from the UK? These are our mum and daughter matching swimwear."
   (No claims; the trunks fact is already in the page's own guide text.)
2. Hebrew search pair and intro (locales/he.json collection_seo keys for swimsuits, plus the Hebrew intro string):
   - Title: "בגדי ים תואמים לאמא ובת ולכל המשפחה" (matching swimsuits for mother and daughter and the whole family).
   - Description: rewrite with "בגדי ים תואמים למשפחה" and mention of trunks for dad and son, written together with the title, at most 155 characters.
   - Intro: add one sentence with "בגדי ים תואמים למשפחה" and a link to the Hebrew family swimwear collection, if that collection has live products; otherwise to the trunks collection.
   - Native Hebrew read before the preview, by an Opus reviewer with the same guards.
3. Option for the CEO (not in the release; English search title on a top-5 collection): title "Mommy and Me Swimsuits – Mother Daughter Matching Swimsuits" (57) with the description unchanged. "Swimsuits" replaces "Swimwear" to match the query; "mommy and me swimsuits" stays first.

## Timing and measurement

- Recommendation: release items 1 and 2 now. They are copy only and harmless off-season, and indexing takes weeks, so they will be in place before the March–July peak.
- Re-measure 2027-01-31 (28 days) and 2027-03-31: /collections/swimsuits position and impressions for the mother-daughter swim queries, by US and UK; /he/collections/swimsuits position for "בגדי ים תואמים למשפחה" in Israel.
