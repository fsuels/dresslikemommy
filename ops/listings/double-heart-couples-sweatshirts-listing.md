# Double Heart Couples Sweatshirts — His and Hers Crewnecks

## Status and links
- Status: DRAFT. Built by Experto Couples on 2026-12-06 under the CEO's brief (reuse of the Double Heart family maker, #1 on the couples reuse list) and sent to Calidad. The CEO activates; Couples never does.
- Admin: https://admin.shopify.com/store/dresslikemommy/products/9610698588257
- Product GID: gid://shopify/Product/9610698588257
- Handle: double-heart-couples-sweatshirts
- Vendor: Dress Like Mommy
- Scripts:
  - Runner: ops/scripts/create-dhcs-double-heart-couples-sweatshirts.py
  - Photos: Codex on the ChatGPT app plus ops/scripts/attach-dhcs-photos.py
  - Translations: ops/scripts/seed-dhcs-translations.py plus finalize_shopify_listing_localization.py. The result is in double-heart-couples-sweatshirts-localization-closeout.json.

## Activation gates (all three must be true; the CEO activates)
1. Calidad PASS.
2. On the next «TURN de 1688», re-read the maker's 48 h dispatch and adult size table on its offer page.
3. Frank answers on pricing couples pieces above the store formula. This question is already pending with him.

## Request resolution
| Field | Resolved value |
|---|---|
| Source | Same maker offer as the Double Heart family listing (辰承, UNPROVEN in our record, 48 h dispatch as last read). No new 1688 browsing. No vendor link in the repo. |
| Listing mode | Couples: adult woman + adult man, one sweatshirt per size, adult-only images |
| Product type | Couples Sweatshirts |
| Taxonomy | Apparel & Accessories > Clothing > Clothing Tops > Sweatshirts |
| Variant model | Size × Color; 9 sizes × 2 colours = 18 variants |
| Colours | White (WHT), Red Raglan (RDR: cream body, red raglan sleeves) |
| Sizes | Woman S, M, L, XL, 2XL, 3XL; Man M, L, XL |
| Shortcode | DHCS |
| Near-duplicate | Reuse was the brief, so the CEO waived the near-duplicate rule for this item |

## Size decision (unisex adult chart, measurements unchanged)
| Picker | Maker | Height (cm) | Weight (kg) | Chest (cm) | Length (cm) |
|---|---|---|---|---:|---:|
| Woman S | S | 150–165 | 42.5–55 | 110 | 61 |
| Woman M | M | 150–170 | 55–65 | 114 | 63 |
| Woman L | L | 155–175 | 65–75 | 118 | 66 |
| Woman XL | XL | 160–180 | 75–85 | 122 | 69 |
| Woman 2XL | 2XL | 165–185 | 85–95 | 126 | 71 |
| Woman 3XL | 3XL | 170–190 | 95–105 | 130 | 73 |
| Man M | XL | 160–180 | 75–85 | 122 | 69 |
| Man L | 2XL | 165–185 | 85–95 | 126 | 71 |
| Man XL | 3XL | 170–190 | 95–105 | 130 | 73 |
- Fulfilment: men's sizes are ordered by the maker size in the table (Man M = maker XL, Man L = 2XL, Man XL = 3XL).

## Title and SEO
- Title: Double Heart Couples Sweatshirts — His and Hers Crewnecks
- SEO title (2026-12-06 CEO search-pair pass): Matching Couple Sweatshirts – Double Heart | Dress Like Mommy
- SEO description: Matching couple sweatshirts for him and her: fleece-lined crewnecks with a small red double heart, in White or Red Raglan. Woman S–3XL, Man M–XL.
- All 20 locales set with the local «matching couple sweatshirts» phrase; receipt ops/category-team/state/receipts-couples/dhcs-search-pairs-2026-12-06.json. Calidad §57 PASS; its fixes written (receipt dhcs-calidad57-2026-12-06.json).
- The copy has no lettering, stock, shipping-speed, review or bestseller claims.

## Pricing
- All 18 variants: price 44.99, compare-at 54.99 (+$10), cost 22.50 (50% of price), stock 100 each at the usual location.
- 44.99 matches the existing couples sweatshirt (navy raglan).
- Landed and net, by the private formula (yuan costs stay private):

