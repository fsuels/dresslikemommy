# Vendor scorecard (read-only), built 2026-12-04 for the 2026-12-05 sourcing turns

Method and limits:
1. Orders: Shopify Admin read-only, 130 orders 2026-10-06 to 2026-12-04 (the app token only sees the last ~60 days, so "90 days" = this window; 8 cancelled orders are excluded from sales). Older orders: only the repo export of 2025-04-28 to 2026-04-28 (83 valid orders, line items, no fulfilment times). 2019-2024 and 2026-04-29 to 2026-10-05 are NOT available (no read_all_orders scope).
2. Maker identity: every Shopify `vendor` and line-item `vendor` is the generic store name, so it cannot identify a maker. Only method that works: product handle -> offer in listing/recipe files -> shop name found in the offer's own evidence folder or in TRUSTED-SUPPLIERS.md. Gown makers by evidence folder (Fanke = 六安凡客新娘服饰). Two handles with several names in the folder were resolved by TRUSTED-SUPPLIERS.md (plaid-reindeer to 赛美人, smiley-heart to 红旺博凯): medium confidence.
3. Time to fulfil = first fulfilment createdAt minus order createdAt, per order (an order with two makers counts for both). It is the date the store marked it fulfilled, not the physical pickup, so it may add BuckyDrop lag. 48/72 h shares use orders older than 72 h; unfulfilled count as late.
4. Cost = Shopify unit cost on file (100% of sold lines). Freight is not stored separately (cost looks landed, about 47% of price, but I cannot prove it), so "margin" = 1 - cost/price, before payment fees and ads. Refund rate = refunded units / units.
5. Samples are tiny (122 orders). Under 5 units = "muestra pequeña", capped at B. Nothing here is statistically firm.

## 1. Last 60-90 days (live orders): totals
122 orders, 346 units, $12,494.55. Maker identified for 42% of revenue ($5,266); 58% ($7,228, 56 of 78 sold products) has no maker in the repo. 8 of 130 orders (6%) were cancelled and refunded, all on products with unknown maker, all unfulfilled. Refunded units after fulfilment: 6 (all unknown maker).

## 2. Per maker (live window)
| Maker | Category sold | Active products now | Units | Rev USD | Orders | Refunded u. (rate) | Median h to fulfil | Cost share | Margin |
|---|---|---|---|---|---|---|---|---|---|
| 东莞市森大服饰 (senda) | family-matching, daddy-and-me | 12 | 57 | 2,427.87 | 17 | 0 (0%) | 64.4 | 51.1% | 48.9% |
| 六安凡客新娘服饰 (Fanke) | maternity | 16 | 5 | 658.44 | 5 | 0 (0%) | 156.4 | 46.0% | 54.0% |
| 广州市赛美人制衣 (smr) | family-matching pajamas | 11 | 16 | 569.01 | 7 | 0 (0%) | 89.0 | 48.8% | 51.2% |
| 北京红旺博凯商贸 | family-matching sweatshirts | 6 | 14 | 470.29 | 4 | 0 (0%) | 149.2 | 47.8% | 52.2% |
| 深圳市斯蒂琪电子商务 | family-matching sweatshirts | 2 | 9 | 375.01 | 3 | 0 (0%) | 129.3 | 44.3% | 55.7% |
| 深圳市诗茹梦制衣 | mommy-and-me pajamas | 5 | 8 | 314.65 | 5 | 0 (0%) | 69.7 | 47.7% | 52.3% |
| 东莞市辰承服饰 | family-matching | 2 | 4 | 166.14 | 1 | 0 | 206.2 | 42.1% | 57.9% |
| 合肥野狼魅力制衣 | family-matching | 1 | 4 | 135.99 | 1 | 0 | 82.7 | 44.1% | 55.9% |
| 曹县弯月服饰 | maternity | 3 | 2 | 99.98 | 1 | 0 | 95.7 | 47.9% | 52.1% |
| 曹县孕味研发服装厂 | maternity | 2 | 1 | 48.99 | 1 | 0 | 61.5 | 47.7% | 52.3% |
| (maker unknown, 56 products) | all categories | n/a | 226 | 7,228.18 | 79 | 6 (2.7%) | 94.1 | 46.9% | 53.1% |

