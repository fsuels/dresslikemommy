# Maternity: unlisted colours and sizes on offers we already use (Experto Maternity, 2026-12-06)

**Source:** saved maker data only: `ops/sourcing/state/skus/` and the recipes, plus one private offer file for the cloud-ruffle gown. 1688 was not opened. No offer ids are in this file.

**Landed % method:**
- Landed = (maker CNY + ¥8 domestic, an assumption) + US YunExpress freight for 1,000 g. The fitted formula is ¥45.4 + ¥8.2 per 100 g, about ¥127, and already includes bag and priority. Then ÷ 7.11, then ÷ our current price.
- An extra colour costs the maker's same price, so its landed % equals the live colours'.
- EU freight (¥95–154 on light parcels, more for gowns) would push every gown above 50%. This is a known US-first assumption.

## Colours the maker sells that we do not list
| Listing | Listed | Extra maker colours (same price) | Make days | Landed % (US) | Can add? |
|---|---|---|---|---|---|
| tiered-ruffle ($133.99, ¥330) | 7 (91 variants) | 21: rose red, coral, champagne, sky blue, light blue, aqua, blue, royal blue, navy, lavender, lilac, purple, white, silver, gray, golden, yellow, orange, burnt orange, olive, grass green | 7 | 49% | Only by swapping out a colour (100-variant cap) |
| deep-V ($136.99, ¥340) | 7 (91) | 8: rose red, purple, orange, light green, light blue, royal blue, green, silver gray | 7 | 49% | Swap only |
| ruffle-slit ($113.99, ¥260) | 7 (91) | 15: black, white, gray, silver, golden, yellow, burnt orange, grass green, aqua, peacock blue, sky blue, royal blue, navy, lavender, lilac | 7 | 49% | Swap only. No unlisted red or pink |
| dotted ($107.99, ¥240) | 6 (78) | ivory (too close to our White) | 10 | 49% | Fits; not proposed |
| sheer robe gown ($130.99, ¥320) | 5 (65) | yellow | 7 | 49% | Fits; no demand signal |
| feather robe ($121.99, ¥289) | 6 (78, 4 paused) | 12: red, magenta (紫红), blush pink (a second listing), coral, gray, purple, sky blue, royal blue, blue, navy, orange, yellow | 10 | 49% | Held until the 1688 turn fixes its colour photos |
| chocolate set ($50.99, ¥75) | Top + skirt | the separate Hat + veil (¥55) | n/a | n/a | An accessory, not a colour; not proposed |

The other 24 listings sell every colour their maker data shows. Most of these maker files list a single "image colour".

## Sizes the maker sells that we do not list
- **US 16W on most US-sized gowns, and 14W on dotted and feather:** dropped on purpose at build time. The maker's chart gives them the same measurements as US 14 and US 16, so they are duplicates, not new sizes.
- **Organza puff-sleeve (US 4, 8, 12, 16):** the maker also sells US 2, 6, 10 and 14 at the same ¥298, 100 in stock each. Our chart has 4 measurement ranges, each covering two maker sizes, so the other 4 have no fit data of their own. Not proposed until the maker's own chart is read in the 1688 turn.
- **Tie-waist V-neck: US 28W** (¥329, 500 in stock). This is a real extension of the plus range, past our 26W limit, and it fits under the cap (26 → 28 variants). The 28W measurements are not saved, so it needs the maker's chart from the 1688 turn. Landed 49%, 5 make days. **My pick for the turn's read list.**

## Red or pink faster than our current reds?
- **No.** Our reds: tiered-ruffle, deep-V and dotted take 7–10 days; cloud-ruffle takes 15.
- Unlisted rose red sits on tiered-ruffle and deep-V. Coral sits on tiered-ruffle. Rose red, magenta and coral sit on the feather robe. Every one is on the same 7- or 10-day offer, so none ships faster.
- The fastest gowns we have are 5 days (sheer-collar and tie-waist). Both already list every maker colour, and the sheer-collar already sells Fuchsia Pink.
- A faster red has to be a new offer. That stays first on the 1688 turn: red or pink with 48-hour dispatch.