| Colour | Landed | Net |
|---|---:|---:|
| White | 45.4% | 47.3% |
| Red Raglan | 48.8% | 44.0% |

- Both colours are within the floors: landed ≤ 50%, net ≥ 35%.

## Metafields and tags
- **Fabric:** shopify.fabric = Cotton + Spandex, from the record (cotton 95 / spandex 5). The body states the full blend.
  - The «Spandex» fabric entry was added 2026-12-06 with CEO approval: metaobject 675423944801, taxonomy reference Lycra (TaxonomyValue/1007), label translated into 20 locales.
- **custom:**
  - category1: Couples
  - subcategory: Sweatshirts
  - subcategory2: Couples Sweatshirts
  - pattern: Double Heart
  - style and type: Crewneck Sweatshirt
- **mm-google-shopping:**
  - gender: unisex
  - age_group: adult
  - condition: new
  - custom labels: Couples / Double Heart / Valentine / Crewneck Sweatshirt / Couples Sweatshirts
- **shopify:**
  - age-group: adult
  - target-gender: Unisex
  - size: S–3XL
  - color-pattern: the family listing's metaobjects
- **Tags:** Couples, Couples Sweatshirts, Matching Couples, His and Hers, Women's/Men's Sweatshirt, Sweatshirts, Crewneck Sweatshirt, Raglan, Heart, Double Heart, Valentine's Day, Winter, White, Red Raglan, Long Sleeve Top, Tops, plus the 9 size labels.

## Images (4, all adult-only)
| # | Content | Variant links |
|---|---|---|
| 1 | Hero (Codex, ChatGPT app): woman and man head to shoes in Red Raglan, on a sunny park path | All 9 Red Raglan variants |
| 3 | Codex: the same couple in White, in a café | All 9 White variants |
| 5 | Adult White piece, cropped from the family listing's White colour shot (child piece removed) | — |
| 6 | Adult Red Raglan piece, cropped from the family listing's Red Raglan colour shot (child piece removed) | — |
- All four were checked against the maker's product shots: small red double heart (one filled heart overlapping one outline heart) on the wearer's left chest, the colours, ribbed collar, cuffs and hem, and no text.

- Alts translated in 20 locales (80 registered 2026-12-06 21:35Z): ops/listings/alt-translations-double-heart-couples-sweatshirts.json.

## Manual follow-ups
- Fulfilment: the maker's offer comes in a thin spring-autumn version and a fleece-lined version; this listing (like the family listing, tag «Fleece Lined») sells the fleece-lined one, so order the fleece SKU of each colour.
- 1688 re-read (next «TURN de 1688»): confirm 48 h dispatch, the adult size table, that the fleece-lined option is still offered, and whether the double heart is embroidered or printed (the body label says «Print»; sourcing notes say embroidered). Fix the label if needed before activation.
- 2026-12-06 Siblings read (via CEO): pt-BR «Dia dos Namorados» → «Dia de São Valentim» (body ×2 + Valentine label); one address form per page: es ustedes, de Sie, it voi, pt-BR vocês. Receipt ops/category-team/state/receipts-couples/dhcs-address-forms-2026-12-06.json.
- The maker is UNPROVEN in our record: watch first-order pickup.

## Price options (2026-12-06, waiting for Frank; CEO: do not change the price until he answers)
- A = keep $44.99 / compare-at $54.99 on all 18 variants (the live navy raglan price).
- B = price floor per colour from `ops/scripts/price_floor_check.py`: White $40.99 / compare-at $50.99, Red Raglan $43.99 / compare-at $53.99. The floor is an ESTIMATE: freight 62.33 CNY interpolated at 300 g declared, FX 6.6459, domestic 8, services 13.5. The 1688 turn reads a fresh freight quote for the real weight.
- A at $44.99: White landed 45.4% / net 47.3%, Red Raglan landed 48.8% / net 44.0% (both above the floor).
- The old B (quick `price()`, $36.99 / $39.99) is withdrawn (CEO 2026-12-06): it sits below the floor.
- One write either way: `python3 ops/scripts/apply-dhcs-price-option.py --option A|B` (dry run), then add `--apply`. Rows: ops/listings/double-heart-couples-sweatshirts-price-options.json. The script stops on any unexpected live price and reads back after writing.
- Colours in our record of the maker offer (read 2026-11-26): only White and Red-sleeve/apricot (Red Raglan), each as spring-autumn or fleece. No third colour is recorded; the 1688 turn checks whether the offer now shows more.

