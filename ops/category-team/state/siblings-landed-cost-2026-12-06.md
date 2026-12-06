# Siblings landed cost, 9 active listings (Experto Siblings, 2026-12-06; for the January price review)

Read only: no price or weight changed. Costs, weights and offer ids stay in the private notes (~/.config/dresslikemommy/sourcing/notes/siblings-landed-cost-2026-12-06.md). Live US prices read from Admin on 2026-12-06.

- Rule (CONTINUOUS-EXPANSION-WORKFLOW.md section 6): landed <= 50% of price, net >= 35%, single-item order.
- F = price formula in ops/sourcing/autosource.py (fx 7.11, built-in freight curve).
- Q = activation-packet basis (fx 6.6459, domestic CNY 8, BuckyDrop YunExpress US freight quote, services CNY 13.5). Q reproduces the packets (burgundy 47.3%, red-diamond 47.4%); it is the stricter one.
- Net = 1 - landed% - payment fee 2.9% - USD 0.30/price - refunds 3.7% (definition of price-check-2026-12-04.md; no marketing, paid ended).
- Weight: "declared" = the maker's offer page states it; "ASSUMED" = not on record.

| Listing | Size | Weight | F landed | F net | Q landed | Q net | Pass |
|---|---|---|---|---|---|---|---|
| burgundy-heart-knit-siblings-matching-sweaters | Child 1-2 Years | declared | 40.3% | 52.5% | 47.3% | 45.6% | yes |
| burgundy-heart-knit-siblings-matching-sweaters | Child 11-12 Years | declared | 40.3% | 52.5% | 47.3% | 45.6% | yes |
| red-diamond-knit-siblings-matching-sweaters | Child 1-2 Years | ASSUMED | 41.1% | 51.5% | 47.4% | 45.3% | yes, if the weight holds |
| red-diamond-knit-siblings-matching-sweaters | Child 11-12 Years | ASSUMED | 41.1% | 51.5% | 47.4% | 45.3% | yes, if the weight holds |
| cable-knit-siblings-matching-sweaters | Child 1-2 Years | declared | 36.9% | 55.7% | 45.3% | 47.3% | yes |
| cable-knit-siblings-matching-sweaters | Child 13-14 Years | declared | 41.8% | 50.8% | 48.3% | 44.3% | yes |
| navy-raglan-siblings-matching-sweatshirts | Child 1-2 Years | declared (low for fleece) | 38.6% | 54.0% | 45.3% | 47.2% | yes |
| navy-raglan-siblings-matching-sweatshirts | Child 11-12 Years | declared (low for fleece) | 38.6% | 54.0% | 45.3% | 47.2% | yes |
| pumpkin-patch-siblings-matching-sweaters | Child 2 Years | declared | 41.7% | 51.0% | 49.3% | 43.3% | yes (tightest) |
| pumpkin-patch-siblings-matching-sweaters | Child 7-8 Years | declared | 41.3% | 51.4% | 48.9% | 43.8% | yes |
| cozy-fleece-siblings-matching-pajamas | Child 2 Years | declared | 41.3% | 51.4% | 48.6% | 44.1% | yes |
| cozy-fleece-siblings-matching-pajamas | Child 15-16 Years | declared (one figure for all sizes) | 35.2% | 57.7% | 41.0% | 51.9% | yes |
| teddy-bear-siblings-christmas-sweaters | Child 2 Years / 7-8 Years | ASSUMED | n/r | n/r | n/r | n/r | unknown |
| nordic-hearts-siblings-christmas-sweaters | Child 2 Years / 7-8 Years | ASSUMED | n/r | n/r | n/r | n/r | unknown |
| red-truck-siblings-christmas-sweaters | Child 2 Years / 7-8 Years | ASSUMED | n/r | n/r | n/r | n/r | unknown |

Notes for January:
- 6 of 9 pass both bases at every size read. Tightest: pumpkin-patch Child 2 Years, Q 49.3%.
- red-diamond depends on an assumed weight: on the Q basis it stays under 50% only up to about 356 g; a 500 g knit would be about 55% (fail). Read its kids gram weight on the offer (TURN step 1).
- navy-raglan: the declared weight is low for a fleece sweatshirt; at 300 g it is still F 41.8% / Q 48.3%, pass.
- cozy-fleece: one pack weight for every size; at 600 g the largest size is still a pass.
- Christmas trio (27.99, frozen until the 2026-12-20 readout): no unit cost or weight on record (as in price-check-2026-12-04.md). On the Q basis a 300 g kids knit at 27.99 passes only at a unit cost far below every kids knit costed above (break-even in the private notes), so the trio is the January price-review risk. Read cost + gram weight on the 3 source offers in the next 1688 TURN, then decide price after 12-20.
