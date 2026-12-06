
# Lote 8 (2026-12-06, read-only; Chrome test profile verified; tab closed)

## 1. Limited 67.4K and not approved ~1K (Products → Needs attention, all 9 issue types; offers = variant × country/language)
| Issue | Offers | Countries | Fixable from Shopify? |
|---|---|---|---|
| Over capacity for Shopping ads (CSS program) | 56,017 (20.3%) | CSS countries (EU) | No. Ads only; free listings are not affected. Ignore while ads are off. |
| Missing shipping info in some countries | 8,801 (3.2%) | Bulgaria, Croatia, India + 3 (same as Nov: MT, IL, KR) | No. Merchant setting (add BG/HR/MT shipping or drop IN/IL/KR). Already in the owner list. |
| Missing product price | 73 | Google-crawled offers (hi/IN etc.) | No (crawl source) |
| Missing Korean business registration number | 33 | KR | No (drop KR) |
| Unsupported currency | 33 | KR etc. | No |
| Missing [availability] | 31 | crawled offers | No |
| Mismatched shipping currency | 9 | RO etc. | No (Merchant shipping) |
| Sale of live animals (false positive) | 6 | IN/hi | No |
| Product page unavailable | 5 | archived products | No; ages out |
Overview: 212K approved, 67.4K limited (+18.3K in 7 days, which is the ads-capacity line growing with today's new listings), 999 not approved (+371), 126 under review. **Nothing is fixable from Shopify fields.** Free-listing reach is limited only by the missing-country shipping, which is owner-gated.
New notice on Overview: Google wants all product images to meet 500×500 px by 2027-01-31. Not checked yet; next read.

## 2. Summer family sets (top 3: Ivory Stripe Cargo 13.4K/1, Scarlet Blossom 9.6K/0, Fresh Blue Plaid 6.0K/1)
- **Searches** (Search Console, web, 3 months, ivory-stripe-cargo page; Shopping-tab queries are not in GSC): "family outfits" 54, "matching family outfits" 37, "retailers with matching family clothing sets" 25, "matching outfits for family" 19/1 click, "family matching sets" 14. These are broad head terms with no season word, which in December mean Christmas intent.
- **On Google Shopping (US, "matching family outfits", 2026-12-06):** all 10 of our cards on the page are summer sets. Competitors in the same rows show Christmas pajamas and family-group photos (PatPat $19.89 with 4.5★ (49 reviews); Children's Place).
- **Photo:** our card shows the variant's photo, which is a flat-lay of ONE piece. Ivory Stripe Cargo shows a single ivory shirt; Scarlet Blossom and Fresh Blue Plaid variants also link to piece flat-lays (checked in Shopify: every Dress/Shirt/Shorts variant links its own piece image). The family photo is only the product's featured image.
- **Title:** Google rewrites our title by putting the variant word into the brand: "Dress Child Like Mommy Ivory Stripe Cargo Matching Family Set", "Child Dress Like Mommy Terracotta Tile…". The " | Dress Like Mommy" suffix in the SEO title is being moved to the front and mixed with the "Dress"/"Child" option values.
- **Price shown:** $21.99 (was $34) for Ivory; $26.99 / $24.99 Terracotta. Competitive with PatPat; price is not the problem.
- **One fix each (Family Matching):**
  1. Ivory Stripe Cargo: link every variant to the family photo (featured image) so Google shows the family. Today the shirt-only flat-lay is shown. These variants are roles, not colours, so the photo-per-colour rule doesn't apply. This also matches the Pinterest parent-image rule.
  2. Scarlet Blossom: same variant-image fix. Title start "Summer Red Floral Family Set – Scarlet Blossom" (season word first, so December head-term searches stop matching it).
  3. Fresh Blue Plaid: same variant-image fix. Title start "Summer Blue Gingham Family Set – Fresh Blue Plaid".
- **Across the catalogue (owner/SEO decision):** drop " | Dress Like Mommy" from SEO titles, or give Google a separate title (supplemental feed title column, US/English). Google turns the suffix into "Dress Child Like Mommy …" on every set with Dress/Child options. This is the biggest title quality issue I've seen. Title change = owner/CEO packet.

## 3. Price competitiveness
Not available. Analytics → Pricing shows no sale-price suggestions ("not eligible"); there is no price benchmark report in the account. The Competitors tab only gives visibility overlap: Walmart 86%, Target 69%, Etsy 67%, Macy's 32%, milkandbaby.com 13%. Our visibility is 100% organic; the leaders are about 90% ads. Nothing to list.

## 4. Spanish Christmas offers (Google Shopping MX, "pijamas navideñas familiares", 2026-12-06)
- Title: Spanish, yes ("Pijamas navideños familiares – Pueblo nevado / Tres árboles / We Are Family…"). Google again puts the brand first plus "Infantil": "Dress Like Mommy Infantil Pijamas navideños familiares – …".
- Currency: shown as MX$652.11 / MX$711.41 with "(USD 33/36)", i.e. priced in USD and converted (MXN can't be enabled on this plan). Correct, but it marks us as a foreign seller.
- Photo: winter family photos (Christmas pajamas on a family), fine.
- **Likely cause: price.** Neighbouring cards are MX$177–531 (Zapaka MX$177–531, PatPat MX$395–435, Amazon MX sellers MX$200–405); ours are MX$652–711 for the child size. Prices are the owner's: list only, goes to the January price review.

# Lote 9 (2026-12-06, read-only)

## 500×500 image check (Google rule from 2027-01-31), Shopify Admin API, 355 ACTIVE products
- First photo under 500 px: **0**.
- Variant photo under 500 px: **0**.
- Any gallery image under 500 px: 6 products, 1 image each. All are a later gallery image (position 3 or 5), which Google takes as additional_image_link. Owners:

| Handle | Position | Size | Owner |
|---|---|---|---|
| matching-dad-son-navy-tropical-cotton-shirts | 3 | 538×423 | Daddy & Me |
| matching-dad-son-cotton-hawaiian-shirts-palm-print-men-kids | 3 | 538×403 | Daddy & Me |
| matching-dad-and-son-green-stripe-swim-trunks-beach-shorts | 3 | 416×403 | Daddy & Me |
| red-striped-cuff-daddy-and-me-sweaters | 3 | 618×391 | Daddy & Me |
| charcoal-layered-daddy-and-me-sweaters | 3 | 562×499 | Daddy & Me |
| blue-tropical-floral-family-matching-beach-dress-and-shirt-set | 5 | 444×574 | Family Matching |

Risk is low: main and variant images all pass. If Google drops an additional image, the offer still shows. Fix when convenient: re-export at 800 px or more, or remove.

## Baselines for re-read on 2026-12-19 / 2026-12-20 (Merchant performance, 28 days to 2026-12-04, all countries unless noted)
**A. Variant-photo test (Family Matching links all variants to the family photo).** Sums of the top-500 offers, so lower bounds:
| Set | Impressions | Clicks | CTR |
|---|---|---|---|
| Ivory Stripe Cargo | 13,405 | 1 | 0.007% |
| Scarlet Blossom | 9,623 | 0 | 0% |
| Fresh Blue Plaid | 6,043 | 1 | 0.017% |
Control: the other 7 summer sets (Tropical Meadow 4,665/0, Skyfade 4,665/0, Bluebell Meadow 3,106/0, Lavender Hydrangea 2,913/0, Terracotta Tile 2,693/0, Tropical Garden 2,132/0, Sunshine Daisy 1,822/0). Change time: Family Matching sends it. Re-read the same view (all-country Products report, top 500 offers, 28 days) and also the US Shopping card photo for "matching family outfits".

**B. The 17 listings activated 2026-12-05/06:** baseline = 0 impressions / 0 clicks (no row in the US report; not yet ingested). The 17: puff-sleeve-ruffle-cloud-high-slit-maternity-gown, cable-knit-siblings, navy-raglan-siblings, navy-raglan-family, red-diamond-knit mommy-and-me / couples / family / daddy-and-me / siblings, burgundy-heart-knit mommy-and-me / siblings, navy-raglan couples / daddy-and-me, nordic-yoke-couples, nordic-half-zip-couples, red-heart-couples, vintage-argyle-couples.

**C. Translated titles in six EU markets** (Customer country filter, 28 days to 2026-12-04):
| Country | Offer rows with impressions | Products clicked | Clicks (rows) | English-title products | Brand-translated titles |
|---|---|---|---|---|---|
| RO | 431 | 9 | 12 (dashboard 11) | 29 | yes («Îmbrăcați-vă ca mami») |
| CZ | 166 | 1 | 1 | 3 (+ English summer set names) | yes («Oblékej se jako máma») |
| NL | 419 | 2 | 3 | 79 | yes («Verkleed je als mama») |
| IT | 500+ (cap) | 3 | 3 | 31 | yes |
| PL | 556 | 9 | 13 (dashboard 15) | 29 | yes («Ubierz się jak Mama») |
| DE | 500+ (cap) | 5 | 6 | 75 | yes («Kleide dich wie Mama») |
Re-read with the same filter. Success = fewer English/brand-translated titles and more offers above "<20" impressions.

## Watch
On the next Shopify→Google ingest: re-read the 17 listings (approval, title as shown, image), plus pom-pom-star out of stock. Report to the CEO in one message.

## Photo test started (baseline A)
Family Matching changed it at 2026-12-06T02:37Z: every variant of ivory-stripe-cargo, scarlet-blossom and fresh-blue-plaid now links to the family first photo (image_link changes). Only these 3 changed. Re-read on 2026-12-19 against baseline A and the 7 control sets.

## Ingest check (2026-12-06, Merchant data last updated 9:37 PM Dec 5, account time)
- All 17 listings of Dec 5–6 are in Google: 33 offers each, all In stock. Each shows a mix of Approved and Limited, with 1–6 Approved among the 13 visible rows. "Limited" sits on EU offers, which matches the Shopping-ads capacity limit (ads only); no disapproval. No product reported under review.
- Title gap: some new listings show the ENGLISH title in some languages (e.g. vintage-argyle couples in CZ (CZK) and one euro market; Red Diamond Knit Mommy & Me / Siblings, Nordic Yoke Couples and Burgundy Heart Siblings rows in English). Translations for these new listings are incomplete in some languages. Passed to SEO with the rest of the translation work.
- pom-pom-star-family-matching-sweaters: Out of stock on all offers. Correct.
- Account: "not showing on Google" fell from 1.13K to 618.
- Family Matching category fix (5 listings, ~02:55Z) is logged; it reaches the feed at the next ingest. Re-read with the 12-19 checks.

## Count settled: child sizes sent as adult (2026-12-06)
Exact figure from a dry run of `ops/scripts/fix_variant_age_group.py`, read-only, all ACTIVE products: **365 sizes in 21 products** (kids 225, toddler 131, infant 9). It includes today's new listings. Plan file, ready to apply: `ops/category-team/state/merchant-age-group-plan-2026-12-06.json`.
- My earlier "357 + 42 = 399 sizes / 24 products" was an estimate. 24 counted products with any unlabelled child variant, including some whose product value is already "kids". Use 365/21 from now on.
- "109 products" is a DIFFERENT fix: products with no `condition` value (would be set to "new"). It is not the age group.
