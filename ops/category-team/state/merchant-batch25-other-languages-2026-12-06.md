# Merchant batch 25 (2026-12-06 night): titles in the other languages, vibrant-rainbow "Latzhose", clicks by language

Read-only. No Shopify or Merchant writes.

Sources:
- Shopify Admin: current translations.
- Team receipts: Couples 9102de2/56af0b1, Daddy bc90371, Siblings eca30df/b0b6b91, Maternity 15f4961, Mommy e20585e.
- Merchant on the test profile, read about 17:50–18:15Z. Chrome was used only while the rotation said WAIT; one tab, closed afterwards.

## 1. Translated titles: sample of 20 offers across it/nl/sv/da/pt-BR/ja/de/es

**Where each language lives in Merchant:**

| Language | Feed label | Countries |
|---|---|---|
| it | EUR_544800865 | Italy |
| it | CHF_544800865 | Switzerland |
| nl | EUR_544800865 | Belgium, Netherlands |
| sv | SEK_544800865 | Sweden |
| da | DKK_544800865 | Denmark |
| pt | EUR_544800865 | Portugal |

- **Portugal's offers carry the pt-BR text.** red-diamond-couples has no pt-PT translation, and the Portugal offer shows the pt-BR title "Suéteres de casal com losangos vermelhos".
  - So every pt-BR pass also changes what Portuguese shoppers see.
- Some variants exist only in CHF, not EUR. Example: the nordic-half-zip "Donna S / Rosso scuro" variant in it.

| Team | Listing | Language | Merchant title now | Matches the Shopify page? | Status |
|---|---|---|---|---|---|
| Couples | navy-raglan | nl | Sweaters voor stellen met navy raglanmouwen \| Dress Like Mommy | yes (Shopify meta_title rewritten 17:38:30Z; Merchant updated 1 min before my read) | Limited* |
| Couples | nordic-half-zip | it (CHF) | Maglioni nordici di coppia con mezza zip \| Dress Like Mommy | yes | Limited* |
| Couples | red-diamond | pt (Portugal, pt-BR text) | Suéteres de casal com losangos vermelhos \| Dress Like Mommy | yes | Limited* |
| Couples | red-diamond | da | Røde parsweatre med rudemønster \| Dress Like Mommy | yes | Approved |
| Daddy | burgundy-trim | it | Maglioni coordinati bordeaux con bordi a contrasto per papà e bambino | yes (meta_title has no suffix) | Limited* |
| Daddy | burgundy-trim | sv | Matchande vinröda tröjor med kontrastkant för pappa och barn | yes | Approved |
| Daddy | navy-cable | nl | Bijpassende marineblauwe kabeltruien voor papa en kind \| Dress Like Mommy | yes | Approved |
| Daddy | red-cable-crew | nl | Bijpassende rode kabeltruien met ronde hals voor papa en kind | yes | Approved |
| Siblings | pumpkin-patch | it | Maglioni con zucca coordinati per fratelli \| Dress Like Mommy | yes | Approved |
| Siblings | pumpkin-patch | pt (Portugal) | Suéteres de abóbora combinando para irmãos \| Dress Like Mommy | yes | Approved |
| Maternity | white-lace set | de | Weißes Spitzen-Umstandsset fürs Fotoshooting \| Dress Like Mommy | yes | Limited* |
| Maternity | tiered-ruffle gown | de | Rotes Tüll-Umstandskleid fürs Fotoshooting \| Dress Like Mommy | yes | Limited* |
| Maternity | bloom fishtail | es (US) | Vestido blanco sirena para fotos de embarazo \| Dress Like Mommy | yes | Approved (1 issue*) |
| Mommy | sunflower | it (CHF) | Costumi mamma e figlia con girasoli \| Dress Like Mommy | yes | Approved |
| Mommy | blue-paisley | it | Costumi mamma e figlia, paisley blu \| Dress Like Mommy | yes | Approved |
| Mommy | sunflower | nl | Badpakken mama en dochter met zonnebloemen \| Dress Like Mommy | yes | Limited* |
| Mommy | blue-paisley | nl | Badmode mama en dochter, blauwe paisley \| Dress Like Mommy | yes | Approved |
| Mommy | pastel-mermaid | ja | not found in feeds US, JP, USD_544866401 or JPY_544800865 | n/a | n/a |
| Mommy | pink-tropical | ja | not looked up (same as above) | n/a | n/a |
| Mommy | color-block | ja | not looked up (same as above) | n/a | n/a |

