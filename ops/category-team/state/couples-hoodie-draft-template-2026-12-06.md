# Couples hoodie — draft template (Experto Couples, 2026-12-06)

Why: demand-gaps-nonxmas-2026-12-06.md row 3 — Swedish "matchande hoodies par" 49 impr / pos 7.9 and "matchande hoodies" 36 / 13.4 (28 days); 0 couples hoodies live. This file is the build sheet so a passing offer from the 1688 turn becomes a DRAFT fast. Nothing here is built yet; no offer is chosen.

## Offer gates (all must pass before building; record in the private round notes, store name only here)
1. Adult-only offer (no child sizes). An offer with child + adult sizes belongs to Family (overlap rule).
2. Maker in Guangdong preferred; card shows 24 h or 48 h dispatch. 15-day promises fail.
3. New design: release-year attribute is the current year.
4. Size chart read from the offer's own description (not a shared chart reused across offers); chest and length in cm for every size.
5. A photo for every colour offered, so each colour gets its own image linked to its variants.
6. Fabric: the full fibre blend as the maker states it (all fibres, no trimming).
7. Landed check at 1000 g before opening the offer (hoodies are heavy; fleece can push past one weight step).
8. Not a duplicate of a live family or couples design.

## Listing fields (copy the navy-raglan-couples-sweatshirts pattern)
- Status: DRAFT. The CEO activates.
- Handle: `<colour-or-design>-couples-hoodies`. Title: "<Design> Couples Hoodies".
- Vendor: Dress Like Mommy. Product type: Couples Hoodies.
- Category: Apparel & Accessories > Clothing > Clothing Tops > Hoodies (`gid://shopify/TaxonomyCategory/aa-1-13-13`).
- One option, Size: Woman S, Woman M, Woman L, Woman XL, Woman 2XL (Woman 3XL only if the chart has it), then Man S, Man M, Man L, Man XL (Man 2XL if the chart has it). Never maker codes. Each label maps to the maker's adult row by chest; one chart row per label. With colours, Size x Color.
- Stock 100 per variant, inventory policy DENY. Four images minimum.
- Price per variant: sale = (CNY cost + domestic CNY) / 7.11 x 4.2, rounded to .99; compare-at = sale + $10. Free shipping absorbed (YunExpress US clothing air mail / EU air cargo). Reference: the navy raglan sweatshirt sells at 44.99 / 54.99.
- Weight: the maker's stated gross weight per size, not 0.
- Metafields: custom.category1 Couples; custom.subcategory Hoodies; custom.subcategory2 Couples Hoodies; custom.style / custom.type Hoodie; custom.pattern <design>.
- Google fields (mm-google-shopping): age_group adult; gender unisex; condition new; custom_product false; custom_label_0 Couples, _1 <design>, _2 Winter, _3 Hoodie, _4 Couples Hoodies.
- Shopify category metafields: age-group adult metaobject (same gid as navy raglan), target-gender, size metaobjects (S–2XL gids as in create-couples-knit-from-family.py), colour-pattern and fabric metaobjects for the real colours and every real fibre.
- Tags: Couples, Couples Hoodies, Hoodie, Hoodies, His and Hers, Matching Couples, Long Sleeve Top, Tops, Fall, Winter, <colour>, <design>, Women's Hoodie, Men's Hoodie, plus one tag per size label. No "Valentine's Day" tag unless the design is red/heart (CEO's Valentine yes/no rule).
- Collections: couples (manual, 290635284577) is added on activation by the CEO/SEO path, not by the draft script.

## Body (same layout as the couples knits)
Intro line; matching-look line; bullets: Couples design, Fabric (full blend), Design (hood, drawstring, kangaroo pocket, ribbed cuffs and hem — only what the photos show), Care (follow the sewn-in label); size range sentence; chart heading; one table (Size / Chest cm / Length cm / Sleeve cm if given); chart note ("Garment measurements in cm; 1-3 cm variance"); men's range note. No stock, shipping-speed, review or bestseller claims.

## Search fields and translations
- SEO title ≤ 65 with " | Dress Like Mommy"; description ≤ 155; always registered together.
- All 20 locales, tables byte-identical to English; German «Sie», Spanish «ustedes»; fi «naiselle ja miehelle», hi «महिला और पुरुष के लिए» (never the doubled genderless pronoun); ko «커플룩», never «패밀리룩».
- Swedish first, since the demand is Swedish: sv title "Matchande hoodies för par – <design>"; check sv search title uses "hoodies par" wording.
- Both auditors after translations: check_size_chart_tables.py and audit_localized_size_chart_variant_mapping.py.

## Build path
Adapt ops/scripts/create-couples-knit-from-family.py (or a hoodie config next to it) with TAXONOMY_GID aa-1-13-13 and the hoodie body; dry run first; then build DRAFT, read back, translations, auditors, report to the CEO for activation.

## English draft text (no listing created; fill the [brackets] from the offer)

Rules kept: same section order as the 8 live couples listings; no stock, shipping-time, review or bestseller claims; every fact comes from the offer (design, colours, fibres, chart). Delete any bullet the photos do not show.

**Title:** [Design] Couples Hoodies — His and Hers

**Search pair (registered together):**
- SEO title (≤65 with brand): `Matching Couples Hoodies, [Design] | Dress Like Mommy`
- SEO description (≤155): `Matching couples hoodies: his and hers [design] hoodies in [colour] [fabric short]. Woman [S]–[max], Man [S]–[max]. Pick a size for each of you.`

**Body (order of the live couples listings):**

> A matching hoodie for the two of you: [one plain sentence on the design and colour, as the photos show it].
>
> Wear them together on weekend walks, travel days or a cosy night in, and the matching look does the rest.
>
> - **Couples design:** the same [design] hoodie in women's and men's sizes.
> - **Fabric:** [full fibre blend as the maker states it, e.g. 60% cotton, 40% polyester] [fleece-lined, if the offer says so].
> - **Design:** long-sleeve pullover hoodie with [drawstring hood], [kangaroo pocket], ribbed cuffs and hem.
> - **Care:** follow the care label sewn into each garment.
>
> Women's sizes S–[max] and men's sizes S–[max]. Choose a size for each of you; the chart below lists garment measurements.
>
> ### Size chart - Hoodie
> | Size | Weight (kg) | Chest (cm) | Sleeve (cm) | Length (cm) |
> |---|---|---|---|---|
> | Woman S | [ ] | [ ] | [ ] | [ ] |
> | … | | | | |
> | Man [max] | [ ] | [ ] | [ ] | [ ] |
>
> Garment measurements in cm. Chest is measured around the whole hoodie under the arms. Measurements may vary by 1-3 cm.
>
> Men's sizes S to [max] only; each men's size is the maker's [maker size] row.

**Variants:** Size = Woman S … Woman [max], Man S … Man [max] (× Color = [colours] if more than one); one photo per colour.

**Not allowed in this text:** "in stock", "ships in", "arrives by", "best seller", star ratings, review counts, "limited", gift-deadline lines.