## Alt check, top 10 maternity listings by 90-day sessions
- **Found:** 27 generic alts, all on the colour photos of 5 gowns, written as "Title in Colour": tiered-ruffle 6, dotted 5, pleated-ruffle 4, deep-V 6, ruffle-slit 6. The other 5 listings already had descriptive alts on every photo.
- **Fixed:** I looked at each photo and wrote what it shows. All are studio shots: front views, and side profiles showing the bump on deep-V. Each new alt names the colour and the gown's real features, and fits the theme's 140-character limit.
- **Translations:** I wrote the 20 languages by hand, reusing the store's existing colour translations, and re-registered all of them. 27 × 20 are OK, with none outdated.
- **Live check:** English, /de and /ja show the new alts, and none of the old-style alts remain.
- **Receipt:** ops/category-team/receipts/maternity-2026-12-06/alts-top10-colour-photos-rewrite.json (before values for rollback).

## Alt check, the other 21 listings (2026-12-06)
- **Found:** 24 generic alts. I fixed 19:
  - sheer-collar: 3
  - sheer robe gown: 4
  - floral cape: 1 (White)
  - cloud-ruffle: 6
  - one-shoulder: 3
  - tie-waist: 1 (Emerald Green)
  - cream set: 1 (the photo with the hat)
- **Method:** I looked at each photo and wrote what it shows, within 140 characters. The 20 languages are hand-written, with the store's colour names. 19 × 20 OK, none outdated.
- **Left on purpose:** the feather robe's 5 colour-photo alts. Those photos are being checked and probably replaced in the 1688 turn, so the alts get written with the new photos.
- The other 13 listings already had descriptive alts on every photo.
- **Receipt:** ops/category-team/receipts/maternity-2026-12-06/alts-other21-colour-photos-rewrite.json

## Native-shopper read of the es/de/fr product titles, all 31 (2026-12-06)
- **Result:** 83 of 93 read naturally and match the product. I fixed 10:
  - **Sheer robe gown:** de was ungrammatical ("Umstandsrobe und mehrlagigen Rüschen", now "mit"). fr said "robe de chambre", which means housecoat; it is now "robe-cape".
  - **White lace set,** es/de/fr: the halter top was called "high neck and off-shoulder", which contradicts itself. It is now "top halter" / "Neckholder-Spitzentop" / "col américain".
  - **Tiered-ruffle and pleated-ruffle,** de: the awkward compound "Umstands-Fotoshootingkleid" became "Umstandskleid fürs Fotoshooting".
  - **Bloom fishtail,** es/de/fr: "mangas de flores" / "Blüten-Puffärmel" / "fleuries" described flowers the gown does not have. The sleeves are ruffled puffs, so it now says "de volantes" / "Rüschen-Puffärmel" / "à volants".
- **Checks:** readback OK on all 10, and the live H1 was read on fr, de and es.
- **Receipt:** ops/category-team/receipts/maternity-2026-12-06/titles-es-de-fr-native-read-fixes.json

## Swedish search fields, Calidad batch 19 WATCH (2026-12-06)
- **Fixed:** dotted, ruffle-slit, tiered-ruffle, deep-V, pleated-ruffle and tiered-sweetheart now have sv titles of 59–62 characters and descriptions of 143–159. The keyword is "gravidklänning för fotografering".
- **Checks:** 0 outdated, 0 missing.
- **Receipt:** ops/category-team/receipts/maternity-2026-12-06/seo-sv-6-length-fix.json

## Swedish search fields over the limits, all listings (2026-12-06, CEO)
- **Scope:** a fresh read of all 31 listings found 22 Swedish pairs over the limits (description over 155 or title over 65). 21 were rewritten, with title and description sent together. The feather robe was left out because it stays out of search-text batches.
- **Lengths now:** titles 50–63 characters, descriptions 139–155.
- **Kept true:** colour counts, sizes, made-to-order and "även röd/vit" all match the English.
- **Checks:** readback 21 × 20 locales with 0 problems, English unchanged. Live check on /sv satin puff-sleeve.
- **Receipt:** receipts/maternity-2026-12-06/seo-sv-21-length-fix.json
- **Still open:** the feather robe's sv pair (title 86, description 160) waits for its photo fix and the lifting of the CEO's exclusion.

