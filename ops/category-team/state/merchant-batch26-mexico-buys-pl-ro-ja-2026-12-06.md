# Merchant batch 26 (2026-12-06 night): Mexico's 2 purchases, Polish and Romanian top offers, Japanese offers

Read-only. No Shopify or Merchant writes. Product level only: no customer or order data was opened.

Sources:
- Merchant Analytics → Performance → Products, last 28 days (Nov 8–Dec 5), filtered by customer country.
- Merchant product list, filtered by language.
- Shopify Admin: pl/ro/ja translations.
- Chrome was used only while the rotation said WAIT; one tab, closed afterwards.

## 1. Mexico's 2 Google-attributed purchases: not pajamas
- Filter: customer country = Mexico. Sorted by purchases, **1 offer carries both purchases**:
  - **Product:** family-matching-original-remix-encore-t-shirt-set ("Family Matching T-Shirts – Original, Remix and Encore Set"), a Matching Family Set.
  - **Offer:** the Spanish offer (feed label USD_544866401), variant "Child 5-6 years / The Original", with 1 click and 2 purchases.
  - **Title in the report:** "Conjuntos a Juego para la Familia - Estilo Coordinado | Viste Como Mamá Infantil 5-6 años / El original". That is the older Spanish title.
  - **Title today:** "Camisetas a juego para la familia – Conjunto "Original", "Remix" y "Encore" | Dress Like Mommy".
- **Reading:**
  - Google counts both purchases as coming from that one click. They may be one basket with 2 items, or 2 orders by the same shopper. I didn't open orders.
  - **No pajama purchase in Mexico in 28 days.** The January note stands: "Mexico is not winnable on price for pajamas". Add: the only Mexican Google sales were a low-price family T-shirt set.

## 2. Polish and Romanian: top offers by impressions (28 days), with today's SEO title
- Impressions are summed per listing over its variant offers. Offers shown as "<20" were counted as 10, so the totals are approximate.
- The report keeps each offer's title as it was when shown. The column below is the **current** Shopify pl/ro SEO title, which is what Google gets now.
- "House form" = "<title> | Dress Like Mommy", 65 characters or fewer.

### Poland (894 offers; 15 clicks over 28 days)
| # | Listing | Impr. / clicks | Current pl SEO title (characters) | Flag |
|---|---|---|---|---|
| 1 | joyful-merry-blessed pajamas | ~223 / 3 | Pasujące rodzinne piżamy świąteczne – Joyful Merry Blessed (58) | no suffix |
| 2 | lights-out-reindeer pajamas | ~161 / 0 | Pasujące rodzinne piżamy świąteczne – Renifer w lampkach (56) | no suffix |
| 3 | plaid-reindeer pajamas | ~121 / 0 | Pasujące rodzinne piżamy świąteczne – Renifer i krata (53) | no suffix |
| 4 | let-it-snow pajamas (the report title "Niech Pada Śnieg" is the old one) | ~117 / 0 | Pasujące rodzinne piżamy świąteczne – Let It Snow \| Dress Like Mommy (68) | 3 over 65 |
| 5 | christmas-knit hats | ~116 / 0 | Jednakowe czapki świąteczne dla całej rodziny \| Dress Like Mommy (64) | OK |
| 6 | cozy-fleece siblings pajamas | ~110 / 0 | Piżamy z polaru do pary dla rodzeństwa \| Dress Like Mommy (57) | OK |
| 7 | reindeer-string-lights sweaters | ~110 / 0 | Rodzinne swetry świąteczne – Renifer z lampkami (47) | no suffix; **suffix-test handle, leave until after 03:30Z** |
| 8 | evergreen-fair-isle pajamas | ~108 / 0 | Pasujące rodzinne piżamy świąteczne – Fair Isle \| Dress Like Mommy (66) | 1 over 65 |
| 9 | ivory-stripe-cargo set | ~100 / 0 | Pasujący zestaw rodzinny cargo w paski, kość słoniowa \| Dress Like Mommy (72) | over 65; word order sounds machine-made. In the report window this offer still had the **English** title |
| 10 | off-shoulder sheer tiered-ruffle maternity robe gown | ~100 / 0 | Prześwitująca suknia ciążowa z peleryną i warstwowymi falbanami \| Dress Like Mommy (82) | too long |
| 11 | buffalo-plaid-tree pajamas | ~80 / 0 | Pasujące rodzinne piżamy świąteczne – Choinka w kratę (53) | no suffix |

- **Polish pattern to fix:** 7 of the top 11 start with "Pasujące rodzinne piżamy świąteczne – …". That is a word-for-word calque of "Matching family Christmas pajamas", and it repeats the same 36 characters before the design name. A native-reader pass should judge it; I'm not a native speaker. A likely more natural form is "Świąteczne piżamy dla całej rodziny – <design>".
- **Still-English pl SEO titles across all 357:** 0. One brand-phrase title, "Rodzinne koszulki I Love Family", is fine.

