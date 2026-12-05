# Experto Maternity (claude/maternity.md)

## State
codex: 2026-12-01T08:18:04.598741+00:00 (1 review DRAFT verified; 9 remaining; source HOLD)

Verified 2026-11-23:
- Runtime: `runtime.py status --role maternity` shows no fresh Codex measurement (observation UNKNOWN, reason rollout_unreadable, no measurement_timestamp). Codex is not active on this role, so Claude holds it.
- Shopify (read-only, connected store): 23 active products match maternity/nursing (title or tag). Product type "Maternity Dresses". Newest five, all created 2026-10-02: Tiered Tulle Sweetheart Sheer-Waist Photoshoot Gown; Ruffle V-Neck Tiered Tulle Train Photoshoot Gown; Pleated Ruffle Tulle V-Neck Photoshoot Gown; Off-Shoulder Sheer Tiered Ruffle Robe Gown; Floral Tulle Cape Slit Photoshoot Gown.
- Nothing new has been listed since 2026-10-02 (the 21-gown owner batch).

Repo-known (Codex checkpoint, 2026-11-13, not re-verified):
- Mix of the 23: 16 gowns, 2 robe gowns, 4 top+skirt sets, 1 dress. 22 of 23 titles say photoshoot. Zero everyday or nursing products.
- Goal in Codex checkpoint: 4 genuinely new standalone maternity/nursing/photoshoot listings; actual 0/4. Nursing lounge candidate and 2 alternates all closed HOLD (offer identity, date/season unverified). Last 1688 query attempt NOT RUN (input fragment failed).
- 1688 site-safety block binding: no other tool/proxy/BuckyDrop to reach blocked content.

Unknown / stale: stock and localization health of the 23, live collection order, traffic or sales per maternity product, any new supplier evidence since 2026-11-13, whether the 1688 block is still in force.

Top 3 opportunities for the coming season (hypotheses, demand not yet evidenced):
1. Everyday/nursing-access maternity dress or lounge set (0 of 23 today). Biggest catalogue gap; needs source-proven nursing opening and current-year date/season. Sells year-round, not only for photoshoots.
2. Maternity + baby-shower / holiday photoshoot angle: re-merchandise the existing 23 gowns (collection top rows, Christmas/winter and baby-shower gifting copy, Pinterest-ready parent images) before adding more stock. Zero sourcing needed, free, fast.
3. Winter/fall-weight maternity layers (knit dress or cardigan set, 2026 Autumn/Winter) for Dec-Feb; the current 23 are tulle, thin on cold-season everyday wear.

- 2026-11-23 merch readback: 23 active, 0 unavailable variants, every colour has its own photo, delivery note on 18/23 (missing on the 5 sets/dress), de translation present on all (other 19 locales unchecked). Collection sort CREATED_DESC. 60d: 4 maternity orders of 75 shop orders. Packet: maternity-merch-packet.md.

- 2026-11-23 APPLIED: maternity collection now MANUAL, 12 pinned (Admin API + storefront JSON confirm; HTML page cached at read time). 12 pinned products: all 20 languages have title+description. 5 sets: records say not made to order, note correctly absent.

## Next
Current owner instruction: “Create the listings and put them in draft.” One review DRAFT 9596595994721 is verified, nine remain; zero fully source-qualified products and zero new publications. Four reviewed images READY, three Black M/L/XL SKUs and actual cm/in chart, SEO/taxonomy/metadata. Native DRAFT; Online Store, APP and MARKET unpublished; inventory0/DENY, with supplier availability unverified. Provisional retail99.99USD and rounded cost50USD are review/accounting values, not landed-cost approval.

Localization finished: 360 translated fields across20locales, no completeness issues, actual chart recognized,60 variant-locale checks with zero unmatched. Independent native audit VERIFIED21/21 exact bodies and63rows after fixing seven corrupt bodies, Spanish/Italian neckline terms and table marker. Source digest `6d24c84f56373d48182fd41a2a247a48a506f4d26e21bca6c7eb741bd7f8c556`.