**Result:**
- **Daddy's it/nl/sv pass (bc90371) changed product titles only, not SEO titles.** Google uses the SEO title, so its 4 offers in this sample still show their earlier SEO titles: last updated 11 hours ago, and identical to the page meta_title. That is expected, not a lag.
- The new title is present on **17 of 17** offers I found, with **0 feed-vs-page differences**, **0 truncated** and **0 disapproved**.
- \*Every "Limited" or issue I opened is a known **ads-only** issue that existed before tonight:
  - "Over capacity for Shopping ads (in CSS program)" in the EU and Switzerland.
  - On the maternity listings, also "Personalized advertising: personal hardships".
- Neither issue stops free listings, and neither comes from the titles.
- **Japanese:** I could not find the Japanese offers' feed label. Japan does show 3.43K impressions and 4 clicks over 28 days, all on Japanese-titled offers, so they exist.
  - The 3 ja titles are **not verified**.
  - It needs the Merchant product list's filter on language ja, which the AI search box didn't handle. I'll do it next time Chrome is free.

## 2. vibrant-rainbow, German "Latzhose"
- I read the Latzhose variant, Mädchen 2 Jahre, on both German feeds:
  - EUR_544800865: **Approved**, 0 issues, updated 14 min before the read.
  - CHF_544800865: **Approved**, 0 issues.
- Title: "Familienoutfits Regenbogen – Shirt & Latzhose | Dress Like Mommy Mädchen 2 Jahre / Latzhose". The colour attribute now reads "Latzhose".
- **Item group:**
  - The item page doesn't show the item_group_id field.
  - The offer ID prefix (shopify_US_7229128441953, the product ID) is unchanged, and the Shopify app sets the group from the product ID. So the group is unchanged; this is inferred, not displayed.
  - No "variant" or "item group" issue appears on any vibrant-rainbow offer I read: Latzhose EUR and CHF, plus T-Shirt EUR in batch 24.
- **Side note, existing issue, not new:** this listing's "Color" option holds garment names (T-shirt / Short / Overall), so Google's colour filter shows "Latzhose" or "T-Shirt" instead of a colour. That is Family Matching's data.

## 3. Free-listing clicks by language, last 28 days (Nov 8–Dec 5)
**Method:**
- Merchant Analytics → Products, 28 days: 903 offers with ≥1 click, 1,092 clicks, which is all of the total.
- Each offer's language is classified from its title and size words.
- Checked against the Countries tab.

| Language | Clicks | Offers clicked | Country check (28 d clicks / impressions) |
|---|---|---|---|
| English | 847 | 697 | US 546, CA 154, AU 115, UK 99, NZ 4 |
| Spanish | 141 | 114 | Mexico 67 (109K impressions), US Spanish offers, Spain 7 |
| French | 40 | 39 | Canada fr, France 3, Belgium, Switzerland |
| German | 20 | 17 | Germany 7, Switzerland, Austria 1 |
| **Polish** | **13** | 9 | **Poland 15 / 2.85K (0.5%)** |
| **Romanian** | **10** | 10 | **Romania 11 / 1.03K (1.1%)** |
| Italian | 7 | 7 | Italy 7 / 1.88K (0.4%), plus part of Switzerland |
| Japanese | 4 | 3 | Japan 4 / 3.43K (0.1%) |
| Dutch | 3 | 2 | Netherlands 4 / 803, Belgium 3 / 510 |
| Swedish | 3 | 2 | Sweden 3 / 833 |
| Hebrew | 3 | 2 | Israel 2 / 4.07K |
| Portuguese | 1 | 1 | Portugal 6 / 3.12K (some Portugal clicks landed on non-pt titles) |

- **Answer:** after es/de/fr, **Polish earns the most**: 13–15 clicks at 0.5% CTR on only 2.85K impressions. **Romanian** is second: 10–11 clicks at the highest CTR of any country, 1.1%.
- **Then:** Italian (7), then Dutch and Swedish (3 each).
- The languages that got passes today (it/nl/sv/da/pt/ja) together earned about 18 clicks in 28 days.
- **Switzerland** (27 clicks, 1.0% CTR) is the biggest market after Mexico, but it spreads across de/fr/it. A de/fr pass also covers most of it.
- **Caveat:** these are small numbers (tens of clicks). The ranking pl > ro > it is clear, but the size of the gaps isn't reliable.

**Correction:** the Countries tab now shows **Mexico with 2 Google-attributed purchases** in the last 28 days (3.0% purchase rate on 67 clicks). Batches 20 and 21 said 0. Attribution updates late, so the earlier read was correct at the time; read it as 2 now.

## Recommendation
1. **Titles:** nothing to fix. Every translated title I found is live in Google within minutes.
2. **Translation passes next:** Polish first, Romanian second, Italian third. Polish and Romanian earn more free clicks than it/nl/sv/da/pt combined.
3. **Portugal:** if anyone writes pt-PT later, note that Portugal currently shows the pt-BR text.
4. **Next:** the title test read at 2026-12-07 03:30Z. At the next Chrome window, find the Japanese feed label and verify the 3 ja titles.
