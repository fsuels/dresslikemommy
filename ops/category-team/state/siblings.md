# Siblings expert state (role id `siblings`)

Brother and sister matching outfits. Dropshipping only: no stock, warehouse, shipping-speed, review or bestseller claims. Private sourcing records (makers, offers) live under `~/.config/dresslikemommy/sourcing/notes/`, never here.

## State
Verified 2026-12-06 (Admin and storefront readback; receipts under `ops/category-team/receipts/`):
- Kids-only siblings listings live: red-diamond-knit, navy-raglan, burgundy-heart-knit, cable-knit, teddy-bear, nordic-hearts, red-truck, pumpkin-patch (sweaters/sweatshirts) and cozy-fleece pajamas. Every one has 5 or more photos.
- Collection order (2026-12-06d): 8 kids-only cards at 1-8, then 5 Family Matching cards at 9-13, the rest, pajamas last. CEO compares clicks; reversible from receipt 06d.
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

Queue, in order:
1. Image search (search 1 of 2): small scattered-hearts knit in red and cream, for brother and sister. Valentine's 2027.
2. Together-heart fabric read on its existing source offer (no search).
3. Age 9-12 chart rows on the source offers of teddy-bear, nordic-hearts and red-truck (3 offers, no search). Their sizes stop at 7-8 years today.
4. Siblings sweatsuits / jogger sets (search 2 of 2). Winter 2026.
5. Siblings hoodies, only if the 2-search cap is not used up; otherwise next turn.

Gates for any build: MOQ 1, Guangdong, dispatch within 48 h, release autumn/winter 2026 or 2027, landed cost 50% or less, net 35% or more, a photo for every colour. Calidad signs before activation.

## Requests
- To the CEO: pricing decision on siblings builds from best sellers (landed cost over 50%).

## Log
- 2026-12-06: collection order, size picker, EU size labels, related products, description claims audit, es "Infantil" size labels.
- 2026-12-06: photo depth rounds 1-5 (Calidad PASS 6, 5, 10, 12, 8).
- 2026-12-06: state file created; 1688 queue written for the next TURN.
- 2026-12-06: related lists on teddy-bear, nordic-hearts, red-truck, cable-knit and cozy-fleece (Calidad FAILs); mobile check of collection cards 1-12 (none sold out, no adult-only hero; 5 family cards show parents with children).
- 2026-12-06: collection reordered children-first (receipt siblings-collection-order-2026-12-06d).