## Native read, it/nl/pt-BR, top 10 listings by Google sessions (2026-12-06)
- **Fixed 3 issues (8 fields):**
  - **White-lace set** product title in it/nl/pt-BR: it said "high neck and bare shoulders", which contradicts the halter top. Now "top all'americana in pizzo" / "kanten haltertop" / "top frente única de renda", matching the es/de/fr fix.
  - **Pleated-ruffle**, nl: "Tule zwangerschapsjurk" corrected to the adjective "Tulen" in the product title and search description. The search title was resent unchanged with it.
  - **Ruffled-tulle**, pt-BR: "feito por encomenda" changed to the idiomatic "feito sob encomenda" in the search description. The search title was resent unchanged with it.
- **Left as is:** the rest reads naturally. Many it/nl/pt search titles run over 65 characters. They were not shortened in this pass:
  - pt-BR: the 4 SEO pairs are measured from 63c75b5.
  - nl: SEO's lane.
  - it: skipped earlier by the CEO.
- **Checks:** readback OK on all 8 fields, live on /it, /nl and /pt.
- **Receipt:** receipts/maternity-2026-12-06/it-nl-pt-native-read-fixes.json

## Red/pink make-time line, es/de/fr against English (2026-12-06)
- **Checked:** 14 listings with a red, pink, rose, fuchsia, blush or burgundy colour, × es/de/fr.
- **Result:** every one gives the same make time as English, so 0 changes:
  - 7 days on 7 listings (corrected 2026-12-06: I first wrote 9; the total is 7 + 3 + 1 + 3 = 14)
  - 10 days on 3 (dotted, organza, feather)
  - 5 days on 1 (sheer collar)
  - "about 15 days, 27–31 days to delivery" on 3 (cloud-ruffle, rose-hem, one-shoulder)
- **Not touched:** nothing added to the product page.

## Native read of the page text in sv/da/no, top 10 listings (2026-12-06, CEO)
- **Read:** 30 page texts (10 listings × sv, da, no), compared with the English.
- **Fixed 5 errors.** Every size table stayed byte-identical: the table SHA-256 values match before and after.
  - **White-lace set,** sv/da/no: the top was described as "high neck, bare shoulders" (off-shoulder), which contradicts the halter. Now "halterneck-topp" / "halterneck-top" / "grimetopp", in line with the other languages.
  - **Deep-V,** no: "Velg den største størrelsen" meant the largest of all sizes. Now "den større", the larger of the two.
  - **Ivory pleated dress,** sv: the typo "pliseringen" is now "plisseringen".
- **Left as is:** the rest reads naturally. Colour lists stay as in English (the "Red" add waits for Frank). Capitalised colour names inside some lists are left alone, a style point only.
- **Size-chart audit** with `check_size_chart_tables.py` (10 listings × sv/da/no): 0 findings, 0 outdated. The script notes Swedish "Byst" where its glossary says "Bröst". "Byst" is the correct word for a women's bust, and the tables were not touched.
- **Checks:** readback OK on all 5, live on /sv, /da and /no.
- **Receipts:** receipts/maternity-2026-12-06/body-sv-da-no-native-read-fixes.json and size-chart-audit-top10-sv-da-no.json

## Where the 15-day gowns sit for Valentine's Day (read 2026-12-06, no change)
- **Positions:** /collections/maternity (manual sort, 31 active) has cloud-ruffle at 10, rose-hem at 11 and one-shoulder cape at 12. The 9 red/pink gowns made in 5–10 days fill positions 1–9.
- **Timing:** these three say "allow about 27–31 days". For delivery by Feb 14 that means ordering by about Jan 14; a late-January order would not arrive in time.

