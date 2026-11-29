# Collections without full language keys (Experto SEO, 2026-11-29, read only)

## Method and limits
- snippets/collection-seo-fallback.liquid on origin/main, parsed for the three keys (H1, search title, meta). A line-based parser, not a Liquid run: check each handle in the snippet before editing. Intro (body) keys are listed separately below where seen.
- 54 collections, 51 published on the Online Store with products: 19 have all three keys, 27 only some, 5 none.
- Search Console, last 28 days, URLs /es /de /fr /it /cs /ro /nl /sv + /collections/<handle> (www and non-www merged by URL; small undercount possible).
- Pattern to copy: a10cb0d (keys) + de2be54 (snippet reads them behind dlm_hub_keys, only for hand-translated languages, and forces theme SEO).

## The 6 with the most non-English impressions
Rule: keep the listed terms in the new title/meta. Query format: impressions/clicks/position.

### 1. matching-family-christmas-outfits (3,571 / 132; no title or meta keys; body christmas_outfits_html exists)
By language: cs 1069/59, ro 822/19, nl 587/23, sv 450/10, it 417/19, es 206/1, de 14/1, fr 6/0.
- cs answer and keep: "vánoční svetry pro celou rodinu" (160/3/8.2), "vánoční svetry pro rodinu" (129/6/8.1), "vánoční svetr pro celou rodinu" (67/6/8.4), "rodinné vánoční svetry", "vánoční outfit pro rodinu", "vánoční oblečení pro rodinu".
- ro: "pulovere craciun familie" (126/1/12.3), "pulover craciun familie" (78/1/6.2), "set pulovere craciun familie" (32/2/18.3), "bluze de craciun pt familie" (16).
- sv: "matchande julkläder familj" (98/1/8.6), "matchande julkläder", "julkläder familj".
- nl: "matching kerst outfit gezin" (45/2/9.0), "matching kerst outfits gezin" (18/1/5.5). The "kerst pyjama gezin" queries sit around position 60.

### 2. family-pajamas (1,665 / 51; H1 and meta keys, no search title) — pajamas: kids' sleepwear hold applies, improve wording only, no safety claims
By language: ro 1384/42, cs 171/9, fr 80/0, sv 18/0, es 8/0, nl 4/0.
- ro answer and keep: "set pijamale familie 4 persoane" (201/7/9.6), "pijamale asortate familie" (90/4/15), "pijamale familie" (63), "set pijamale familie 3 persoane" (49), "pijamale de familie", "pijamale mama si bebe", "pijamale mama tata si copil".

### 3. pajamas (1,645 / 35; H1 key only) — pajamas: same hold
By language: es 1020/18, sv 211/6, de 173/3, ro 133/6, cs 76/1, fr 22/0, it 9/1.
- es answer and keep: "pijamas mamá e hija" (27 + 20), "pijama para mamá y bebé" (21/0/10.4), "pijama mama y bebe", "conjunto de pijama para mama y bebe".
- sv: "pyjamas mamma dotter" (23/0/8.0), "matchande pyjamas mamma barn". cs: "pyžamo pro maminku a dceru" (21/1/6.8).

### 4. sweaters (987 / 50; H1 key sweaters_mom) — this is the mom-and-daughter sweater page
By language: it 674/37, de 271/13, cs 16, sv 14, ro 5, es 4, fr 3.
- it answer and keep: "maglione mamma e figlia" (30/0/2.2), "cardigan e maglia abbinati"; also seen "maglioni coordinati famiglia".
- de: "pullover mama und kind" (12/0/9.6), "mutter tochter pulli", "pullover mutter tochter", "mama kind pullover".

### 5. christmas-sweaters (902 / 42; H1 key + body)
By language: nl 663/36, ro 92/2, cs 65/2, sv 45/0, fr 20/1, de 14/1.
- nl answer and keep: "kersttrui voor het hele gezin" (39/0/30.4), "kersttrui moeder dochter" (26/3/5.3), "kersttrui hele gezin", "kersttrui gezin", "matchende kersttrui gezin".
- cs: "rodinné vánoční svetry" (12/0/7.8).

### 6. matching-family-sweatshirts (765 / 32; no title or meta keys; body family_sweatshirts exists)
By language: it 174/10, ro 153/5, sv 113/5, nl 110/7, es 99/1, cs 66/3, de 37/0, fr 13/1.
- ro answer and keep: "hanorace familie" (33/1/17), "set hanorace familie". cs: "rodinné mikiny" (18 impressions over both spellings, position 11-14), "mikiny pro rodinu". it: "felpe coordinate famiglia" (7/1/3.9), "felpa mamma e figlia". sv: "matchande hoodies". nl: "familie trui".

## Next two if the pajama pages are skipped
family-sweaters 577/21 (es 278, cs 131, fr 88; H1 only) and trunks 400/25 (nl 329, cs 63; H1 only, swim off season).

## All collections lacking at least one key
| Collection | Products | Keys present | Impr / clicks (8 languages) |
| --- | --- | --- | --- |
| matching-family-christmas-outfits | 157 | none | 3571/132 |
| family-pajamas | 77 | H1, meta | 1665/51 |
| pajamas | 62 | H1 | 1645/35 |
| sweaters | 67 | H1 | 987/50 |
| christmas-sweaters | 32 | H1 | 902/42 |
| matching-family-sweatshirts | 23 | none | 765/32 |
| family-sweaters | 84 | H1 | 577/21 |
| trunks | 16 | H1 | 400/25 |
| halloween-family-pajamas | 8 | none | 272/0 |
| christmas-pajamas | 81 | H1 | 206/7 |
| matching-hawaiian-outfits | 27 | H1 | 57/1 |
| sundresses | 41 | H1 | 56/2 |
| siblings-matching-outfits | 3 | none | 30/2 |
| tops | 35 | H1 | 15/0 |
| midi-dresses | 57 | H1 | 9/0 |
| fall-winter | 318 | H1 | 5/1 |
| christmas-tops | 32 | H1 | 5/0 |
| new-matching-outfits | 539 | H1 | 4/0 |
| maternity | 46 | H1 | 3/0 |
| new-pajama-drop | 19 | none | 2/0 |
| best-sellers | 521 | H1, search title | 1/0 |
| formal-dresses | 8 | H1 | 1/0 |
| jumpsuits | 4 | H1 | 0/0 |
| mini-dresses | 22 | H1 | 0/0 |
| rompers | 20 | H1 | 0/0 |
| bottoms | 16 | H1 | 0/0 |
| leggings | 14 | H1 | 0/0 |
| pants | 5 | H1 | 0/0 |
| new-arrivals | 886 | H1 | 0/0 |
| popular-mommy-me-1 | 539 | H1 | 0/0 |
| popular-family-matching | 364 | H1 | 0/0 |
| valentines-day-matching-outfits-1 | 32 | H1 | 0/0 |
