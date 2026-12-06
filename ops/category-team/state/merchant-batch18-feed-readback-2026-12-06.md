# Merchant batch 2026-12-06 (evening): today's listing changes, sold-out listings, draft pre-check

Read-only. No Merchant Center or Shopify writes. Sources:
- Shopify Admin (all 357 active listings plus 4 drafts).
- Merchant item pages on the test profile: US English, US Spanish, AU and MX Spanish offers.

## 1. Today's listing changes: Shopify data and what Google shows
- **Summer colours** (Family Matching, 16:04–16:12Z): all correct in Google, with 0 issues. Read 1–8 minutes after sync.

  | Set | Google colour |
  |---|---|
  | Sunset Ombre | Blue/Green/Purple; Spanish offers (US and MX) "Azul/verde/morado" |
  | Willow Wildflower | Beige |
  | Coastal Blue Stripe | Blue/White in US, AU and MX Spanish |
  | Ivory Linen | Beige, pattern Solid |
  | Picnic Plaid | Unchanged on purpose: its variant colour wins |

  Remaining: Sunset Ombre's pattern shows "Solid", which is wrong for tie-dye. Pattern is packet D (Frank's yes).
- **Daddy baby sets** (10 tee/onesie sets plus the striped cardigan family set). Today's change was to the size-chart translations in the description, which Google doesn't read.
  - Shopify: 12 listings with baby sizes. Every baby variant has age_group infant, matching its size: 34 variants.
  - Google, 3 read:

    | Set | Size | Age | Gender | Colour | Synced |
    |---|---|---|---|---|---|
    | pizza-slice | Baby 6-9 months; Spanish "Bebé de 6 a 9 meses" | Infant | Unisex | Black | 26 minutes before the read |
    | striped-tie | Baby 6-9 months | Infant | Unisex | Black | |
    | bestie-heart | Baby 6-9 months | Infant | **Male** | **none** | |

    All have 0 issues. Bestie-heart's male gender and missing colour existed before today and weren't caused by today's work (note to Daddy & Me).
- **cream-chiffon.** Today's change was to the size-chart translation in the description, which Google doesn't read.
  - Google: Child 2-3 Years / Toddler / Female / White, 0 issues.
  - The Spanish offer reads "Niña 2-3 años".
- **Old values still showing in Google: 0.** No sync lag remaining.

## 2. Sold-out listings in free listings
- Shopify has 3 active listings with every variant unavailable:
  - nordic-heart-reindeer-family-matching-sweaters (13/13)
  - red-plaid-family-matching-tops (22/22)
  - pom-pom-star-family-matching-sweaters (16/16)
- Google shows all 3 as **Out of stock** and Approved (US). nordic-heart also reads Out of stock on AU and MX Spanish. Updated 10–14 hours before my read.
- Active listings fully sold out but shown in stock: **0**.

## 3. Drafts: what Google will need at activation
| Draft | Gender | Age group (product) | Age per size | Colour | Material | Google category |
|---|---|---|---|---|---|---|
| love-you-heart-siblings-matching-sweatsuits | unisex | kids | **missing** (12 variants) | Color option Gray/Cream; color-pattern Gray+Beige | Cotton/Polyester | from Shopify category (Baby & Children's Outfits): OK |
| scribble-heart-siblings-matching-sweatshirts | unisex | kids | **missing** (28) | Color option White/Pink/Light Blue/Red | Cotton | Sweatshirts: OK |
| scribble-heart-couples-sweatshirts | unisex | adult | missing (24); not needed, all sizes are adult | Color option, 4 colours | Cotton | Sweatshirts: OK |
| red-heart-daddy-and-me-sweaters | male | **adult** | **missing** (13) | no Color option; color-pattern Beige+Red → "beige/red" | **4 materials** (Acrylic/Modal/Polyester/Nylon) | Sweaters: OK |

What this means at activation:
- **red-heart-daddy:** every child size, including Child 6-12 Months, would go to Google as Adult. That is the worst gap. Needed per size: 6-12 Months = infant; 1-2, 2-3 and 4 Years = toddler; 5-6 to 11-12 Years = kids; 13-14 Years and Father = adult.
  - Also:
    - Product gender "male" applies to every child size. Fine if the listing is for sons; "unisex" on child sizes if it's for any child.
    - Google takes at most 3 materials; keep the main 3.
- **Siblings, both listings:** 2-3 and 4 Years would go as "kids"; correct is toddler. Child 13-14 Years would also go as "kids"; correct is adult (see the settled value below). The rest are right.
- **Settled value, Child 13-14 Years = adult** (CEO asked, 2026-12-06). Google's age_group page defines kids as "5-13 years old" and adult as "typically teens or older (13 years old or more)": https://support.google.com/merchants/answer/6324463. A 13-14 size fits ages 13 and 14, which Google counts as adult. Same value on every draft (Daddy red-heart already has adult; Siblings scribble-heart sets adult).
- google_product_category and mm-google-shopping.color are empty on all 4. That's fine: the app uses the Shopify category and the colour option or color-pattern.

## Recommendation
1. Before activation, each owner sets mm-google-shopping.age_group per variant on red-heart-daddy (required) and on the 2 Siblings drafts (recommended), using the size→age map above. Same method as the father-son shirt sets.
   - Gate: if the CEO counts this as an age_group write under Frank's rule, it goes into the 365 child-size packet instead. My view: it's a new listing being created correctly, not a bulk change to live listings.
2. Nothing new for Frank beyond the 4 decisions already listed.
3. Title test read stays at 2026-12-07 03:30Z.
