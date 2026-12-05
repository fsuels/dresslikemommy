# Experto Couples (role `couples`) — Claude side

## State
claude: 2026-11-23 (unit 3: first 1688 sourcing, Valentine pajamas)

Runtime check (2026-11-23): `runtime.py status --role couples` shows the Codex entry with status UNKNOWN, context_fraction null, reason rollout_unreadable, and no fresh measurement_timestamp. Not less than 90 min old, so Claude holds the role.

VERIFIED 2026-11-23 (Shopify Admin read-only, connector answered without prompt):
- Store has 323 active products in total.
- Collection "Matching Couples Outfits" (handle couples) lists 101 products, of which about 17 are adult-couple items: all ARCHIVED, created July-Aug 2022 (couple tees, hoodies, King/Queen). The 84 others are Family Matching sweaters, sweatshirts and pajamas (Sep 2026 and earlier).
- Active products with a couples tag or type: 0. Active adult-only couple products by title: 0.
- Newest five in the collection (all Family, not couple): Sky Blue Stripe sweatshirts (2026-10-01), San Francisco sweatshirts (2026-10-01), One Big Star (2026-09-30), Duck Parade (2026-09-29), Make Life Sweet (2026-09-29). Red Runner Raglan (2026-10-01) is DRAFT.
- So the category has no true adult couples listing live. The collection is filled with Family products (Family Matching owns them).

REPO_KNOWN, saved checkpoint (2026-11-10/11): last two sourcing actions ended not_run. Browser Use site safety denied the 1688 homepage in Chrome Test (PROB-2026-11-10-1688-BROWSER-READ-DENIED stays open). 0 searches submitted, 0 exact offers read, 0 drafts, 0 Quality reviews, 0 publications. Saved pool: 205 title-matched couple candidates, 13 sleepwear all saved Reject; no qualified adult candidate with ship/season evidence.

STALE or UNKNOWN: the earlier counts 0/2/3 Couples (Sep 27) are historical. Whether the 1688 denial still applies today is UNKNOWN. No current supplier evidence, no qualified offer, no current-year/season check, no landed-cost quote. Chrome test profile not verified this unit (no browser used).

