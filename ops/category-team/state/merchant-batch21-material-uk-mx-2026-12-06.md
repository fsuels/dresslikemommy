# Merchant batch 2026-12-06 (late night): material format, UK and Mexico click-through

Read-only. No Merchant Center or Shopify writes, nothing downloaded, no ads clicked. Sources:
- Shopify Admin: price lists and variant prices.
- Merchant on the test profile: item pages, shipping policies, and Analytics → Products filtered by customer country, last 7 days (Nov 29–Dec 5).
- Search Console: web search results, last 28 days, UK and Mexico.
- Google Shopping Mexico results pages (google.com.mx, gl=mx, Spanish). This time Google served a real Mexican view with MXN prices and Mexican stores.

## 1. Material: what Google receives
| Listing | shopify.fabric entries | Material in Google |
|---|---|---|
| nordic-yoke, nordic-half-zip, red-cable-crew, red-striped-cuff (Couples) | 1 | Viscose |
| big-trouble father-baby tee | 1 | Cotton |
| mom-child two-piece swimsuit (2022) | 1 | Nylon |
| red-diamond (Couples) | 3 | none |
| navy-raglan (Couples) | 2 | none |
| red-heart, vintage-argyle (Couples) | 4 | none |
| blue-paisley swimsuits (2024) | 2 | none |
| yellow family beach set (2024) | 2 | none |

- **6 of 6 single-material listings show Material; 0 of 6 multi-material listings do.** Old and new listings behave the same.
- So the Google app sends Material only when shopify.fabric has exactly one entry. Google's own spec accepts "cotton/polyester" with up to 3, but the app sends nothing for 2 or more.
- No listing uses an mm-google-shopping.material metafield. Only third-party docs mention that key; Shopify doesn't document it, and testing it would be a write.
- **Corrected checklist line (replaces the batch 19 version):**
  > Before activation, set mm-google-shopping.age_group on every variant from its size (months = infant; Child 1–4 Years = toddler; Child 5–12 Years = kids; Child 13-14 Years and adult sizes = adult), set shopify.fabric to the one main material (Google receives Material only when exactly one is set; put the blend in the description), and have Merchant read the draft back.
- Material is optional, so this costs filter matches, not approval. Red-heart-daddy (3 materials) will reach Google with no Material unless Daddy trims it to one.

## 2 and 3. UK and Mexico: one table for Frank

| | United Kingdom | Mexico | US (reference) |
|---|---|---|---|
| Free-listing impressions, last 7 days | 26.7K (3x the week before) | 44.9K (+69%) | 60.5K |
| Clicks / CTR | 25 / **0.09%** | 14 / **0.03%** | 181 / 0.30% |
| Google-attributed purchases, 28 days | 0 | 0 | 6 |
| Where the impressions go (top 500 offers, about 89% of the UK's and 86% of Mexico's) | **Summer sets 53%** (12.5K, **0 clicks**); Christmas/knits 31% (7.3K, 10 clicks); maternity 5% | **Spanish Christmas pajamas and sweaters 83%** (31.8K, 8 clicks); everything else under 5% each | |
| Price list | GBP, US price **+15%**, rounded | International market: **same USD price, 0% adjustment**. Google converts it to MXN and shows "USD 36" under the peso price | USD |
| Example, Jolly Crew pajamas Mother M (sale / regular) | **£33 / £42** | **US$35.99 / $45.99** → Google shows **MX$711** | $35.99 / $45.99 |
| Delivery promise in Merchant | Free, **9–15 days** | Free, **5–6 days** | Free, 6–7 days |
| Top web queries, Search Console 28 days (impressions / clicks / position) → page that answers | matching family outfits 152/0/12.7 → summer blog; mother and daughter matching swimsuits 80/0/33.5 → swimsuits collection; family christmas sweaters 76/0/6.8 → sweaters guide plus jingle-bells; mother daughter matching swimsuits 40; matching mom and daughter swim suits 33; mom and daughter swim suit 31; matching family shirts 30; maternity photoshoot dress 27/3/1.9; daddy and me t shirts 25; family matching tshirts 24/1 | pijamas navideñas familiares **285/1/1.1** → our Spanish pajama pages (plaid-tree-trio 73, evergreen-fair-isle 62, joyful-merry-blessed 52, we-are-family 28) at **position 1**; outfit navideño familiar 2026 75/0; pijamas navideñas 49/1; trajes de baño familiares 38/0; pijamas familiares navideñas 33/0/1.0; pijama navideña familiar 30/0; conjuntos familiares 24; sudaderas familiares 14/1; suéter navideño familia 14/0; pijamas de navidad familiar 13/0 | |

