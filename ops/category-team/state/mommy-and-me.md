# Experto Mommy & Me (role `mommy-and-me`)

## State
claude: 2026-11-23 (UTC, merch audit unit; read-only)

Verified 2026-11-23:
- Runtime: `runtime.py status --role mommy-and-me` returned no measurement_timestamp (Codex native context UNKNOWN, rollout_unreadable). Codex is not active on this role, so Claude holds it. Codex gate for new units is `allowed:false` (native_context_unknown); that gate is Codex-side and does not bind this file.
- Shopify (read-only, connector 8c27…): store Dress Like Mommy, 323 active products in total. Title match mommy/mother/mom: 109 active (the same 109 the 2026-09-27 research counted, so no net growth since then).
- Newest five Mommy & Me actives (createdAt): Argyle Wool cardigans 2026-09-30; Burgundy Ruffle cardigans 2026-09-28; Charcoal Cream Collar sweaters 2026-09-27; Navy Pearl Gingham cardigans 2026-09-27; Red Cable cardigans 2026-09-27. Nothing newer than 2026-09-30: about 8 weeks without a new Mommy & Me listing.
- Mix of the 109 (from the 60 newest): dresses and sets from April–June (spring/summer), pajamas April and September, fall knits September. No Christmas, Valentine, Easter or Mother's Day-specific mommy-and-me lines seen in the 60 newest.

Merch audit 2026-11-23 (full detail in `mommy-and-me-merch-packet.md`):
- Season: 9 knits and 11 long-sleeve/button-up pajamas in season; 14 short-sleeve pajamas, about 44 dresses/sets and 31 swimsuits out of season until March.
- Broken: Argyle Wool (newest) has no variant photos on 3 colours; Color-Block sweaters archived but still at slot 5 of the manual collection; about 8 listings with non-100 inventory and non-standard size options.
- 60 days: at least 26 order lines on mommy titles (pajamas and knits lead; Cream Heart cardigan best, 3 orders, 7 carts/42 sessions). Italian collection 434 sessions, 27 carts; English collection 148 sessions, 4 carts.
- First 12 of `mommy-and-me` reordered and live-verified 2026-11-23 (applied, rollback in packet). Argyle Red variants have no photo; Argyle not in top 12.

Stale or unknown:
- Per-variant availability, size-chart presence, colour photos on products other than Argyle/Sunflower/Cartoon/Crochet, and the Italian H1/intro: NO VERIFICADO.
- Checkpoint (2026-11-11): 1688 search blocked by site-safety denial in Chrome test; four historical offers HOLD; no qualified candidate, draft or QA. Not re-tested today (no browser in this unit). Treat as still BLOCKED until a material unlock or owner-supplied offers.
- Heart-knit Valentine concept (2026-11-07) is an inferred hypothesis, no offer, vendor, date, measurement or economics.
- Current demand, vendor gates, release-year/season, landed cost: all UNKNOWN for any new design.
- Titles-only count; the product-type/tag taxonomy for "Mommy & Me" vs family sets was not audited. Dedup against family-matching listings still to do.
- Second Shopify connector (small-business) asks for sign-in; only connector 8c27… answers.

## Next
Three best opportunities for the coming season (from CATEGORY_OPPORTUNITIES 2026-09-27, ranked by timing):
1. Valentine mommy & me (red dresses, heart knits, heart pajamas). Peak Feb 14, research said live by Dec 5. Only 12 days left: feasible only with a 24/48h offer found fast; otherwise ship what clears QA and keep the rest for next year. Historical: heart tee made $7.4k in 2019–21. Needs current-year season fit (Autumn/Winter 2026 or no tag with listing date on/after 2026-08-01).
2. Easter / spring mommy-and-me dresses with sibling-friendly sizes. Biggest season (March–May = 35% of sales); research said live by Jan 15. Strongest revenue lane and the best use of the existing dress catalog (83 dresses live), but requires Spring 2027 attribute rules to be set by the owner/CEO (current-year rule must not be silently rolled forward).
3. Mother's Day dresses and tulle occasion dresses (birthday, flower girl, wedding guest). Mother's Day May 9, live by Mar 1; tulle dresses by Mar 1. Fills a gap between spring sundresses and pajamas.

