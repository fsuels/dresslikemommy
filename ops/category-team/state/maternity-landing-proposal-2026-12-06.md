# Maternity landing gaps: proposal (Experto SEO, 2026-12-06, proposal only)

CEO unit: three maternity landing gaps from Maternity's demand table (`maternity-search-demand-2026-12-06.md`): black gowns, Easter/pastel gowns, and the home page ranking at 10-13 for the main "maternity gown for photoshoot" queries. Collection copy only, through a theme snippet. No product page template change, no product or price change.

## What the data says (Search Console, 90 days to 2026-12-06, all countries)

1. **Home page instead of the collection (the big one).** For the main photoshoot-gown queries Google shows the home page, not /collections/maternity:
   - "maternity gown for photoshoot" 104 impr: home 99 at 11.3.
   - "maternity gowns for photoshoot" 52: home 47 at 12.6.
   - "maternity photoshoot gowns" 38: home 38 at 11.2.
   - Also "tulle maternity dress for photoshoot" (home 34 at 10.8), "maternity outfits for photoshoot" (29 at 11.1), "flowy maternity photoshoot dress" (29 at 9.4), "maternity tulle gown" (22 at 11.8), "ruffle maternity dresses for photoshoot" (18 at 12.2) and others.
   - Roughly 350 impressions in 90 days go to the home page at 9-13, with 0 clicks.
   - /collections/maternity itself: 303 impr at 21.8. It ranks only for generic "maternity dress" (49 at 23.4), "cute maternity dresses" 15 at 20.3, "maternity easter dress" 14 at 20.0, "elegant maternity gowns" 12 at 15.0.
   - Why (inference): the collection page has one intro sentence ("Maternity outfits for your photoshoot, with dresses and gowns for bump photos: tulle, ruffle, off-shoulder and slit styles, plus two-piece photo sets…") and then the grid. The home page mentions maternity once, in a link to the collection, so Google is using the site's authority, not its content. The collection has nothing that says "maternity gowns for photoshoot" as a phrase, no colour guidance and no help text.
2. **Black gowns.** Demand is small: "sorte maternity-kjoler" (Danish) 12 at 28.2 on /da/collections/maternity; "black maternity dress for photoshoot" image 4 at 44.5; "black dress maternity shoot" 1 at 2.0. Catalog: 7 active gowns offer black. Maternity's usable list (the feather-trim robe is excluded): tiered-ruffle-tulle-off-shoulder, dotted-tulle-off-shoulder, deep-v-tiered-ruffle-tulle, puff-sleeve-ruffle-cloud-high-slit, one-shoulder-rosette-cape-chiffon (all …-maternity-gown). None opens on black by default (default colour can't change before 12-26), so link text must say "also in black". A product exists; the page never says "black".
3. **Easter and pastels.** "maternity easter dress" 14 at 20.0 + "maternity easter dresses" 2 at 21.5 (collection), and in image search blue/pink colour queries (about 50 impressions, positions 28-51: "dusty blue maternity dress", "pink tulle maternity dress", "blue maternity dress for photoshoot"…). Catalog: pastels on many gowns: dusty blue (6), blush pink (5), sky/light blue (6), dusty rose (4), lavender (2), mint green, soft yellow, lilac, light pink. Again the product exists; the page never names the colours or a spring/Easter use.

None of these are product gaps for 1688. All three are landing/copy gaps on one collection.

## Proposed change (one theme release, Calidad preview first)

New snippet `snippets/collection-guide-maternity.liquid`, wired like `collection-guide-swimsuits` (add `'maternity'` to the `head_guide` list in `collection-seo-fallback.liquid`, one `when 'maternity'` branch that renders the snippet's `intro` and `guide`). English first; the other languages keep today's text until a native pass (es/de/fr/sv/no/da get the same block in a later unit).

Intro (replaces the single sentence, English):
"Maternity gowns for your photoshoot: tulle, flowy and off-shoulder dresses and gowns for bump photos, plus two-piece photo sets. Each style lists its colours and sizes on the product page."

Guide block (short, under the grid, English):
- **Choosing a gown for the shoot**: tulle and tiered ruffles for a soft, flowy outdoor look; off-shoulder and deep-V for close-ups; a high slit or a cape for movement shots; two-piece sets (lace top and skirt) when you want the bump bare. Links to 3-4 example gowns and the lace-top set (all ACTIVE, checked at build time).
- **Colours**: white and ivory for a classic shoot; **black maternity gowns** for a dramatic evening or studio look (link tiered-ruffle-tulle-off-shoulder and dotted-tulle-off-shoulder, worded "also in black"); **soft pastels for spring and Easter photos** (lavender, soft yellow, mint, light blue, sky blue) (link pleated-ruffle-tulle-v-neck, the one gown with 5 pastels, plus tiered-tulle-sweetheart-sheer-waist in sky blue); burgundy, red and emerald for Christmas and winter.
- **Sizing**: one line, "Each gown has its own size chart on the product page; measure the bump at its widest point and choose by the chart." (no fit or stretch claims beyond the chart).
- Link to the English guide `maternity-photoshoot-gown-guide` (it already links the collection once).
- Anchor-text links (Maternity's query-to-page map): "tulle maternity gown for your photoshoot" -> tiered-ruffle-tulle-off-shoulder (already wins "tulle maternity dress"); "flowy maternity photoshoot dress" -> pleated-ruffle-tulle-v-neck; "fluffy maternity dress" -> cloud-sleeve-ruffle-tulle-slit (already position 1.0 on 3 impressions). The collection itself is the target for "maternity gowns for photoshoot", "maternity outfits for photoshoot" and "long maternity dresses for photoshoot".
- Delivery line if any timing is mentioned: "Delivery time depends on your country; the product page shows the estimate." No stock, speed, review or bestseller words.

English search title: keep "Maternity Photoshoot Dresses & Gowns" (no change); the intro carries "maternity gowns for photoshoot". Home page: no change in this release (recommendation: give Google a better collection page first). Maternity suggests home-page anchor links to tiered-ruffle and the collection; that is a home change for the CEO to decide, best after the 2027-01-31 read shows whether the collection copy alone moved the queries off the home page.
- Christmas wording for no/sv ("gravidkjole jul"): not proposed; Maternity reports 27-31 days delivery, so the red gowns are better framed for Valentine's Day in a later unit.

## Recommendation and measurement

- Recommendation: build the snippet now (English), Calidad preview, release. Black and pastel lines are true to the catalog today; Easter 2027 is 2027-03-28, and indexing takes weeks, so the spring line is in place in time.
- Re-measure 2027-01-31 and 2027-03-31 (28 days): share of the 10 photoshoot-gown queries above that land on /collections/maternity instead of "/", its position, and clicks; "maternity easter dress" position on 03-31.
- Kill criterion: if by 2027-03-31 the home page still takes the photoshoot-gown queries and the collection's position did not improve, stop adding copy and look at internal links instead.
