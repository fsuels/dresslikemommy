# Merchant batch 42 (2026-12-06, read 19:53–20:08Z): translated-text readback, knit attribute audit, knit click rate by country

Read-only. No Shopify or Merchant writes.
- Chrome test profile, while the rotation said WAIT. One tab, closed afterwards.
- Receipts were read from origin/main in a temporary read-only worktree, since removed.

## Pick
**Next native read: Mexican Spanish on the Christmas knits.** Mexico shows them 24.5K times in 28 days for 8 clicks (0.03%). That's the most impressions and the lowest click rate of any country.

Australia is also low (0.11%) while in English. So part of the gap is price, currency or shipping, not only language. Check the Mexico offer's title and price display in the same pass.

## 1. Feed readback of today's translated writes (33 offers)

**Where each language's offer lives:**
- cs = CZK_544800865
- da = DKK_544800865
- el, nl, de, it, and no = EUR_544800865 (NOK_544800865 doesn't exist)
- pl = PLN, ro = RON (both _544800865)

| Write | Offers read | Text on Google | Status |
|---|---|---|---|
| Mommy & Me search titles cs (2d62ffa) | black-bow, navy-sprig, blue-watercolor | new title, all 3 | 1 Approved, 2 Limited (CZ Shopping-ads capacity, ads-only) |
| da (6fdd418) | black-bow, navy-sprig, lavender | new title, all 3 | Approved, 0 issues |
| el (7269483) | black-bow, blue-watercolor, lavender | new title (lavender shows «Λεβαντί», a later Calidad fix, 7de49bd) | Approved; black-bow and blue-watercolor have 1 ads-only "personal hardships" flag (Greece/Cyprus) |
| no (fedf976) | navy-sprig | new title | Approved, 0 |
| nl (2765f50) | black-bow, red-tropical-leaf, ocean-bloom | new title, all 3 | 2 Approved; black-bow Limited (NL/BE Shopping-ads capacity, ads-only) |
| Mommy pl/ro/it search titles (1049ee6) | black-bow, ocean-bloom, pink-resort (pl); black-bow, pink-resort, blue-daisy (ro); black-bow, pastel, willow (it) | new title, all 9 | **Approved, 0 issues, all 9** |
| Family pl/it tee bodies (b15c4b0) | brush-heart, love-tee, cartoon (pl); cartoon, eternal-love, red-plaid (it) | offer not re-sent (last update ~1 h before the write) | 4 Approved; love-tee pl and cartoon it Limited (Shopping-ads capacity, ads-only) |
| Maternity de Sie bodies (509be38) | puff-sleeve-cloud, rose-hem, one-shoulder-rosette | offer not re-sent (last update 3 h ago) | 2 Approved; rosette Limited (DE capacity plus personal hardships, ads-only) |

- **0 disapproved, 0 free-listing issues.** Every "Limited" or flag is ads-only: account-wide Shopping-ads capacity, or "personal hardships".
- **Confirmed for cs, da, el, no, nl, pl, ro, it and de:** the offer title is the search title, and body edits don't trigger a feed update. Body-only writes can't move Google text.
- **New observation:** "personal hardships" also appears on Mommy & Me dresses in Greek, not only on maternity listings. It's ads-only; no action while ads are off.

## 2. Knit and sweatshirt attributes (80 active listings with type Sweaters or Sweatshirts)

Source: Shopify Admin API. Checked on Google for 5 listings (en-US item pages).

| Attribute | What Google gets | Listings | Fix (proposal only) |
|---|---|---|---|
| **Age group** | child sizes sent as **Adult** | **19 knit listings** (Family 14, Mommy 3, Daddy 2). Corrected in batch 44: the script counts **365 variants on 21 listings** across all categories; 419 came from a looser heuristic | **All 19 are already in the staged age-group fix** (merchant-age-group-plan-2026-12-06.json) waiting for Frank's yes |
| Age group | toddler sizes (1–4 years) sent as Kids | **Siblings 8**: teddy-bear, red-truck, nordic-hearts, pumpkin-patch, cable-knit, navy-raglan, red-diamond, burgundy-heart (3–15 variants each) | Siblings sets variant `mm-google-shopping.age_group` = toddler on Child 1-2 through 4 Years. Small; owner's call |
| **Material** | **blank** (checked: cable-knit heart, striped cardigans) | **11**. Family 8: striped cardigans, cable-knit heart, red-cable heart cardigans, oversized heart patch, cable-horse, together-heart, sky-blue-stripe, doodle-christmas-tree. Mommy 3: cream-heart cardigans, navy-gingham-bow, argyle-wool | Owner fills `shopify.fabric` with the **real full blend** from the supplier page (truth rule: never guess) |
| **Pattern** | **"Solid" on 78 of 80**, including Nordic, fair-isle, argyle, stripe, cable and print knits (checked: striped cardigans, Nordic half-zip, cable-knit heart) | 78 | Pattern comes from the colour reference: every plain-colour reference carries "Solid". A real fix needs colour entries that carry a pattern (Striped and Checkered exist; Nordic, argyle and fair isle don't). **Hypothesis, low priority:** test on 1 striped listing before any wider change |
| Gender | correct | 80 (3 have no product value, but Google reads Male or Female per variant) | none |
| Colour | correct by variant | no single-reference multi-colour knit left (happy-faces fixed) | none |
| Size type | not sent (Google assumes regular) | 80 | none needed for knits |

The 13–14 Years sizes go as Adult on nordic-half-zip and red-heart. That's correct (Google: 13+ is adult), so they're not counted.

## 3. Knit click rate by country (Merchant Analytics, last 28 days, all traffic)

- **Method:** product-ID prefix filters that contain only knit listings, 37 knits in 8 groups. They include all 12 Family Christmas knits and the new everyday knits.
- **Limits:** countries under 20 impressions a day show "<20" and count as 0. The 2 groups with no Mexico or UK row in the top 14 are counted as 0 there.
- Custom labels can't be used to filter: they're translated per language.

| Country | Impressions | Clicks | Click rate |
|---|---|---|---|
| **Mexico** | **24.5K** | **8** | **0.03%** |
| **Australia** | 9.2K | 10 | 0.11% |
| United States | 27.7K | 147 | 0.53% |
| Canada | 5.2K | 35 | 0.68% |
| United Kingdom | 1.7K+ | 12 | ~0.7% |
| Poland | ~100 | 5 | high, tiny base |
| Germany | ~240 | 1 | ~0.4%, tiny base |
| Other EU | under 100 each | 0–2 | too small to rank |

- Mexico gets almost as many knit impressions as the US but **1/18th of the click rate**.
- Mexico is almost all Christmas knits (18.9K of 24.5K on the reindeer group).
- Everyday knits (nordic-yoke, red-lace-bow, nordic-half-zip, red-heart) click at 1.5–2.6% in the US, against 0.1–0.4% for the Christmas group.

## Recommendation (pick first)
1. **Mexican Spanish native read of the 12 Family Christmas knits' es search titles**, plus a check of the Mexico offer (price, currency, title) in Merchant. It's the largest low-click block.
2. **Material on 11 knits** (Family 8, Mommy 3), with real blends from the supplier pages. It's a cheap fix that fills a blank Google field.
3. **The age-group yes** still covers 19 of the 80 knits (365 variants on 21 listings in all; see batch 44). It's waiting on Frank.
4. **Pattern:** hold; it's a hypothesis, with a one-listing test later.
