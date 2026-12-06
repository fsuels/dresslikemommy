# Siblings expert state (role id `siblings`)

Brother and sister matching outfits. Dropshipping only: no stock, warehouse, shipping-speed, review or bestseller claims. Private sourcing records (makers, offers) live under `~/.config/dresslikemommy/sourcing/notes/`, never here.

## State
Verified 2026-12-06 (Admin and storefront readback; receipts under `ops/category-team/receipts/`):
- Kids-only siblings listings live: red-diamond-knit, navy-raglan, burgundy-heart-knit, cable-knit, teddy-bear, nordic-hearts, red-truck, pumpkin-patch (sweaters/sweatshirts) and cozy-fleece pajamas. Every one has 5 or more photos.
- Collection order (2026-12-06e): 7 kids-only winter cards at 1-7, Family Matching cards 8-18, pumpkin-patch (autumn) 19, pajamas last; the DRAFT sweatsuit sits at 22 and is not shown. Reversible from receipts 06d/06e.
- DRAFT love-you-heart-siblings-matching-sweatsuits: ON HOLD (CEO 2026-12-06). The maker was set up with a Korean brand whose neck label likely ships on the garment, so the owner decides. No translations or spend until he answers. Calidad: chart/labels PASS; gray photos #4 and #6 FAIL (swirl texture), not fixed while on hold.
- DRAFT scribble-heart-siblings-matching-sweatshirts: 28.99/38.99, Calidad PASS, related list set, planned slot 4. Translations: options and metafields done; title, body, SEO and 3 metafields still missing because the Google translate endpoint answers 429 (CAPTCHA page) from this machine. The Google path is a stop (CEO); when the maker is close to GOOD, translate with `ops/scripts/codex_fill_missing_translations.py` (ChatGPT-app Codex, fills only missing fields): `collect --handles scribble-heart-siblings-matching-sweatshirts --types Product,Metafield,ProductOption,ProductOptionValue`, then `run`, then `register` (dry run; check body_html and the size chart) and `register --execute`; then `finalize_shopify_listing_localization.py` (or the three audits if throttled). Untested by its owner for --types Product. It stays DRAFT until its maker turns GOOD in VENDOR_TRACK_RECORD.md (10+ units, no incident) through orders on the live scribble-heart family listing; then activate. No freight quote today (BuckyDrop signed out; owner step).
- Heartbeat check: (1) the scribble maker's status in VENDOR_TRACK_RECORD.md; activate the scribble DRAFT when it is GOOD. (2) The Valentine order was applied 2026-12-06T04:31:59Z (receipt 06f-valentine); keep it until mid-February. (3) Scribble translations: do NOT re-run the Google path (CAPTCHA = stop); use the Codex script from Mommy & Me when the maker is close to GOOD.
- Photo depth: a snowy head-to-shoes photo plus a flat-lay close-up on siblings cards and on Family Matching rounds 3-5 (receipts siblings-photo-depth*, family-christmas-, family-winter-knits-, family-heart-sweatshirts-photo-depth-2026-12-06).
- No siblings build from best sellers is eligible: landed cost is over 50% at current prices. The CEO took pricing to the owner.
- Owner hold: children's loose sleepwear (cozy-fleece, plaid-reindeer pajamas) is not promoted or linked from guides.
- Open fabric issues sit with Family Matching: sky-blue-stripe is contradicted, doodle is unsupported.

## Next: 1688 TURN (start only when the CEO sends the word TURN)
Rules:
- Lock `state/SOURCING_LOCK` first.
- `ops/sourcing/COPILOT_PRESCREEN.md` first.
- At most 2 searches and 10 offers, 8-10 s apart.
- AlphaShop last; never Inquiry.
- Stop at any login or slider: `sourcing_rotation.py pause` plus one line in `state/_OWNER.md`.
- End with `sourcing_rotation.py result --role siblings --found N` and delete the lock.

