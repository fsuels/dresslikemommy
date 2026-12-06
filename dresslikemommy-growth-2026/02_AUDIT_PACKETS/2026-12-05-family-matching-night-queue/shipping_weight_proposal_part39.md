# Family sweaters: shipping weight 0 g, proposed weights (LIST ONLY, nothing written)

Read 2026-12-06 from Shopify Admin (inventoryItem.measurement.weight). 46 active family sweater/sweatshirt/hoodie/knit/hat listings were checked; 43 have 0 g on every variant. Source of each proposal = maker data already saved in `ops/listings/` (package weight from the offer page). No new 1688 read.

## A. Per-size maker data saved (write as-is)
Ladder (vendor evidence, offer level): Child 2Y 220, 3Y 240, 4Y 260, 5Y 280, 6Y/6-7Y 300; Adult XXS 400, XS 430, S 460, M 490, L 520, XL 550, 2XL 580, 3XL 610 g.
| Listing | Source | Note |
|---|---|---|
| christmas-stocking | vendor-evidence package_weight_g | 13 sizes, exact ladder |
| candy-cane-reindeer | vendor-evidence package_weight_g_offer_level | same ladder |
| santa-tree-delivery | listing.md "sibling 123-18" | same ladder (same series) |
| santa-hat-reindeer | vendor-evidence package_weight_g | child 2Y 215, 3Y 330 (likely maker typo; propose 230), 4Y 245, 5Y 260, 6Y 280; adult XXS 350 … 3XL 560 (+30/size) |

## B. Same size set and maker series, ladder inferred (needs CEO ok to reuse)
nordic-heart-reindeer, reindeer-row, nordic-reindeer: same 13-size set (Child 2 Y–6-7 Y, Adult XXS–3XL) and same 123-series maker as A. Propose the A ladder.

## C. One offer-level weight (same value for every size)
| Listing | Maker value | Proposal |
|---|---|---|
| jingle-bells-santa | 600 g unit weight | child 300, adult 600 (600 for every size overstates kids) |
| vintage-argyle | 380 g every size | 380 all |
| double-heart | 300 g every size | 300 all |
| navy-raglan | offer declares 200 g per size | child 200, adult 300 (costing used 300/450) |

## D. Only costing weights saved (not a maker figure)
| Listing | Saved figure | Proposal |
|---|---|---|
| nordic-half-zip | quote at 500 g | child 350, adult 500 |
| red-heart | quote at 500 g | child 350, adult 500 |
| brush-heart-love | quote child 320 / adult 450 | 320 / 450 |
| doodle-christmas-tree | offer lists none; costed 350 / 600 upper bound | 250 / 450 typical |

## E. No maker weight saved (28 listings; A4+B3+C4+D4+E28 = 43)
nordic-yoke, christmas-reindeer, sky-blue-stripe, santa-tree-topper, santa-and-friends, christmas-knit hats, reindeer-string-lights, striped heart cardigans, together-heart (maker page: parcel 400 g only), happy-faces, little-lamb, smiley-heart, duck-parade, pom-pom-star, polar-bear, hooray-sun, starry-sky, little-heart, san-francisco, eternal-bliss-hearts, cute-happy-bunny-bear, scribble-heart, pure-joy-heart hoodies, panda, one-big-star, moon-and-star, make-life-sweet, good-luck-smile.
Proposal: knit sweaters child 300 / adult 500 g; sweatshirts child 250 / adult 450 g; hats 100 g. These are type defaults, not maker figures: mark them estimated and replace them on the next read of each offer page.

## Why it matters and owner
- 0 g leaves checkout shipping rates and any weight-based rule blind. This store ships free, so the shopper-facing risk is low.
- Variant weight feeds Google shipping_weight, so Merchant must be told before and after any write.
- Recommendation: write A + C now that the CEO allows it (maker figures, low risk). B needs one yes. D/E wait for a maker read.
