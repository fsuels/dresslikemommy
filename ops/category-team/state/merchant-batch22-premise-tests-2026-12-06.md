# Merchant batch 2026-12-06 (premise tests): Mexico price, UK exclusion, material

Read-only, with no writes anywhere. This tests the two picks from batch 21 before either goes to Frank.

## 1. Mexico at MX$400–450 per piece: fails the gate. Honest line: «Mexico is not winnable on price for pajamas»

Inputs:
- **Product costs** come from the listing files (vendor unit prices, CNY) for the 5 Mexican top-impression pajama sets: joyful-merry-blessed, let-it-snow, evergreen-fair-isle, we-are-family-red and snowy-village-stripes. Adult ¥37 (evergreen ¥35); child ¥27. All 5 share one vendor price sheet.
- **Domestic China shipping:** ¥5.
- **Packing and services:** ¥13.50, the workflow figure.
- **Mexico freight:** ¥76.15, YunExpress Air Cargo (General), 500 g parcel. Source: the BuckyDrop public calculator reading in transit-evidence-2026-11-27.md, the only Mexico line in the repo.
- **FX:** 7.11 CNY/USD. MXN 19.76 per USD, implied by Google's MX$711 for US$35.99.
- **Fees:** about 5.9% + $0.30 (card 2.9%, international 1%, currency conversion 2%; an assumption). No refund allowance, so net is if anything overstated.

| Piece | Landed cost | At MX$400 (US$20.25): landed / net | At MX$450 (US$22.78): landed / net | At today's price: landed / net | Price for landed = 50% |
|---|---|---|---|---|---|
| Adult (¥37) | US$18.52 | **91% / 1%** | **81% / 11%** | US$35.99: 51% / 42% | US$37.03 = MX$732 |
| Adult, evergreen (¥35) | US$18.23 | 90% / 3% | 80% / 13% | 51% / 43% | US$36.47 = MX$720 |
| Child (¥27) | US$17.11 | 85% / 8% | 75% / 18% | US$32.99: 52% / 41% | US$34.22 = MX$676 |

- **Gate:** landed ≤50% and net ≥35%. At MX$400–450, every piece fails both.
  - To meet the landed gate a piece must sell at MX$676–732 or more. That's where we already are, and it's about 1.8x the Mexican median for Christmas pajamas (MX$384–395).
- **Mexico freight alone is US$10.71 per parcel,** more than half of a MX$400 price.
- **Even today's price sits at 51–52% landed in Mexico** on this freight line, just over the gate.
- **Limits of these numbers:**
  - The freight figure is a public-calculator reading for a 500 g T-shirt parcel, not an account quote, and the real pajama-set weight per piece isn't in the listing files.
  - A real BuckyDrop quote could move it either way, but not by the roughly 2x needed.
- **The line for Frank:** Mexico is not winnable on price for pajamas. Mexican shoppers find us at position 1 but local sellers are at MX$177–450, and our cost to land one piece is about MX$340–365. Keep the free listings (they cost nothing); don't cut the price.
- I withdraw the batch 21 pick of a Mexico price list.

## 2. UK: no evidence that low CTR on summer sets lowers our Christmas offers
- **Google's documentation.** I found no statement that free-listing CTR, at offer or account level, affects how other offers rank.
  - Google's "Free listings for products" and "Tips to optimize your product data" pages describe matching by relevance and product data quality.
  - The CTR definition page ties CTR to *expected CTR in Ad Rank*, which is paid ads only.
  - Sources: https://support.google.com/merchants/answer/13889434, https://support.google.com/merchants/answer/7380908, https://support.google.com/merchants/answer/2615875
- **Our data:** nothing points to suppression.
  - UK impressions tripled week over week (8.8K → 26.7K) while the summer sets were showing.
  - UK Christmas offers got 7.3K impressions and 10 clicks (0.14%) in the same week.
  - I have no earlier UK week split by category, so this is not proof either way.
- **Verdict:** neither side has evidence. Excluding summer sets in the UK would only remove free exposure, and it would cut against the decision not to exclude summer sets.
- I withdraw the batch 21 UK pick. A low UK CTR is a reporting effect (summer impressions in winter), not a cost.

## 3. Material: which live listings show a single fabric today
Active listings: 357.

| shopify.fabric entries | Listings | What Google gets |
|---|---|---|
| 0 | 97 | no material |
| **1** | **214** | that material |
| 2 | 32 | no material |
| 3 | 8 | no material |
| 4 | 6 | no material |

- **The 214 single-material listings by type:** family pajamas 42, Family Matching 33, maternity dresses 26, family tops 20, family sets 20, family sweaters 13, family dresses 11, family sweatshirts 10, swimwear 9, Mommy sweaters 5, Daddy sweaters 5, maternity sets 5, Couples sweaters 4, other 11.
- **The 46 multi-material listings:**
  - 14 mommy-and-me swimsuits and the beach sets (2 each).
  - Knit sweaters at 3–4 each: the red-diamond family across 5 categories, red-heart, vintage-argyle, heart-button, burgundy-heart, nordic-reindeer, santa-hat-reindeer, pumpkin-patch.
  - 2-material sweatshirts: navy-raglan in 4 categories, smiley-heart, eternal-bliss, little-heart and others.
- **Held as instructed:** no change to shopify.fabric on live listings. The checklist line stays a candidate.
- **Correction on my advice to Daddy & Me:** red-heart-daddy (DRAFT) now has fabric = Acrylic only, done at 721f611 after my message. Its real blend is 30% acrylic, 27% modal, 25% polyester, 18% nylon.
  - Under the rule "a single main material must not misstate a blend", Acrylic alone at 30% probably misstates it.
  - Restoring the blend means Google shows no material, which is optional and doesn't affect approval. The CEO decides; I've told Daddy & Me this is pending.

## Recommendation
1. **Mexico, to Frank:** "Mexico is not winnable on price for pajamas: landed cost is MX$340–365 per piece against a local median of MX$395; keep the free listings, no price cut." No decision is needed unless he wants to stop showing in Mexico.
2. **UK:** no action. Both batch 21 picks are withdrawn.
3. **Material:** keep the checklist line as a candidate. Red-heart-daddy's fabric is your call: restore the blend (honest, no material in Google) or keep Acrylic (shows in Google, understates the blend). My pick is to restore the blend.
4. Next: the title test read at 2026-12-07 03:30Z.
