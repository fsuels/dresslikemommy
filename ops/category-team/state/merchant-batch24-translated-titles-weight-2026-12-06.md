# Merchant batch 2026-12-06 (night): translated titles in the feed, nordic-heart after tag removal, shipping weight

Read-only. No Shopify or Merchant writes. Sources:
- Shopify Admin: translations, variant weights, publications.
- Team receipts:
  - Mommy & Me: 6b2b85d and e20585e.
  - Daddy & Me: b9c66d4.
  - Family Matching: 6403f39.
  - Maternity: 63c75b5.
- Google Merchant help pages.
- Merchant item pages on the test profile (testhqfinds), read 2026-12-06 about 17:35–17:50Z, after the rotation returned WAIT. One tab, closed afterwards.

## 1. Translated titles: a sample of 20 offers
The sample covers 4 teams and 3 languages. In Shopify, all 20 are ACTIVE with **0 outdated** translations.

| Team | Listing | Language | Translated SEO title now (what Google should show) |
|---|---|---|---|
| Mommy | red-botanical swimsuits | es | Bañadores enteros mamá e hija, rojo tropical \| Dress Like Mommy |
| Mommy | red-botanical swimsuits | fr | Maillots une pièce mère-fille, rouge tropical \| Dress Like Mommy |
| Mommy | leopard-ruffle swimsuits | es | Bañadores mamá e hija, leopardo con volantes \| Dress Like Mommy |
| Mommy | pink-halter dresses | fr | Robes dos nu roses mère-fille \| Dress Like Mommy |
| Mommy | cream-chiffon maxi | es | Vestidos largos de gasa crema mamá e hija \| Dress Like Mommy |
| Mommy | white-crochet set | de | Mama-Tochter-Häkelset für den Strand \| Dress Like Mommy |
| Mommy | mom-child two-piece swimsuit | es | Bikinis a juego mamá e hija, tropicales \| Dress Like Mommy |
| Daddy | navy-cable crew | de | Navy Zopfpullover Papa und Kind im Partnerlook \| Dress Like Mommy |
| Daddy | red-striped-cuff | de | Rote Pullover Papa und Kind im Partnerlook \| Dress Like Mommy |
| Daddy | navy-floral shirt | es | Camisas papá y peque: floral azul marino \| Dress Like Mommy |
| Daddy | navy-tropical shirts | fr | Chemises papa et enfant, tropical marine \| Dress Like Mommy |
| Family | tropical-floral shirt and dress | es | Looks familiares a juego – Flores tropicales \| Dress Like Mommy (rewritten at 17:26:59Z) |
| Family | vibrant-rainbow | de | Familienoutfits Regenbogen – Shirt & Latzhose \| Dress Like Mommy |
| Family | classic-red-plaid pajamas | fr | Pyjamas de Noël assortis – Carreaux rouges \| Dress Like Mommy (rewritten at 17:26:59Z) |
| Family | candy-cane-reindeer | es | Suéteres navideños familiares – Reno y bastón \| Dress Like Mommy |
| Family | together-heart | fr | Pulls assortis en famille – Together Heart \| Dress Like Mommy |
| Maternity | tiered-ruffle tulle gown | es | Vestido rojo de tul para fotos de embarazo \| Dress Like Mommy |
| Maternity | dotted-tulle gown | de | Umstandskleid fürs Fotoshooting, Punkte-Tüll \| Dress Like Mommy |
| Maternity | deep-v tulle gown | fr | Robe de grossesse col V pour séance photo \| Dress Like Mommy |
| Maternity | ruffle-slit gown | es | Vestido con abertura para fotos de embarazo \| Dress Like Mommy |

- **Note:** red-striped-cuff-daddy is one of the 5 handles in the 03:30Z suffix test. Today Daddy changed its **de** product title and de SEO title. The test reads en and es, so de is outside the test.
- **Merchant read: 20 of 20 show the new translated title exactly as in Shopify, plus the size/colour suffix.**
  - **Feed title vs page:** 0 differences. Both tropical-floral es and classic-red-plaid fr already show Family's 17:26:59Z rewrite; their offers updated 4–5 minutes before the read.
  - **Truncated:** 0. Every title is the full SEO title plus the variant, well under the 150-character limit.
  - **Disapproved:** 0.
  - **Where the offers live:** es is read on feed US (language es); fr and de are read on feed EUR_544800865. The one exception is dotted-tulle de: that variant has no EUR offer, so it was read on CHF_544800865 (Switzerland), where it is Approved.