Note: Search Console shows web search only. Merchant has no per-query report for free listings, so these are the closest available query data, not Shopping-tab queries.

### Mexico: our price next to the first Google Shopping results (per piece, MXN)
| Query | Our card | First 16 organic cards: median | Range | Who's there |
|---|---|---|---|---|
| pijamas navideñas familiares | MX$711 (shown twice) | **MX$395** | 177–721 | Amazon MX 200–450, PatPat 395–435, Zapaka 177–595, Corazón de Algodón 675 |
| outfit navideño familiar 2026 | MX$652 | **MX$275** | 99–845 | mostly Etsy 99–540 |
| pijamas navideñas | MX$711 (twice) | **MX$384** | 179–1,299 | Coppel 249–319, Walmart MX 324, Lefties 249, Liverpool 1,299, Amazon MX 179–800 |
| trajes de baño familiares | MX$672 | **MX$599** | 289–1,244 | Mercado Libre 289–839, Amazon 393–847, Sanborns 968 |
| pijamas familiares navideñas | MX$711 (twice) | **MX$395** | 177–721 | same as the first query |

## Reading
- **Mexico: price.**
  - The season and language are right (83% of exposure is Spanish Christmas).
  - We already rank at position 1 for the main query.
  - Delivery is promised fast (5–6 days).
  - The card shows MX$711 with "USD 36" next to Mexican stores at MX$177–450 per piece. That's about 1.8x the median for Christmas pajamas, and shoppers don't click.
  - Swimwear is the one place we sit near the market (MX$672 vs median 599).
  - The MXN price is just the US price converted: no Mexico price list exists, and MXN can't be enabled on this plan.
- **UK: season, not price.**
  - Half of UK impressions are summer family sets in December, with 0 clicks. Christmas offers get 0.14%, still below the US but not broken.
  - The £33 sale price is the +15% list.
  - The 9–15 day delivery is a second drag for Christmas buyers.
  - Price may matter too, but this read can't separate it from the season.
- **The fixes differ:**
  - **Mexico:** a price decision for Frank's January review, or excluding Mexico from Christmas items. Either one is Frank's.
  - **UK:** excluding summer sets from the UK feed only, during Dec–Feb. That's a Merchant/Shopify write, so Frank's yes; it doesn't touch the Australian and US summer traffic the CEO protected.

## Recommendation
1. **To Frank (January price review): Mexico.** Show the table and the 5-query comparison. Options in order:
   - (a) A Mexico-specific price for pajamas at about MX$400–450 per piece. That needs a Mexico market or price list; check margin against the BuckyDrop cost formula first.
   - (b) Take Mexico out of Christmas pajama free listings.
   - (c) Leave it. Free impressions cost nothing, but there have been 0 sales in 28 days.
   - My pick is (a) for pajamas only, if margin allows. Mexican clicks at position 1 are the best free traffic we're not converting.
2. **UK:** exclude summer family sets from the UK feed until March. That needs Frank's yes for the Merchant/Shopify write. Re-read UK CTR a week after.
3. **Checklist:** adopt the corrected line in section 1 (one material). Tell Daddy that red-heart's 3 materials will show none in Google.
4. Couples re-read on Dec 9–10; title test read at 03:30Z.
