# Mommy & Me: thick/warm claims without maker data (2026-12-06)

Owner: Experto Mommy & Me. Read-only, except the translation-drift fixes in section C. English descriptions are Frank's call.

## How it was read
- Admin GraphQL: 13 ACTIVE Mommy & Me knit listings (sweaters, cardigans, the cardigan-and-dress set, and navy-sprig's cardigan). Pajamas were excluded.
- English body text, plus the es/de/fr body, title and SEO fields. Words searched: thick, warm/warmth, heavy, fleece, plush, lined, cozy; grueso, abrigado, cálido, forrado, polar, acogedor; dick, warm, gefüttert, kuschelig; épais, chaud, doublé, douillet.
- Maker evidence: the `ops/listings/` records for each handle, searched for 加厚, 加绒, 克重, 厚薄, 厚度, 保暖 and "thickness". **No listing has a maker thickness or warmth attribute.**

## A. Warmth claims with maker data behind them
None.

## B. Warmth claims with NO maker data (for Frank's decision; nothing edited)
| # | Listing | English claim | Same claim in es/de/fr | Note |
|---|---|---|---|---|
| 1 | red-lace-bow | "Fabric: Thick, soft knit"; "A thick, cozy knit for chilly fall and winter days" | grueso / dick / épaisse | 2026-09-27 template |
| 2 | red-cable-cardigan | same as 1 | grueso / dick / épaisse | |
| 3 | navy-pearl-gingham | same as 1 | grueso / dick / épaisse | |
| 4 | charcoal-cream-collar | same as 1 | grueso / dick / épaisse | |
| 5 | burgundy-ruffle | same as 1 | grueso / dick / épaisse; the es/de/fr SEO descriptions also say "thick knit" | SEO descriptions follow the English body |
| 6 | burgundy-heart-knit | "A thick, soft brushed knit" | grueso, perchado / dick, angeraut / épaisse, grattée | the body gives the fibre % but no thickness |
| 7 | argyle-wool | "Fabric: Warm knit"; "A warm knit for cold fall and winter days" | cálido / warm / chaude | |
| 8 | red-diamond-knit | "A soft, warm knit for chilly fall and winter days" | cálido / warm / chaude | the body gives the fibre % but no thickness |
| 9 | black-and-white-stripe | "soft knit fabric for warmth and comfort" | de "für Wärme" | legacy 2024 text, no listing record |
| 10 | navy-gingham-bow | "soft knit fabric for warmth and comfort" | de "für Wärme" | legacy 2024 text, no listing record |

- "Thick" (rows 1–6) states a measurable fabric fact, so those go first if Frank wants changes.
- "Warm knit" (rows 7–10) is generic knitwear wording.
- cream-heart, heart-button and navy-sprig make no warmth claim; they only say "cozy" or "acogedor/douillet", and the translations match the English.

## C. Translation drift: a language said more than the English (FIXED 2026-12-06)
| Listing | Locale | Before | After | English |
|---|---|---|---|---|
| red-lace-bow, red-cable-cardigan, navy-pearl-gingham, charcoal-cream-collar, burgundy-ruffle, argyle-wool | es | "...pasar la Navidad en familia bien abrigados" (warmly wrapped up) | "...para una Navidad en familia acogedora" | "for a cozy family Christmas" |
| the same 6 | fr | "...passer Noël bien au chaud en famille" (nice and warm) | "...pour un Noël douillet en famille" | same |
| red-cable-cardigan | es | "un cálido punto de ochos" (a warm cable knit) | "un acogedor punto de ochos" | "a cozy cable knit" |
| red-diamond-knit, burgundy-heart-knit | es | "para ir a juego y bien abrigados" | "para un look a juego acogedor" | "for a cozy matching look" |

- 15 replacements in 14 body_html translations, done with translationsRegister. Admin readback 14/14, with the old phrase gone.
- Live readback 3/3: red-cable es, argyle fr and burgundy-heart es serve the new phrase and not the old one.
- Receipt with before and after: `ops/organic/receipts/2026-12-06/mm-warmth-drift/apply.json`.
- Not touched: English, titles, SEO fields, other languages and pajamas.
