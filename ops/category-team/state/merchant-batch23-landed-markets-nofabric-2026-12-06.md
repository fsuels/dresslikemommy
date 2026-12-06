# Merchant batch 2026-12-06 (night): landed % by market for top sellers; the 97 listings with no fabric

Read-only. No Shopify, Merchant or theme writes. Sources:
- Shopify Admin: today's variant prices and the price lists.
- Listing files in the repo: vendor unit costs in CNY.
- BuckyDrop public fee calculator (no login), read 2026-12-06. These are **calculator readings, not account quotes.**
- Shopify Admin: shopify.fabric and English descriptions for all 357 active listings.

## 1. Landed % at today's prices, by market (for Frank's January price review)

**Method (standing):**
- landed = (CNY unit + ¥8 domestic + freight + ¥13.5 services) / 6.6459
- Fees 2.9% + $0.30; refunds 3.7%.
- Gate: landed ≤50% and net ≥35%.
- Market price = US price × the market's price-list adjustment:
  - UK, Germany and France: +15%.
  - Australia: +20%.
  - US, Canada and Mexico: 0%. Mexico is in the International list; Canada has no list.

**Freight (calculator reading):**
- Parcel: 500 g, 30x25x5 cm, 1 item, clothing, from the BuckyDrop warehouse.

| Market | Line | Days | Freight |
|---|---|---|---|
| US | YunExpress clothing Registered Air Mail | 7–14 | ¥80.88 |
| Canada | same | 14–24 | ¥68.00 |
| UK | same | 7–14 | ¥58.83 |
| Germany | same | 14–21 | ¥109.23 |
| France | same | 14–21 | ¥104.50 |
| Australia | EUB (no YunExpress line offered) | 15–25 | ¥66.00 |
| Mexico | YunExpress Air Cargo (General) | 7–14 | ¥76.15 |

**Results:** worst case for each listing, landed % / net %. "Worst case" pairs the cheapest variant price with the highest vendor cost in its role. **Bold** = passes the 50% landed gate.

| Listing | US | CA | UK | DE | FR | AU | MX |
|---|---|---|---|---|---|---|---|
| plaid-reindeer | 59/33 | 53/39 | **43/50** | 63/30 | 61/32 | **44/49** | 57/36 |
| santa-and-friends | 62/31 | 56/37 | **45/48** | 65/28 | 63/30 | **46/47** | 60/33 |
| rainbow-hearts | 61/31 | 56/37 | **45/48** | 64/29 | 62/31 | **46/47** | 59/33 |
| nordic-yoke | 61/31 | 56/37 | **46/47** | 63/30 | 61/31 | **46/47** | 59/33 |
| burgundy-trim-crew | 62/31 | 56/36 | **46/47** | 64/29 | 62/31 | **46/46** | 60/33 |
| smiley-heart | 68/25 | 61/31 | **49/44** | 72/21 | 70/23 | **50/43** | 65/27 |
| nordic-heart-reindeer | 67/26 | 61/31 | **50/43** | 68/24 | 67/26 | **50/42** | 65/28 |
| jingle-bells-santa | 67/26 | 61/31 | **50/43** | 68/24 | 67/26 | **50/42** | 65/28 |
| reindeer-row | 67/26 | 61/31 | **50/43** | 68/24 | 67/26 | **50/42** | 65/28 |
| sky-blue-stripe | 68/24 | 62/31 | **50/43** | 71/21 | 69/23 | 51/42 | 66/27 |
| christmas-reindeer | 69/23 | 63/29 | 51/41 | 72/21 | 70/23 | 52/41 | 67/25 |
| little-heart | 70/22 | 63/29 | 51/42 | 75/17 | 73/20 | 52/41 | 68/24 |
| cream-heart (cost source uncertain) | 86/6 | 78/14 | 63/29 | 89/3 | 87/5 | 64/28 | 83/9 |
| **Over 50% landed (of 13)** | **13** | **13** | **3** | **13** | **13** | **4** | **13** |

Figures are rounded to whole percent. Cells showing 50 are counted as passing, but they sit within half a point of the gate either way, so treat them as borderline.

