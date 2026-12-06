# Merchant batch 27 (2026-12-06, about 18:00Z): maternity pl/ro titles, item issues, pl/ro handles by owner

Read-only. No Shopify or Merchant writes.
- Chrome: test profile, used only while the rotation said WAIT (17:58Z). One tab, closed afterwards.
- Shopify: Admin API reads of the pl/ro meta_title translations.
- Pajama titles in pl/ro were left out on purpose (owner's pajama hold).

## 1. Maternity pl/ro SEO titles in Merchant: 10 of 10 present, not truncated, none disapproved
Maternity wrote these at 17:51–17:53Z. Merchant updated the offers 7–9 minutes before my read.

| Lang | Listing (variant read) | Merchant title = Shopify meta_title + variant | Status |
|---|---|---|---|
| pl | tiered-ruffle (Czerwony / US 2) | Suknia ciążowa do sesji z falbanami z tiulu \| Dress Like Mommy | Limited* |
| pl | dotted-tulle (Czerwony / US 2) | Suknia ciążowa do sesji z tiulu w kropki \| Dress Like Mommy | Limited* |
| pl | ruffled-tulle (Różowy beż / US 2) | Tiulowa suknia ciążowa z odkrytymi ramionami \| Dress Like Mommy | Limited* |
| pl | tiered-tulle-sweetheart (Błękitny / US 2) | Tiulowa suknia ciążowa do sesji zdjęciowej \| Dress Like Mommy | Limited* |
| pl | ivory-pleated rosette | Plisowana sukienka ciążowa na sesję zdjęciową \| Dress Like Mommy | Approved (1 issue*) |
| ro | tiered-ruffle (Roșu / US 2) | Rochie de maternitate cu volane din tul \| Dress Like Mommy | Limited* |
| ro | dotted-tulle (Roșu / US 2) | Rochie de maternitate din tul cu buline \| Dress Like Mommy | Limited* |
| ro | ruffled-tulle (Bej rozaliu / US 2) | Rochie pentru gravide cu umerii goi, din tul \| Dress Like Mommy | Limited* |
| ro | tiered-tulle-sweetheart (Albastru celest / US 2) | Rochie de maternitate din tul albastru \| Dress Like Mommy | Limited* |
| ro | ivory-pleated | Rochie plisată ivoire de maternitate \| Dress Like Mommy | Approved (1 issue*) |

\*Opened on pl tiered-ruffle. The 2 issues are the known **ads-only** ones:
- "Over capacity for Shopping ads (in CSS program)", which limits visibility in Poland.
- "Personalized advertising: personal hardships".

Neither stops free listings, and neither comes from the titles.

**The other 3 maternity listings from the batch 26 lists are fixed in Shopify too** (API, 18:00Z):

| Listing | pl | ro |
|---|---|---|
| off-shoulder-sheer-tiered-ruffle robe gown | 58 (was 82) | 63 |
| ruffle-slit | 65 | 62 (was 71) |
| floral-tulle-cape | 63 | 60 (was 77) |

## 2. Item-level issues today (free listings; Needs attention, all fixes). Google lists 9, not 10.

| # | Issue | Offers today | Lote 8 | Fixable by expert listing data? |
|---|---|---|---|---|
| 1 | Over capacity for Shopping ads (CSS program) | 57,020 (20.6%) | 56,017 (20.3%) | No. Account-level ads capacity in EU CSS countries, and paid ads are ended. |
| 2 | Missing shipping info in some countries | 8,849 (3.2%) | 8,801 (3.2%) | No. It's a Merchant shipping setting for countries we don't ship to (BG/HR/IN and others). Leave it. |
| 3 | Missing product price | 69 | 73 | No. Crawled offers (Google reading pages), not the feed. |
| 4 | Missing Korean business registration number | 35 | 33 | No. A Korea account setting; Korea isn't a target market. |
| 5 | Unsupported currency | 35 | 33 | No. Market/currency setup. |
| 6 | Missing attribute: [availability] | 27 | 31 | No. Crawled offers, for example Japan (batch 26). |
| 7 | Mismatched currency in shipping information | 9 | 9 | No. Shipping currency in Merchant (RO and others). |
| 8 | Sale of live animals | 6 | 6 | No. Google false positive (IN/hi). Only an appeal fixes it. |
| 9 | Product page unavailable | 3 | 5 | No. All 3 are one **ARCHIVED** listing, grapevine-mommy-and-me-pajamas (Mother One Size, en/sv/fr). Its page is gone, so Google will drop the offers. Nothing to do: it's archived, and it's a pajama. |

**Reading:**
- The counts are flat against Lote 8.
- **None of the 9 is fixable by listing data the experts own.**
- The title passes added 0 issues.
- The real listing-data gaps (titles, the fabric blend) don't show up as Merchant "issues". They are quality work, tracked in batches 23–26.

## 3. pl/ro titles outside pajamas in the top lists: handles by owner (Shopify, 18:00Z)

| Owner | Handle | pl now | ro now | Action |
|---|---|---|---|---|
| Mommy & Me | sunflower-mommy-and-me-maxi-dresses | 93 characters: "Sukienki maxi mama i córka w słoneczniki — Bez rękawów, wzór w słoneczniki \| Dress Like Mommy" | 115 characters (same paste pattern) | Fix both to ≤65. Messaged (ro earlier, pl at about 18:00Z). |
| Family Matching | ivory-stripe-cargo-family-matching-set | 72, reads machine-made | 64; "Ivory Stripe Cargo" left in English | Fix pl to ≤65; translate the ro design name. Messaged. |
| Family Matching | reindeer-string-lights-family-matching-sweaters | 47, no brand ending | 45, no brand ending | **Hold.** It's in the 03:30Z suffix test. Decide after that read. Messaged. |
| Family Matching | christmas-knit-family-matching-hats | 64 OK | 61 OK | none |
| Maternity | the 3 listings in §1 | OK | OK | none |

Excluded under the pajama hold: every Christmas pajama, the cozy-fleece siblings pajamas, and the cartoon mom-and-child pajama sets.

## Recommendation
1. **Sunflower first.** It's the Romanian #1 listing by impressions, and both its pl and ro titles are pastes (93 and 115 characters). Mommy & Me has the exact handle.
2. **ivory-stripe-cargo second** (Family Matching): Polish #9.
3. **Issues:** no action. All 9 are settings, crawl or ads items, and the counts are flat.
4. **Next:** the title test read at 2026-12-07 03:30Z, then the reindeer-string-lights decision.
