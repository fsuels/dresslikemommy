# Merchant batch 32 (2026-12-06, before 19:16Z; clock times first written here were estimates, corrected): attribute gaps by category, child offers sent as "Adult", striped-cardigan readback

Read-only. No Shopify or Merchant writes.
- Chrome: test profile, used only while the rotation said WAIT (checked 19:1xZ). One tab, closed afterwards.
- Shopify: Admin API read of all **357 active products** (scratch file, not in repo). Plus a **dry run** of `ops/scripts/fix_variant_age_group.py`, which wrote nothing.

## 1. Key finding: child sizes on 23 listings reach Google as "Adult"
**Merchant item pages, read at about 19:1xZ:**

| Offer | Variant | Age group Google has | Correct |
|---|---|---|---|
| scribble-heart-family-matching-sweatshirts (en-US) | Child 2-3 Years / White | **Adult (13+ years old)** | toddler |
| argyle-wool-mommy-and-me-cardigans (en-US) | Child 4 Years / Gray | **Adult (13+ years old)** | toddler |
| dotted-tulle maternity gown (en-US) | Red / US 2 | Adult | Adult, correct |
| nordic-yoke-couples-sweaters (en-US) | Woman S / Cream | Adult | Adult, correct |
| striped cardigans it | Bebè 0-6 mesi | Infant | correct (variant value set) |
| striped cardigans sv | Baby 1-2 år | Toddler | correct (variant value set) |

**Cause:**
- Google takes age_group from the variant metafield `mm-google-shopping.age_group`. If that is empty, it uses the product's.
- On these listings the product value is "adult", and the child variants have no value of their own. So every child size is sent as Adult.

**Affected (Shopify read):**

| Team | Listings | Child variants |
|---|---|---|
| Family | 16 | 347 |
| Mommy | 5 | 37 |
| Daddy | 2 | 14 |

- **Family:** scribble-heart, hooray-sun, happy-faces, pure-joy-heart hoodies, cute-happy-bunny-bear, panda, make-life-sweet, duck-parade, one-big-star, san-francisco, sky-blue-stripe, doodle-christmas-tree and navy-raglan sweatshirts; red-heart, nordic-half-zip and red-diamond-knit sweaters.
- **Mommy:** argyle-wool cardigans, heart-button cardigan-dress sets, puppy-good-night fleece pajamas, red-diamond-knit sweaters, burgundy-heart-knit sweaters.
- **Daddy:** red-diamond-knit sweaters, navy-raglan sweatshirts.
- **Not a problem:** the 9 Siblings listings also have no variant values, but their product value is "kids", so Google gets kids.

**Dry run** of `fix_variant_age_group.py --handles <the 32 listings>`:
- **364 changes on 20 products:** 224 kids, 131 toddler, 9 infant.
- Labels map like this: Child 2-3 Years and Child 4 Years → toddler; Child 5-6 Years and up → kids; Child 6-12 Months → infant.
- The script only touches variants where Google receives missing or "adult" and the age can be proved from the label.
- The gap between 23 listings / 398 variants and 20 / 364 is labels the script can't prove or doesn't treat as child. Those are left for the owners to check.

**Why it matters:** a 2-3 year sweatshirt offer labelled Adult is shown and grouped as adult clothing. This hits the December sweatshirt and sweater listings that are drawing impressions now.

**What fixes it:** run the existing script with `--apply --out <before.json>`; `--rollback <before.json>` undoes it. This is an **age_group bulk write, so it needs Frank's own yes.** The packet below is ready.

## 2. Other attribute gaps by category (product-level Shopify fields the Google app reads)

| Team | Active | No colour metafield | …and no Color option either (real colour gap) | No shopify.fabric | Product age group missing |
|---|---|---|---|---|---|
| Family | 146 | 10 | **5** | 47 | 0 |
| Mommy | 112 | 34 | 0 | 39 | 0 |
| Daddy (incl. 18 men/boys shirts) | 51 | 11 | **2** | 11 | 0 |
| Maternity | 31 | 0 | 0 | 0 | 31 (Google infers Adult, which is correct) |
| Couples | 8 | 0 | 0 | 0 | 0 |
| Siblings | 9 | 0 | 0 | 0 | 0 |