Next `dlm-mat-20261201-manual-source-verification`: native manual source verification, then continue sourcing without retrying blocked content. Readable MAT03/MAT05 have no numeric chart; MAT08 is10-daypresale; exact other pages hit CAPTCHA. A separate invalid-URL policy rejection was not retried. Do not describe all Taobao as blocked. Draft creation authority persists, supplier contact/publication do not. No Shopify write or expert assignment remains pending; manual takeover has not yet been invoked at this file checkpoint. Product proof: `ops/listings/fold-over-off-shoulder-knit-maternity-maxi-dress-final-readback.json` and independent draft review.

## Vendors to watch
(Shop names only, no links. Sources: TRUSTED-SUPPLIERS.md, ceo.md, rule 16 in CONTINUOUS-EXPANSION-WORKFLOW.md. Nothing opened on 1688 for this section.)
- **Fanke (made-to-order maternity gown shop behind the 21-gown batch and 7 drafts)**: Western tulle/satin photoshoot gowns; owner yes 2026-12-01 for up to 15-day dispatch on new gowns; own orders 4, 2 fulfilled in 6.5 days, 0 late. Last read 2026-12-04: Maternity dress category 46 offers, newest release 2026-10-31, nothing after that date. Re-check only for a release dated after 2026-10-31.
- **东莞泳顺制衣 (14 y)**: PASS supplier (pickup 100%, fulfilment 100%, service 4.2, 1332 orders/30d). Its photoshoot gowns sell from 2 pieces; its minimum-1 gowns are 2025 releases. Read 2026-12-04. Watch for a 2026 minimum-1 gown.
- Failed 2026-12-04, do not retry unless the fact changes: 西乡倩倩时尚服饰商行 (45-day dispatch), 广州爱悠雅 velvet dress (7-day, pickup under 95%), Cao county studio-style gown (Asian studio style), shops 1 year old.

## First turn searches (Western photoshoot gowns, never Asian 影楼 studio sets)
Order: Copilot pre-screen (COPILOT_PRESCREEN.md) on 1688 search, 60 offers each; keep 2026 listing, pickup >= 95%, store >= 5 y, dispatch <= 48h (Fanke up to 15 d); then AlphaShop Sourcing "Search Merchants by Product", one short request each.
1. Part 1 (vendors): re-read Fanke category, newest release date; re-read 东莞泳顺 for a new minimum-1 gown.
2. 1688 search: 欧美 孕妇 拍照 礼服 长裙 2026 / 跨境 孕妇 写真 拖尾 长裙 / 孕妇 薄纱 摄影 礼服 欧美风 / 孕妇 缎面 拖尾 礼服 (current and next season: winter/Valentine, baby-shower).
3. Everyday gap (0 of 23): 孕妇 哺乳 连衣裙 秋冬 2026 / 孕妇 针织 连衣裙 秋冬 / 孕妇 套装 秋冬 哺乳 (nursing access must be source-proven).
4. AlphaShop short asks: "maternity photoshoot gown", "maternity satin gown", "nursing maternity dress".
Reject: 影楼 / 古风 / 中式 studio sets, licensed looks, minimum 2+. Qualify at most two offers; 50% landed, 35% net. A turn with nothing is logged with the queries used.

## Requests
- To CEO: approve or reject the pin in maternity-merch-packet.md. Also confirm whether the 1688 site-safety block is still in force and whether I may use Chrome `test`.
- To Experto SEO (later): maternity collection H1/intro and baby-shower keywords once the top-row picks exist.