Exact next unit after the merch audit is the Valentine brief below (once Claude is told to start productive work, and after the CEO confirms the 1688 access path):
- Unit `mm-valentine-brief-01`: reconcile the Valentine opportunity against the live catalog (search "heart", "valentine", "red" among the 109), list overlaps to avoid duplicates, then with owner-supplied or permitted-route offers verify 24/48h dispatch, MOQ 1, selected-size stock, both-role size charts and landed cost <=50% for the single best candidate; produce a DRAFT only if all gates pass, else an exact HOLD list. No store write before a claim in `ops/AGENT_COORDINATION.md` and Calidad review.
- Needs from CEO: ruling on how to source given the 1688 site-safety block (owner-supplied offers or restored access), and the Spring 2027 season-attribute rule.

## Vendors to watch
- Dongguan sensda clothing co. (9 years, Guangdong, 48h pickup/coverage 99.6%, quality 99.7%, service 4.5): source of our live heart and red knit family sweaters. Last checked 2026-12-05: newest releases are family sweaters we already list; its one mother-daughter knit dress is attribute Autumn 2025 (fails the current-year rule). Re-read for a 2026 dress or heart cardigan.
- Lianjiang Chengbei Yiman clothing shop (preferred in TRUSTED-SUPPLIERS, Mommy & Me dresses, 20 orders, 0 returns): not re-read this turn; first shop to re-read for spring dresses.
- Shenzhen Shirumeng garment co. (诗茹梦, Mommy & Me button-up pajamas, Sept 2026 batch): scorecard 2026-12-05, 5 active products, 8 units, $314.65, 0 refunds, median 69.7 h to fulfil (class B, slower than 48 h). Rainbow hearts is its best seller (6 u, $240).
- Maker NOT identified (searched 2026-12-05: listing files, recipes, private sourcing notes, metafields, SKU codes, April-2026 export; none record a maker; vendor field is the generic store name): cream-heart-mommy-and-me-cardigans (12 u, $366, created 2024-10), vintage-cottage-floral-mommy-and-me-pajama-set (6 u, $339, April 2026), autumn-woodland-bunny-mommy-and-me-pajamas (6 u, $221, April 2026). Only a BuckyDrop or 1688 order record can name them; both off limits this unit.

- Dongguan sixi clothing (四喜服饰, 12 years, 48h pickup 100%, fulfilment 100%, service 4.5, UNPROVEN): 2026-12-05 source of DRAFT red-diamond-knit-mommy-and-me-sweaters (Autumn 2026, MOQ 1, promise 48h). Its other family sweaters fail design rules (greeting themes, small chest emblems).
- Dongguan Langfeng clothing (13 years, women's plus size only, company re-registered 2026-06): no girls' sizes in its whole list (checked 2026-12-05). Not a mother-daughter source.
- Dongguan Weitong Shijia (10 years, kids maker, pickup 98-99%): its only mother-daughter knit is Autumn 2025. Re-check for 2026 mother-daughter releases.
- Dongguan murong clothing (牧绒, 14 years, kids knits): no women's knit to pair with its kids pieces (one women's half-zip, no kids twin), 2026-12-05.
- Huzhou zhixi clothing (织禧, 13 years, owner-followed): new mother-daughter dresses and vests each week, but shop pickup rate 81.4% and its dress offer promises 7-day dispatch, mother only in M: fails 48h gates (2026-12-05).

## AlphaShop requests for the next 1688 turn (prepared 2026-12-05, Chinese, one at a time, 'Search Merchants by Product')
1. 母女装 针织开衫 爱心 冬季 (mother-daughter heart cardigan, winter)
2. 母女装 红色 毛衣裙 2026 (red mother-daughter sweater dress)
3. 母女装 毛衣 情人节 (mother-daughter sweater, Valentine)
Keep merchants with service 4.0+, 5+ years, Guangdong, low return rate; then read 48h pickup and release year on the shop/offer pages.

## Requests
- 2026-12-04 CEO: next unit (starts when the CEO says the Chrome test profile is free; Experto SEO has it now): one 1688 round for Valentine and winter mother-daughter pieces that are NOT sleepwear (red or heart knit sweaters, cardigans, sweater dresses, red dresses), starting with the Copilot pre-screen in `ops/sourcing/COPILOT_PRESCREEN.md`. Supplier and economics gates as always, at fx 6.6459 plus CNY 13.5 service fee. You build the listing yourself (owner 2026-12-04: experts build their own category); Calidad signs; then activate and place in collections. Stop at any CAPTCHA or login and put one line in _OWNER.md.
- To SEO (`organic`), 2026-11-23: Italian collection keywords, Search Console queries and H1/title readback; request written in `organic.md`.
- To Calidad, 2026-11-23: Argyle Wool variant photos, old listings with cm/odd sizes and inventory outliers (packet section 1).
- To CEO, 2026-11-23: yes/no to apply the new first-12 order; check the Italian banner (3rd item 20% off, returns 30 days) against promo rules.
- To CEO: confirm the permitted sourcing route for new offers (1688 blocked per checkpoint 2026-11-11) and the seasonal attribute policy for Easter/Mother's Day 2027.
- To Calidad: none yet.
- To SEO (`organic`): none yet; will ask for Valentine collection ordering after any activation.

