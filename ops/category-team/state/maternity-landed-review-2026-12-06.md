# Maternity landed cost review for the January price review (2026-12-06)

Owner: Experto Maternity. Read-only analysis: no price, weight or listing was changed.
Costs, offer ids and freight inputs are private (~/.config/dresslikemommy/sourcing-private/maternity-landed-2026-12-06.md).

## Method
- Same model as `ops/scripts/price_floor_check.py`: landed = product cost (highest SKU cost of the listing) + domestic freight + YunExpress US clothing freight for the declared weight + BuckyDrop services, at 6.6459 CNY/USD. Fees 2.9% + $0.30, refunds 3.7%.
- Target: landed ≤ 50% of price and net ≥ 35%. Price = lowest live variant price (one price per listing except the cream set).
- Weight = the offer's declared weight in the recipe (offer attribute or pack info). None is a measured parcel weight.
- "Landed % if heavier": gowns at 1,500 g, sets +200 g. Tulle gowns with long trains are where the declared 1,000 g is least trustworthy.

## Result
- **8 of 31 meet both targets** (all built with a current freight quote, landed 48.7–49.0%).
- **23 miss the landed target** at 53.3–55.5%. Net stays ≥ 37% on all of them, so they are profitable but above the 50% line. Cause: they were priced with the older freight model (lower freight, CNY 7.11), which today's quote overtakes.
- Cream set: 3-piece $65.99 is 54.9% / 38.0%; with hat $76.99 is 53.9% / 39.1%.
- If real gown weight is 1.5 kg, every gown is above 52%, including the 8 that pass today.

