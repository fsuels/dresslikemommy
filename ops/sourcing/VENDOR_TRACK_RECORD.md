# Vendor track record (read-only build 2026-12-04; owner request: only very good makers, never reuse failed ones)

Method and limits:
1. Orders: Shopify Admin read-only, 130 orders 2026-10-07 to 2026-12-05 (the token sees about 60 days; no read_all_orders scope). Per order: cancelReason, refunds with line items and notes, fulfilments (all 97 fulfilled orders carry tracking). Older: repo export 2025-04-28 to 2026-04-28 (89 orders, no refund notes, no cancel reasons, no fulfilment times). 2019-2024 and 2026-04-29 to 2026-10-05 are NOT readable.
2. Maker per product comes from `vendor-scorecard-2026-12-05.md`, the category "Vendors to watch", `TRUSTED-SUPPLIERS.md` and `ops/sourcing/state/autosource_seen.json` (company per offer). Shopify `vendor` is the generic store name, so 58% of 2026 revenue has no maker. Units and hours for the main makers are copied from the scorecard (same window); I recomputed only 鑫盛盛 and the cancellations.
3. Hours = order created to first fulfilment as marked in Shopify (includes BuckyDrop lag). The BuckyDrop history rows (2023-07 to 2026-09) count purchase-order items, not sales, and "returned" has no stated reason.
4. Chargebacks/disputes: NOT READABLE (`disputes` returns ACCESS_DENIED for this token; needs read_shopify_payments_disputes). So no maker can be BLOCKED on a chargeback yet. The "11.42% chargeback" Payments label is open in PROBLEM_TRACKER and traces to the 2026-09-12 card-testing pattern, not to a maker.
5. Cancel reason in Shopify is the store's own choice, not the maker's statement; "maker-caused" below is an inference from reason plus delay, marked unconfirmed. Samples are tiny: treat WATCH/BLOCKED as a flag to verify, GOOD as "no known problem".

