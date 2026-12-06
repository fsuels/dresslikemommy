# Merchant: hidden offers, title rewrites, ready files (2026-12-06)

Read-only. Nothing written to Merchant or Shopify. Chrome test profile (testhqfinds), one own tab, closed. Shopify via Admin API.

## 1. Child age-group count: settled
- **365 child sizes in 21 products** (225 kids, 131 toddler, 9 infant). Script dry run re-run 2026-12-06: same 365 variant ids as the saved plan.
- **109** is a different fix: products missing `condition = new`.
- The old "399 / 24" was a count before the Dec 5-6 listings were fixed. The Frank card and the status file both say 365/21.

## 2. The 616 offers Google is not showing
Source: Merchant → Products, filter "Visibility: Not showing" (616 offers). All 616 are "Not approved". Read every row; the reason was opened on one offer per group.

**Key fact:** these are almost all offers that Google built itself by crawling our translated store pages (Hebrew, Hindi, Korean, Japanese, Arabic). They have numeric offer ids, not our `shopify_US_…` ids, so they don't come from the Shopify feed. We don't ship to these countries.

| # | Reason (Merchant wording) | Offers | Countries | Examples (product) | Fix | Who |
|---|---|---|---|---|---|---|
| 1 | Missing shipping info in some countries | ~502 | Israel 261, India 209, South Korea 32 | rainbow-trim-mommy-and-me-swimsuits (he), two-hearts family sweatshirts (hi), Korean swimsuit offers (ko) | none needed: we don't sell there. Optional Merchant tidy-up: exclude IL/IN/KR from the online-store source | owner, Merchant setting, no sales effect |
| 2 | Missing product price | 73 | India 24, Japan 22, US 19 (Arabic/Hebrew/Swedish/Norwegian pages), Egypt 3, others 5 | Arabic abstract-print mommy-and-me swim set (US/ar), Hebrew blue-floral swimsuits (US/iw), Japanese offers | none: the crawler couldn't read a price on a foreign-language page | — |
| 3 | Missing availability | 29 | US 13 (ru/ar/ko/iw pages), Japan 7, India 4, others 5 | Russian "Tropical Meadow" family set (US/ru), Arabic swim offers (US/ar), Japanese offers | none, same cause | — |
| 4 | Mismatched currency in shipping information | ~12 | RO 3, NL 1, FI 2, CZ 2, DK 1, GR 1, SE 1, CA 1 | Fairy Tale Messenger pajamas (ro), reindeer-snowflake onesie pajamas (nl), floral one-piece swimsuits (fi) | none: a crawled USD price against our EUR/RON/DKK shipping | — |
| 5 | Product page unavailable (404) | ~5 | US, AU, FI, SE, CA | grapevine-mommy-and-me-pajamas (all 5) | none: the product is ARCHIVED in Shopify; the offers expire on their own | — |

Also on the account issue list: KR business-number 33 (same Korean offers) and "live animals" 6 (not in the 616).

**Free Shopify fixes: none.** Nothing to send to the experts. None of the 616 is a product we sell in a country we ship to.
**Ads capacity:** not part of the 616. The 56K "Limited" offers are the separate EU ads-capacity limit (ads only; free listings still show).
**Trend:** not-showing fell from 1.13K (Dec 5 read) to 616 with no action from us.

## 3. Google's title rewrites (top 20 products by free-listing impressions)
Merchant shows only our title. Google's rewritten title is visible only on Google Shopping. I read it there on 2026-12-06 (US, en and es searches).

