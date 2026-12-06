# Family Matching: thick/warm claims without maker data (read-only, 2026-12-06)

Owner of this list: Experto Family Matching. Read-only. Nothing was edited. English descriptions are Frank's call (CEO, 2026-12-06).

## How it was read

- Admin GraphQL, all ACTIVE products with `custom.category1 = Family Matching`: 146 listings.
- English body: words thick, warm/warmth, heavy, fleece-lined, plush, insulated, keeps ... warm.
- Spanish, German and French bodies (translatableResources): abrigado, grueso, cálido, forrado, afelpado, polar; dick, warm, gefüttert, Fleece, kuschelig; épais, chaud, doublé, polaire.
- Maker evidence: listing records in `ops/listings/` for each handle (maker attributes such as 加厚 = thick, 加绒 = fleece-lined, 克重 = fabric weight, 厚薄).
- 66 listings hit the English words. 54 of them only say "warm-weather" or describe a warm colour (summer sets, tropical shirts, plaid tops). Those are not warmth claims and are left out below.

## A. Fabric warmth claims, maker data behind them (keep)

| Listing | Claim (EN) | Maker data |
|---|---|---|
| christmas-reindeer-family-matching-sweaters | "Warm, thick polyester knit"; "A thick knit ... for cold December days" | maker attribute 加厚 (thick) on the offer |
| polar-bear-christmas-family-matching-sweaters | "Thick, soft polyester knit"; "A warm, heavier-weight knit" | maker attribute 厚薄 = 加厚 (thick) |

## B. Fabric warmth claims, NO maker data found (for Frank's decision)

| # | Listing | EN claim | Same claim in es/de/fr | Note |
|---|---|---|---|---|
| 1 | nordic-yoke-family-matching-sweaters | "Fabric: Thick, soft knit"; "A thick, cozy knit for chilly fall and winter days" | grueso / dick / épaisse | search fields on hold (CEO) until SEO sends GSC positions |
| 2 | nordic-half-zip-family-matching-sweaters | "Fabric: Thick, soft knit; maker gives viscose (modal type) 70%"; "A thick, cozy knit" | grueso / dick / épaisse | fiber is maker data, thickness is not; SEO description also says "thick soft knit" (held) |
| 3 | pom-pom-star-family-matching-sweaters | "Fabric: Thick, soft knit"; "A thick, cozy knit" | grueso / dick / épaisse | |
| 4 | red-heart-family-matching-sweaters | "A soft, warm knit for chilly fall and winter days" | cálido / warm / chaude | |
| 5 | vintage-argyle-family-matching-sweaters | "A soft, warm knit for chilly fall and winter days" | cálido / warm / chaude | |
| 6 | red-diamond-knit-family-matching-sweaters | "A soft, warm knit for chilly fall and winter days" | cálido + "look ... abrigado" (es) / warm / chaude | body gives 50% viscose, 28% polyester, 22% nylon, no thickness |
| 7 | double-heart-family-matching-sweatshirts | "The fleece-lined crewneck sweatshirt" | forro polar / Fleece-Futter / doublé polaire | strongest claim: a lining is a construction fact; listing record has no fleece/加绒 attribute |
| 8 | family-matching-cable-knit-sweaters-heart-embroidered-unisex-pullovers | "soft knit fabric for warmth"; "keeps everyone warm and cozy" | de/fr: "hält alle warm" / "garde ... au chaud" | legacy listing, no listing record |
| 9 | family-matching-red-cable-knit-cardigans-elegant-heart-button-design | "soft knit fabric for warmth and comfort" | de: "Komfort und Wärme" | legacy listing, no listing record |
| 10 | matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids | "Soft, knitted fabric offers warmth and comfort" | — | legacy listing, no listing record |

The softer "warm knit" wording (rows 4–6, 8–10) is a generic knitwear description. The "thick" (rows 1–3) and "fleece-lined" (row 7) wording states a measurable fabric fact, so those four go first if Frank wants changes.

## C. Translation-only claims (not in the English)

| Listing | Locale | Text | Note |
|---|---|---|---|
| hooray-sun-family-matching-sweatshirts | fr | "Une maille de coton douce pour passer les fêtes bien au chaud" | EN has no warmth claim |
| panda-family-matching-sweatshirts | fr | same sentence | EN has no warmth claim |
| one-big-star-family-matching-sweatshirts | fr | same sentence | EN has no warmth claim |

These three are translation drift, not Frank's English. They can be corrected by whoever owns the fr translations, with the same translationsRegister + digest path used for earlier fixes. Not done: the CEO asked for a read-only list.

## Limits

- Evidence check covered `ops/listings/` records only. A maker attribute recorded somewhere else (an audit packet, a private sourcing note) would not show here. Rows 8–10 have no listing record at all.
- Only es/de/fr translations were read; the other 17 locales likely mirror the English.
- Couples / Daddy & Me / Mommy & Me copies of nordic-yoke, nordic-half-zip, pom-pom-star, vintage-argyle and red-diamond-knit reuse the same fabric sentences; they belong to other experts and were not listed.
