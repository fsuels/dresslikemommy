# Merchant batch 44 (2026-12-06, ~20:12Z): age-group dry run refreshed, proposals (c) and (d), 03:30Z checklist

No writes. The dry run is read-only (`fix_variant_age_group.py` without `--apply`, Shopify Admin API reads). No Chrome this batch.

## 1. Age-group fix: dry run against today's catalogue (ready for Frank's yes)

**Result: 365 variant changes on 21 listings** (to kids 225, toddler 131, infant 9).
- It matches the staged plan `merchant-age-group-plan-2026-12-06.json` exactly: the same 365 variant IDs.
- No listing created since the plan needs it. The Dec 5–6 listings already send the right age group.
- **Correction to batch 42:** it said "419 child variants on 19 knits". That count came from my looser size heuristic. The script's true figure is **365 variants on 21 listings across all categories** (19 knits plus 2 non-knits, below).

| Owner | Listings | Variants | Listings (variants) |
|---|---|---|---|
| Family Matching | 14 | 317 | bunny 42, one-big-star 42, make-life-sweet 42, duck 49, happy-faces 32, scribble-heart 24, panda 18, doodle 16, hooray 16, pure-joy 8, navy-raglan 7, red-diamond 7, san-francisco 7, sky-blue-stripe 7 |
| Mommy & Me | 5 | 34 | argyle-wool 15, burgundy-heart-knit 7, red-diamond-knit 7, puppy-good-night pajamas 4, elegant-beige-chiffon dresses 1 |
| Daddy & Me | 2 | 14 | navy-raglan 7, red-diamond-knit 7 |

**Skipped on purpose: 40 child-option labels** the script can't prove an age for: "Adult S–4XL" options sold on child rows, "Tree Stripe", "Garland", and Father/Mother sizes. They stay as they are. Nothing is guessed.

