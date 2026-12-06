# PROPOSAL (not a prompt change): new-listing day-1 Merchant checklist

Author: Experto Google Merchant, 2026-12-06, for the weekly prompt review.

**Status:** proposal only. It doesn't edit `ops/prompts/START-HERE.md` or any builder prompt. If adopted, the reviewer freezes failures and a holdout, then promotes one rule at a time.

**Evidence:**
- Batches 32, 38, 39 and 40: 36 listings activated in the last 30 days, plus the Valentine top 12.
- Batch 41: Swedish wording.
- All Merchant readbacks were on en-US item pages, one child variant each.

## Before Activate (Shopify)

1. **Age group on child variants.**
   - If the product age_group is adult (or empty) and the listing has Child or Baby sizes, set the variant `mm-google-shopping.age_group` on every child variant: infant (0–12 months), toddler (1–5 years), kids (above that).
   - **Seen:** 8 of the 36 new listings and happy-faces send child sizes as Adult.
2. **Toddler vs kids.**
   - A product value of "kids" sends Child 1-2 and 2 Years as Kids.
   - Set toddler on those variants, or leave it and note why.
   - **Seen:** 5 new Siblings listings.
3. **Colour reference holds every colour.**
   - With 2 or more colours in the Color option, the product colour reference must list 2 or more colours, ideally all of them.
   - A single reference paints every variant that one colour on Google.
   - **Seen:** embroidered-heart Red shown as Gray; happy-faces Cream shown as Beige. Both fixed.
4. **No vague multi-value colour on a one-colour listing.**
   - A navy sweater whose reference reads "beige/blue/red" goes to Google as that phrase.
   - Use the colour the shopper sees first.
   - **Seen:** the 4 navy-raglan listings.
5. **Search title and search description in every language.** Google's foreign-language offers (sv, es, de, pl, ro) take the search fields, not the product title or body. Check them for:
   - stock or shipping false friends (sv «i lager» means "in stock");
   - the length limits (≤65 / ≤155).
6. **Fabric states the real full blend** (`shopify.fabric`). Never trim it.

## Day 1 after Activate (Merchant, one child variant, en-US)

7. Status is Approved. Age group, Gender, Color and Size match the variant.
8. "Needs attention" contains only known ads-only items, or none. Known items:
   - maternity "personal hardships";
   - SEK "over capacity (CSS)".
9. Daily impressions start on day 1–2. If there are none by day 3, flag it to Merchant.

## Product-type guidance (from traction, not a rule)

10. **Everyday and Valentine knits** earn ~1 click a day in week 1 (1.1–1.15%).
    - Print sweatshirts, pajamas and off-season prints had 0 clicks on ~1,100 impressions.
    - Prefer knits while the season lasts.
11. **First image contrasts with the scene; solid or simple pattern.** This is a hypothesis: the batch 37 title-order rule did not hold up. Keep it as a check, not a gate.

## Binary criteria for the reviewer
- A listing passes when 1–9 are all true at the day-1 read.
- **Frozen failures to test against:**
  - red-diamond-knit (Mommy), age group Adult;
  - happy-faces, Cream shown as Beige;
  - navy-raglan (Family), colour "beige/blue/red";
  - pumpkin-patch (Siblings), toddler sent as Kids.
- **Holdout:** nordic-half-zip (Family). It passes 1–9.