## Fanke recognition list for the next 1688 turn (2026-12-06)
- **Prepared:** a list of our 24 Fanke listings, each with its offer id, the colours we sell and the visual trait to recognise it. It is in the private sourcing folder only, because it holds ids.
- **Method:** the shop list page exposes every card's offer id through the page data, so matching is by exact id. The trait is the fallback for relisted offers.

## Calidad batch 21: custom.style / custom.pattern translations, plus the same errors in titles (2026-12-06)
These two metafields render in JSON-LD, meta tags and the dataLayer.

**Metafield values: 63 fixed, readback 63/63 OK.**
- **Robe gown,** style and pattern: the housecoat/bathrobe word was replaced with cape/robe-gown wording in 12 locales each: fr, it, nl, cs, da, el, he, no, pl, ro, ru and sv. Examples: fr "Robe-cape", sv "Kappklänning", nl "Capejurk", ru "Платье-накидка". Kept as acceptable: es "bata", de "Robe" and fi "kaapu" (Calidad NOTE).
- **White-lace set,** pattern ("Lace Halter"): 19 locales said high neck plus bare or off shoulders. Now halter in every one. ko was already right.
- **Bloom gown,** pattern ("Bloom Fishtail"): all 20 said floral or blooming. Now ruffle/fishtail wording in each.

**Same errors in product titles of the other locales: 39 fixed, readback 39/39 OK.**
- Robe gown: 10 locales.
- White-lace set: 13 locales.
- Bloom gown: 16 locales.
- es/de/fr/it/nl/pt-BR titles were already fixed earlier.

**Live checks:** fr robe pattern, es lace pattern, de bloom pattern and the sv robe title are live, and the old words are gone from those pages.

**Receipts:** receipts/maternity-2026-12-06/metafield-style-pattern-translation-fixes.json and titles-robe-halter-bloom-other-locales.json.

**Still open: the robe gown's page text and photo alt texts** still use the housecoat word.
- Page text: it, nl, cs, da, el, he, no, pl, ru and sv.
- Alt texts: it, cs, el, he, pl, ro, ru and sv.
- This is the next batch, with the size tables kept byte-identical.

## Listings 11–20: es/de/fr page-text read, alt sweep and a dated Valentine task (2026-12-06)
**Page text, es/de/fr, listings 11–20 by visits (feather robe excluded): 6 fixes on 4 listings, readback 6/6 OK.**
- Ivory-floral set, es: "bajo la barriguita" → "bajo la barriga".
- Floral-cape gown, fr: "Confection à la commande" → "Confection sur commande".
- Robe gown, de (2): the housecoat wording → "eine transparente Tüll-Robe" and "offene Robe aus transparentem Tüll".
- Robe gown, fr (2): "façon peignoir" → "robe-cape" wording.
- Size tables byte-identical; `check_size_chart_tables.py` on 10 listings × es/de/fr: 0 findings, 0 outdated.
- English, prices and photos untouched.

**Alt texts:** the only generic alts left ("Title in Colour") are the feather robe's 5, which stays excluded until its photo review. Every other maternity alt describes the scene.

**Dated task, CEO-approved 2026-12-06:** on **2027-01-14**, move the 3 fifteen-day red/pink gowns below the faster gowns in the Valentine collection order. Run the dry run that day and apply only after the CEO's yes. The before-order is saved in maternity-valentine-collection-order-dryrun-2026-12-06.md.

**Next batch (proposed):** the robe gown's page text (it, nl, cs, da, el, he, no, pl, ru, sv) and alt texts (it, cs, el, he, pl, ro, ru, sv) still use the housecoat word.

**Receipts:** receipts/maternity-2026-12-06/body-es-de-fr-listings-11-20-fixes.json and size-chart-audit-11-20-es-de-fr.json.

