# Maternity source and SKU risk (read-only, 2026-12-06, asked by the CEO)

Data: Shopify ACTIVE products in the maternity collection (31; no active maternity-tagged product sits outside it). Units: orders in the last 90 days, cancelled excluded (counts only, no order numbers, no customer data; 134 orders scanned). "Source" = a supplier reference in the private index (`~/.config/dresslikemommy/source-index.tsv`, never committed). No links or offer ids in this file. Nothing in Shopify was changed.

## 1. Source on record
- **31 of 31** active maternity listings have a 1688 source reference in the private index (added from the builder recipes in `ops/sourcing/state/recipes/`). **0 missing**, so no repo or git trace search was needed.
- Private index: the empty maker column was filled for 28 of 31 (backup in the private rollback folder). The 3 one-size sets from the 48 h maker group (chocolate bandeau, ivory-pleated rosette dress, cream bustier set) have the offer reference but no maker name in the recipe; I check it in the 1688 turn.
- **Concentration:** 24 of 31 come from one maker (Fanke); Fuenna 2; 曹县孕味 2; 3 unnamed. If Fanke's shop drops or changes, 24 listings are exposed at once; TURN step 0 (one read of the Fanke shop list) covers them.
- **Stock:** every listing has a hand-set number (100 per size; 198–300 on the best sellers). Stock does not follow the maker, so it cannot warn that a source has died. feather robe has 0 on its 4 paused colours (known).

## 2. Units in the last 90 days (all have a source)
| Units 90d | Listing | Maker | Make days |
|---|---|---|---|
| 2 | dotted-tulle-off-shoulder-gown | Fanke | 10 |
| 1 | tiered-ruffle-tulle-off-shoulder-gown | Fanke | 7 |
| 1 | deep-v-tiered-ruffle-tulle-gown | Fanke | 7 |
| 1 | pleated-ruffle-tulle-v-neck-gown | Fanke | 7 |
| 1 | ivory-floral-lace-top-tiered-ruffle-skirt-set | 曹县孕味 | 0 |
| 1 | chocolate-bandeau-draped-skirt-set | not named | 0 |
| 1 | ivory-pleated-off-shoulder-rosette-dress | not named | 0 |

Total: 8 units over 7 listings; the other 24 sold 0.

## 3. Shared SKUs
- **0** maternity listings share a SKU with any other active listing in the store. 0 variants without a SKU, 0 repeated SKUs inside a listing.

## 4. Make days: Admin against the recorded offer (no 1688 opened)
Admin = `custom.made_to_order_days` read today. Recorded = the dispatch promise noted from the offer at build time (recipe evidence lines; private index points to the same offer). Page = the days stated in the description today.

| Days (Admin = recorded) | Listings | Page text | Offer last read |
|---|---|---|---|
| 0 | 5: ivory-floral-lace-top-tiered-ruffle-skirt-set, chocolate-bandeau-draped-skirt-set, ivory-pleated-off-shoulder-rosette-dress, white-lace-halter-crop-top-flowing-skirt-set, cream-sheer-top-bustier-skirt-set | no make-time line (48 h dispatch) | 2026-10-01/02 |
| 5 | 2: sheer-tulle-ruffle-collar-gown, ruffle-tulle-v-neck-tie-waist-gown | "about 5 days to make" | 2026-10-01/02 |
| 7 | 12: tiered-ruffle-tulle-off-shoulder-gown, deep-v-tiered-ruffle-tulle-gown, ruffle-slit-off-shoulder-gown, ruffled-tulle-off-shoulder-gown, floral-tulle-cape-slit-gown, ruffle-trim-v-neck-tiered-train-gown, off-shoulder-sheer-tiered-ruffle-robe-gown, pleated-ruffle-tulle-v-neck-gown, strapless-ruffle-tulle-mermaid-gown, cloud-sleeve-ruffle-tulle-slit-gown, tiered-tulle-sweetheart-sheer-waist-gown, bloom-puff-sleeve-fishtail-gown | "about 7 days to make" | 2026-10-01/02 |
| 10 | 4: dotted-tulle-off-shoulder-gown, organza-puff-sleeve-off-shoulder-gown, feather-trim-deep-v-robe-gown, lavender-halter-mesh-gown | "about 10 days to make" | 2026-10-01/02 |
| 15 | 8: puff-sleeve-ruffle-cloud-high-slit-gown, rose-hem-tulle-off-shoulder-gown, one-shoulder-rosette-cape-chiffon-gown, champagne-tulle-puff-sleeve-bow-gown, ruffle-collar-organza-off-shoulder-gown, satin-statement-puff-sleeve-ruffle-train-gown, ruffle-cloud-3d-bodice-tulle-gown, boho-lace-off-shoulder-2-piece-set | "ready to ship in about 15 days … allow about 27–31 days" | 2026-12-01 |

- **Match: 31 of 31.** Admin, the recorded offer promise and the page text agree on every listing.
- **Doubtful, re-read in my 1688 turn:**
  - **dotted** (10 days): the record also holds a maker note "ship time by agreement"; confirm the 10-day promise still stands.
  - **The 23 listings built 2026-10-01/02**: their offers were last read over two months ago. They are re-read in the order already set in `maternity-night-2026-12-05.md` (TURN step 0b), top sellers first.
  - **Colours added 2026-12-05 (Red on tiered-ruffle and deep-V, Fuchsia Pink on ruffle-slit):** the private index holds one offer per listing, so they are recorded under the same offer and promise. In the turn I confirm that offer still lists those colours.

## 5. Not in scope, flagged to the CEO
- 27 of the 31 maternity builder recipes in `ops/sourcing/state/recipes/` (committed) name the maker's 1688 shop id or shop domain in their evidence lines (29 recipes store-wide). No offer links or offer ids. I did not change them: the recipes are shared builder files and the call is the CEO's.
