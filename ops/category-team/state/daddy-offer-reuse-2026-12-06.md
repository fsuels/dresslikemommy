# Daddy & Me: reuse of approved offers (2026-12-06, Experto Daddy & Me; CEO order)

Question: for my listings that have a registered source, which colourways or sizes on the same offer are not listed yet, using only what the repo and the private index already record? With landed % by the standing formula.

**Formula** (`ops/scripts/price_floor_check.py`): landed USD = (unit CNY + domestic 7.8 + freight + services 13.5) / FX 6.6459. Targets: landed ≤ 50% of price, net ≥ 35%.
Freight by weight is a straight line fitted to the team's four quotes (200 g 53.05, 300 g 60.51, 450 g 75.79, 500 g 80.88 CNY): about 33.46 + 0.0941 × grams. These are estimates; a build still needs a fresh quote under 72 h.
No source ids or links appear here; they live only in the private index.

## Coverage
Active Daddy-owned listings with a registered source: **17** (15 already in the index, plus navy-raglan and red-diamond, whose rows I added to the private index today from their listing files).
- senda knits: 5
- 四喜 knit and sweatshirt: 2
- tee offers: 10. One blank/print offer is shared by 9 product records across Daddy and Family (medium confidence: which print sits on it is not confirmed). One multi-design offer covers 3 listings. 2 tee offers sit on a single listing each. Big-trouble has 2 offers.

## What each offer has that we don't list
| Offer (maker) | Our Daddy listings on it | Already reused elsewhere | Not listed yet, per repo records | Can it be built now? |
|---|---|---|---|---|
| senda burgundy offer | burgundy-trim | Mommy & Me (the offer's other style) | Baby romper rows (a different garment, excluded at build); no Couples version | No: senda is WATCH, no new senda builds |
| senda charcoal offer | charcoal-layered | Mommy & Me | Baby romper rows; no Couples version | No (senda WATCH) |
| senda navy cable offer | navy-cable | Mommy & Me | Baby romper rows; no Couples version | No (senda WATCH) |
| senda red cable offer | red-cable-crew | Mommy & Me, Couples | Baby romper rows | No (senda WATCH) |
| senda red striped offer | red-striped-cuff | Mommy & Me, Couples | Baby romper rows | No (senda WATCH) |
| 四喜 red diamond offer | red-diamond-knit | Mommy & Me, Couples, Family, Siblings | Father S and 2XL+: the maker has no honest men's row (its XL–3XL map to our M–XL). Other colourways: not recorded | No: 四喜 is UNPROVEN, no new builds (CEO) |
| 四喜 navy raglan offer | navy-raglan | Family, Siblings, Couples | Same father-size limit; other colourways not recorded | No (四喜 UNPROVEN) |
| blank/print tee offer (9 records) | big-trouble, bestie-heart, pizza, mr-fix-it, player-1 | 2 Family tee listings | Colours and sizes not recorded in the repo; prints probably applied per design | Needs 1 offer page to read; 1 page also confirms 5 listings' source |
| multi-design tee offer | beer-monster, striped-tie, daddysaurus | none | Other designs on the offer: not recorded | Needs 1 offer page |
| single tee offers | heartfelt; top-dad | none | not recorded | Needs offer pages |

**Result:** the repo records no unlisted colourway on an offer that can be built today. Every recorded gap is either a different garment (baby romper), a size the maker doesn't make (father S, 2XL+ on 四喜), or a maker that is blocked for new builds (senda WATCH, 四喜 UNPROVEN). The only cheap wins left need offer reads: the shared blank tee offer and the multi-design tee offer, 1 page each, which also confirm the source of 8 live listings.

## Landed % on the live senda knits (finding)
- **Weight gap:** all 5 senda sweaters have **weight 0 g on every variant** in Shopify, the same gap Red Heart had before its fix to 500 g. So the exact landed cost cannot be computed, and the shipping weight sent to Google is 0.
- At realistic knit weights the **child sizes are above the 50% landed target** (maker child cost up to CNY 45–52; prices 35.99–37.99):

| Listing | Child @300 g | Child @400 g | Child @500 g | Father @400 g | Father @500 g |
|---|---|---|---|---|---|
| burgundy-trim (child 36.99, father 47.99) | 53.7% | 57.5% | 61.3% | 48.7% | 51.7% |
| charcoal-layered (37.99 / 48.99) | 53.4% | 57.2% | 60.9% | 48.6% | 51.5% |
| navy-cable (37.99 / 49.99) | 53.4% | 57.2% | 60.9% | 48.3% | 51.1% |
| red-cable (37.99 / 48.99) | 53.0% | 56.8% | 60.5% | 48.6% | 51.5% |
| red-striped-cuff (35.99 / 47.99) | 53.5% | 57.4% | 61.4% | 48.7% | 51.7% |

These are computed with the formula above at the maximum unit cost recorded per role. Smaller child sizes cost less, so these are the worst case per role.

**Recommendation:** first record the real weights. Read the maker's declared weight per size at a 1688 turn, or use Calidad's 500 g knit precedent. Then get one fresh 500 g US quote and re-run `price_floor_check.py`. Any price change is the CEO's and Frank's call, and no price has been changed.