**Apply (only after Frank's own yes):**
```bash
python3 ops/scripts/fix_variant_age_group.py --apply --out dresslikemommy-growth-2026/02_AUDIT_PACKETS/<apply-date>-merchant-variant-age-group/before.json
```
**Rollback:**
```bash
python3 ops/scripts/fix_variant_age_group.py --rollback dresslikemommy-growth-2026/02_AUDIT_PACKETS/<apply-date>-merchant-variant-age-group/before.json
```
- `<apply-date>` is the UTC date of the run, e.g. `2026-12-07`.
- Run the dry run again just before applying. If the count changes, report it before writing.
- **Readback after the apply:** 1 en-US offer per owner (Family duck, Mommy argyle-wool, Daddy navy-raglan) should show the child age group.

## 2c. Proposal: Siblings toddler sizes sent as Kids (for the 12-26 list)

**Problem:** Child 1-2 through 4 Years sizes go to Google as **Kids**. Google's rule is toddler for ages 1–5. The effect is small: Kids is still a child age group, so these sizes keep showing in child searches. Only toddler-specific filters miss them.

**Scope: 61 variants on 10 listings.**

| Listing | Owner | Variants |
|---|---|---|
| cable-knit (colour-first titles) | Siblings | 15 |
| cozy-fleece pajamas | Siblings | 15 |
| pumpkin-patch | Siblings | 12 |
| burgundy-heart-knit | Siblings | 3 |
| navy-raglan | Siblings | 3 |
| nordic-hearts | Siblings | 3 |
| red-diamond-knit | Siblings | 3 |
| red-truck | Siblings | 3 |
| teddy-bear | Siblings | 3 |
| elegant-beige-chiffon dresses (Child 4 Years) | Mommy & Me | 1 |

**Exact change:** set the variant metafield `mm-google-shopping.age_group` to `toddler` on those 61 variants. Nothing else changes.

**Tooling gap:** `fix_variant_age_group.py` only touches variants whose age group is empty or `adult`. It skips `kids`, so `--handles` alone won't do it. Two options:
- a one-off script with the same before/after/rollback JSON pattern (my pick: it leaves the tested script unchanged);
- or an `--include-kids` flag added to the script, with a test.

**Gate:** a Merchant production write, so it needs Frank's yes. It's lower value than item 1, so do it after item 1, never in the same run.

**Readback:** the Siblings cable-knit "Child 2 Years" variant, en-US, Age group = Toddler.

## 2d. Proposal: one-listing pattern test (for the 12-26 list)

**Problem:** 78 of 80 knits go to Google with Pattern "Solid". Google takes the pattern from the colour reference's `pattern_taxonomy_reference`, and every plain colour carries Solid. This is a hypothesis: a correct pattern may help knits appear in "striped sweater" filters. It's unproven.

**Test listing (my pick): `matching-family-striped-cardigans…` (Family).**
- It already references 3 colours (Red, White, Blue) and has a single "Stripes" colour option, so changing the reference list can't mix up per-variant colours.
- It isn't in the suffix test.
- **Fallback if Family declines:** `red-striped-cuff-couples-sweaters` (Couples; references Red and White).
- **Rejected:**
  - red-striped-cuff-daddy: in the suffix test.
  - sky-blue-stripe: one reference, and "Sky Blue" is a real colour choice.
  - black-and-white-stripe: no references.

**Exact change:** add the existing Striped metaobject `130283765857` (pattern Striped 2875) to the listing's colour reference list, keeping Red, White and Blue. Nothing else changes.

**Before:** save the current reference list (3 IDs) to a receipt.
**After, read on Google en-US at 24h and 72h:**
- Pattern = Striped?
- Colour unchanged?
- Still Approved, no new issues?

**Success:** Striped shows with no colour change and no new issue. Then propose the same change for the other striped listings, one owner at a time.
**Kill:** the colour changes, an issue appears, or the pattern is still Solid at 72h. Then roll back.
**Rollback:** restore the saved 3-ID list.

**Gate:** a Merchant-facing product write, so it needs Frank's yes and the owner's agreement. Not before 12-26.

## 3. 03:30Z read (2026-12-07): checklist additions

The existing list stays:
- suffix-test handles (blue-plaid-reindeer, doodle-christmas-tree, red-striped-cuff-daddy, reindeer-string-lights, santa-tree-delivery);
- es robe gown (USD_544866401), it chic swimsuit set (EUR), pt-BR robe gown, sv charcoal-cream-collar, a Daddy tee (en-US and sv), a de gown, and a Family other-language disapproval spot-check.

**Added:**

| Item | Where it shows | What to read |
|---|---|---|
| Maternity's 8 translated titles, **cs** (fea658e, 20:14:39–43Z) | CZK_544800865 offers | the offer title equals the new cs search title; Approved; no new issue |
| Maternity titles, **fi** | fi offer if it exists (feed label not yet confirmed; try EUR_544800865 first) | same as cs. If there's no fi offer, note "storefront-only" |
| Maternity titles, **ko** and **ru** | **no feed offers** in either language | storefront check only: the title renders on the /ko and /ru product pages. Not a Merchant item |
| Family fabric on doodle-christmas-tree and sky-blue-stripe (20:14–20:15Z); Mommy fabric Wool 100% on argyle-wool | en-US US offers | Material = cotton/polyester (Family 2) or wool (argyle-wool); Approved; no new issue |
| Maternity es search pairs on feather (20:35:30Z) and ruffle-trim (20:35:42Z), bb7310d | USD_544866401 offers | new es title on the offer; Approved; no new issue |
| Mommy sv search title on red-gingham (20:30:31Z) | SEK_544800865 offer | new sv title on the offer; Approved |
| Maternity es product_type on 31 listings (20:43:47–20:51:58Z) | USD_544866401 offer of dotted-tulle-off-shoulder gown | Product type shows «Vestidos de embarazada»; Approved; no new issue |
| Daddy ro navy-raglan search pair («Bluze sport», 20:46:34Z) | RON_544800865 offer | new ro title on the offer; Approved |
| Daddy navy-raglan sv and it search titles (after ~20:49Z) | SEK_544800865 and EUR_544800865 offers | new titles on the offers; Approved |
| SEO's collection-copy changes | **no feed effect**: collection H1, intro and guide come from theme snippets, not product data | spot-check 1 changed collection page live (cache-busted) for the new copy; no Merchant read |

Order: the suffix test first (pick: whether the nordic+polar test is worth running this season), then the translated offers, then the storefront-only checks.