- **Statuses:** 13 Approved; 5 Limited (navy-tropical fr, classic-red-plaid fr, deep-v fr, navy-cable de, red-striped-cuff de).
  - All 5 Limited: on 3 of them the issue reads "Over capacity for Shopping ads (in CSS program)", limiting visibility in BE/FR/LU or AT/DE/LU.
  - That is an account-level Shopping **ads** capacity limit in EU CSS countries. The Overview also says 57K products are held back by capacity. It existed before today's writes and is not caused by them.
- **Needs attention (1) on the maternity gowns (es and en):** "Personalized advertising: personal hardships", which limits visibility in the US. This is Google's pregnancy-related ads-personalisation policy. It does not stop free listings, existed before today, and is not caused by the titles.
- it/nl/ja (Mommy, e20585e) and sv/pt were not sampled. My sample covered es/de/fr only.

## 2. nordic-heart-reindeer after the tag removal (Shopify side)
- ACTIVE, updatedAt 17:11:35Z, total inventory 0, 0 of 13 variants available.
- 43 tags. "Christmas Tree" is still there, and it is still in christmas-tops, family-sweaters and 15 other collections.
- Published on all 8 channel catalogs, as before. The SEO title is unchanged.
- Tags and collections are not feed fields, so nothing in the feed changes.
- **Merchant (US en, Child 2 Years / Navy):** Approved, Out of stock, 0 issues, same SEO title. The last update was 11 hours ago, so the tag change caused no feed update. **Nothing changed for the offer.**

## 3. Shipping weight
- **Shopify:**
  - The 13 costed top sellers: **375 of 375 variants have weight 0** (OUNCES), all with requiresShipping = true. The CEO's figure was 189; my count takes up to 100 variants per listing.
  - All active variants in the store: **8,012 zero, 314 set**.
- **Google's rule:**
  - shipping_weight is optional.
  - It is required only when the account's shipping uses carrier-calculated rates or a weight-based table. If it's missing in that case, offers can be disapproved.
  - Sources: https://support.google.com/merchants/answer/6324503, https://support.google.com/merchants/answer/7052112, https://support.google.com/merchants/answer/15254380
- **What Google receives today**, from the Merchant shipping calculator on plaid-reindeer, US:
  - Shipping is "defined in your product feed" at **$0.00**, and "if you create a shipping policy in Merchant Center, it will not apply to this product".
  - The Shopify app sends a flat $0 shipping cost per offer, so weight plays no part in Google's shipping price.
  - No shipping-weight attribute appears on the item pages I read: plaid-reindeer, nordic-heart and the 20 samples. With weight 0, the app sends no weight.
- **Effect on free listings: none.** Nothing is carrier-calculated or weight-based, there are 0 weight-related issues across the 22 offers read, and the shipping price shown is free.
- **Correction to batch 21:** I had said each country's free rate comes from a Merchant shipping policy. For the price, the offer's own feed value ($0) is what applies.
- **The real cost of weight 0 is internal:** our own landed math has no per-listing weight, as Calidad's rerun shows. It isn't a Google problem.

## Recommendation
1. **Titles:** nothing to fix. Team title changes reach Google within about 5–50 minutes, intact, in es/de/fr.
2. **nordic-heart:** nothing changed in Google.
3. **Weight:** leave Shopify weight at 0 as far as Google is concerned; it has no free-listing effect. Fill real weights only if we want our own landed math, or carrier-calculated rates, to use them. That is a CEO/Calidad decision about data, not a Google fix.
4. **Separate, not urgent:** "Over capacity for Shopping ads" in EU CSS countries only limits ads, and paid ads are ended. No action.
5. **Next:** the title test read at 2026-12-07 03:30Z.