| Listing | Lowest live price | Landed % | Net % | Meets ≤50/≥35 | Lowest .99 price that meets | Weight basis | Landed % if heavier (g) |
|---|---|---|---|---|---|---|---|
| ivory-pleated-off-shoulder-rosette-maternity-photoshoot-dress | $48.99 | 55.5 | 37.3 | NO | $54.99 | declared 600 g | 60.9 (800 g) |
| chocolate-bandeau-draped-skirt-maternity-photoshoot-set | $50.99 | 54.9 | 37.9 | NO | $55.99 | declared 600 g | 60.0 (800 g) |
| cream-sheer-top-bustier-skirt-maternity-photoshoot-set | $65.99 | 54.9 | 38.0 | NO | $72.99 | declared 600 g | 58.9 (800 g) |
| ivory-floral-lace-top-tiered-ruffle-skirt-maternity-photoshoot-set | $48.99 | 54.6 | 38.2 | NO | $53.99 | declared 400 g; recipe uses 400 g, offer says 300 g | 60.2 (600 g) |
| white-lace-halter-crop-top-flowing-skirt-maternity-photoshoot-set | $58.99 | 54.3 | 38.6 | NO | $64.99 | declared 400 g; recipe uses 400 g, offer says 300 g | 58.9 (600 g) |
| dotted-tulle-off-shoulder-maternity-gown | $107.99 | 53.7 | 39.4 | NO | $116.99 | declared 1000 g (tulle: real weight risk) | 59.8 (1500 g) |
| bloom-puff-sleeve-fishtail-maternity-gown | $134.99 | 53.6 | 39.6 | NO | $144.99 | declared 1000 g | 58.4 (1500 g) |
| feather-trim-deep-v-maternity-robe-gown | $121.99 | 53.6 | 39.5 | NO | $130.99 | declared 1000 g | 59.0 (1500 g) |
| ruffle-slit-off-shoulder-maternity-gown | $113.99 | 53.6 | 39.6 | NO | $122.99 | declared 1000 g (tulle: real weight risk) | 59.3 (1500 g) |
| off-shoulder-sheer-tiered-ruffle-maternity-robe-gown | $130.99 | 53.5 | 39.7 | NO | $140.99 | declared 1000 g (tulle: real weight risk) | 58.5 (1500 g) |
| ruffle-trim-v-neck-tiered-train-maternity-gown | $147.99 | 53.5 | 39.7 | NO | $158.99 | declared 1000 g (tulle: real weight risk) | 57.9 (1500 g) |
| strapless-ruffle-tulle-mermaid-maternity-gown | $130.99 | 53.5 | 39.7 | NO | $140.99 | declared 1000 g (tulle: real weight risk) | 58.5 (1500 g) |
| tiered-tulle-sweetheart-sheer-waist-maternity-gown | $130.99 | 53.5 | 39.7 | NO | $140.99 | declared 1000 g (tulle: real weight risk) | 58.5 (1500 g) |
| deep-v-tiered-ruffle-tulle-maternity-gown | $136.99 | 53.4 | 39.8 | NO | $146.99 | declared 1000 g (tulle: real weight risk) | 58.1 (1500 g) |
| lavender-halter-mesh-maternity-gown | $136.99 | 53.4 | 39.8 | NO | $146.99 | declared 800 g | 60.1 (1500 g) |
| organza-puff-sleeve-off-shoulder-maternity-gown | $124.99 | 53.4 | 39.7 | NO | $133.99 | declared 1000 g (tulle: real weight risk) | 58.7 (1500 g) |
| ruffled-tulle-off-shoulder-maternity-gown | $140.99 | 53.4 | 39.7 | NO | $150.99 | declared 1000 g (tulle: real weight risk) | 58.1 (1500 g) |
| sheer-tulle-ruffle-collar-maternity-gown | $150.99 | 53.4 | 39.8 | NO | $161.99 | declared 1000 g (tulle: real weight risk) | 57.7 (1500 g) |
| tiered-ruffle-tulle-off-shoulder-maternity-gown | $133.99 | 53.4 | 39.7 | NO | $143.99 | declared 1000 g (tulle: real weight risk) | 58.3 (1500 g) |
| cloud-sleeve-ruffle-tulle-slit-maternity-gown | $139.99 | 53.3 | 39.9 | NO | $149.99 | declared 1000 g (tulle: real weight risk) | 58.0 (1500 g) |
| floral-tulle-cape-slit-maternity-gown | $139.99 | 53.3 | 39.9 | NO | $149.99 | declared 1000 g (tulle: real weight risk) | 58.0 (1500 g) |
| pleated-ruffle-tulle-v-neck-maternity-gown | $139.99 | 53.3 | 39.9 | NO | $149.99 | declared 1000 g (tulle: real weight risk) | 58.0 (1500 g) |
| ruffle-tulle-v-neck-tie-waist-maternity-gown | $133.99 | 53.3 | 39.9 | NO | $142.99 | declared 1000 g (tulle: real weight risk) | 58.2 (1500 g) |
| boho-lace-off-shoulder-2-piece-maternity-photoshoot-set | $136.99 | 49.0 | 44.2 | yes | $134.99 | declared 1000 g | 53.7 (1500 g) |
| champagne-tulle-puff-sleeve-bow-maternity-gown | $139.99 | 49.0 | 44.2 | yes | $137.99 | declared 1000 g (tulle: real weight risk) | 53.7 (1500 g) |
| puff-sleeve-ruffle-cloud-high-slit-maternity-gown | $142.99 | 49.0 | 44.2 | yes | $140.99 | declared 1000 g (tulle: real weight risk) | 53.6 (1500 g) |
| ruffle-cloud-3d-bodice-tulle-maternity-gown | $136.99 | 49.0 | 44.2 | yes | $134.99 | declared 1000 g (tulle: real weight risk) | 53.7 (1500 g) |
| ruffle-collar-organza-off-shoulder-maternity-gown | $127.99 | 48.9 | 44.3 | yes | $125.99 | declared 1000 g (tulle: real weight risk) | 54.0 (1500 g) |
| rose-hem-tulle-off-shoulder-maternity-gown | $161.99 | 48.8 | 44.4 | yes | $158.99 | declared 1000 g (tulle: real weight risk) | 52.9 (1500 g) |
| satin-statement-puff-sleeve-ruffle-train-maternity-gown | $158.99 | 48.8 | 44.4 | yes | $155.99 | declared 1000 g (tulle: real weight risk) | 52.9 (1500 g) |
| one-shoulder-rosette-cape-chiffon-maternity-gown | $132.99 | 48.7 | 44.4 | yes | $129.99 | declared 1000 g | 53.7 (1500 g) |

## For the January review (not applied)
1. Get one real parcel weight for a tulle gown from the next order or a BuckyDrop quote before repricing. Weight is the biggest unknown.
2. Options per listing: raise to the price in the "Lowest .99 price that meets" column (about +$9–10 on gowns, +$5–7 on sets), or accept 53–55% landed with net ≥ 37%.
3. The cream set has the weakest margin. It also has 0 clicks on 475 US impressions, so its photo test after 12-26 comes before any price change.
