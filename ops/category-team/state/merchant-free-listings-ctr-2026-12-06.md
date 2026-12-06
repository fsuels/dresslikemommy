# Free listings: low CTR, no-click and attribute gaps (2026-12-06)

Read-only. Nothing written to Merchant or Shopify. Shopify read 2026-12-06 via Admin API.

## 4. Category attributes on the listings activated 2026-12-05/06 (16 active products created since Dec 4; brush-heart was Dec 4)

All 16 have shopify color-pattern, fabric and target-gender, and condition=new plus mm-google-shopping gender/age_group at product level.

| Handle | Gap | Effect in Google | Owner |
|---|---|---|---|
| puff-sleeve-ruffle-cloud-high-slit-maternity-gown | no shopify `size`, no shopify `age-group` (product age_group adult is set) | weaker size filter match | maternity expert |
| navy-raglan-family-matching-sweatshirts | no shopify `size` | weaker size filter match | family-matching expert |
| navy-raglan-family-matching-sweatshirts, red-diamond-knit-mommy-and-me, burgundy-heart-knit-mommy-and-me, red-diamond-knit-family-matching, red-diamond-knit-daddy-and-me, navy-raglan-daddy-and-me | product age_group = adult, 7 child variants each have no variant age_group = 42 child sizes sent as adult | child sizes shown to adult searches; same issue as the 357-variant fix waiting for Frank | listing workflow (fix needs Frank's yes) |
| cable-knit-siblings, navy-raglan-siblings, red-diamond-knit-siblings, burgundy-heart-knit-siblings | product age_group = kids, no variant value; 1-2 Years would be toddler | minor | none now |
| couples (4) and brush-heart | no gap | — | — |

Reference: brush-heart-love-family (Dec 4) already has a variant age_group on all 42 child variants, so the workflow can do it; today's batch skipped that step.

## SEO meta-title test baseline (SEO request 2026-12-06; re-measure 2026-12-20)
Source: Merchant performance scrape 2026-12-05, US, free listings, last 28 days (to Dec 4), before the 2026-12-06 change. The all-country click column is the 28-day all-country free-click scrape.

| Role | Handle | Product id | US impressions 28d | US clicks 28d | US CTR | All-country clicks |
|---|---|---|---|---|---|---|
| test | pure-joy-heart-family-matching-hoodies | 9476364533857 | 459 | 6 | 1.31% | (Merchant title «Family Matching Hoodies - Fleece»; match probable) |
| test | family-matching-cable-knit-sweaters-heart-embroidered-unisex-pullovers | 7241063825505 | 363 | 0 | 0% | 2 |
| test | pink-resort-ruffle-mommy-and-me-dresses | 7607758422113 | 269 | 0 | 0% | 2 |
| control | nordic-yoke-family-matching-sweaters | 9474007629921 | 992 | 17 | 1.71% | 40 |
| control | cute-matching-mom-and-daughter-cartoon-pajama-set-fun-and-cozy-sleepwear | 7228788867169 | 262 | 2 | 0.76% | n/a |

Caveat: Merchant free listings show the Shopify product title, not the SEO meta title. A meta-title change should not move these numbers. Use Search Console web results as the main measure; Merchant is the no-change check. On 2026-12-20, re-read the same view and window length.

## Key fact found today: Merchant offer titles = Shopify SEO title + variant
Performance report rows read "<SEO meta title> <variant>". Examples: nordic-yoke = "Matching Family Sweaters – Nordic Knit | Dress Like Mommy Adult 3XL / Cream"; ivory-stripe-cargo = "Ivory Stripe Cargo Matching Family Set | Dress Like Mommy …". Foreign offers use the translated SEO title. So SEO title work is also Google Shopping title work. (Corrects my earlier note to SEO.)

## 1. 20 products with the most impressions and CTR below the account average
Merchant → Analytics → Products → Performance, last 28 days, all countries, Ads+Organic (ads are off). Account: 472.76K impressions, 1.06K clicks, CTR 0.22%. Built from the 500 highest-impression offers, summed per title (a product's other offers are not included, so totals are lower bounds).

| # | Title start shoppers see (Merchant) | Impr. | Clicks | Store price (from) | Likely cause | One fix | Owner |
|---|---|---|---|---|---|---|---|
| 1 | Ivory Stripe Cargo Matching Family Set | 13,405 | 1 | $19.99 | summer set served in December | exclude summer sets from free listings until March (excluded_destination via Google app or a Merchant rule), or retitle "summer" so it stops matching winter searches | merchant (packet) + family-matching |
| 2 | Scarlet Blossom Matching Family Set | 9,623 | 0 | $23.99 | summer | same as 1 | same |
| 3 | Fresh Blue Plaid Family Matching Set | 6,043 | 1 | $28.99 | summer | same | same |
| 4 | Navidad Alegre y Bendecida Pijamas familiares (es) | 5,823 | 5 | — | Spanish offer (MX/ES), old product name | check the photo and price in MX; Christmas is in season | SEO (es title) |
| 5 | Que Nieve Pijamas familiares (es) | 4,784 | 2 | — | same | same | SEO |
| 6 | Tropical Meadow Family Matching Set | 4,665 | 0 | $21.99 | summer | same as 1 | family-matching |
| 7 | Skyfade Family Matching Set | 4,665 | 0 | $21.99 | summer | same as 1 | family-matching |
| 8 | Plaid Reindeer Family Pajamas | 4,498 | 2 | — | generic start, many sellers use the same words | design-first title (SEO test model) | SEO |
| 9 | Snowy Village Stripes Family Pajamas | 4,065 | 1 | $32.99 | Christmas, in season; title OK | test main photo (whole family on white) | family-matching |
| 10 | Suéteres navideños familiares – Renos nórdicos (es) | 3,619 | 0 | $32.99 | es offer | check es title and photo | SEO |
| 11 | Bluebell Meadow Matching Family Set | 3,106 | 0 | $23.99 | summer | same as 1 | family-matching |
| 12 | Pijamas navideños familiares – We Are Family rojo (es) | 3,052 | 2 | — | es | — | SEO |
| 13 | Lavender Hydrangea Matching Family Set | 2,913 | 0 | $38.99 | summer, highest price of the sets | same as 1 | family-matching |
| 14 | Terracotta Tile Matching Family Set | 2,693 | 0 | $22.99 | summer | same as 1 | family-matching |
| 15 | Pijamas navideños familiares – Fair Isle (es) | 2,609 | 0 | $32.99 | es | — | SEO |
| 16 | Suéteres navideños familiares – Papá Noel con árbol (es) | 2,544 | 1 | — | es | — | SEO |
| 17 | Pijamas navideños familiares – Pueblo nevado (es) | 2,494 | 0 | $32.99 | es | — | SEO |
| 18 | Suéteres navideños familiares – Reno con luces (es) | 2,415 | 0 | — | es | — | SEO |
| 19 | Tropical Garden Matching Family Set | 2,132 | 0 | $24.99 | summer | same as 1 | family-matching |
| 20 | Sunshine Daisy Family Set | 1,822 | 0 | $28.99 | summer | same as 1 | family-matching |

Reading: about 52K impressions (11% of the account) go to 10 summer family sets with 2 clicks. They are served in December and use up impression share that Christmas items could get. The Spanish Christmas offers are the second block (about 30K impressions, about 0.05% CTR). Photo and price vs neighbours were not compared on the Google results page this round (no Shopping search done, to stay read-only and quick). A "—" price means the Merchant title did not match an active Shopify title one-to-one.

## 2. No-click products in RO, CZ, NL, IT, PL, DE (Customer country filter, 28 days)
Most offers in these countries get under 20 impressions (Merchant shows "<20"), so the "no click" lists below are mostly offers with little exposure, not offers that were seen and ignored.

| Country | Offer rows | Products clicked (clicks) | 5 no-click products with the most exposure | Likely cause |
|---|---|---|---|---|
| RO | 431 | 9 (12) | Rochie pentru gravide umerii goi și șliț (72 impr.); Rochii mamă și fiică floarea-soarelui (33); Pijamale Crăciun Ren și carouri (9 offers <20); Carouri roșii (7); Fair Isle (7) | low exposure; 29 English titles; brand translated |
| CZ | 166 | 1 (1) | Těhotenské tylové šaty s volány (7 offers); Bluebell Meadow Family Set (6, English, summer); Radostné a požehnané Vánoce pyžama (6); Sob zamotaný ve světýlkách (6); Ať sněží (5) | low exposure; English summer titles |
| NL | 419 | 2 (3) | Ivory Stripe Cargo Matching Family Set (11 offers, English, summer); Zwangerschapsjurk blote schouders split (8); gestippelde tule (8); geplisseerde ruches V-hals (7); Fresh Blue Plaid (6, English, summer) | 79 English titles; summer; one Romanian title in NL |
| IT | 500 (cap) | 3 (3) | We Are Family rosso (55 impr.); Righe e villaggio innevato (51); Cappelli natalizi coordinati (31); Abito premaman tulle volant V (25); Abito premaman spacco mantella (23) | Christmas offers seen and not clicked; 31 English titles; brand translated |
| PL | 500 (cap) | 9 (13) | Niech Pada Śnieg piżamy (70); We Are Family w Czerwieni (54); Tęczowe Paski "| Ubierz się jak Mama" (43); Plisowana sukienka ciążowa (42); Fair Isle piżamy (37) | Christmas pajamas seen, not clicked; brand translated |
| DE | 500 (cap) | 5 (6) | Family Matching Cardigans - Red Cable Knit (93, English); Elfenbeinfarbenes plissiertes Umstandskleid (35); Umstandskleid Plisseevolants (32); Strickjacken Mutter Tochter "Mama L" (24); Schulterfreies Umstandskleid Rüschentüll (20) | 75 English titles; brand translated "Kleide dich wie Mama" |

Price/currency: from batch 7, RON/PLN/CZK show at most +1.5% drift vs the store, and the delivery promise is 9–15 business days vs the store's Dec 24–31 estimate. Neither is the main cause at these volumes; the titles are. Translation problems were sent to SEO on 2026-12-06.

## 3. ACTIVE in-stock products with zero impressions (28 days)
Method: all 14,701 US offer rows in the performance report (28 days, US customers) were summed by title and matched to the SEO titles of the 353 ACTIVE Shopify products (all in stock, all on the Google channel). Products with no matching row were then checked by keyword for old or translated titles.

- **21 of 353 had no US impressions.**
  - **16 are the listings created 2026-12-04 to 2026-12-06.** They are too new: the first ingest is still going (brush-heart, the Cloud gown, the cable-knit/navy-raglan/red-diamond/burgundy-heart families, the nordic-yoke and half-zip couples). Nothing to fix except the attribute gaps in section 4.
  - **5 are old summer items:** tropical-zip mommy-and-me swimsuits; love-grows, cute-dinosaur and eternal-love family T-shirts; green-tropical-leaf daddy-and-me swim shorts. They have only "<20" rows under Spanish or old titles. Merchant shows them approved or "Limited" with no blocking issue (tropical-zip offer read: Approved in PL/ES/DK, Limited in CH/GR, low click potential). The cause is the season, not a data error. Nothing to fix from Shopify fields.
- 3 more looked like zero but are not: pure-joy-heart hoodies, embroidered-heart sweaters and pink-resort-ruffle dresses got new SEO titles today, so their rows still carry the old titles (baseline above: 459, 363 and 269 US impressions).
- Account context (Overview, 2026-12-06): 275K offers; 212K approved, 67.4K limited (+18.3K over 7 days), 1K not approved, 137 under review. "Not showing on Google": 1.13K offers. The limited count is up again; I'll recheck the cause at the next read (last time the jump was the Shopping-ads capacity limit, which does not apply to free listings).
- **Fixable from Shopify fields now: none** beyond section 4 (child age_group on 6 new listings, size on the Cloud gown and navy-raglan-family).

## First three fixes (recommendation)
1. **Child age_group on the existing 357 variants plus the 42 from today** (Shopify metafield; owner yes is pending; the CEO has put it first). It puts child sizes in front of kids searches, in season and right now.
2. **Fix translated SEO titles** (owner: SEO). Keep "Dress Like Mommy" untranslated, translate the English titles in NL/DE/IT/RO/PL, and fix the Romanian title in the NL feed. Merchant titles come from SEO titles, so this changes Google titles in 6+ markets at once.
3. **Stop serving the 10 summer family sets in winter** (about 52K impressions, 2 clicks in 28 days). Packet option: a Merchant rule or Google & YouTube app exclusion for the "Matching Family Sets" summer group until March. This is a Merchant/app write, so it needs Frank's yes. It frees impression share for Christmas items. A cheaper alternative with no write: leave them as is. Impressions are free, so the gain is only indirect (account-level CTR and quality signal). I recommend the exclusion only if Frank wants a cleaner account; otherwise fixes 1 and 2 come first.