## 3. Top 15 products by revenue (live window)
| # | Product handle | Maker | Units | Rev USD | Orders |
|---|---|---|---|---|---|
| 1 | nordic-yoke-family-matching-sweaters | senda | 40 | 1,712 | 10 |
| 2 | christmas-reindeer-family-matching-sweaters | UNKNOWN | 32 | 1,050 | 9 |
| 3 | nordic-heart-reindeer-family-matching-sweaters | UNKNOWN | 15 | 549 | 4 |
| 4 | tropical-palm-floral-family-matching-shirt-and-dress-set | UNKNOWN | 12 | 384 | 4 |
| 5 | santa-and-friends-family-matching-sweatshirts | 斯蒂琪 | 9 | 375 | 3 |
| 6 | burgundy-trim-crew-daddy-and-me-sweaters | senda | 9 | 371 | 4 |
| 7 | cream-heart-mommy-and-me-cardigans | UNKNOWN | 12 | 366 | 6 |
| 8 | vintage-cottage-floral-mommy-and-me-pajama-set | UNKNOWN | 6 | 339 | 3 |
| 9 | plaid-reindeer-family-matching-pajamas | 赛美人 (medium) | 9 | 333 | 4 |
| 10 | smiley-heart-family-matching-sweatshirts | 红旺博凯 (medium) | 7 | 242 | 2 |
| 11 | rainbow-hearts-mommy-and-me-pajamas | 诗茹梦 | 6 | 240 | 3 |
| 12 | matching-dad-and-son-green-stripe-swim-trunks-beach-shorts | UNKNOWN | 9 | 236 | 4 |
| 13 | little-heart-family-matching-sweatshirts | 红旺博凯 | 7 | 228 | 2 |
| 14 | jingle-bells-santa-family-matching-sweaters | UNKNOWN | 6 | 226 | 3 |
| 15 | autumn-woodland-bunny-mommy-and-me-pajamas | UNKNOWN | 6 | 221 | 3 |

Sold with unknown maker: 56 products. Largest: items 2, 3, 4, 7, 8, 12, 14, 15 above (all made in the 2026-09-25 curl-era listings whose shop name was not recorded). Re-source by reading the maker from the Shopify admin source field or the private round notes before the next re-order. Top unknown revenue: $1,050 (reindeer), $549 (nordic heart), $384, $366.

## 4. Ranking
Rule: A = sells + median fulfilment <= 48 h + low refunds. No maker reaches A: the best median is 61-64 h and only senda has any order inside 48 h (4 of 14).
| Class | Makers | Reason |
|---|---|---|
| A | none | no median within 48 h |
| B (9 sells, problem noted) | senda (57 u, 17 orders: 64 h median, 29% within 48 h, 0 refunds; best of all) | slower than 48 h |
| B | 诗茹梦 (8 u, 5 orders, 70 h, 0 refunds) | slower than 48 h; 2 of 4 eligible orders still unfulfilled |
| B | 赛美人 (16 u, 7 orders, 89 h) | its page promises 7 days; 0 orders inside 48 h |
| B | 红旺博凯 (14 u, 4 orders, 149 h; 1 order took 358 h) | fails 48 h pickup (TRUSTED-SUPPLIERS owner exception); 4 orders only |
| B | 斯蒂琪 (9 u, 3 orders, 129 h; one order 357 h) | 15-day promise; 3 orders only |
| B | Fanke (5 u, 5 orders, 156 h) | made to order, owner allows 15 days; 2 of 5 orders not yet fulfilled |
| B, muestra pequeña | 辰承 (4 u, 206 h), 野狼魅力 (4 u, 83 h), 曹县弯月 (2 u, 96 h), 曹县孕味 (1 u, 61 h) | under 5 units |
| C (no sales in window) | 广州佐雅服装 (9 products, none active), 娅罗娜服饰 (1 product, none active), 苏州富恩娜商贸 (2 active gowns, 0 sold) | no sales |
| UNKNOWN | 56 sold products, 58% of revenue | maker not in repo |

Count: A 0, B 10 (4 of them muestra pequeña), C 3, UNKNOWN 1 bucket (56 products).

