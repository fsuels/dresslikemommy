# Daddy & Me: senda sweater weights and landed cost, evidence for Frank (2026-12-06, Experto Daddy & Me)

Status: **evidence only. Nothing changed.** No weights or prices were touched. On 2026-12-06 the CEO put weights on live listings under Frank's pending yes,. No source ids or links here.

## Inputs
- **Shopify today:** weight 0 g on every variant of all 5 listings (76 variants), so the feed sends shipping weight 0.
- **Maker's declared weight:** 500 g. This is the weight attribute on senda knit offers, as recorded in the couples activation packets for the same senda knits (`red-cable-crew-couples-sweaters-activation-packet.json`, `red-striped-cuff-couples-sweaters-activation-packet.json`: weight_g 500, "maker attribute on senda knit offers (round 2026-11-26)"). It is one value per offer; the maker declares no per-size weight, so 500 g applies to every size. That flatters small child sizes and may understate 3XL–4XL. The couples packets also show the effect of 600 g and 700 g.
- **Unit cost (CNY):** the maximum per role from each Daddy listing file ("Child up to ¥…; Father up to ¥…"). Per-size costs are not recorded, so the child rows are a worst case.
- **Freight:** CNY 80.88 for 500 g to the US. This is a **calculator reading** (BuckyDrop public Shipping Fee Calculator, no login, read 2026-12-06T00:24Z, as cited in the couples packets), not an invoice. A fresh quote under 72 h is needed before any change.
- **Standard formula** (`ops/scripts/price_floor_check.py`):
  - landed = (unit + domestic 7.8 + freight + services 13.5) / FX 6.6459, each part rounded;
  - net = price − landed − (2.9% + 0.30) − 3.7% refunds;
  - targets: landed ≤ 50% of price, net ≥ 35%.

## Result per listing and size
| Listing | Sizes | Weight now | Declared weight | Unit CNY | Price | Landed USD | Landed % | Net % | Over 50%? | Lowest passing price (same inputs) |
|---|---|---|---|---|---|---|---|---|---|---|
| burgundy-trim-crew-daddy-and-me-sweaters | Child 6-12 Months – Child 13-14 Years (9) | 0 g | 500 g | 49 | 36.99 | 22.74 | 61.5% | 31.1% | yes, every size | 45.99 |
| burgundy-trim-crew-daddy-and-me-sweaters | Father S – Father 4XL (7) | 0 g | 500 g | 63 | 47.99 | 24.85 | 51.8% | 41.0% | yes, every size | 49.99 |
| charcoal-layered-daddy-and-me-sweaters | Child 6-12 Months – Child 13-14 Years (9) | 0 g | 500 g | 52 | 37.99 | 23.19 | 61.0% | 31.6% | yes, every size | 46.99 |
| charcoal-layered-daddy-and-me-sweaters | Father S – Father 4XL (7) | 0 g | 500 g | 66 | 48.99 | 25.30 | 51.6% | 41.2% | yes, every size | 50.99 |
| navy-cable-crew-daddy-and-me-sweaters | Child 6-12 Months – Child 13-14 Years (9) | 0 g | 500 g | 52 | 37.99 | 23.19 | 61.0% | 31.6% | yes, every size | 46.99 |
| navy-cable-crew-daddy-and-me-sweaters | Father S – Father 4XL (7) | 0 g | 500 g | 68 | 49.99 | 25.60 | 51.2% | 41.6% | yes, every size | 51.99 |
| red-cable-crew-daddy-and-me-sweaters | Child 6-12 Months – Child 13-14 Years (9) | 0 g | 500 g | 51 | 37.99 | 23.04 | 60.6% | 32.0% | yes, every size | 46.99 |
| red-cable-crew-daddy-and-me-sweaters | Father S – Father 4XL (7) | 0 g | 500 g | 66 | 48.99 | 25.30 | 51.6% | 41.2% | yes, every size | 50.99 |
| red-striped-cuff-daddy-and-me-sweaters | Child 6-12 Months – Child 13-14 Years (9) | 0 g | 500 g | 45 | 35.99 | 22.14 | 61.5% | 31.1% | yes, every size | 44.99 |
| red-striped-cuff-daddy-and-me-sweaters | Father S – Father 4XL (7) | 0 g | 500 g | 63 | 47.99 | 24.85 | 51.8% | 41.0% | yes, every size | 49.99 |

## Reading
- At the maker's declared 500 g, **all 76 variants are over 50% landed**: child sizes 60.6–61.5%, father sizes 51.2–51.8%.
- Child sizes also **miss the 35% net target** (31.1–32.0%). Father sizes pass on net (41.0–41.6%).
- The lowest passing price uses exactly these inputs (`price_floor_check.minimum_price`). It is not a recommendation to reprice: prices are Frank's call, and the same senda offers already sell (burgundy-trim 9 units since 2026-10-01).
- Why the gap: these listings were priced on 2026-09-27 with cost set at 50% of price, before the landed-freight formula existed.

## What Frank's yes would cover (one step each)
1. Set the weight to 500 g on the 76 variants, from the maker's declared attribute; same fix and receipt format as Red Heart (`daddy-red-heart-draft/weight-500g.json`).
2. Separate decision: re-price or keep. If re-pricing, first take a fresh 500 g quote and re-run `price_floor_check.py`.