## Log
- 2026-11-26T18:07Z (autopilot): item 131 read (pleated gown EN/es/it): no proven blocker; no writes.
- 2026-11-26: gown pages now show maternity styles under similar styles in English (commit 2c140bc, live EN/ES readback).
- 2026-11-26: gown size charts now show inches with correct headers and a cm/in switch for US (6a1a7ef, live script verified; browser click not seen).
- 2026-11-26: gown PDP check (Pleated Ruffle, Dotted Tulle): colours, delivery and chart ok; chart cm only (queued, CEO item 19); fixed English 'Save %' pill on translated pages (0d94d93).
- 2026-11-23: orientation only. Read team and role docs, runtime status (no active Codex), Shopify read: 23 active, newest 2026-10-02. No writes.
- 2026-11-23: unit maternity-catalog-merch-01 done (read-only). Packet and keyword request to organic written. Nothing applied.
- 2026-11-23: applied collection pin, readback done, translations 12x20 present, 5 sets resolved.
- 2026-11-27T09:43Z: collection order, three outfits with a sale moved to positions 3-5 (public readback); rollback receipts/2026-11-27/maternity-order/before.md.
- 2026-11-29T18:15Z (autopilot 385): gown/set pages link back to Maternity, not Dresses (1ddf67f; en and es live). Rollback: revert + sync-theme.

- 2026-12-01: ten-draft request expanded;20 original pages/14 suppliers checked and46 catalog images audited.0 qualified/0 newdrafts. Best leadS has source cm chart/inch conversions andBlack/M stock; supplier/date/dispatch/economics missing. Exact enquiry prepared, not sent; owner question pending. No Shopify writes.

- 2026-12-01: absent -> review DRAFT9596595994721,4READY images,3variants,20locale repair in progress; native publication/markets all empty, publishedAt null. SourceHOLD retained; rollback archive only this product. Nine remaining; manual source CAPTCHA blocks fresh data.

- 2026-12-01: Review product localization and independent21-body/63-row checks VERIFIED. Actual delivery remains1reviewDRAFT/10,0sourcequalified,0newpublished. Next exact manual source verification; no routine DRAFT permission request.
- 2026-12-05 sourcing turn 1 (cheap steps only): new-arrivals feed read (only Huzhou zhixi, mother-daughter vests/dresses, 0 maternity); store search for Fanke in My suppliers (All tabs): not followed or bought by the owner account. Followed/bought shops serving maternity: none. No open search run. Next turn: Fanke newest-release date, then prepared searches.
- 2026-12-05 season readiness (read-only): maternity collection 55 products (MANUAL; 17 gowns first, then sets). Winter/Valentine colours already in the top 17: Red+Pink (dotted-tulle, 2 u sold), Burgundy+Blush (deep-v, tiered-ruffle, feather-trim robe, off-shoulder sheer robe, ruffle-slit). Top sellers dotted-tulle, deep-v, tiered-ruffle, pleated-ruffle, ivory rosette: every colour has its own variant photo, all media READY, made-to-order note present on the gowns (7-10 d), none on the 3 sets (correct). No defect found, no live change. Valentine collection (33 products) holds no maternity: add of 6 gowns (dotted-tulle, deep-v, tiered-ruffle, feather-trim robe, off-shoulder sheer robe, ruffle-slit; rollback: remove the same 6 ids) DENIED by the app's auto-mode classifier at 2026-12-05; not applied, needs owner or CEO go-ahead.