## Robe gown "housecoat" word removed, plus a native pl/ro search pass on the top 10 (2026-12-06)
**Robe gown (off-shoulder-sheer-tiered-ruffle-maternity-robe-gown): 96 fields fixed, readback 96/96 OK.**
- **Page text:** 10 locales (it, nl, cs, da, el, he, no, pl, ru, sv). Size tables byte-identical; `check_size_chart_tables.py` on 10 locales: 0 findings.
- **Photo alt texts:** 68 alts in 8 locales (it, cs, el, he, pl, ro, ru, sv).
- **Search title and description:** 9 locales carried the same word, so these pairs were fixed together.
- **Wording:** each language uses the same term already in the style/pattern fields and titles, for example it "mantella", pl "peleryna", ro "pelerină", ru "накидка", he "גלימה", sv "kappa".
- **Rescan:** the old word appears 0 times in all 12 checked locales; es "bata" is accepted. On the live pages in it, pl, ru, cs, sv, he and nl it appears 0 times.

**pl/ro search titles and descriptions, top 10 by visits: 20 pairs rewritten natively, readback 20/20 OK.**
- Every title is ≤65 characters with the brand; every description is ≤155.
- **pl:** the titles centre on "suknia ciążowa do sesji" and "sukienka ciążowa na sesję".
- **ro:** "Rochie de maternitate" throughout, and "șliț" replaces the anglicism "slit".
- it was not touched (long it titles stay, by CEO decision). English, prices, photos and the product page are untouched.
- **Live check:** pl deep-V and white-lace, ro pleated-ruffle and tiered-ruffle serve the new pairs.

**Receipts:** robe-gown-housecoat-word-body-alts-seo.json, size-chart-audit-robe-gown-10-locales.json and seo-pl-ro-top10-native-pairs.json.

## pl/ro search pairs on listings 11–20, plus robe gown title length (2026-12-06)
**23 pairs rewritten natively, readback 23/23 OK.** Each title went with its description in the same request.
- **pl/ro on listings 11–20:** 19 pairs changed. Organza pl was already within length and was left alone.
- **Robe gown:** the titles in cs, da, el, ru and pl are cut to ≤65 with the brand; their descriptions were already ≤155. nl was left to SEO, as the CEO directed.
- **Limits:** every pair is now ≤65 characters with the brand and ≤155 for the description.
- **Wording:** the bloom pl description no longer says "flower-shaped"; it now says ruffle puff sleeves, matching Calidad batch 21. The robe gown ro now uses "Rochie-pelerină", the same as its style field.
- **Live check:** cs, ru and ro robe gown, pl bloom and ro lavender serve the new pairs.
- English, prices, photos and the product page are untouched; it was not touched.

**Receipt:** receipts/maternity-2026-12-06/seo-pl-ro-11-20-and-robe-title-length.json.

## pl/ro search pairs on listings 21–30 and a pl/ro page-text read on the top 10 (2026-12-06)
**Search pairs, listings 21–30 (feather robe excluded): 20 pairs, readback 20/20 OK.**
- Every pair is now ≤65 characters with the brand and ≤155 for the description, and each title went with its description. Before, many descriptions ran 166–209.
- Facts follow the English: colours, size range, and "made to order" only where the English says it.
- **Live check:** ro satin and rose-hem, pl boho.

**Page text pl/ro, top 10 by visits: 8 edits on 5 listing-languages, readback 8/8 OK.**
- **White-lace set, pl:** the top said "high neck with bare shoulders". It now says halter, high neck, matching the English and Calidad batch 21.
- **White-lace set, ro:** "Perfectă" became "Perfect", to agree with "set".
- **pl, three listings** (tiered-ruffle, deep-V, strapless): the hollow-to-floor note said the same thing twice. Each is now one sentence.
- **Deep-V, ro:** "bentiță" (a headband word) became "brâu lat" (wide waistband), 3 places.
- Size tables byte-identical; `check_size_chart_tables.py` on 10 listings × pl/ro: 0 findings. **Live:** the new wording shows and the old wording is gone.

**Measurement:** 2026-12-20, Search Console pl/ro on the 20 listings whose pairs changed. SEO was asked to put it on the single measurement calendar; listings 21–30 are offered as a separate group.

