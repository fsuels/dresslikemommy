# Merchant batch 39 (2026-12-06, read about 19:05–19:20Z): product colour reference vs the Color option (the Gray-for-Red pattern)

Read-only. No Shopify or Merchant writes.
- **Shopify:** Admin API read of all 357 active products, comparing the `shopify.color-pattern` references with the Color option values.
  - The script token can't resolve colour metaobjects, so the names were read with the Shopify connector. This corrects batch 38: metaobject 69944672353 exists and is "Gray".
- **Merchant:** en-US item pages, one sample variant per listing, in the Chrome test profile while the rotation said WAIT. One tab, closed afterwards.
- **Clock note:** the times in my batch 32–38 headers and log were wrong estimates (they were later than the real clock). They're corrected to "before 19:16Z".

## How Google picks the colour (14 samples)

| Product colour reference | What Google shows | Samples |
|---|---|---|
| 2 or more colours, even fewer than the options | **the variant's own Color value** (Burgundy, Orange, Champagne Gold, Ivory, Cream, Cream Polka Dot) | 10 of 10 match the variant |
| none | the variant's own Color value (White, Red) | 2 of 2 |
| **exactly 1 colour** | **that one colour on every variant** | 2 of 2: Red variant shown as Gray; "Cream – Mom & Girl" shown as Beige |

So the error isn't "fewer references than options". It's **a single reference on a listing with 2 or more colours**. That is inferred from 14 samples; it fits every one.

## Listings with the error (all 357 active scanned)

| Listing | Owner | Color option | Colour reference | Google shows (sample) | State |
|---|---|---|---|---|---|
| family-matching-cable-knit-sweaters-heart-embroidered | Family | Red, White, Gray, Purple | was Gray only | Child 1 Year / **Red** → **Gray** (batch 38) | **Fixed by Family at 19:15:49Z:** reference now Red, White, Gray, Purple. **Read back at 19:19Z: Red (en-US) / Rojo (es-US), Approved** |
| happy-faces-family-matching-sweatshirts | Family | Cream – Mom & Girl, Cream – Dad & Boy, Brown – Mom & Girl, Brown – Dad & Boy | Beige only | Child 6-12 Months / Cream – Mom & Girl → **Beige** | **Open.** The Brown variants are expected to show Beige too (inferred, not read). Fix: add Brown (and keep Beige or White for cream) to the reference |

**No other listing has the pattern.** Every other single-reference listing has one colour, or keeps colours in a non-colour option. For example, the red-cable-knit heart cardigans have a Style option (Pullover / Cardigan) and a Red reference, which is correct. **So the CEO's "red-cable cardigans if same" needs no change.**

## Fewer references than colours, but Google is correct (no action)
These keep their own variant colour on Google. The missing references only affect Shopify's colour filter on the storefront, not the feed.

| Owner | Listings |
|---|---|
| Family | little-heart (7 colours / 6 refs; Burgundy shown correctly), make-life-sweet (Orange correct), brush-heart-love (Cream correct) |
| Maternity | ruffle-slit (Champagne Gold correct), tiered-ruffle-tulle (Ivory correct), deep-v-tiered (Champagne Gold correct), puff-sleeve-cloud (Burgundy correct) |
| Siblings | pumpkin-patch (Orange correct), cozy-fleece pajamas (Cream Polka Dot correct), cable-knit (Ivory correct) |

No colour reference at all on 15 multi-colour listings: 11 Mommy swimsuits and dresses, 1 Daddy swim trunks, 2 Family. Google shows the variant colour (2 samples correct). No feed action.

## Recommendation
1. **Family:** fix happy-faces the same way as embroidered-heart: list every real colour, Beige/White for cream and Brown. It goes through the same owner-proposes, CEO-decides path.
2. **Merchant readback after sync:** the embroidered-heart Red variant should show Red. Happy-faces Brown should show Brown after its fix.
3. **Rule for new listings (all owners):** if a listing has 2 or more colours, the product colour reference must hold 2 or more colours, ideally all of them. A single reference paints every variant that colour on Google.