## 1. Makers (shop names only)
Units/orders/hours = live window 2026-10-07 to 12-05 unless marked H (BuckyDrop history, PO items). Refunded u. = refunded after fulfilment or cancelled, attributed only when the maker is known.
| Maker | Category | Active products | Units | Orders | Cancelled orders | Refunded u. | Disputes | Median h | Incidents | STATUS |
|---|---|---|---|---|---|---|---|---|---|---|
| 东莞市森大服饰 (senda) | family, daddy | 12 | 57 | 17 | 0 | 0 | n/r | 64 | none; 2026-09-28 its other designs promise 3-10 d (no new designs); IP-pony logos screened; 2026-12-05 family-matching: new plain red/burgundy family knits listed 2026-11-17/23/24 promise 7 d (fail 48 h), New Year ones carry Chinese characters; INCIDENT 2026-12-05: the source offer of Pom-Pom Star family sweaters was found DELISTED on the Couples 1688 read; listing paused at 0 stock by the CEO (ACTIVE kept), couples draft stays DRAFT; no order lost, cause (stock-out or design withdrawn) not stated by the maker. CEO ruling 2026-12-06: a delisted offer on an active listing is an incident; rule 2 applies | WATCH since 2026-12-05; returns to GOOD after the next 5 orders dispatched on time with no further delisting; live senda listings stay on sale; new senda offers need a second, cleaner maker compared |
| 广州市赛美人制衣 (smr) | family pajamas | 11 | 16 | 7 | 0 | 0 | n/r | 89 | page promises 7 d, 0 orders inside 48 h | GOOD |
| 东莞市鑫盛盛服饰 | family sweaters | 3 (Ho Ho Santa archived 2026-11-26) | 21 | 7 | 2 | 0 | n/r | 43 (3 filled, 4 unfilled) | 2 orders on Ho Ho Santa (orders of 2026-11-04) cancelled "inventory" after 11 and 19 days; maker from the offer's company record, cause unconfirmed; offer promised 15 d; pickup 95.37% | WATCH (BLOCKED if cause confirmed) |
| 北京红旺博凯商贸 | family sweatshirts | 6 | 14 | 4 | 0 | 0 | n/r | 149 | one order 358 h; fails 48 h pickup (86%), owner exception 2026-09-27 | WATCH |
| 深圳市斯蒂琪电子商务 | family sweatshirts, dress sets | 2 | 9 (+17 H) | 3 (+10 H) | 0 | 0 (1 of 17 H returned) | n/r | 129 | one order 357 h; 15-day promise | WATCH |
| 六安凡客新娘服饰 (Fanke) | maternity gowns | 16 | 5 | 5 | 0 | 0 | n/r | 156 | made to order; owner allows 15 d (2026-12-01); 2 of 5 orders still open | WATCH (owner exception) |
| 深圳市诗茹梦制衣 | mommy-and-me pajamas | 5 | 8 | 5 | 0 | 0 | n/r | 70 | 2 of 4 eligible orders still unfulfilled | UNPROVEN |
| 东莞市辰承服饰 | family sweatshirts | 2 | 4 | 1 | 0 | 0 | n/r | 206 (1 order) | one slow order | UNPROVEN |
| 合肥野狼魅力制衣 | family sweatshirts | 1 | 4 | 1 | 0 | 0 | n/r | 83 | none | UNPROVEN |
| 曹县弯月服饰 | maternity | 3 | 2 | 1 | 0 | 0 | n/r | 96 | none | UNPROVEN |
| 曹县孕味研发服装厂 | maternity | 2 | 1 | 1 | 0 | 0 | n/r | 62 | none | UNPROVEN |
| 广州佐雅服装 | Christmas pajamas | 0 | 39 H | 13 H | 0 | 1 H returned | n/r | n/a | no sales now | GOOD (history) |
| 廉江市城北依曼 | mommy-and-me dresses | not checked | 45 H | 20 H | 0 | 0 returned | n/r | n/a (lead 2.6 d) | none | GOOD (history) |
| 广州衣林服饰实力工厂 | safari/animal pajamas | not checked | 53 H | 23 H | 0 | 4 returned | n/r | n/a (lead 2.5 d) | earlier IP-term flag on other offers | GOOD (history) |
| 东莞市必橙纺织品 | Christmas crew pajamas | not checked | 25 H | 6 H | 0 | 0 returned | n/r | n/a | none | GOOD (history) |
| 湖州托马拓制衣厂 | family sets | not checked | 22 H | 8 H | 0 | 0 returned | n/r | n/a (p90 7.6 d) | none | GOOD (history) |
| 绍兴市越城区涟可服装厂 | family dress+shirt sets | not checked | 149 H | 47 H | 0 | 4 returned | n/r | n/a (lead 3.5 d, p90 10.3) | slow tail | GOOD (history) |
| 嗨鱼泳衣 (兴城, Liaoning) | swimwear | not checked | 125 H | 63 H | 0 | 7 returned | n/r | n/a (lead 3.9 d) | 2026-09-08 one PO never shipped (Xingcheng cluster); far origin | WATCH |
| 广州布莱士服饰商行 | solid dresses | not checked | n/a | 7 H | 0 | 0 | n/r | n/a (lead 8.2 d) | slow, p90 25 d | WATCH |
| 深圳市宝安区新安丹维尔潮男服饰商行 | tie-dye dress | not checked | n/a | 11 H | 0 | 0 | n/r | n/a (lead 5.4 d) | p90 44 d | WATCH |
| 广州玺召服饰 | knit sweaters | 0 | 49 H | 26 H | 1 order unsourceable (offer delisted, 2026-09-27) | 2 returned | n/r | n/a | store gone, every offer 404 since 2026-09-27 | BLOCKED |
| 温州市龙湾海滨陈东弟 | winter nightgown | not checked | 45 H | 25 H | 0 | 10 returned (22%) | n/r | n/a (p90 14.3 d) | return rate 22% (reason not stated) | BLOCKED (rule 3b) |
| 东莞市虎门昱宝贝服饰店 | Ivory Meadow dresses | not checked | 8 H | 4 H | 0 | 6 returned (75%) | n/r | n/a | return rate 75% (reason not stated) | BLOCKED (rule 3b) |
| 广州千程 | spring dresses | not checked | 32 H | 16 H | 0 | 7 returned (22%) | n/r | n/a (p90 15.7 d) | return rate 22% | BLOCKED (rule 3b) |
| 广州市艾莉雅服饰 | family pajamas | 0 | 0 | 0 | 0 | 0 | n/r | n/a | failed 48 h pickup (87%); owner first approved then refused the exception 2026-09-28 | BLOCKED |
| 东莞市四喜服饰有限公司 (sixi) | family sweatshirts, knits | 0 | 0 | 0 | 0 | 0 | n/r | n/a | none yet; shop page read 2026-12-05: 12 years, 48 h pickup 100%, 48 h fulfilment 100%, service 4.5, 1,024 orders/30 d, quality returns 0.10%, disputes 0.00%, repeat buyers 87.9%; its 2026 family sweatshirt offers show MOQ 1, 50-100 stock per size; navy raglan offer (kids + adult sizes) feeds navy-raglan-siblings (active) and navy-raglan-family (DRAFT 2026-12-05); no order of ours yet | UNPROVEN |
| 东莞市牧绒服饰有限公司 (murong) | kids cable knits | 0 | 0 | 0 | 0 | 0 | n/r | n/a | none yet; shop read 2026-12-05 (siblings): 14 years on 1688 (company re-registered 2025-08), 48 h pickup 97.98%, 48 h fulfilment 98.68%, service 4.5 (product experience 3.3, after-sales 3.3), 25,587 orders/30 d, quality returns 0.04%, disputes 0.00%; winter 2026 cable knit MOQ 1, 500/size; 2026-12-05 family-matching: no 2026 adult cable knit (adult cables listed 2025-11; 2026 adult knits are plain men's crews/half-zips, men's sizes only); its "亲子" kids offers are kids-only; no order of ours yet | UNPROVEN |
| 深圳市宝安区腾云鸽服装店 (tengyunge) | kids Christmas jacquard knits | 1 (teddy-bear siblings; nordic-hearts and red-truck siblings probably the same shop, offer match unconfirmed) | 0 | 0 | 0 | 0 | n/r | n/a | none yet; shop read 2026-12-06 (siblings): 14 years on 1688 (established 2013-08), Shenzhen Bao'an, Guangdong, service 5.0, 48 h pickup 99.8%, shop repeat rate 65%; teddy-bear source sizes 100-140 cm only (no 9-12 years), main fabric cotton 67%; truck and reindeer jacquards still listed 2026-12-06; added on CEO yes 2026-12-06; no order of ours yet | UNPROVEN |
| 台州市椒江梦婕服装厂 (mengjie) | kids fleece two-piece sets (siblings) | 1 (cozy-fleece-siblings, under the owner's sleepwear hold) | 0 | 0 | 0 | 0 | n/r | n/a | none yet; shop read 2026-12-01 (siblings build): 7 years on 1688 (established 2019-01), 48 h pickup 99.07%, 48 h fulfilment 99.08%, service 4.5, 11,706 orders/30 d, quality returns 0.08%, disputes 0.00%; offer: release Fall 2026, MOQ 1, dispatch promise 2 days; repeat-buyer rate n/r; no order of ours yet | UNPROVEN |
| 台州市亦晗贸易有限公司 (yihan, trading company) | kids knit sweaters (siblings) | 1 (pumpkin-patch-siblings) | 0 | 0 | 0 | 0 | n/r | n/a | none yet; shop read 2026-12-01 (siblings build): 6 years on 1688 (established 2018-02), 48 h pickup 97.92%, 48 h fulfilment 98.39%, service 4.5, 2,482 orders/30 d, quality returns 0.08%, disputes 0.00%; offer: release winter 2026, MOQ 1, dispatch promise 2 days, sizes 90-140 cm; repeat-buyer rate n/r; trading company, real factory n/r; no order of ours yet | UNPROVEN |
n/r = not readable (ACCESS_DENIED). Products with no known maker (56 sold products) are in section 4. Counts: GOOD 7, WATCH 8, BLOCKED 5, UNPROVEN 9 (29 makers).

## 2. Proposed status rules (apply in this order: BLOCKED, WATCH, UNPROVEN, GOOD)
1. BLOCKED = any chargeback tied to product quality or non-delivery; or 2+ cancellations caused by the maker (out of stock, delisted, could not ship); or a quality failure confirmed by a customer; or a failed supplier gate the owner refused to waive.
2. WATCH = 1 maker-caused incident, or median fulfilment over 120 h (applies with 3+ fulfilled orders; a single slow order does not count).
3. UNPROVEN = fewer than 10 units sold. GOOD = 10+ units, zero maker-caused incidents.
3b. My addition, needs owner yes: return rate of 20% or more on 8+ items counts as a customer-confirmed quality failure. Without it, the three return-rate makers drop to WATCH.
4. A maker moves from BLOCKED only by a written owner decision. A dated incident needs the cause written in this file.
5. Cause rule: a cancellation reason "inventory" with the maker known counts as maker-caused only after the BuckyDrop or 1688 order record names the shop's stock-out; until then it is "unconfirmed" and counts as 1 incident per product, not per order.

## 3. Never use again (BLOCKED)
- 广州玺召服饰: store not found, all known offers 404 since 2026-09-27; the order sold from it could not be sourced. TRUSTED-SUPPLIERS.md.
- 广州市艾莉雅服饰: failed 48 h pickup (87%); owner refused the exception 2026-09-28 after first approving it; 15-day promises on other designs. TRUSTED-SUPPLIERS.md.
- 东莞市虎门昱宝贝服饰店: 6 of 8 items returned (BuckyDrop study 2026-09-27). Rule 3b.
- 温州市龙湾海滨陈东弟: 10 of 45 items returned, p90 lead 14 d. Rule 3b.
- 广州千程: 7 of 32 items returned, p90 lead 15.7 d. Rule 3b.
Not BLOCKED by rule but never used (failed the gate before any order, TRUSTED-SUPPLIERS Avoid list 2026-09-26): 宁尧, 啸扬, 诚成, 乐野, 哈莱潮, 杭州盈天, 欧美妮, 天穗, 茂兴发, 衣林商贸(广州) (note: a different company from the GOOD 衣林服饰实力工厂, easy to confuse), 东营大不同. Decision for owner: add these to a do-not-source list too (recommended: yes, no cost).
Pending a confirm: 鑫盛盛 becomes BLOCKED if its stock-out on Ho Ho Santa is confirmed (rule 1 counts 2 cancelled orders). It is also the maker of Nordic Heart Reindeer (15 u) and, by same-series evidence, Jingle Bells Santa; do not pause those listings on this alone.

## 4. Incidents with unknown maker (experts: identify these shops next; never print offer ids here)
Window 2026-10-07 to 12-05 (cancel reason as recorded; all cancelled orders were refunded unfulfilled):
- flamingo-mommy-and-me-swimsuits: 1 order, 2 units, cancelled "inventory" after 102 h.
- tiered-smocked-mommy-and-me-dresses: 1 order, 2 units, "inventory" after 12 h.
- snowflake-reindeer-family-matching-onesie-pajamas: 1 order, 3 units, "inventory" after 503 h (21 days). Offer exists in its listing file but the company is not recorded.
- bamboo-garden-panda-mommy-and-me-pajamas: 1 order, 2 units, "inventory" after 109 h.
- fairy-tale-messenger-mommy-and-me-pajamas: 1 order, 3 units, "inventory" after 260 h.
- grapevine-mommy-and-me-pajamas: 1 order, 2 units, reason "customer" after 355 h (not maker).
- nautical-stripe-mommy-and-me-swimsuits: 2 units refunded after the order shipped, 2026-10-29: "Mother S out of stock", full set refunded (note text).
- blue-floral-mommy-and-me-swimsuits and father-and-son-matching-swim-trunks-elegant-blue-and-white-paisley-...: 4 units refunded 2026-11-23, note "OUT OF STOCK", 21 days after the order.
Older export 2025-04-28 to 2026-04-28 (reason not recorded; 5 cancelled unfulfilled, 1 refunded after delivery):
- Mommy and Me Matching Rainbow Stripe Jumpsuit Set: 1 unit, 2025-09-30, 5 days.
- Chic Color-Block One-Piece Swimsuit for Mother & Daughter: 2 orders, 2025-10-10, 3 days each (same product, same size: 2 incidents).
- Family Matching Rainbow Striped Sweater: 3 units, 2025-11-25, 1 day. Its 1688 offer id is in the Shopify line-item vendor field (readable by the next expert).
- Mother Daughter Flag Maxi Dress: 2026-03-03 cancel after 17 days (2 units) and 2026-03-28 refund of 2 units after fulfilment: 2 incidents on one product; the strongest unknown-maker candidate.
- Matching Floral Print Jumpsuits: 2 units, 2026-04-13, 12 days. Offer id in the line-item vendor field.
Count: 8 recent events (not counting Ho Ho Santa) and 5 older products, 13 in all, maker unknown.

## 5. The 8 cancelled orders in the recent window
All refunded in full and unfulfilled; cancel text recorded: "Order canceled". No fraud or payment flag found: every order was paid, and the card-testing pattern in PROBLEM_TRACKER is dated 2026-09-12, before this window.
| # | Date | Product handles (units) | Cancel reason recorded | Looks like |
|---|---|---|---|---|
| 1 | 2026-10-14 | flamingo-mommy-and-me-swimsuits (2) | inventory | maker/stock (unconfirmed) |
| 2 | 2026-10-25 | tiered-smocked-mommy-and-me-dresses (2) | inventory | maker/stock (unconfirmed); fast at 12 h, could be our own stock check |
| 3 | 2026-10-26 | snowflake-reindeer-family-matching-onesie-pajamas (3) | inventory | maker/stock (unconfirmed); 21 days waiting |
| 4 | 2026-11-04 | ho-ho-santa-family-matching-sweaters (3) | inventory | maker/stock (鑫盛盛, unconfirmed) |
| 5 | 2026-11-04 | ho-ho-santa-family-matching-sweaters (3) | inventory | maker/stock (鑫盛盛, unconfirmed) |
| 6 | 2026-11-11 | bamboo-garden-panda-mommy-and-me-pajamas (2) | inventory | maker/stock (unconfirmed) |
| 7 | 2026-11-12 | fairy-tale-messenger-mommy-and-me-pajamas (3) | inventory | maker/stock (unconfirmed) |
| 8 | 2026-11-16 | grapevine-mommy-and-me-pajamas (2) | customer | customer-caused |
Orders 1-7 took 12 to 503 h to cancel, so most were open waiting for a supplier answer: listings were sellable while the source could not supply. Fix to prevent them: stock-check (or a BuckyDrop quote) before activating, and set low stock on single-source designs.

## Next
1. Owner yes/no on rule 3b and on the do-not-source list. 2. Identify the 13 unknown-maker events (start with Flag Maxi Dress, Color-Block swimsuit, Flamingo). 3. Ask for the Shopify scope to read disputes, then re-run section 1. 4. Record the maker shop name in every new listing note.

## Update 2026-12-05 14:10Z (daily maker check, read-only)
Read: Shopify Admin orders, same 130 orders (2026-10-07 to 2026-12-05; no new order since 02:35Z today). Changes counted since the scorecard data cut (2026-12-05 ~00:07Z) and since this file was written (11:13Z). Ages are hours from order creation to 14:10Z. Disputes still not readable.
What changed:
- No new cancellation and no new refund for any maker (none since 2026-12-04).
- New fulfilments since the cut: senda 2 (Nordic Yoke 60 h, Red Cable Crew 67 h); unknown maker 1 (Christmas Reindeer). senda now 16 of 17 orders fulfilled, median still 64 h.
- Attribution correction: Together Heart is 红旺博凯 (TRUSTED-SUPPLIERS.md) but was missing from the scorecard. With it 红旺博凯 = 5 orders, 19 units, 4 fulfilled, median 139 h (was 149 h). Still WATCH (median over 120 h).
Paid orders still unfulfilled today (over 72 h / over 5 days = 120 h):
| Maker | Over 72 h | Over 5 d | Ages (h) | Note |
|---|---|---|---|---|
| 东莞市鑫盛盛服饰 | 3 | 2 | 219, 212, 112 (+1 at 53) | all Nordic Heart Reindeer; same maker as the 2 Ho Ho Santa "inventory" cancels after 11 and 19 days |
| 六安凡客新娘服饰 (Fanke) | 2 | 1 | 144, 75 | inside the owner's 15-day allowance |
| 北京红旺博凯商贸 | 1 | 1 | 121 | Smiley Heart |
| 深圳市诗茹梦制衣 | 1 | 0 | 110 (+1 at 19) | Rainbow Hearts |
| 东莞市森大服饰 (senda) | 1 | 0 | 86 | Nordic Yoke |
| maker unknown | 9 | 8 | 896 (partly fulfilled), 681, 316, 311, 299, 239, 192, 121, 103 | swimsuits/trunks, Watercolor Stripe maxi, Reindeer Row x2, Christmas Reindeer, Cream Heart x2 |
| Total | 17 | 12 | | 12 h order in progress not counted |
Status: no maker changes status by rule today (none changed in this file).
Decisions for CEO:
1. 鑫盛盛: 3 Nordic Heart Reindeer orders open 112-219 h. Read their BuckyDrop/1688 order state now; if the shop reports a stock-out, rule 1 makes 鑫盛盛 BLOCKED (2+ maker-caused cancels) and its 3 active products (Nordic Heart Reindeer, Jingle Bells Santa, one more) need a pause decision.
2. Unknown-maker orders at 896 h and 681 h (about 37 and 28 days) are the oldest open; identify their makers and supply state first.
3. BLOCKED makers with active products: 玺召 and 艾莉雅 have 0; the three rule-3b makers are still "not checked" (no handle-to-maker map for legacy products), so not readable today.

## Update 2026-12-06 (Experto Couples, 1688 re-reads in the pane; shop names only)
Offer pages re-read 2026-12-05/06. Prices are the adult maximum per piece shown on the page.
| Maker | Design (our listing) | Dispatch promise | Adult CNY max | Release | Note |
|---|---|---|---|---|---|
| 东莞市森大服饰 (senda) | Nordic Yoke (family + couples) | 48 h | 69 | Fall 2026 | shop 9 y, pickup 99.6% |
| 东莞市森大服饰 (senda) | Burgundy ruffle (mommy-and-me) | 48 h | 69 | Fall 2026 | unchanged |
| 东莞市森大服饰 (senda) | Navy cable / navy pearl gingham | 48 h | 75 | Fall 2026 | unchanged |
| 东莞市森大服饰 (senda) | Pom-pom star (family ACTIVE, couples DRAFT) | DELISTED | - | - | see incident below |
Incident 2026-12-06, senda, pom-pom star: the maker's offer page returns 404 on two loads; the whole senda catalog (4 pages, 39 red designs viewed) has no relisted star design. Cause: supplier delisted the design (not a cancellation, no customer order affected as of the read). Action taken: CEO set pom-pom-star-family-matching-sweaters to 0 stock; the couples draft stays DRAFT. Counts as a supply-continuity incident, not maker-caused under rule 5 (no order failed). senda stays GOOD. Rule for experts: re-read every senda source offer before a seasonal push; senda removes designs.

## Daily check 2026-12-06 14:10Z (CEO, read-only Admin; orders created since 2026-11-26; no order numbers)

- 41 paid orders in the window: 22 fulfilled, 19 open, 0 cancelled, 0 refunded.
- Fulfilled, hours from order to fulfilment: 34, 47, 48, 50, 58, 60, 64, 67, 70, 85, 88, 93, 93, 99, 99, 106, 109, 117, 123, 129, 134 (median about 88 h). At or under 48 h: 3 of 22.
- Open more than 72 h (10): nordic-heart-reindeer family sweaters 236 h and 136 h; green-stripe dad and son swim trunks 216 h; tiered-ruffle maternity gown 168 h (made to order, 10-day rule); smiley-heart family sweatshirts 145 h; cream-heart mommy-and-me cardigans 127 h; pleated-ruffle maternity gown 99 h (made to order); paisley + green tropical-leaf swim trunks 88 h; jingle-bells-santa family sweaters 77 h; plaid-reindeer family pajamas 73 h.
- Open under 72 h (9): 1 h to 59 h, normal.
- By listing, fulfilled since the last cut: nordic-yoke family 5 (48, 60, 64, 99 h and one more), cream-heart cardigans 2 (106, 134 h), rainbow-hearts pajamas 2 (70, 123 h), red-cable-crew and red-striped-cuff daddy-and-me 1 each (67, 47 h), christmas-reindeer family 1 (50 h), sky-blue-stripe 1 (34 h), together-heart 1 (129 h).
- Limit of this check: the maker side (purchase placed, maker dispatch) lives in BuckyDrop, which is signed out in the side browser, so the cause of each open order is not known here. No status changes proposed from this read alone; nordic-heart-reindeer stays at 0 stock (set 2026-12-06 06:16Z).

## Update 2026-12-06 ~16:45Z (Experto Daddy & Me, 1688 turn in the side pane; shop names only)
- 湖州托马拓制衣厂: shop gone (company search 2026-11-26 found no shop; its only known offer is 404). Status stays GOOD (history) but there is nothing to read; treat as unavailable.
- 广州衣林服饰实力工厂: not findable by company search on 2026-12-06; the search returns only 衣林商贸(广州) (Avoid list, a different company). Treat as unavailable until its shop page is found another way.
- 绍兴市越城区涟可服装厂: newest list read; 2026 dad shirt + heart shirt + romper set promises 15 days (fails 48 h). No change of status.
- New lead, never used: 合肥 wild wolf charm garment (Hefei, Anhui): 13 years, five-star, 48 h shipping, 24 h/48 h pickup 100%, quality 99.9%. UNPROVEN (2026-12-06). Not built: waits for Frank's yes on maker photos. Fits Daddy & Me, Family and Couples.
- Correction 2026-12-06 (CEO, from Siblings): the line above is wrong on "never used". 合肥野狼魅力 is the same maker as the 合肥野狼魅力制衣 row in section 1: 1 order, 4 units, median 83 h against a 48 h promise. Status UNPROVEN with a slow first order; no build planned (CEO 2026-12-06).
