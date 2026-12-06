# Merchant batch 49 (2026-12-06, ~22:10Z): rollout list for the Google material field on blended listings

Read-only (Shopify Admin reads). **Nothing is written.** The one-listing test on double-heart waits for Frank's yes, relayed by the CEO.

## What this is for
- Google shows Material only when `shopify.fabric` holds one fibre (batch 48). These **49 active listings** hold 2–4 fibres, so Google shows no Material for them.
- Plan: put the true blend as text in the Google app's own field `mm-google-shopping.material`. `shopify.fabric` stays unchanged.
- None of the 49 has `mm-google-shopping.material` set today.

## Rules for the string
- Google's format: the **primary material first**, then **up to 2 more**, separated by `/` (Google Merchant material attribute spec).
- The order below is the order stored in `shopify.fabric`, **not** proven to be largest share first. Each owner confirms the order from the source composition line before writing; where the source gives percentages, put the largest first.
- **6 listings have 4 fibres**, more than Google's 3. These need an owner/CEO decision: keep the field blank, or send the 3 largest fibres. Sending 3 of 4 would be trimming, which the full-blend rule forbids. My pick: leave those 6 blank.

## Clean baseline
- good-luck-smile-family-matching-sweatshirts (cotton/polyester), unchanged since 2026-12-01. The en-US offer before-read is in the ~22:16Z session.

## Family Matching (20)

| Listing | Fibres in shopify.fabric | Proposed text | Fibres > 3 |
|---|---|---|---|
| brush-heart-love-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| cute-happy-bunny-bear-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| doodle-christmas-tree-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| double-heart-family-matching-sweatshirts | cotton, spandex | `cotton/spandex` |  |
| duck-parade-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| eternal-bliss-hearts-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| good-luck-smile-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| little-heart-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| matching-family-yellow-beach-outfits-summer-vacation-dresses-shorts-set | polyester, cotton | `polyester/cotton` |  |
| moon-and-star-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| navy-raglan-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| nordic-reindeer-family-matching-sweaters | acrylic, viscose, polyester | `acrylic/viscose/polyester` |  |
| red-diamond-knit-family-matching-sweaters | viscose, polyester, nylon | `viscose/polyester/nylon` |  |
| red-heart-family-matching-sweaters | acrylic, modal, polyester, nylon | `acrylic/modal/polyester/nylon` | **yes** |
| san-francisco-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| santa-hat-reindeer-family-matching-sweaters | acrylic, viscose, polyester | `acrylic/viscose/polyester` |  |
| sky-blue-stripe-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| smiley-heart-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| starry-sky-family-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| vintage-argyle-family-matching-sweaters | acrylic, polyester, nylon, wool | `acrylic/polyester/nylon/wool` | **yes** |

## Mommy & Me (16)

| Listing | Fibres in shopify.fabric | Proposed text | Fibres > 3 |
|---|---|---|---|
| animal-ruffle-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| blue-baroque-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| blue-paisley-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| burgundy-heart-knit-mommy-and-me-sweaters | polyester, acrylic, viscose, nylon | `polyester/acrylic/viscose/nylon` | **yes** |
| cow-print-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| heart-button-mommy-and-me-cardigan-dress-sets | acrylic, modal, polyester, nylon | `acrylic/modal/polyester/nylon` | **yes** |
| leopard-mesh-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| leopard-ruffle-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| mommy-and-me-french-halter-neck-tiered-dress-white-cotton-silk-sleeveless-a-line-beach-dress | cotton, polyester | `cotton/polyester` |  |
| pastel-mermaid-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| pink-tropical-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| rainbow-trim-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| red-botanical-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| red-diamond-knit-mommy-and-me-sweaters | viscose, polyester, nylon | `viscose/polyester/nylon` |  |
| red-tropical-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |
| tropical-floral-mommy-and-me-swimsuits | nylon, polyester | `nylon/polyester` |  |

## Siblings (7)