## AlphaShop requests for the next turn (max 3, Western style only, page alphashop.cn/sourcing, "Search Merchants by Product")
1. 孕妇拍照礼服 欧美 薄纱 拖尾 (tulle train photoshoot gown)
2. 孕妇写真裙 缎面 长袖 冬季 (satin long-sleeve winter gown)
3. 哺乳孕妇连衣裙 秋冬 针织 (nursing knit dress, everyday gap)
Filter: service 4.0+, 5+ years, Guangdong first, Primary Source Factory; skip 影楼/古风/中式 studio sets. Read pickup/fulfilment on the shop page.
- 2026-12-05 sourcing turn 2 (no builds): Fanke new-products list read: 3 NEW Western maternity gowns released 2026-11-18 (newer than anything built; the 12-02 releases are cosplay). Own-order watch OK (5 orders, 0 late). Fanke offers qualified on offer pages (Winter 2026, 1 piece, "Ships in 15 days" = rule 16, shop service 4.0, 8 y, shop fulfilment 71% not applied to made-to-order per rule 16):
  A) puff-sleeve mesh high-slit train gown, CNY 315-320, 8 colours (champagne, light pink, royal blue, navy, dusty blue, sky blue, lilac, blush), sizes US2-12+; gown_listing price ~$138.99 (land (320+3+124.45+13.5)/6.6459 x2.06), in line with our $108-162 gowns; Valentine fit via light pink/blush.
  B) cape fishtail gown, CNY 200, white only, Winter 2026, sizes US2-26W; price ~$105.99; weaker (1 colour, we have ivory).
  Third (one-shoulder sheer mesh flower, CNY 240) offer id not found yet. NOT built: ops/sourcing/gown_save_offer.py (SKU/vendor-images saver) is missing from the repo, and the image step needs the ChatGPT-app Codex. Next unit: recreate the saver, save A (then B), build with gown_listing.py. AlphaShop step not run. App pane cannot open offers from the shop cards (iframe); find ids via s.1688.com search on the exact title and filter ids > 1098e12.
- 2026-12-05 BUILT DRAFT `puff-sleeve-ruffle-cloud-high-slit-maternity-gown` (Fanke offer A; id in private notes only): 7 colours (Red, Burgundy, Blush Pink, Light Pink, Champagne, Black, Dusty Blue) x 14 sizes = 98 variants, 100 stock each, $142.99 (landed $69.36 = 48.5% at fx 6.6459, freight CNY 124.45 from the 2026-12-01 quote: STALE for activation, re-quote needed), made to order 15 d, tag Valentine's Day, 10 media (hero = close shot) with all 98 variants linked to their colour photo, 20 locales, closeout passed (ops/listings/...-localization-closeout.json). Status DRAFT, not published. Photos are AI-built from the maker's colour refs (Codex), checked on the QA sheet. NEXT: Calidad receipt, fresh freight quote, then CEO activates. New tools: ops/sourcing/gown_save_offer.py (private saver), gown_listing.py reads ~/.config/dresslikemommy/sourcing-private/gown-offers/, env GOWN_NO_ACTIVATE=1 makes `finish` stop at closeout.
- 2026-12-05T09:40Z freight re-quote for the cloud-ruffle gown (BuckyDrop public calculator, USA, 1000 g, 40x30x8 cm, YunExpress clothing Registered Air Mail, bag only): CNY 124.45, unchanged; landed 69.36 USD = 48.5% of 142.99 at fx 6.6459 + CNY 13.5 services + CNY 3 domestic. 50% ceiling = 138.72 minimum price; 142.99 keeps 1.5 pts of headroom. Weight/size caveat: a very bulky ruffle parcel could exceed 1 kg.
- 2026-12-05T10:20Z next-gown check (no builds): B (cape fishtail, white only) skipped: adds nothing to the ivory/white gowns we have (strapless mermaid, one-shoulder cape). C (one-shoulder sheer mesh, CNY 240, 5 colours lilac/black/light green/white/light blue, Winter 2026, 15 d, 1 piece): id found via a title search (the shop list page cannot expose ids in the app pane); NOT buildable: the offer's description has no size chart (text only), and it is fully see-through (needs a slip, not in the offer). Would price ~118.99 at the same quote. Colour-name check on the active gown: maker's 腮红粉 (blush powder) photo is the PALE pink and 浅粉色 (light pink) the STRONGER pink, so Blush Pink/Light Pink are not swapped against the maker's names; the visible problem is that 'Light Pink' reads paler than it looks. Suggested fix, needs Calidad: rename the strong one 'Pink' and the pale one 'Light Pink' (3 places: option values, alt text, 20 translations).
- 2026-12-05 puff-sleeve gown photos: owner rule from the CEO, the first photo of every gown is studio full length (hem and train visible), never a close crop; colour photos come from that first photo (colour_jobs copies its framing). Regenerated the studio red full length and the 6 colour photos; swapped live (first = studio full length, garden second, old close crop kept third as a detail photo, 98/98 variants linked to their own colour, 11 media, product stayed active). Rollback ids saved privately before the swap. Close-shot prompt line must not be used again for gowns.

