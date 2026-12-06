# Shopify product category audit (becomes the Google product category), 2026-12-06

Read-only, Shopify Admin API, 355 ACTIVE products. Nothing changed. Clicks are 28-day Google free-listing clicks (Merchant scrape 2026-12-05) where saved; 0 means no click or not in the scrape.

## Summary
- (a) **No category:** 0. One product is set to "Uncategorized", which is the same thing in practice (below).
- (b) **Wrong or weak category:** 22 products. 16 are clear errors (Family Matching 5, Mommy & Me 6, Daddy & Me 5) and 6 are borderline (5 maternity sets kept on purpose, plus scarlet-ruffle to confirm).
- (c) **The 17 listings from Dec 5–6:** all correct (Sweaters, Sweatshirts or Maternity Dresses; couples are not under kids).
- Category totals: Sweaters 52, Pajamas 44, Dresses 43, Outfit Sets 42, T-Shirts 34, Maternity Dresses 31, Sweatshirts 26, Shirts 25, Swimwear (all types) 41, Dress Shirts 9, and 1 each of Cardigans, Clothing Tops, Vests, Tank Tops, Skirts, Onesies, Winter Hats and Uncategorized.

## Clear errors, by owning expert

### Family Matching
| Handle | Now | Correct | Clicks |
|---|---|---|---|
| elegant-matching-family-outfits-light-blue-halter-dresses-casual-t-shirt-set-for-summer | Dresses | Outfit Sets (dresses + T-shirts) | 5 |
| matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids | Sweaters | Clothing Tops > Cardigans | 2 |
| gradient-ombre-family-matching-outfits-pink-blue-t-shirts-with-white-shorts-set | Clothing Tops (generic) | Outfit Sets | 1 |
| sky-blue-family-matching-set | **Uncategorized** | Outfit Sets | 0 |
| family-matching-red-cable-knit-cardigans-elegant-heart-button-design | Sweaters | Cardigans (93 DE impressions, 0 clicks) | 0 |

### Mommy & Me
| Handle | Now | Correct | Clicks |
|---|---|---|---|
| burgundy-ruffle-mommy-and-me-sweaters (cardigans) | Sweaters | Cardigans | 3 |
| watercolor-bunny-garden-mommy-and-me-pajamas (title says Nightgowns) | Pajamas | Sleepwear & Loungewear > Nightgowns | 1 |
| navy-gingham-bow-mommy-and-me-cardigans | Sweaters | Cardigans | 0 |
| red-cable-cardigan-mommy-and-me-sweaters | Sweaters | Cardigans | 0 |
| navy-pearl-gingham-mommy-and-me-sweaters (cardigans) | Sweaters | Cardigans | 0 |
| argyle-wool-mommy-and-me-cardigans | Sweaters | Cardigans | 0 |

### Daddy & Me
| Handle | Now | Correct | Clicks |
|---|---|---|---|
| 5 "T-shirt + onesie" sets: big-trouble/little-trouble, mr-fix-it/mr-broke-it, player-1/player-2, top-dad/top-son, bestie-heart | T-Shirts | Outfit Sets (each pairs an adult tee with a baby one-piece) | 0 each |

## Borderline (leave unless the owner wants it tidy)
- Maternity 2-piece photoshoot sets filed as Maternity Dresses: cream-sheer-top-bustier-skirt, chocolate-bandeau-draped-skirt, white-lace-halter-crop-top-flowing-skirt, ivory-floral-lace-top-tiered-ruffle-skirt, boho-lace-off-shoulder-2-piece. Shopify has no "maternity set" category, and shoppers search for these as maternity dresses, so Maternity Dresses is the better choice for search. **Keep.** Owner: maternity expert.
- scarlet-ruffle-mommy-and-me-set is in Tank Tops. Correct only if the set is tops only; otherwise Outfit Sets. Owner: Mommy & Me to confirm.
- summer-plaid "Hoodie & Shorts" and ivory-linen "Vest, Shirt…" are in Outfit Sets. That's correct; no change.

## Recommendation
1. **Family Matching first:** sky-blue set is Uncategorized, plus the light-blue halter set (5 clicks) and gradient-ombre to Outfit Sets, plus 2 family cardigans to Cardigans. It's the only real gap and the products with clicks.
2. **Mommy & Me second:** 5 cardigans to Cardigans, watercolor nightgowns to Nightgowns. Cardigans are in season.
3. **Daddy & Me last:** 5 summer tee+onesie sets to Outfit Sets, 0 clicks, off season.
Each is a Shopify category field change on the product, the expert's own catalogue write; no Merchant write. Google picks it up at the next ingest.