## 5. By year
Only two years exist in the data (see limit 1). Year 2026 = repo export Jan to 28 Apr plus live 6 Oct to 4 Dec; 29 Apr to 5 Oct 2026 is missing. 2025 = 28 Apr to 31 Dec (partial). 2019-2024: NOT MEASURABLE (peak year 2020 at about $117k is in the owner memory only, no order lines in reach).
Maker identity by year: 2025 is 100% unidentified (old products are not in the repo recipes, vendor field is generic). Maker identified by repo mapping: 2026 35% of revenue; all-time 28%. No revenue sits in deleted products (all line items still link to a product).
| Year | Maker | Orders | Units | Rev USD | Refunded u. | Share of year |
|---|---|---|---|---|---|---|
| 2025 | (unidentified, all makers) | 42 | 156 | 3,396 | 0 | 100% |
| 2026 | (unidentified) | 120 | 348 | 9,886 | 8 (2.3%) | 65.2% |
| 2026 | senda | 17 | 57 | 2,428 | 0 | 16.0% |
| 2026 | Fanke | 5 | 5 | 658 | 0 | 4.3% |
| 2026 | 赛美人 | 7 | 16 | 569 | 0 | 3.8% |
| 2026 | 红旺博凯 | 4 | 14 | 470 | 0 | 3.1% |
| 2026 | 斯蒂琪 | 3 | 9 | 375 | 0 | 2.5% |
| 2026 | 诗茹梦 | 5 | 8 | 315 | 0 | 2.1% |
| 2026 | 辰承 | 1 | 4 | 166 | 0 | 1.1% |
| 2026 | 野狼魅力 | 1 | 4 | 136 | 0 | 0.9% |
| 2026 | 曹县弯月 | 1 | 2 | 100 | 0 | 0.7% |
All-time (2025-04-28 to 2026-12-04, with the gap): total $18,549, 162 orders per unidentified bucket.
| Maker | Orders | Units | Rev USD | Refunded u. | Share | Active products today |
|---|---|---|---|---|---|---|
| (unidentified) | 162 | 504 | 13,283 | 8 (1.6%) | 71.6% | n/a |
| senda | 17 | 57 | 2,428 | 0 | 13.1% | 12 |
| Fanke | 5 | 5 | 658 | 0 | 3.5% | 16 |
| 赛美人 | 7 | 16 | 569 | 0 | 3.1% | 11 |
| 红旺博凯 | 4 | 14 | 470 | 0 | 2.5% | 6 |
| 斯蒂琪 | 3 | 9 | 375 | 0 | 2.0% | 2 |
| 诗茹梦 | 5 | 8 | 315 | 0 | 1.7% | 5 |
Every maker above still has active products. Makers of the older unidentified products (2025 sales) cannot be said to be active or gone. One known gone: 广州玺召服饰 (every offer 404 since 2026-09-27, per TRUSTED-SUPPLIERS.md); its earlier sales cannot be sized here.

## 6. Reliability (2025-2026; only 2026-10-06 onward has fulfilment times)
Minimum 5 orders to rank. 2025 reliability: NOT MEASURABLE (export has no fulfilment data).
| Maker | Orders | <=48 h | <=72 h | Median h | P90 h | Refund rate | Cancelled share |
|---|---|---|---|---|---|---|---|
| 诗茹梦 | 5 | 0% (0/4) | 50% (2/4) | 69.7 | 74.2 | 0% | 0% |
| senda | 17 | 29% (4/14) | 64% (9/14) | 64.4 | 131.5 | 0% | 0% |
| 赛美人 | 7 | 0% (0/6) | 33% (2/6) | 89.0 | 137.6 | 0% | 0% |
| Fanke | 5 | 0% (0/4) | 0% | 156.4 | 273.8 | 0% | 0% |
| (unknown makers) | 87 | 8% (6/74) | 16% (12/74) | 94.1 | 179.0 | 2.7% | 9.2% (8) |
Below 5 orders, not ranked: 红旺博凯 (4 orders, median 149 h), 斯蒂琪 (3, 129 h), 辰承 (1), 野狼魅力 (1), 曹县弯月 (1), 曹县孕味 (1). Best on time: senda, then 诗茹梦. Worst problem: shop-wide, the median order takes 3-4 days to be marked fulfilled (owner rule is 24-48 h); 8 of 130 orders were cancelled and refunded before shipping.

## 7. Always watch (new releases every sourcing turn)
1. 东莞市森大服饰 (senda): family-matching + daddy-and-me; 57 u, $2,428, 29% within 48 h, 0 refunds, margin 49%. Best seller and best on time.
2. 北京红旺博凯商贸: family-matching; 14 u, $470, 0 refunds, margin 52%, slow (149 h): watch for releases but check the owner exception.
3. 广州市赛美人制衣 (smr): family-matching pajamas; 16 u, $569, 0 refunds, margin 51%, 89 h.
4. 深圳市诗茹梦制衣: mommy-and-me pajamas; 8 u, $315, 0 refunds, margin 52%, 70 h, fastest after senda.
5. 深圳市斯蒂琪电子商务: family-matching sweatshirts; 9 u, $375, margin 56%, 129 h (3 orders only).
6. 六安凡客新娘服饰 (Fanke): maternity; 5 u, $658 (highest value per unit), margin 54%, made to order 156 h (allowed up to 15 d).
7. 合肥野狼魅力制衣: family-matching; muestra pequeña (4 u, 83 h, margin 56%) but TRUSTED-SUPPLIERS lists 48 h shipping: test with a second design.
Not covered: daddy-and-me beyond senda, couples (no sales) and siblings (TYG Kids: no sold product mapped to it in this window).

## Next
Record the maker name inside each new listing's private sourcing note, so the next scorecard covers more than 42% of revenue; for the 8 unknown top products, read the maker from the private round notes before any re-order.