## Next 1688 turn: 5 product leads (2026-12-05, from 30-day data and the best sellers)
Data (ShopifyQL, 30 days, product landing pages): tiered ruffle off-shoulder gown 96+22 locale sessions / 4 ATC / 1 order; dotted tulle gown 47+ / 3 ATC / 2 orders (best seller); pleated ruffle V-neck 38 / 0 / 1; ruffled tulle off-shoulder robe 31+3 / 4 ATC / 0 (best add-to-cart rate); strapless mermaid 24 / 1; sweetheart sheer-waist 22+6 / 2. No per-product Search Console rows exist for these gowns yet (striking-distance report predates them).
1. Long-sleeve dotted tulle off-shoulder gown (sibling of the best seller; winter cover): dusty blue, black, champagne, burgundy; US 2-22W like the live gowns. Open Fanke first (made to order, up to 15 d), then 1688 search 欧美 孕妇 波点 薄纱 长袖 拖尾 礼服.
2. Tiered ruffle tulle gown with long sheer bishop sleeves and high slit (the most-visited style, winter version): dusty blue, white, burgundy, black. Fanke first.
3. Sheer ruffle robe gown over a full-length opaque slip (the robe has the best add-to-cart rate; the slip answers the see-through objection that killed offer C): nude blush, white, dusty pink. Fanke first; reject any offer without a lining/slip in its own photos.
4. Satin off-shoulder wrap gown with a train (satin gap; Valentine red, burgundy, champagne, black): 东莞泳顺 first (needs a 2026 minimum-1 gown), then Fanke; search 孕妇 缎面 拖尾 礼服 欧美.
5. Everyday nursing knit maxi dress, autumn/winter (0 everyday listings): oatmeal, black, burgundy, sage; S-XXL; nursing access must be visible in the maker's own photos. Open UNPROVEN 曹县孕味研发服装厂 then 曹县弯月服饰 (both maternity makers, 0 late), then 孕妇 哺乳 针织 连衣裙 秋冬 2026.
- 2026-12-05 growth-queue audit of 31 active maternity listings: first photo full length on all 31 (contact sheet), variant photos full length and linked on the 9 multi-colour gowns, 0 empty alt texts, size chart table on all 31, made-to-order note on every gown (the 5 one-size sets are mto 0 by recipe), gender/age group/colour-pattern set on all, translations current on all except one: boho lace 2-piece set product type outdated in 20 locales, fixed by copying the live "Maternity Dress Sets" translations of the sister sets (receipt ops/category-team/receipts/maternity-2026-12-05/, readback 0/20 outdated). Nothing else needed a change; titles, prices and descriptions untouched.
- 2026-12-05 1688 turn 2 (in-app pane, 2 open searches, 10 offer pages, no slider/login): 欧美 孕妇 长袖 薄纱 拖尾 礼服 and 孕妇 缎面 拖尾 礼服 欧美. Found 0 buildable. Fanke offers in results were already listed (ruffled robe, dotted, tiered, strapless mermaid, floral cape) or a near-duplicate (strapless mermaid + long mesh cardigan, Summer 2026, nude apricot/dusty blue, CNY 345: same base gown as our strapless mermaid; skipped to avoid cannibalising). Every other new Western gown (long-sleeve off-shoulder, strapless long-sleeve fishtail, V-neck puff sleeve, feather tiered, one-shoulder tulle, bean-paste strap gown; Summer/Fall 2026, CNY 217-248, US 0-28W) came from two Lu'an shops open 1 year (源尚婚纱礼服店: fulfilment 77%, ships 7 d; 唯诺婚纱礼服店: three-star, pickup 99.4%, quality 100%, ships 4 d): fail store >= 5 y and 48 h. Satin search: no maternity satin gown from a qualifying maker. AlphaShop not run (needs the Chrome test profile; this turn had the app pane only). Nothing in the repo names offers.
