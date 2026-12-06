# Family Matching: source check of the top 10 listings by sessions (2026-12-06)

Question (CEO): for each live top listing, does my private file hold a source offer that was re-read in the last 30 days?
- Sessions and add-to-cart counts are Shopify sessions by landing page, last 30 days.
- No offer ids or links here; the private file holds them.
- "Not re-read" includes listings with no source on record at all. Those are the oldest, so they come first, ordered by risk and then by sessions.

| Order to verify | Listing | Sessions / with add-to-cart | Maker (shop name) | Source re-read in 30 d? | Why this place |
|---|---|---|---|---|---|
| 1 | nordic-heart-reindeer-family-matching-sweaters | 60 / 7 | 鑫盛盛 (BLOCKED if its Ho Ho Santa stock-out is confirmed) | No. Source reference IS on file (maker named; private index). | Maker under review; 3 orders open 112-219 h |
| 2 | jingle-bells-santa-family-matching-sweaters | 32 / 4 | 鑫盛盛 (same-series evidence) | No. Source reference IS on file (no maker name; private index). | Same maker risk |
| 3 | christmas-reindeer-family-matching-sweaters | 76 / 9 | unknown | No. Source reference IS on file (no maker name; private index). | #2 by sessions; maker unknown; an order fulfilled late |
| 4 | reindeer-row-family-matching-sweaters | 57 / 5 | unknown | No. Source reference IS on file (maker named; private index). | Maker unknown; 2 orders were slow |
| 5 | jolly-crew-family-matching-pajamas | 55 / 5 | unknown | No. Source reference IS on file (no maker name; private index). | High sessions |
| 6 | nordic-reindeer-family-matching-sweaters | 36 / 3 | unknown | No. Source reference IS on file (maker named; private index). | Its photo becomes #1 on 25 Dec |
| 7 | matching-family-beach-outfits-holiday-palm-tree-print-summer-dresses-shorts-set | 27 / 1 | unknown | No. No offer on record. | Also on the beach chart-rows item |
| 8 | sky-blue-stripe-family-matching-sweatshirts | 32 / 4 | recorded in the private spec | No. Read only when the listing was built, no read since. | Offer known, one cheap re-read |
| - | nordic-yoke-family-matching-sweaters | 129 / 20 | 东莞市森大服饰 (senda, GOOD) | **Yes**, 2026-12-06 (live, 48 h dispatch) | OK |
| - | red-plaid-family-matching-tops | 39 / 7 | recorded privately | Yes, 2026-12-06: **delisted**, stock now 0 | See PROB-2026-12-06-FAMILY-SOURCE-OFFERS-DELISTED |

Result: 8 of my top 10 have no source re-read in the last 30 days, and 7 of those have no offer on record at all.

Recommendation:
- First, find the offers without 1688. The BuckyDrop order history (read-only) shows the source product of each past order for items 1-7. Every one of them has sold, so no search budget is spent.
- The next 1688 turns then spend their page reads on those 8 offers in this order: one read each. Check that it is live, the 48 h dispatch, and stock on the best-selling sizes.
- Record each offer only in the private file.
- A 404 means stock to 0 the same day, through the CEO, as with red-plaid.

## Added 2026-12-06 (Calidad sweep 14, CEO): five summer listings with no source on record. They are also blocked from close-ups: every photo is in the generated 941x1672 format, so there is no real photo to crop.
| 9 | elegant-matching-family-outfits-light-blue-halter-dresses-casual-t-shirt-set-for-summer | 24 / 0 | unknown | No. No offer on record. | Compare-at about 2.7x the price; needs a maker photo |
| 10 | vibrant-rainbow-family-matching-outfits-striped-t-shirts-and-yellow-overalls-set-for-family-outings | 22 / 0 | unknown | No. No offer on record. | Option rename proposal; chart heights missing |
| 11 | bluebell-meadow-family-matching-set | 17 / 1 | unknown | No. Source reference IS on file (no maker name; private index). | Photo #3 is a different size (1400x1750), possibly a maker photo |
| 12 | sunlit-floral-family-matching-set | 18 / 1 | unknown | No. Source reference IS on file (no maker name; private index). | Generated back view removed 2026-12-06 |
| 13 | tropical-floral-family-matching-shirt-and-dress-outfit-set | 16 / 2 | unknown | No. No offer on record. | Size-step gaps; Girl 1-2 dress length |


## Correction 2026-12-06T06:05Z (private source index from Mommy & Me)
- "No offer on record" was wrong for 9 of these 13 listings: their listing files carry a source reference (4 of them name the maker). I had only searched my private list. The private index is ~/.config/dresslikemommy/source-index.tsv (never in the repo).
- Still no source anywhere: palm-tree beach set, light-blue halter, vibrant-rainbow and tropical-floral.
- Next 1688 turn: re-read the 9 listings by their reference instead of an image search. Maker photos at higher resolution could replace the close-ups removed for low resolution (nordic-heart-reindeer, nordic-reindeer, christmas-reindeer), but downloading needs Frank's yes.