| Listing | Fibres in shopify.fabric | Proposed text | Fibres > 3 |
|---|---|---|---|
| cable-knit-siblings-matching-sweaters | polyester, viscose | `polyester/viscose` |  |
| navy-raglan-siblings-matching-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| nordic-hearts-siblings-christmas-sweaters | cotton, polyester | `cotton/polyester` |  |
| pumpkin-patch-siblings-matching-sweaters | acrylic, polyester, nylon | `acrylic/polyester/nylon` |  |
| red-diamond-knit-siblings-matching-sweaters | viscose, polyester, nylon | `viscose/polyester/nylon` |  |
| red-truck-siblings-christmas-sweaters | cotton, polyester | `cotton/polyester` |  |
| teddy-bear-siblings-christmas-sweaters | cotton, polyester | `cotton/polyester` |  |

## Couples (4)

| Listing | Fibres in shopify.fabric | Proposed text | Fibres > 3 |
|---|---|---|---|
| navy-raglan-couples-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| red-diamond-knit-couples-sweaters | viscose, polyester, nylon | `viscose/polyester/nylon` |  |
| red-heart-couples-sweaters | acrylic, modal, polyester, nylon | `acrylic/modal/polyester/nylon` | **yes** |
| vintage-argyle-couples-sweaters | acrylic, polyester, nylon, wool | `acrylic/polyester/nylon/wool` | **yes** |

## Daddy & Me (2)

| Listing | Fibres in shopify.fabric | Proposed text | Fibres > 3 |
|---|---|---|---|
| navy-raglan-daddy-and-me-sweatshirts | cotton, polyester | `cotton/polyester` |  |
| red-diamond-knit-daddy-and-me-sweaters | viscose, polyester, nylon | `viscose/polyester/nylon` |  |

## Order (if Frank says yes)
1. Test: double-heart only, `cotton/spandex`. Read en-US at 24h: Material shows, Approved, no new issue.
2. If it works: one owner at a time, 3-fibre-or-fewer listings only, after the owner confirms the order.
3. Rollback for any listing: clear `mm-google-shopping.material`.

## Google read (22:12–22:16Z): 17 offers, peer AFTERs plus the clean baseline

Chrome test profile (testhqfinds, verified), rotation WAIT, one tab, closed. Each Google title was compared with the live store search title in the same language: **17/17 match**.

| Offer | Feed | Status | Material on Google | Issue |
|---|---|---|---|---|
| red-heart couples en / es | US / USD | Approved / Approved | none / none | 0 / 0 |
| red-heart couples el | EUR | Limited | none | Over capacity for Shopping ads (CSS), ads-only |
| nordic-yoke couples en / es | US / USD | Approved / Approved | Viscose | 0 / 0 |
| navy-raglan couples nl | EUR | Limited | none | Over capacity for Shopping ads (CSS), ads-only |
| nordic-half-zip couples fi | **EUR** | Limited | Viscose | Over capacity for Shopping ads (CSS), ads-only |
| feather-trim gown da | DKK | Approved | Polyester | Personalized advertising: personal hardships (ads-only, known) |
| tiered-tulle gown en | US | Approved | Polyester | Personalized advertising: personal hardships (ads-only, known) |
| red-tropical swimsuits es | USD | Approved | none | 0 |
| red-gingham set de | EUR | Approved | Cotton | 0 |
| vibrant-rainbow es (title «…Rayas y overol») | USD | Approved | Cotton | 0 |
| cow-print swimsuits es / nl | USD / EUR | Approved / Approved | none | 0 / 0 |
| red-diamond-knit es | USD | Approved | none | 0 |
| burgundy-heart-knit es | USD | Approved | none | 0 |
| **good-luck-smile sweatshirts en (baseline)** | US | Approved | **none** | 0 |

- **Baseline for the material test (clean, untouched since 12-01):** good-luck-smile, fabric Cotton + Polyester → Google shows no Material, Approved, 0 issues. Same as double-heart now. If the double-heart text test (`mm-google-shopping.material` = "cotton/spandex") shows Material while good-luck-smile still shows none, the text field is the cause.
- **fi offers exist:** they sit in EUR_544800865 (country Finland). Batch 44's "fi feed label unconfirmed" is answered.
- **red-diamond-knit es:** the Google title is already Spanish («Suéteres rojos con rombos para mamá y su peque»), so Mommy's es/fi swap fix has reached Google. burgundy-heart-knit es title reads «Suéteres burdeos con corazón para mamá y peque»; whether the description now says «afelpado» was not readable in the truncated line (NOT READ).
- The two Limited reasons are ads-only and already known (batches 24, 27). Paid ads are ended, so no action.