### Romania (454 offers; 11 clicks over 28 days, the highest CTR of any country at 1.1%)
| # | Listing | Impr. / clicks | Current ro SEO title (characters) | Flag |
|---|---|---|---|---|
| 1 | sunflower mommy-and-me maxi dresses | ~123 / 0 | Rochii mamă și fiică cu floarea-soarelui — Rochie maxi fără mâneci, cu imprimeu floarea-soarelui \| Dress Like Mommy (115) | **far too long**; says "floarea-soarelui" twice; reads as a pasted product title |
| 2 | plaid-reindeer pajamas | ~90 / 0 | Pijamale de Crăciun asortate pentru familie – Ren și carouri (60) | no suffix |
| 3 | ruffle-slit maternity gown | ~73 / 0 | Rochie pentru gravide cu umerii goi și șliț cu volan \| Dress Like Mommy (71) | over 65 |
| 4 | classic-red-plaid pajamas | ~70 / 0 | Pijamale de Crăciun asortate pentru familie – Carouri roșii (59) | no suffix |
| 5 | evergreen-fair-isle pajamas | ~70 / 0 | Pijamale de Crăciun asortate pentru familie – Fair Isle (55) | no suffix |
| 6 | jolly-crew pajamas | ~70 / 1 | Pijamale de Crăciun asortate pentru familie – Jolly Crew (56) | no suffix |
| 7 | lights-out-reindeer pajamas | ~60 / 2 | Pijamale de Crăciun asortate pentru familie – Ren încurcat în lumini (68) | over 65, no suffix |
| 8 | dotted-tulle maternity gown | ~60 / 0 | Rochie de maternitate din tul cu buline \| Dress Like Mommy (58) | "Rochie de maternitate" is a calque; the other gowns use "Rochie pentru gravide" |
| 9 | floral-tulle cape maternity gown | ~60 / 0 | Rochie pentru gravide cu pelerină din tul cu flori și șliț \| Dress Like Mommy (77) | over 65 |
| 10 | green-plaid-merry-tree pajamas | ~50 / 1 | Pijamale de Crăciun asortate pentru familie – Brad și carouri verzi (67) | over 65, no suffix |
| (also) | cartoon mom-and-child pajama set (2 listings) | ~60 each / 0 | Seturi de Pijamale mamă și copil - Imprimeu Desene Animate \| Dress Like Mommy | Title Case and hyphen; reads machine-made |
| (also) | let-it-snow pajamas | | "Să Ningă: Pijamale de Crăciun asortate pentru familie" | design name translated literally, and the colon form is inconsistent with the rest |

- **Romanian pattern:** the pajama titles are consistent ("Pijamale de Crăciun asortate pentru familie – <design>") but mostly lack the suffix. The worst are the sunflower dress (115 characters) and the cartoon pajama sets.
- **Still-English ro SEO titles:** 0 found.
- **Overlap:** Polish and Romanian share the same top products: the Christmas pajamas (plaid-reindeer, lights-out, evergreen, jolly-crew, red-plaid, buffalo/green-plaid) plus 3–4 maternity tulle gowns. Experts can do both languages per listing in one pass.

## 3. Japanese offers: found; the 3 titles not verified, stopped as asked
- The Merchant product list's **Language = ja** filter shows **270 offers, feed label JP**, country Japan.
- **They are not from the Shopify app feed.**
  - Their offer IDs are numeric (for example 3031483966187711276), not shopify_US_…, and the item page says **Source: Online store**.
  - So Google builds them by crawling our /ja pages. The price shows as US$19.99.
- **Titles follow the page.** For example, tropical-zip's Japanese offer title equals the Shopify ja meta_title "トロピカルジップのママとおそろい水着 — ハイネックのツーピースセット | Dress Like Mommy".
  - So ja title changes reach Google only when Google next crawls the page; the one I read was updated 2 hours earlier.
- **Status:** in the 26 rows I could read, 18 are Approved and 8 Not approved. The one I opened is Not approved for "Missing attribute: [availability] — prevents from showing in Japan".
- **Not verified:** pastel-mermaid, pink-tropical and color-block were not among the 26 rows the list rendered, and searching by title isn't reliable here. Stopped as instructed.
- **Context:** Japan isn't a market we sell to (repo note: JP not sellable). These crawled offers got 3.43K impressions and 4 clicks in 28 days. No action recommended.

## Recommendation
1. **January note on Mexico:** "Mexico is not winnable on price for pajamas. The only 2 Mexican Google sales in 28 days were a family T-shirt set, not pajamas."
2. **Polish and Romanian passes (CEO routes to experts):** start with the Christmas pajamas shared by both lists, then the maternity tulle gowns. Per listing, bring both SEO titles to house form ("<title> | Dress Like Mommy", ≤65) and get a native-reader verdict on "Pasujące rodzinne…" (pl).
   - First fixes: the ro sunflower dress (115 characters) and the ro cartoon pajama titles.
   - Leave reindeer-string-lights until after the 03:30Z title read.
3. **Japanese:** no action. Crawled offers in a market we don't sell to.
4. **Next:** the title test read at 2026-12-07 03:30Z.