Queue, in order (rewritten 2026-12-06 07:40Z on the CEO's order; offer ids only in the private notes):
1. Unbranded heart sweatshirt + jogger set for brother and sister (replaces the Love You set; first search of the next TURN). Words like 儿童 爱心 刺绣 卫衣套装 加绒 2026 冬; no brand words. Reject any offer whose brand attribute or photos show a third-party or foreign brand, or whose company says it is a brand's partner. First check whether a maker already GOOD sells one: GOOD today is smr only (pajamas); senda is WATCH. A new maker starts UNPROVEN, so a find can only be a DRAFT until it is GOOD.
2. Siblings hoodies, Winter 2026 / Valentine's 2027, same design for brother and sister.
3. A second Valentine's search for heart knits or sweatshirts for brother and sister. The little-hearts image search found only girls' styles or makers that fail the gates.
4. When senda returns to GOOD: the offer behind nordic-yoke-family, kids sizes only (CEO noted it as the pick).
5. Together-heart fabric: needs the source offer id from Family Matching or the owner (the listing was built from owner images).
Closed: the mini turn (sweatsuit brand + chart, scribble weight + sizes) is done; teddy-bear 9-12 years = no (maker sells 100-140 cm). Scribble colour stock is read by Couples on its turn and shared with me.

Gates for any build: MOQ 1, Guangdong, dispatch within 48 h, release autumn/winter 2026 or 2027, landed cost 50% or less, net 35% or more, a photo for every colour. Calidad signs before activation.

## Requests
- To the owner (via the CEO): the Love You sweatsuit brand question.
- To the CEO: pricing decision on siblings builds from best sellers (landed cost over 50%).

## Log
- 2026-12-06: collection order, size picker, EU size labels, related products, description claims audit, es "Infantil" size labels.
- 2026-12-06: photo depth rounds 1-5 (Calidad PASS 6, 5, 10, 12, 8).
- 2026-12-06: state file created; 1688 queue written for the next TURN.
- 2026-12-06: related lists on teddy-bear, nordic-hearts, red-truck, cable-knit and cozy-fleece (Calidad FAILs); mobile check of collection cards 1-12 (none sold out, no adult-only hero; 5 family cards show parents with children).
- 2026-12-06: collection reordered children-first (receipt siblings-collection-order-2026-12-06d).
- 2026-12-06: 1688 turn (2 searches, 7 pages): 1 offer passes the numeric gates (heart fleece sweatsuit set) pending a brand check; teddy-bear has no 9-12 years.
- 2026-12-06: love-you-heart sweatsuit DRAFT built; pumpkin-patch moved to #19 (receipt 06e, phone readback); 6 winter/Valentine Pins 48-53; 6 Valentine guide picks sent to SEO; Valentine tag was already on red-diamond and burgundy-heart.
- 2026-12-06: sweatsuit DRAFT close-up added at #3, Calidad photos PASS 7/7. Photo depth on the 8 kids-only listings: all have a head-to-shoes #2 and a close-up #3, no gaps. de/fr/es/it/nl scan of alts and option names/values: 0 missing, 0 outdated, 0 left in English (es "Color" is correct). On a phone, the age guide and collection intro link no pajamas and no sold-out piece.
- 2026-12-06: CEO reuse review of 5 Family Matching heart sweatshirts: scribble-heart YES as DRAFT (maker UNPROVEN, gate numbers pass); double-heart NO (206 h order); little-heart, smiley-heart (WATCH) and sky-blue NO. Built scribble-heart-siblings-matching-sweatshirts DRAFT (28 variants, 9 photos, colour links); sent to Calidad.
- 2026-12-06: 3-page mini TURN, no searches, no login or slider; `result --found 0`. Sweatsuit: maker chart size N = height N-10..N, so the labels moved down one band (2-3 to 11-12); 6-row chart applied; fabric is polyester-cotton fleece; brand finding to the CEO. Scribble: 350 g, 100% cotton, 7 sizes 100-160 confirmed; re-priced 28.99/38.99.
- 2026-12-06: CEO holds the sweatsuit (owner brand call) and keeps scribble DRAFT until its maker is GOOD. Related lists: burgundy-heart 3→6, navy-raglan 5→6, pumpkin-patch 0→6, scribble DRAFT 0→6 (receipt 06b). Alt scan: 62 photos from the last 72 h on 19 collection listings x 20 locales, 0 missing/outdated/English. Valentine order planned (receipt valentine-plan). GOOD-maker family offers with a kids run: none today (senda WATCH since 12-05; smr = pajamas, on hold).
- 2026-12-06: Valentine order applied 04:31:59Z (receipt 06f-valentine, readback 23/23, phone read 21 cards in order); Merchant told. Phone read of burgundy and red-diamond against smiley-heart (the best-converting family heart sweatshirt, 11 sessions / 2 carts in 30 days): season, full-length shot, close-up and picker all OK; the only gap was a photo of each child alone, and Calidad said no (no measured gap). Pins 48-53 re-checked live: postable as written. 1688 queue rewritten in turn order.