## Draft readiness pass (2026-12-06, CEO batch; nothing activated)
- Translations: all 20 locales read against the English (title, SEO title and description, option labels, 4 alts, body; tables out of scope) under today's lessons (English lettering stays, body size labels identical to the size buttons, no stock or shipping claims, adult-only audience, fleece = inside lining, print vs embroidery). 14 fixes applied to the draft and read back 14/14, none outdated:
  - ar: SEO description said the collar is fleece-lined (now the sweatshirt is lined inside); alts 1-2 singular/dual mismatch.
  - fr title: missing «à». pt-BR body: «Dia de São Valentim» ×2 → «Dia dos Namorados» (store convention for couples).
  - pl alts 1-2: «dopasowanych» (close-fitting) → «pasujących do siebie» (matching). fi alts 1-2: «yhteensopivissa» (compatible, devices) → «samanlaisissa».
  - ru body: «cm» → «см» ×2. hi body: raglan spelling aligned with the colour button ×2.
  - Clean: cs, da, de, el, es, he, it, ja, ko, nl, no, ro, sv. Body size lines match the buttons in all 20.
  - Seed files updated to match: translation-seed-double-heart-couples-sweatshirts.json, alt-translations-double-heart-couples-sweatshirts.json.
- Photo per colour: Red Raglan's 9 variants → image 1 (couple in Red Raglan); White's 9 variants → image 2 (couple in White). Images 3-4 are the flat lays. Alts present in English and 20 locales.

## What changes after the maker re-read (exact list; nothing else moves)
Our record of the offer (read 2026-11-26): small red EMBROIDERED double heart on the flat lay; colours White and Red-sleeve/apricot, each spring-autumn or fleece; adult S-4XL; 300 g declared on every SKU; dl 2. The body today says «Print:» and never says embroidered.

| Re-read result | What changes |
|---|---|
| Heart is embroidered (record says so) | Run `python3 ops/scripts/apply-dhcs-embroidered.py` (dry run), then `--apply`. Rows: `ops/listings/double-heart-couples-sweatshirts-embroidered-rows.json`. EN «A small double heart» → «A small embroidered double heart» (label «Print:» kept, as on red-heart couples); 20 locales get the word for embroidered and the house label for embroidered motifs copied from red-heart couples (e.g. de Muster, es Motivo); tag «Embroidered». Title, SEO, alts, images: no change. Dry run 2026-12-07: 21/21 bodies, every find unique. |
| Heart is printed | No change. |
| Fleece SKU still offered with a fleece inside | No change; fulfilment orders the FLEECE SKU only (the spring-autumn SKU is thinner and cheaper; never substitute). |
| Fleece SKU gone or not fleece inside | Remove «fleece-lined» from: EN body first line and «Print:» line, SEO description, and the same three places in 20 locales; ko meta wording (Calidad §79) goes with it. Price floor drops (unit cost falls), so recheck. |
| Adult S-4XL still in stock, both colours | Option to add Man 2XL = maker 4XL (2 new variants, a chart row, «Man M through Man 2XL» size lines in 21 languages, option-value translations, shopify.size 2XL). Only if the CEO wants it; the build stays S-3XL / M-XL otherwise. |
| A size below 4XL is out of stock in either colour | Delete those variants and chart rows; fix the size lines in 21 languages. |
| A third colour with its own photo | New Color value + 9 variants, one couple photo (Codex), one adult flat lay, alts in 21 languages, tags; floor re-run at its SKU cost. |
| Red-sleeve colour delisted | Delete 9 Red Raglan variants; image 1 (hero) must be replaced by the White couple photo; remove Red Raglan from title-free fields (SEO description, tags, alts). |
| dl ≥ 3 (not 48 h) | Stays DRAFT; no activation (gate). |
| Fresh freight quote for the real weight | Re-run price_floor_check.py with that quote and FX; if a floor moves above 44.99, the A/B options above are rewritten for Frank. Today's estimate is 300 g → CNY 62.33 (2026-12-06 quote, interpolated). |
