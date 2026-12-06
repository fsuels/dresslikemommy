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