**Reading:**
- **Mexico isn't the outlier.**
  - Under the standing method, the US, Canada, Germany, France and Mexico are all above 50% landed for every costed top seller.
  - The UK and Australia mostly pass, because their price lists add 15–20% and their freight is cheaper.
  - Germany and France are the worst markets: freight is ¥105–109, and the +15% doesn't cover it.
- **Net margin** is under the 35% gate in the US, DE, FR and MX for all 13. Canada sits at 29–39%.
- **cream-heart is far off in every market:** 63–89% landed at US$24.99 / 32.99. Its cost source is uncertain, so it needs a cost check before any price talk.

**Correction to batch 22 (Mexico):**
- Batch 22 used FX 7.11, ¥5 domestic and no refund allowance. That is less conservative than the standing method.
- Under the standing method Mexico is worse. Example: plaid-reindeer, MX 57% landed / 36% net.
- The batch 22 conclusion stands: Mexico isn't winnable on price.

**Caveats (read these before it goes to Frank):**
1. **Weight.** Every market uses one 500 g parcel. Tees and sweatshirts likely weigh less, so these rows probably overstate freight for them. Heavy knits may weigh more.
2. **Worst-case pairing.** A sale mixes roles and sizes, so the average landed % is lower than shown.
3. **Not account quotes.** These are public-calculator readings from today; BuckyDrop account rates and current promos may differ.
4. **Top 20 by clicks, but only 13 have a cost on file.**
   - No cost in the repo for: tropical-palm, green-stripe swim trunks, tropical-meadow, vintage-cottage, autumn-woodland, together-heart.
   - ho-ho-santa is ARCHIVED and was left out.

**Before Frank sees it:** Calidad or the owning expert should take each listing's chargeable weight from its activation packet and rerun the US row. If the US still shows 55–70% landed, the January review is about the US price level, not Mexico.

## 2. The 97 active listings with no shopify.fabric

| Product type | Listings | Material stated in English description |
|---|---|---|
| Matching Family Sets | 32 | 2* |
| Swimwear | 18 | 0 |
| Matching Family Tops | 12 | 0 |
| Dresses | 10 | 0 |
| Matching Family Dresses | 7 | 0 |
| Matching Family Sweaters | 6 | 0 |
| Sets | 5 | 0 |
| Sweaters | 2 | 0 |
| Family Matching Sweatshirts | 2 | **2** |
| Pajamas | 1 | 0 |
| Skirts | 1 | 0 |
| Mommy and Me Sweaters | 1 | 0 |
| **Total** | **97** | **2 real fibre statements** |

**By owner:**
- Mommy & Me: 39.
- Daddy & Me: 11, mostly swim trunks plus the striped cardigans.
- Family Matching: 47.

**Material in the English description, checked in context:**
- Can be filled from the description as written:
  - sky-blue-stripe sweatshirts (Family Matching): "54% cotton / 46% polyester". That's a blend, so the full blend goes in, and Google will show no material. Truth first.
  - doodle-christmas-tree sweatshirts (Family Matching): "61% cotton / 39% polyester". Same: full blend.
- \*Not fillable from the description:
  - ivory-linen and terracotta-tile sets say "**linen-look** woven". That's an appearance, not a fibre. Writing "Linen" would be false. The real fibre must come from the vendor sheet.
  - sunlit-floral mentions linen only as a styling tip ("pair with … linen pants"). No fibre is stated.
- **The other 95** state no fibre in English. Owners must take the fibre from the vendor sheet in the listing file, or the 1688 offer's 面料/成分 line. Examples: the cream-heart cardigans, most swimsuits and maxi dresses, beach sets, and the cable-knit and heart sweaters.

**Note:** filling shopify.fabric on a live listing is a product-data write by the owning expert. The CEO ruling holds: the real fibre, the full blend if it's a blend, and never a single "main" fibre that misstates it.

## Recommendation
1. **For Frank's January review:** present this as "landed cost is over 50% in five of seven markets at 500 g calculator freight." Do that only after the weight rerun above, because weight is the biggest unknown.
2. **Fabric:** Family Matching fills the 2 sweatshirt blends from their own descriptions now. All other owners take fibres from their vendor sheets. No one writes "Linen" for "linen-look".
3. **Next:** the title test read at 2026-12-07 03:30Z.