## Next
Next 1688 turn: open these 5 leads in order (from the collection's 30-day numbers 2026-12-05: knit jacquard sweaters lead sales; Valentine search words in GSC 2026-12-04 are "valentine's day family matching", "mommy and me valentines pajamas"). Adults only, S to 3XL or 4XL, one design in a his and a hers cut, 2026 or 2027 release attribute, 48 h promise, a photo per colour.
1. Couple Nordic jacquard crewneck (best-selling look: Nordic Yoke 24 u, Christmas Reindeer 20 u, Nordic Heart Reindeer 15 u in 30 d). Navy/cream or red/white, no reindeer so it sells past Christmas into winter and Valentine. First maker: senda (GOOD; all-products list, adult-only knits; re-check the 48 h promise, it showed 3-10 d on some designs). Second: 四喜 (UNPROVEN, 12 y, 48 h, 100%/100%).
2. Couple red heart jacquard or heart-intarsia crewneck (Valentine). Colours red, cream. First: 四喜 (its red heart knits are family cuts; ask for adult-only listings via its all-products list), then senda red sweaters. Not 鑫盛盛 (shop opened Oct 2025, return rate 73.9%).
3. Couple flannel or coral-fleece pajama set, plaid or solid, men's and women's cut sold as one set. First: 常熟盛成 (9 y, five-star, 48 h, pickup 99.6%; its current couple sets carry 2022/2023 attributes, so only a listing with a 2026 attribute). Second: 诗茹梦 cotton couple pajamas (HOLD: needs freight quote and a price of about $49-50 per set from the CEO).
4. "Mr & Mrs" or "King & Queen" fleece hoodies, black/white or red/white, plain lettering and no crown logo copied from a brand (archived 2019-21 King/Queen hoodies had 13-14 photos and the highest price tier). Open search 情侣卫衣 加绒 MR MRS 2026, Guangdong filter, 48 h filter.
5. Couple cable-knit cardigans with heart buttons, cream or red (Cream Heart mommy-and-me cardigans sold 10 u in 30 d; the red heart-button family cardigan is in this collection). Open search 情侣开衫 爱心纽扣 针织 2026秋冬, then compare with the existing cardigan's maker if the family-matching lane has it recorded.
Gates as always: landed 50% or less, net 35% or more, MOQ 1, no brand look-alike, a photo per colour, Calidad before activation.

## Vendors to watch
Empty (2026-12-04). No shop has passed every check yet. Shops seen, none qualified: Shenzhen shop with Derong striped fleece couple set (HOLD, Autumn 2026, 48h pickup 100%, price needs about $45-51; re-read only if a lighter-weight release appears); Shantou 98-99% shops (FAIL: 3-year tenure, under 100 orders/30 days); one 9-year Guangzhou cardigan shop (FAIL: 48h fulfilment 95.86%). Shop names stay in private sourcing notes. Enter the list after one offer passes.

## First sourcing turn: exact searches (Valentine 2027, not run yet)
Start with `ops/sourcing/COPILOT_PRESCREEN.md`. Write `state/SOURCING_LOCK` (couples + UTC). Max 2 offers qualified; order:
1. 情侣短袖T恤 纯棉 爱心 2026新款 (couple cotton short-sleeve tee, hearts)
2. 情侣卫衣 爱心 2026春季 (couple hoodie/sweatshirt, hearts)
3. 情侣装 国王王后 T恤 (King/Queen tees, only if 1-2 give nothing)
Filters: Guangdong origin, 48h dispatch, shop 5+ years, fulfilment 97%+, "time to market" 2026 (ignore title year), adult sizes S-XXL both ways, pure cotton under 300 g so freight stays low, a photo per colour. Skip red zodiac/wedding and thick fleece. Check price: landed at most 50% of sale at (CNY+5)/7.11x4.2. Zero pass is a valid result: log what was searched. Delete the lock when done.

## Six wide searches for the next 1688 turn (ranked by expected demand, 2026-12-05; not run yet)
Filters for all: Guangdong, 48h dispatch, shop 5+ y, fulfilment 97%+, release year 2026 (read the attribute, not the title), adult sizes S-XXL both ways, photo per colour, no brands/characters, landed 50% or less.
1. 情侣卫衣 连帽 加绒 2026秋冬 (his-and-hers hoodies, fleece, all-year best seller)
2. 情侣睡衣 纯棉 家居服 套装 2026 (couple cotton pajama sets, not thick fleece; Valentine and all year)
3. 情侣毛衣 针织 2026秋冬 (couple knit sweaters, cardigans)
4. 情侣T恤 纯棉 印花 2026春夏 (light tees; spring/summer, King/Queen, Mr/Mrs, honeymoon text)
5. 情侣装 周年纪念 结婚 蜜月 套装 (anniversary, honeymoon, wedding-gift pieces, shirts)
6. 情侣装 情人节 爱心 红色 卫衣 2026 (Valentine heart sweatshirts, red/pink)
Unbranded only (skip AMI/CDG/Kith).

## Vendors to watch (update)
- 诗茹梦 (Shenzhen shirumeng garment, UNPROVEN, 6 y, Guangdong): 2026-12-05 couple cotton pajama set (Fall 2026) HOLD on price/freight; last read 2026-12-05.
- 广州市赛美人制衣 (saimeiren, GOOD): new list read 2026-12-05, only Christmas family pajamas (passed to family-matching).

## Requests
- To CEO: confirm whether the 1688 site-safety denial is lifted, or supply a current exact adult-couple offer.
- To Family Matching: the 84 Family products sit inside the couples collection; please confirm they stay there (Family owns them). I will not touch them.
- To SEO: the "Matching Couples Outfits" collection currently shows mostly family products; adult-couple copy is misleading until real couple items exist. No change made.

## Log
- 2026-11-26T22:14Z (autopilot): /collections/couples text retranslated in 20 languages (old text was outdated, no Christmas links); live cs/it/es/pt; rollback receipts/2026-11-26/couples-body/before.json.
- 2026-11-23: Orientation only. Read team rules, role brief and checkpoints; runtime status read; Shopify read-only counts. No browser, no writes, no git.
- 2026-11-23: Unit 2 (CEO request): archived check, adult-piece review, Valentine 2027 brief written to couples-valentine-packet.md. Shopify read-only; nothing applied.
- 2026-11-23: Unit 3: 1688 search (in-app pane, logged out), 5 offers read, 0 pass, 1 HOLD. Tab closed. No draft, no git.
- 2026-11-25 (CEO, side-browser round, query "couple sweaters 2026 autumn-winter", page 1, 52 offers listed, 3 read): two heart-pattern couple cardigans from one Shenzhen shop FAIL (dispatch promise 6 days); one old-money couple cardigan from a 9-year Guangzhou shop FAIL (48h fulfillment 95.86%, rule 97%; pickup 95.77%, service 4.5, 978 orders in 30 days). 0 pass. Offer ids are in the private sourcing notes, not here.
- 2026-12-05 (sourcing turn, in-app pane): followed feed read: only Huzhou zhixi (mother-daughter) with new models, 0 couples pieces. Search 1 (couple cotton heart tee 2026) page 1: mostly branded copies (AMI, CDG, Kith: skip) and summer tees; Copilot data not available in the pane. 2 unbranded heart tees opened: FAIL both (2-year Hebei shop, pickup 77.8%; 1-year Jiangxi shop, fulfilment 89%). 0 pass. Next turn: search 2 (sweatshirt hearts), then 3 (King/Queen).
- 2026-12-05 (CEO unit, Shopify Admin read + collection write): couples collection census before: 109 products = 61 active, 3 draft, 45 archived; all 61 active are Family Matching sweaters/sweatshirts/pajamas/tropical (0 couple-type). Added 12 active heart/love products that have adult men and women sizes (collectionAddProducts, no title/price/copy change): striped-cardigans-navy-red-heart, colorful-heart-brushstroke tees, family-love-heart tees, love-balloon tees, minimalist-heart tees, colorful-love-lettering tees, eternal-love tees, heart-embroidered cable-knit pullovers, red cable-knit heart cardigans, oversized heart-patch sweaters, blue-apricot-heart (VE/LO) tops, red-heart-raglan tops. Readback: active 73. Rollback: collectionRemoveProducts of those 12 product IDs (7227418738785, 7229259874401, 7230327128161, 7230332895329, 7230336729185, 7230339711073, 7230645239905, 7241063825505, 7241105670241, 7241201942625, 7536982163553, 7545279840353). Not added: summer shirt-and-dress sets, dad-son shirts, mother-only pajamas.
- 2026-12-05 (sourcing turn 2, in-app pane, slow): GOOD makers: saimeiren new list read (only Christmas family pajamas, 0 couples); senda not in followed tabs (no list read). Search 1 hoodies "couple fleece hoodie 2026": mostly brand look-alikes (Dicki, Canada Goose, Essentials, Crooks) and plain unisex hoodies; 2 opened FAIL: Shenzhen Xixiang plant (service 3.5, fulfilment 92%), Jieyang shop (1 year). Search 2 pajamas "couple cotton pajamas 2026": 1 opened = Shenzhen shirumeng (诗茹梦, UNPROVEN in track record, 6 y, Guangdong, quality 99.8%, pickup 98.8%, released Oct 2026, 100% cotton ~1 kg, dispatch within 24h, price CNY 62.58-68.88 per couple set, sizes F M-XXL / M L-3XL): HOLD, not built. Why: store-formula price about $40 but landed (CNY 62.6+5+13.5 service+~1 kg freight, estimate) about 24 USD = over 50%; passes only at about $49-50 per set (compare-at +$10), needs a real freight quote and a CEO price call; maker's own history (70 h median, 2 of 4 orders unfilled) is mixed; store return rate 46.7%. Not opened: gauze and wedding-red pajamas. Next turn: searches 3 (knit sweaters), 6 (Valentine sweatshirts).
- 2026-12-05 (sourcing turn 3, CEO plan: feeds first, AlphaShop, no open search; found 0): Followed feed + badges read: nothing for couples (Dongguan xinshengsheng: Christmas unisex sweaters, shop opened Oct 2025, return rate 73.9% = FAIL; 四喜 sixi, 12 y: only family sweatshirts/knits, 33.9-55.9 CNY, sizes baby to adult = for family-matching; tianming: family Christmas pajamas; laimengde/hongwang: family sheep/new-year). GOOD maker senda (shop read via an offer page; not followed): only red family sweaters (some titled 'couple wear'), already judged in family-matching (cost, no 48 h promise) = skipped. AlphaShop (Chrome test profile verified, 2 requests): (1) Valentine couple heart sweaters: 揭阳铁尚衣选 plaid-heart (Winter 2021, pickup 88.5%) FAIL; 虎门淇淇 MOQ 2; 素燃 (Heyhenry brand look-alike) FAIL; others service <4.0 or 2 y. (2) couple fleece pajamas: 常熟盛成 (Changshu, 9 y, five-star, service 4.5, pickup 99.6%, 48 h promise, Jiangsu): coral-fleece couple pajamas are Autumn 2022 / 2023 by attribute = FAIL release year, sold per piece by gender (43.9 CNY/piece); its new list 2026-11-19 couple robes (36 CNY, listed 2026-11-19, 48 h) show 'Autumn 2022' attribute, one size, 800 g/piece = FAIL (design year, not sized); rest of rows Shantou/Taizhou/Shenzhen with service <4 or fulfilment <97 or 1-2 y. No open search (both sources empty but heart knits already covered by request 1). Maker note: 盛成 is a strong shop (loungewear #2, fulfilment/pickup 99.6%): if a 2026-attribute couple set appears there it is the first to check. Next: 诗茹梦 pajama freight quote + CEO price call; Valentine tees/sweatshirts (search 4/6).
- 2026-12-05 growth unit (no 1688, no browser; Admin token + ShopifyQL connector): couples collection = 122 products, 74 active, all owned by family-matching (adult sizes). 30-d landing numbers ranked (receipt folder below). Fixes: (a) 336 outdated translated descriptions on 22 top listings (empty size-chart columns removed to match English, re-registered; Admin readback 336/336 clean; 95 left because the number check could not prove a match); (b) happy-faces sweatshirts: 60 variants linked to the featured photo (the other 11 flagged listings already had links). First photos of the 12 zero-order listings checked visually: all show the whole garment on people. Not changed: Merchant age_group missing on 8 heart tees/sweaters (mixed child + adult sizes, merchant lane); happy-faces lacks a photo per colour; tropical-floral 40 missing metafield translations. Receipts ops/organic/receipts/2026-12-05/couples-body-outdated/ and couples-variant-media/. Live storefront check BLOCKED (429 to shell).