| # | Product (handle) | Our title (SEO title + variant) | Google Shopping shows |
|---|---|---|---|
| 1 | ivory-stripe-cargo-family-matching-set | Ivory Stripe Cargo Matching Family Set \| Dress Like Mommy | Dress Child Like Mommy Ivory Stripe Cargo Matching Family Set |
| 2 | scarlet-blossom-family-matching-set | Scarlet Blossom Matching Family Set \| Dress Like Mommy | Scarlet Blossom Matching Family Set Dress Child Like Mommy |
| 3 | fresh-blue-plaid-family-matching-set | Fresh Blue Plaid Family Matching Set \| Dress Like Mommy | Dress Like Mommy Fresh Blue Plaid Family Matching Set Child |
| 4 | tropical-meadow-family-matching-set | Tropical Meadow Family Matching Set \| Dress Like Mommy | not in my searches |
| 5 | skyfade-family-matching-set | Skyfade Family Matching Set \| Dress Like Mommy | not in my searches |
| 6 | plaid-reindeer-family-matching-pajamas | Matching Family Christmas Pajamas – Plaid Reindeer \| Dress Like Mommy | Dress Like Mommy Child Matching Family Christmas Pajamas – Plaid Reindeer |
| 7 | snowy-village-stripes-family-matching-pajamas | Matching Family Christmas Pajamas – Snowy Village \| Dress Like Mommy | Dress Like Mommy Child Matching Family Christmas Pajamas – Snowy Village |
| 8 | bluebell-meadow-family-matching-set | Bluebell Meadow Matching Family Set \| Dress Like Mommy | Bluebell Meadow Matching Family Set Dress Child Like Mommy |
| 9 | lavender-hydrangea-family-matching-set | Lavender Hydrangea Matching Family Set \| Dress Like Mommy | Lavender Hydrangea Matching Family Set Dress Child Like Mommy |
| 10 | terracotta-tile-family-matching-set | Terracotta Tile Matching Family Set \| Dress Like Mommy | Child Dress Like Mommy Terracotta Tile Matching Family Set |
| 11 | tropical-garden-family-matching-set | Tropical Garden Matching Family Set \| Dress Like Mommy | Tropical Garden Matching Family Set Dress Child Like Mommy |
| 12 | sunshine-daisy-family-matching-set | Sunshine Daisy Family Set \| Dress Like Mommy | Sunshine Daisy Family Set Dress Child Like Mommy |
| 13 | joyful-merry-blessed-family-matching-pajamas (es) | Navidad Alegre y Bendecida: Pijamas familiares a juego | Dress Like Mommy Infantil Pijamas navideños familiares – Joyful Merry Blessed |
| 14 | let-it-snow-family-matching-pajamas (es) | Pijamas navideños familiares a juego – Let It Snow \| Dress Like Mommy | Dress Like Mommy Infantil Pijamas navideños familiares – Let It Snow |
| 15 | nordic-reindeer-family-matching-sweaters (es) | Suéteres navideños familiares – Renos nórdicos \| Dress Like Mommy | Dress Like Mommy Adulto Suéteres navideños familiares – Renos nórdicos |
| 16 | we-are-family-red-family-matching-pajamas (es) | Pijamas navideños familiares a juego – We Are Family rojo | Dress Like Mommy Infantil Pijamas navideños familiares – We Are Family |
| 17 | evergreen-fair-isle-family-matching-pajamas (es) | Pijamas navideños familiares a juego – Fair Isle \| Dress Like Mommy | Dress Like Mommy Infantil Pijamas navideños familiares – Fair Isle |
| 18 | santa-tree-delivery-family-matching-sweaters (es) | Suéteres navideños familiares – Papá Noel con árbol \| Dress Like Mommy | Dress Like Mommy Adulto Suéteres navideños familiares – Papá Noel con árbol |
| 19 | snowy-village-stripes-family-matching-pajamas (es) | Pijamas navideños familiares a juego – Pueblo nevado | Dress Like Mommy Infantil Pijamas navideños familiares – Pueblo nevado |
| 20 | reindeer-string-lights-family-matching-sweaters (es) | Suéteres navideños familiares – Reno con luces \| Dress Like Mommy | not in my searches |

What Google does (for SEO):
- It removes our " | Dress Like Mommy" suffix and puts the brand back in itself, usually at the front. Example: es titles without the suffix (row 13) still get "Dress Like Mommy" added.
- It adds the age word from the size (Child / Infantil / Adulto). On sets with a "Dress" option it splits the brand: "Dress **Child** Like Mommy". That happens on 9 of the 11 summer sets seen.
- In Spanish it drops "a juego" and swaps our Spanish design name for the English one ("Joyful Merry Blessed", "We Are Family").
- Also: the Spanish Christmas offers with about 30K impressions are **US Spanish-language** offers (feed label US), not Mexico or Spain.

Recommendation for SEO (hypothesis, not tested): drop " | Dress Like Mommy" from the SEO titles of the Dress/Child-option sets. The brand is already sent as a separate field. Re-read Google Shopping 7 days later. A title change is an owner/CEO packet; I don't make it.

## 4. Files ready to apply (not uploaded)
- **Highlights:** [merchant-supplemental-highlights-draft-2026-12-06.tsv](merchant-supplemental-highlights-draft-2026-12-06.tsv)
  - 862 rows = 30 products, all variants. Checked 2026-12-06 against Shopify: every id is a live ACTIVE variant; no duplicates; every row has 3-4 highlights (Google needs at least 2), none over 150 characters; `product_detail` format is "General:Fabric:…".
  - To apply on Frank's yes: Merchant → Data sources → Add supplementary source → Google Sheets or file upload. Feed label **US**, language **English**, link it to the Shopify source. That keeps it to English/US.
  - Undo: delete that supplementary source.
- **Child age group:**
  - Readable list: [merchant-age-group-list-2026-12-06.csv](merchant-age-group-list-2026-12-06.csv), 365 rows: handle, variant id, variant, now, new.
  - Machine plan: [merchant-age-group-plan-2026-12-06.json](merchant-age-group-plan-2026-12-06.json).
  - To apply on Frank's yes: `python3 ops/scripts/fix_variant_age_group.py --apply --out <before.json>`. It writes only the variant `age_group` metafield and saves the before-state.
  - Undo: `--rollback <before.json>`.