- Every active product has a product category, and all of them are Apparel. Gender is set on all of them.
- **Real colour gaps** (no colour anywhere Google can read it):
  - Family: tropical-floral shirt-and-dress set, tropical-palm-floral shirt-and-dress set, blue-tropical-floral beach dress-and-shirt set, beach outfits with floral dresses and shorts, rainbow-stripe set.
  - Daddy: the mr-fix-it/mr-broke-it tee and the daddy-baby-bestie-heart tee.
  - Colour is required for apparel. Owners can add it as a colour metafield, with no option change.
- **Fabric:** 97 listings have no shopify.fabric, mostly summer swim and older sets. Material is optional for Google. The full-blend rule means each one needs the real blend from its owner, not a guess. It's low priority versus age group.
- **Maternity:** no age group at product or variant level, but Google shows Adult (inferred), which is right. No action.

## 3. Striped-cardigan readback (Family, it 18:26:13Z, sv 18:26:54Z)
- it (EUR_544800865), Bebè 0-6 mesi: "Cardigan Coordinati per Famiglia - Righe Blu Navy e Rosse | Dress Like Mommy Bebè 0-6 mesi / Strisce". **Approved**, 0 issues, updated 9 minutes before the read, age group Infant.
- sv (SEK_544800865), Baby 1-2 år: "Matchande koftor för familjen — Marinblått och rött, randigt | Dress Like Mommy Baby 1-2 år / Ränder". **Approved**, 0 issues, updated 8 minutes before the read, age group Toddler.
- The offer IDs keep the product ID (shopify_US_7227418738785_…), so the item group is unchanged.

## Approval packet: age group (for Frank, through the CEO)
- **What:** set the variant age_group on the child sizes of 20 listings (Family, Mommy, Daddy): 364 variants, values from the size label (toddler/kids/infant).
- **Before:** Google gets "Adult" for these child sizes, as read on the scribble-heart and argyle offers.
- **Tool:** the existing `ops/scripts/fix_variant_age_group.py`. Dry run already done. It writes a before-state file with `--out` and undoes with `--rollback`.
- **After:** read back 3 offers in Merchant (one Family, one Mommy, one Daddy) once synced. Expect Toddler or Kids, and the item group unchanged.
- **Risk:** low. The metafield isn't on the storefront; it's a Google attribute only. The offer IDs don't change.
- **Recommendation: yes.** It's the largest wrong-data item in the feed right now, and it touches the December sweatshirts.

## Update (before 19:16Z; "19:30Z" was an estimate): the CEO accepted the batch; the write waits for Frank's own yes, passed on by the CEO

**Dry run split by owner** (`fix_variant_age_group.py --handles <owner's list>`, nothing written):

| Owner | Sizes to change | Listings | Values |
|---|---|---|---|
| Family | 317 | 14 | toddler 116, kids 192, infant 9 |
| Mommy | 33 | 4 | toddler 9, kids 24 |
| Daddy | 14 | 2 | toddler 6, kids 8 |
| **Total** | **364** | **20** | |

- **Left out by the script:** red-heart and nordic-half-zip (Family) and heart-button (Mommy), with 1 child size each. The script finds nothing it can change on them now.
- **Readback after a yes** (Merchant, en-US; expected value):

| Owner | Offer | Expected |
|---|---|---|
| Family | scribble-heart, Child 2-3 Years / White (shopify_US_9475650486369_48922924515425) | Toddler |
| Mommy | argyle-wool cardigans, Child 4 Years / Gray (shopify_US_9477258674273_49006078623841) | Toddler |
| Daddy | red-diamond-knit sweaters, Child 5-6 Years / Red (shopify_US_9609735995489_51281515315297) | Kids |

- Item groups are unchanged; offer IDs keep the product ID.
- **Colour gaps sent to owners:** Family 5 (19:2xZ), Daddy 2 (19:3xZ). They propose the colour values; the CEO decides.
- **Mommy's pl range restore** («lata» → «lat», 18:36–18:45Z), readback at 18:4xZ on cream-heart (PLN): «Dziewczynka 2-3 lat» and «3-4 lat», Approved, 0 issues, age group Toddler. The feed shows the restored ranges; no disapprovals.