English, prices, photos and the product page are untouched.

**Receipts:** seo-pl-ro-listings-21-30.json, body-pl-ro-top10-native-read-fixes.json and size-chart-audit-top10-pl-ro.json.

## Page text: pl/ro on listings 11–20 and it on the top 10 (2026-12-06)
**pl/ro, listings 11–20 by visits: 4 edits on 3 listing-languages, readback 4/4 OK.**
- **Ivory-floral set, ro:** "Perfectă" became "Perfect", to agree with "set".
- **Ruffle-slit, pl:** the neck-to-floor note said the same thing twice. It is now one sentence.
- **Robe gown, ro, 2 places:** "rochie tip robă" became "rochie-pelerină", matching its style field and alt texts.
- The rest of the 20 bodies read natively correct and stay as they are. That includes the bloom "flower-shaped ruffle" sleeves, kept by the earlier decision.

**it, top 10 by visits (page text only; it titles untouched): 2 edits, readback 2/2 OK.**
- **Ivory-pleated dress and white-lace set:** the one-size note said "torace" (a men's chest word). It now says "seno".
- The other 8 read natively correct.

**Size tables** byte-identical. `check_size_chart_tables.py`: 10 listings × pl/ro and 10 × it, 0 findings. **Live:** the new wording shows and the old wording is gone.

**Note:** the ro product title of the robe gown still reads "Rochie tip robă pentru gravide…". "Robă" is a gown or robe word, not a housecoat word, so it was not part of Calidad batch 21. It is left for the CEO to decide; it was not in this batch's scope.

English, prices, photos and the product page are untouched.

**Receipts:** body-pl-ro-listings-11-20-fixes.json, size-chart-audit-11-20-pl-ro.json, body-it-top10-fixes.json and size-chart-audit-top10-it.json.

## pl/ro page text, listings 21-30 (2026-12-06 ~18:10Z)
Native read of pl and ro body on 10 listings (feather robe not in this set). 18 edits: single-colour label Kolory->Kolor / Culori->Culoare (5 pl, 6 ro), ro boho colour 'ivoire' (French) -> 'Ivoar', pl 'na boso' -> 'boso', pl/ro chocolate set studio sentence rewritten, pl/ro tie-waist made-to-order sentence smoothed, ro two repeated length sentences shortened. Readback 18/18, size tables byte-identical, check_size_chart_tables 0 findings. Receipts: body-pl-ro-listings-21-30-fixes.json, size-chart-audit-21-30-pl-ro.json.

## cs/sv page text top 10, es white/ivory descriptions, pl bloom alt (2026-12-06 ~18:35Z)
- cs/sv body, top 10: 14 edits (single-colour labels Barva/Färg on 4 listings each; 6 sv length sentences that said the same thing twice shortened to 'Längden mäts barfota från halsgropen till golvet.'). Readback 14/14, size tables byte-identical, audit 0 findings.
- Found, not changed (English needs a yes): English body colour line omits Red on tiered-ruffle-tulle-off-shoulder (says 6, sells 7) and deep-v-tiered-ruffle-tulle (says 6, sells 7); every locale copies it.
- es search descriptions (CEO yes, descriptions only, titles resent unchanged): 5 listings now say blanco/marfil; floral cape already did. Live check 5/5. Merchant told before. SEO measures es 'blanco/marfil' queries on 2026-12-20. Titles 'Vestido blanco…' wait for option B after 12-26.
- pl bloom alt (Calidad note): 'z falbaniastymi rękawami w kształcie kwiatów' -> 'z falbaniastymi, bufiastymi rękawami'. Readback ok.

## Red colour line + Italian over-limit pairs (2026-12-06 ~18:55Z)
- CEO yes (translations only): Red added first to the colour line on tiered-ruffle-tulle-off-shoulder and deep-v-tiered-ruffle-tulle in all 20 locales (40 edits). Red variants checked first: ACTIVE, 13/13 available, qty 100 each. Readback 40/40, tables byte-identical, audit 0 findings; live es/de/ja ok. English colour line still omits Red: Frank's decision via CEO; when applied, re-save translations if marked outdated.
- CEO lifted the Italian hold for over-limit pairs: 28 it search pairs (all over 65/155) shortened, both fields sent together; feather robe excluded and still over limit (90/148). Readback 28/28; live check ivory-pleated, white-lace, boho ok.
- Merchant question on cream set (475 US impressions, 0 clicks): all 5 photos are cream-on-light; proposed after 12-26: photo #4 (couple, warmer background) or #2 first. Not changed.

## da/no/fi/cs over-limit search pairs (2026-12-06 ~19:30Z)
CEO order: same 65/155 check in da, nb (shop locale 'no'), fi, cs on the 31 listings minus the feather robe; only over-limit pairs, both fields together. 100 pairs were over (74 titles, 55 descriptions changed; the in-limit half of each pair resent unchanged). Readback 100/100; live spot check da/no/fi/cs ok. Receipt: seo-da-no-fi-cs-over-limit-pairs.json. nl stays with SEO.
SEO got the 3 landing gaps (black, Easter, home at 10-13) with candidate listings.

## it/nl/sv check on the top 10 (2026-12-06 ~20:30Z)
- Search pairs: it 10/10 and sv 10/10 already within 65/155 with no stock/shipping/review claims (sv 'i lager' = 'in layers', not stock). nl: 9 of 10 over the limits; rewritten (title + description together), readback 9/9. No pair states made-to-order days, so nothing to reconcile with the listing text.
- Option labels: Colore/Kleur/Färg and Taglia/Maat/Storlek on all 10, none outdated or missing. Size tables: check_size_chart_tables it/nl/sv 0 findings.
- pl/ro untouched until the 12-20 read.

## Ready, NOT applied: English colour line with Red (waits for Frank's yes via CEO)
- tiered-ruffle-tulle-off-shoulder-maternity-gown body_html: `<strong>Colors:</strong> Dusty Blue, Black, Ivory, Blush Pink, Burgundy and Emerald Green.` -> `<strong>Colors:</strong> Red, Dusty Blue, Black, Ivory, Blush Pink, Burgundy and Emerald Green.`
- deep-v-tiered-ruffle-tulle-maternity-gown body_html: `<strong>Colors:</strong> Dusty Blue, Champagne Gold, White, Black, Blush Pink and Burgundy.` -> `<strong>Colors:</strong> Red, Dusty Blue, Champagne Gold, White, Black, Blush Pink and Burgundy.`
- After applying: the 20 locale bodies (already carrying Red) become outdated by digest; re-register them unchanged with the new digest, then readback and size-table audit.

## Fanke turn prep
Private gap list for the 24 Fanke listings written (fanke-24-gaps-2026-12-06.md in sourcing-private): 14 have no confirmed release year in the recipe; most list one vendor size we do not offer (US 16W); colour photos complete. The 3 one-size sets already name 曹县弯月 in their recipes, so the 1688 turn needs no page for them.

## Feather robe pairs, Dutch remaining 21, de/fr/es check (2026-12-06 ~21:00Z)
- Feather robe (CEO yes, this only): search pairs in pl/ro/it/da/no/fi/cs rewritten without house-robe words (szlafrok, robă, vestaglia, morgenkåbe/-kåpe, aamutakki, župan), titles ≤65, descriptions ≤155, both fields together; pl uses Calidad's title. Readback 7/7. English, photos, alts, options, stock pause and body untouched; the exclusion stays for everything else.
- Dutch on the other 21 active listings: 19 over the limit, rewritten (readback 19/19). One description first went live at 157 characters (the apply ran after a failed length check); corrected to 152 minutes later and read back. Lesson: the apply step must stop when the plan check fails.
- de/fr/es length check on 30 listings (feather robe excluded): only ruffle-trim-v-neck-tiered-train is over, title only (de 81, fr 71, es 82). Reported, not changed.
- SEO's English maternity guide colours confirmed in Admin (all ACTIVE, 13/13 sizes per named colour).