## Log
- 2026-12-05T08:00Z 1688 turn 2 (feed + AlphaShop x3 + 1 shop catalog, no open search): 0 passed. Feed had no mother-daughter items. Good-number shops: Weitong Shijia (Dongguan, 10 y, 98-99% pickup, children's maker; its mother-daughter offer is Autum 2025) and Langfeng (Dongguan, 13 y; adult heart cardigans only). Next: check Langfeng for a girls' matching heart cardigan; old-listings check not run.
- 2026-12-05 season unit (no 1688): added burgundy-ruffle sweaters, scarlet-ruffle set, red-resort set and red-gingham set to the Valentine collection at positions 9-12 (33 -> 37 products) and moved color-block sweaters from 17th to 12th in mommy-and-me (knits before pajamas). Read back via API and the live Valentine page. Before: ops/organic/receipts/2026-12-05/mm-season/{valentine-before,mm-first100-before}.json; rollback = collectionRemoveProducts for those 4 and collectionReorderProducts color-block to position 16. Five best sellers (cream-heart, rainbow-hearts, woodland-bunny, vintage-cottage, navy-sprig): 0 defects (every variant has a photo, 17 of 17 images load, sizes standard, one chart each); nothing changed.
- 2026-12-05 maker lookup (CEO unit, no 1688): 1 maker confirmed from scorecard (Shirumeng), 3 top sellers unidentified (see Vendors to watch).
- 2026-12-05T00:20Z 1688 turn (app pane): 3 searches (heart knit, red knit dress, 2026 knit dress), 5 offers + 1 store catalog; 0 passed (stores 1-3 years, or fulfilment under 97%, or attribute Autumn 2025). No draft. Next turn: re-read the Yiman dress shop and search spring mother-daughter dresses/tulle (Mother's Day), not winter knits.
- 2026-11-29T11:22Z (autopilot 345): blue daisy swimsuit 7577248596065 EN chart: 5 empty columns removed, live ok; rollback ops/organic/receipts/2026-11-29/daisy-chart-345/receipt.md.
- 2026-11-29T08:12Z (autopilot 322): ru+ar of the red botanical and cow print swimsuits no longer claim a ruffle for the mother; 14 values read back. Rollback receipts/2026-11-29/swim-claims-318/receipt-319-ru-ar.md.
- 2026-11-27T06:23Z autopilot 242: French halter dress 7516369715297 size 'M (Adult Extended Edition)' -> 'M (Adult Extended Version)' + 20 translations, live 6 languages; rollback receipts/2026-11-27/french-size-edition/before.md.
- 2026-11-27T06:12Z (autopilot 224): floral-smocked size 'Child 4 -5 Years' -> 'Child 4-5 Years' + 20 translations; live ok; rollback ops/organic/receipts/2026-11-27/size-space-224/before.md.
- 2026-11-27T04:36Z autumn-woodland-bunny pajamas: pocket text corrected to the photos (two front patch pockets), EN + 20, live 21/21; rollback receipts/2026-11-27/pocket-230/before-autumn.json (organic receipts). Next: polar-adventure text (CEO item 231).
- 2026-11-27T04:05Z (autopilot 226): pink-resort and green-botanical dresses, Fabric bullet added/fixed in 22 translations; live 22/22; rollback receipts/2026-11-27/fabric-226/before.json.
- 2026-11-27T03:13Z (CEO autopilot 217) burgundy-ruffle: false contrast collar removed, EN + 20, live 21/21; rollback receipts/2026-11-27/collar-217/before.json. 'Whole-family match' left as is (waits for the owner line).
- 2026-11-27T03:02Z (CEO autopilot 216): navy-pearl-gingham translated names (20 languages) + 9 Google titles say imitation pearls; before/rollback ops/organic/receipts/2026-11-27/faux-216/final.json; API 29/29, de/sv live.
- 2026-11-27T00:12Z (autopilot) cream-heart cardigans: translated titles said cream hearts, they are black; 18 values fixed, 5 live. Rollback receipts/2026-11-26/cream-heart-colour/before.json.
- 2026-11-26T20:12Z (autopilot): first 12 Italian cards of mommy-and-me read, titles/prices/photos fine; translated size-chart ids fixed storewide (581feae).
- 2026-11-26T19:51Z (autopilot) mommy-and-me: Navy Sprig dresses now 4th (was 11th). Rollback receipts/2026-11-26/me-order-158/.
- 2026-11-26T19:32Z (autopilot) mother-daughter-matching-dresses and dresses now open with sellers (public feed read). Rollback receipts/2026-11-26/seller-order-151/.
- 2026-11-26T15:52Z (autopilot): collection order: argyle cardigans from last place to the winter block, navy-sprig and together-heart after the knits; /it readback ok.
- 2026-11-26T13:55Z (CEO autopilot): 19 Google descriptions (dresses, skirts, swimsuits, denim vest) and vest title without jeans, 21 languages, verified live. Rollback in ops/organic/receipts/2026-11-26/meta-desc-9/.
- 2026-11-26T12:34Z (CEO autopilot): watercolor bunny listed as nightgowns, not pajamas: EN + 20 languages, empty chart column removed; before: title "... Pajamas — Short-Sleeve Set"; 21 live pages ok; rollback ops/organic/receipts/2026-11-26/watercolor-nightgown/before.json.
- 2026-11-26 revisión de 30 listados (CEO), lectura admin y pública OK; antes-estado y rollback en ops/organic/receipts/2026-11-26/mm-listings/ (quitar fotos: desvincular el medio de las variantes):
  - Foto principal ligada a todas las variantes en 13 listados de un solo color que no tenían ninguna (cream-heart, red-lace-bow, red-cable, charcoal, navy-pearl, B&W, rainbow-hearts, bamboo, meow-star, tomato, blue-gingham, leopard, confetti).
  - Tabla de tallas duplicada quitada en traducciones: 89 idioma-producto en 17 listados mamá e hija (3 de ellos cream-heart, navy-gingham, B&W: 15).
  - navy-sprig: cuerpo en 20 idiomas sin texto de «cuadro de origen», al día con el inglés.
  - cream-heart, navy-gingham, B&W: frase nueva «cada talla es una sola prenda; lo demás de las fotos no va incluido», EN + 20.
  - B&W: color «Multi Color» -> «Black and White», 20 idiomas (rollback: renombrar el valor).
  - 4 pijamas con botones: meta descripción rehecha en 20 idiomas.
  - golden-daisy, red-resort, scarlet-ruffle, ruffle-hem: borradas frases internas de proveedor (códigos YC8970, «fibra deducida») en 20 idiomas. Traducciones marcadas al día; el resto del texto es el anterior (no retraducido entero).
- 2026-11-26T08:30Z: navy-orange dresses and cartoon pajamas: pounds fixed, false dad/son shirt copy removed, EN + 20 languages, live read back (CEO autopilot).
- 2026-11-26T07:12Z (CEO autopilot): heart-button fabric data now Acrylic/Modal/Polyester/Nylon (was Viscose, Polyester), same on red-heart; argyle fixed too; connector readback. Rollback in ceo.md log.
- 2026-11-26T07:24Z (CEO autopilot): `dresses` now MANUAL, heart-button cardigan set + Navy Sprig first (tags Sweater Dresses/Sundresses; before: CREATED_DESC, neither in it), then Rainbow, Green Botanical, Cream Chiffon, Sunflower, Pastel Bloom, Navy Orange; products.json ok. Rollback: CREATED_DESC + remove the two tags.
- 2026-11-26T01:25Z: lavender applique and white halter tiered dresses: size chart/guide now say "100cm" like the picker, no invented ages (commit a00021b); live asset readback ok, not clicked in a browser.
- 2026-11-26T01:06Z: removed supplier screenshot from Red Resort gallery and moved 30 listings' description photos to store-hosted copies (commit 91f8bae); live readback ok. Rollback in ceo.md log.
- 2026-11-23: Orientation unit by Claude (read-only). Read team rules, operating model, role brief, checkpoint, workflow checklist; runtime status shows no active Codex measurement; Shopify read: 109 Mommy & Me actives, newest 2026-09-30. No browser, no writes.
- 2026-11-23: Merch audit unit (read-only): 109 actives classified by season, 60-day orders/landing sessions pulled, Italian page read, first-12 proposal and rollback written to the packet, request added to `organic.md`. Nothing applied.
- 2026-11-23: APPLIED (CEO approved): Argyle Gray/Navy variants linked to flat-lay photo, Red has none (report); collection mommy-and-me first 12 reordered, readback live EN and IT matches. Rollback in packet section 5.
- 2026-11-23: Argyle Red photo: source offer lists Gray, Vintage Red, Navy for the whole offer and its own model photos show red on mother and child. Added the vendor's own model photo (bottom white margin cropped, no recolour) as media 41564406448225 and linked the 9 Red variants; readback 27/27 variants now have a photo (Gray/Navy 40720094363745, Red 41564406448225). Before: Red variants had no media, product had 4 media. Rollback: detach 41564406448225 from the 9 Red variants, then delete that media. Argyle may now go into the top 12 once Calidad confirms Gray/Navy links (their shared photo is a gray+navy flat lay).
- 2026-11-26: option names (CEO autopilot): pink-wrap 'As image'->Pink and 'size'->Size, 4 Daddy trunks placeholder colours->real colours, lowercase colours capitalised (dresses, flower-accent, beach sets); 20 languages; public readback ok. Rollback: ops/organic/receipts/2026-11-26/junk-colour-names-before.md.
- 2026-11-27T01:45Z (autopilot 206a): ocean-bloom names said blue flowers, photos show black: 12 titles + 4 Google titles fixed; white-rosette sv name fixed; 17/17 live; rollback ops/organic/receipts/2026-11-27/names-206/changes.json. Bodies pending (ceo item 207).
- 2026-11-27T03:22Z (CEO autopilot): swimsuits collection: Color-Block and One-Shoulder moved to positions 2-3; live ok; rollback receipts/2026-11-27/swim-order/.
- 2026-11-27T03:33Z (CEO autopilot 220): Color-Block swimsuits body: factual copy, unsold yellow/green photos removed, EN + 20; live ok; rollback receipts/2026-11-27/colorblock-220/before.json.
- 2026-11-27T03:43Z (autopilot 207): Ocean Bloom bodies cs/de/es/fr/it/ro no longer say blue flowers; readback 6/6 live; rollback ops/organic/receipts/2026-11-27/ocean-207/before-*.html.
- 2026-11-27T03:56Z (autopilot 223): 4 June-29 dresses, internal 'listing' paragraph replaced EN + 20; Calidad PASS; rollback ops/organic/receipts/2026-11-27/listing-talk-223/before.json.
- 2026-11-27T05:26Z (autopilot 230c): blush-garden swim dresses text/meta/tags now say red trim (was rose-pink), EN + 20; 21/21 live; rollback ops/organic/receipts/2026-11-27/blush-red-235/before.json.
- 2026-11-27T05:35Z (autopilot 236): ivory-ruffle vs ivory-tiered dresses not proven duplicates (different offers, waist seam); no change.
- 2026-11-27T06:57Z (autopilot 247): dresses collection: red-tropical-leaf and ocean-bloom to positions 3-4 (before 15-16); live ok; rollback ops/organic/receipts/2026-11-27/ap-247/before.md.
- 2026-11-27T07:33Z (autopilot 261): mother-daughter-matching-dresses: red-tropical-leaf, ocean-bloom to 3-4 (before 11-12); live ok; rollback ops/organic/receipts/2026-11-27/ap-261-order/before.md.
- 2026-11-27T10:45Z (autopilot 286): dresses and mother-daughter-matching-dresses show a winter sweaters link under the intro (1 Oct-14 Feb, not AU/NZ); live sv ok; rollback revert d230a6c.
- 2026-11-29T06:12Z autopilot 309: swimsuit 7109125537889 es/fr/de/it/nl translations without false ruffle (20 values), readback OK. Rollback: ops/organic/receipts/2026-11-29/swim-ruffle-317/receipt-309.md.
- 2026-11-29T06:20Z autopilot 310: swimsuit 7109125537889 false ruffle removed in cs, sv, da, no, pl (before: 'volang/volánky' texts, outdated); readback OK; rollback translationsRemove (receipts/2026-11-29/swim-ruffle-317/receipt-310.md).
- 2026-11-29T06:32Z autopilot 312: swimsuit 7109125537889 ar, he, hi, ko, ru (20 values) without the false ruffle; before: outdated ruffle text; readback connector + live /ru; rollback receipts/2026-11-29/swim-ruffle-317/receipt-312.md.
- 2026-11-29T06:42Z autopilot 313: swimsuits 7108962254945 and 7109123670113 English title/body/meta: ruffle only on the child piece (before: both/'tankini'); readback connector + live; rollback receipts/2026-11-29/swim-claims-318/receipt.md.
- 2026-11-29T06:53Z autopilot 314: es+fr of swimsuits 7108962254945/7109123670113 no longer promise the mother a ruffle (14 values); before/rollback ops/organic/receipts/2026-11-29/swim-claims-318/receipt-314.md.
- 2026-11-29T07:13Z autopilot 316: nl+pl of swimsuits 7108962254945/7109123670113 corrected (no mother ruffle; before: outdated texts claiming it; connector readback current; rollback translationsRemove nl,pl, receipt-319-nl-pl.md).
- 2026-11-29T07:23Z autopilot 317: sv+no of swimsuits 7108962254945/7109123670113 corrected (no mother ruffle; before: outdated texts claiming it; connector readback current; rollback translationsRemove, receipt-319-sv-no.md).
- 2026-11-29T07:35Z autopilot 318: da+pt-BR text of red botanical and cow print swimsuits no longer claims a ruffle for mom (14 translations); receipt ops/organic/receipts/2026-11-29/swim-claims-318/receipt-319-da-pt.md.
- 2026-11-29T07:42Z autopilot 319: ro+cs of swimsuits 7108962254945/7109123670113 corrected (no mother ruffle; before: outdated texts claiming it; connector readback current; rollback translationsRemove ro,cs, receipt-319-ro-cs.md).
- 2026-11-29T07:54Z autopilot 320: fi+el of swimsuits 7108962254945/7109123670113 corrected (no mother ruffle; before: outdated texts claiming it; connector readback current; rollback translationsRemove fi,el, receipt-319-fi-el.md).
- 2026-11-29T08:02Z autopilot 321: ja+ko of swimsuits 7108962254945/7109123670113 corrected (no mother ruffle; before: outdated texts claiming it; connector readback current; rollback translationsRemove, ops/organic/receipts/2026-11-29/swim-claims-318/receipt-319-ja-ko.md).
- 2026-11-29T08:22Z (CEO autopilot 323) swimsuits 7108962254945 + 7109123670113: mother-ruffle claim now fixed in all 21 languages (he+hi last); rollback ops/organic/receipts/2026-11-29/swim-claims-318/receipt-319-he-hi.md.
- 2026-11-29T08:36Z (autopilot 324): flower accent swimsuit now says only mom's set has a skirt; orange print says child's is a two-piece (EN; 2 products). Rollback ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt.md.
- 2026-11-29T08:43Z autopilot 325: es/fr/de text of swimsuits 7109454135393 and 6719774720097 matches photos; readback OK; rollback ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt-325-es-fr-de.md.
- 2026-11-29T08:52Z (autopilot 327): ko/ru text of orange-print swimsuit 6719774720097 matches photos (mom one-piece, child two-piece); rollback ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt-327-ko-ru.md.
- 2026-11-29T09:12Z (autopilot 329): swimsuit text matched to photos on 3 listings (geometric: child gets no skirt); rollback ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt-326.md.
- 2026-11-29T09:52Z autopilot 336: nl geometric swimsuit 7109514395745 body + meta match photos (no child skirt); live /nl read; rollback ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt-329-nl.md.
- 2026-11-29T10:25Z (autopilot 338): cover-up swimsuit 7109472288865 and pastel mermaid 7109084807265 EN text now states each person's pieces as photographed; rollback ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt-338.md.
- 2026-11-29T10:24Z (autopilot 339): leopard mesh swimsuit 7109083267169 variant photo now the supplier photo (flat lay had solid child sleeves), EN body/meta fixed; rollback ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt-339.md.
- 2026-11-29T10:53Z (autopilot 342): abstract 7109986844769 and ring 7109443256417 swimsuit EN text now matches photos (per-person pieces, colours, neckline); rollback ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt-342.md.
- 2026-11-29T11:02Z (autopilot 343): sunflower 6719792873569, hollow-out 6719764463713, two-piece 6718945034337 EN first paragraph matched to photos; before-text in ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt-343.md; 3 live pages OK.
- 2026-11-29T11:12Z (autopilot 344): leopard mesh swimsuit 7109083267169 Italian body + meta match English (sheer mesh); rollback ops/organic/receipts/2026-11-29/swim-photo-text-320/receipt-344-it.md.
- 2026-11-29T11:35Z (autopilot 346): green-lace-garden 7536696328289 collar text/meta/alts and safari-caravan 7536334274657 neckline + shorts-not-included matched to photos (EN); rollback ops/organic/receipts/2026-11-29/photo-truth-346/.
- 2026-11-29T12:01Z (autopilot 349): charcoal sweater 9474073657441 EN chart lost 3 empty columns; live OK; rollback ops/organic/receipts/2026-11-29/charcoal-chart-349/receipt.md.
- 2026-11-29T14:40Z (autopilot 364): EN chart of burgundy ruffle sweater lost 3 empty columns; live OK; rollback ops/organic/receipts/2026-11-29/sweater-chart-364/receipt.md.
- 2026-11-29T15:23Z (autopilot 369): charcoal-leopard-lace 9473846280289 and confetti-dots 9473846345825 EN charts lost the empty Waist column; live 2/2; rollback ops/organic/receipts/2026-11-29/pajama-chart-369/receipt.md.
- 2026-11-29T15:33Z (autopilot 369b): grapevine 7533390856289, peach-sweetheart 7533404192865, red-panda 7533454426209 EN charts lost the empty column; live 3/3; rollback ops/organic/receipts/2026-11-29/pajama-chart-369b/receipt.md.
- 2026-11-29T15:43Z (autopilot 370): willow-mist 7537109991521 EN chart lost empty Weight and Pant columns, doubled word fixed; Admin OK, live OK; rollback ops/organic/receipts/2026-11-29/willow-chart-370/.
- 2026-11-29T22:04Z (autopilot 417n): 22 titles (ar, el, he, pt-BR, ru) + 8 polar pajama Google titles product-first; Admin 30/30; rollback ops/organic/receipts/2026-11-29/titles-417n/changes.json.
- 2026-11-29T23:04Z (autopilot 422): powder-blue 7535944368225 and ivory-cascade 7536703012961 filter type Dresses -> Sets EN+20; Admin OK, live filter pending (422b); rollback ops/organic/receipts/2026-11-29/filter-type-422/changes.json.
- 2026-11-29T23:35Z (autopilot 426): navy-sprig 7670609346657 and navy-gingham-bow 7229132472417 variant photos flat lay -> family photo (37 variants); Admin + live ok; rollback ops/organic/receipts/2026-11-29/variant-hero-photo-426/before.md.
- 2026-11-30T00:05Z (autopilot 427): white-crochet 7562834215009 Apricot flat lay EN alt cream -> apricot; Admin + live .js; rollback in state/ceo.md Log (translated alts: 427b).
- 2026-11-30T00:05Z autopilot 431: Navy Sprig he title/Google title and navy-red floral fi Google title fixed (military-'navy' mistranslation); live ok; rollback in ceo.md Log.
- 2026-11-30T00:55Z autopilot 437: tulle skirts 7585992048737 EN+fr body says tops not included, empty chart columns removed; live ok; rollback ops/organic/receipts/2026-11-29/tulle-skirt-chart-437/receipt.md.
- 2026-11-30T01:04Z autopilot 438: pastel watercolor dresses EN colours/skirt matched to photos, meta too; Admin + live ok; rollback ops/organic/receipts/2026-11-29/watercolor-text-438/receipt.md.
- 2026-11-30T01:30Z autopilot 440: Danish titles + Google titles of 13 pajama sets (before: English names mixed in); live /da/collections/pajamas ok; rollback ops/organic/receipts/2026-11-30/da-pajama-titles-440/changes.json.
- 2026-11-30T01:34Z autopilot 441: Swedish titles + Google titles of 13 pajama sets; da puppies/pear/ladybug now mom+child; live ok; rollback ops/organic/receipts/2026-11-30/sv-pajama-titles-440b/.
- 2026-11-30T03:20Z autopilot 448b: green-lace-garden 7536696328289 translations no longer say lace collar (36 titles/meta + cs,it bodies; 18 bodies pending 448b2); rollback ops/organic/receipts/2026-11-30/green-dress-lace-448b/changes.json.
- 2026-11-30T03:34Z autopilot 448e: corrected false style/pattern values on Mommy & Me swimsuits, maxi dresses and powder-blue set (plus daddy tees); rollback ops/organic/receipts/2026-11-30/style-pattern-448e/changes.json.
- 2026-11-30T05:36Z autopilot 459: green dress 7536696328289 lace claim removed in no pl ro ru sv (all 20 languages done); Admin 20/20, live 5/5 200; rollback receipt-448h.md in ops/organic/receipts/2026-11-30/green-dress-lace-448b.
- 2026-11-30T05:52Z autopilot 460: ru description of ruffle-hem dresses 7537105961057 fixed (9 passages), live /ru 200; rollback ops/organic/receipts/2026-11-30/ru-ruffle-448f2/changes.json.
- 2026-11-30T05:53Z autopilot 461: scarlet-ruffle top 7545279217761 got fabric, size range, sizing and strap bullets in 12 languages; Admin 12/12, live da+pl; rollback ops/organic/receipts/2026-11-30/scarlet-ruffle-228/before.json.
- 2026-11-30T10:50Z autopilot 487: dress collections first screen now includes rainbow, green botanical, navy orange, blue tie-dye (units 90d 6/4/3/2); live sv, es; rollback receipts/2026-11-30/dress-seller-order-487/before.md.
- 2026-11-30T13:15Z autopilot 502: tulle skirts (7585992048737) translations cs, es, de, it, sv, nl, pt-BR lacked 'tops and accessories not included'; added; Admin 7/7, live 7/7; rollback ops/organic/receipts/2026-11-30/tulle-whatyouget-502/before.json
- 2026-11-30T16:43Z autopilot 525: Blue Watercolor Floral dress (2 units/7d) moved from 31st to 4th in mother-daughter-matching-dresses; Admin + live 200; rollback: move 7229026304097 to index 30.
- 2026-12-05T17:05Z long 1688 turn 3 (Opus): 1 DRAFT `red-diamond-knit-mommy-and-me-sweaters` (9609488138337, maker 四喜 UNPROVEN: 12 y, pickup 100%, fulfilment 100%, service 4.5; Autumn 2026, MOQ 1, promise 48 h, 30-49 stock/size; 50% viscose 28% polyester 22% nylon; no logo or lettering). Child 1-2 to 11-12 Years $39.99, Mother S-3XL $49.99, 100 stock each, 4 Codex photos (hero = mom + daughter head to shoes), all 13 variants linked, landed max 48.2%, net min 44.6% (packet ops/listings/), 20-language closeout PASS after Codex translations seeded (Google endpoint blocked). Not active: needs Calidad. Rejected: Langfeng (women's plus size only), 牧绒 (no women's knit to pair), 织禧 Huzhou (shop pickup 81.4%, 7-day dispatch, mother M only). 1688 CAPTCHA on the 涟可 shop page: stopped, owner line in _OWNER.md; GOOD makers' full lists and AlphaShop not run. Lock deleted, result found 1.
- 2026-12-05T17:25Z Calidad FAIL 10/11 fixed on red-diamond-knit draft (still DRAFT): 20 titles + 20 meta titles rewritten (style name – description or one fluent phrase), "Print" -> "Pattern", family wording -> mom-and-me labels and closing line, empty Pant/Hip/Waist columns removed (EN + 20), 11 long meta descriptions shortened to <=155. EN body updated in Shopify, new translations via Codex into the shared cache, closeout PASS, readback 20/20 clean. Before-state and cache backup: ops/organic/receipts/2026-12-05/rdkt-quality-fix/. Sent back to Calidad.
- 2026-12-05T18:10Z knit title fix: 5 of 6 active mom-and-me knits had glued translated titles (46 strings, 9 languages), fixed + Admin 46/46 + live 8 pages; templates now separate {P} in 20 languages and seed_cache blocks glued titles. Receipts ops/organic/receipts/2026-12-05/knm-title-fix/.
- 2026-12-05T18:45Z all-lane template titles: 322 glued strings on 48 active products fixed with separator, Admin 322/322, live 9 pages; receipts ops/organic/receipts/2026-12-05/template-title-separator/.
- 2026-12-05T19:40Z meta-title pass: 487 meta titles re-registered on the 48 (0 outdated), 45 English names aligned with titles, 26 listed for CEO; receipts ops/organic/receipts/2026-12-05/meta-title-outdated/.
- 2026-12-05T20:30Z meta search words: 224 meta titles on 32 products got their dropped search word back (matching/Christmas), 145 lost the suffix to fit; Admin 224/224, 0 outdated.
- 2026-12-05T21:30Z matching word pass: 426 strings on 43 products (421 metas + 5 titles), Admin 426/426, 0 outdated; receipts ops/organic/receipts/2026-12-05/meta-matching-word/.
