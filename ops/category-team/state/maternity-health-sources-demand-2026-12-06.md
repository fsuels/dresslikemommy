# Maternity: mobile health, pl/ro buy flow, source risk and demand gaps (Experto Maternity, 2026-12-06)

Read-only except the approved ro product title (step 0). No customer data was entered. The test carts did not go past the cart drawer and were emptied (0 items). No links or offer ids are in this file.

## 0. Robe gown ro product title (CEO-approved)
- **Before:** "Rochie tip robă pentru gravide, transparentă, cu umerii goi și volane etajate".
- **After:** "Rochie-pelerină transparentă pentru gravide, cu volane etajate".
- Readback OK, not outdated. Merchant was told, because the title feeds Google. Receipt: receipts/maternity-2026-12-06/ro-title-robe-gown.json.

## 1. Mobile health, 31 active listings (Admin plus live, 375 px)
| Check | Result |
|---|---|
| Broken photo (every gallery image loaded live) | 0 of 31 |
| Media not READY in Admin | 0 |
| Colour without its own photo, or a photo shared across colours | 0 |
| First (default) variant sold out | 0 of 31 |
| Size chart present (table plus size-guide block) | 31 of 31 |
| "Compare all sizes" opens on mobile (tested on lavender) | opens; table visible, 4 rows |
| Sold-out variants still shown | feather robe only: 52 of 78 (4 paused colours, known; its first variant is in stock) |

Receipt: receipts/maternity-2026-12-06/mobile-health-31.json.

## 2. pl/ro buy flow on mobile (tiered-ruffle, live): BUG FOUND
- **English:** the sticky button reads "Select size". Tapping it scrolls to the size picker and adds nothing.
- **pl and ro:** the sticky button reads "Dodaj do koszyka" / "Adăugați în coș". One tap put **Red / US 2** in the cart with no size chosen. The cart drawer opened correctly with the checkout button, and the items were removed.
- **Cause:** sections/main-product.liquid, `isSizeOptionGroup()` tests the translated option name against `/\bsize\b/`. In other languages the name is Rozmiar, Mărime, Größe, Talla, Taille, Taglia… so the "choose a size first" guard is off in all 20 non-English languages, store-wide. `isColorOptionGroup()` has the same limit (`/\bcolou?r\b/`).
- **Risk:** wrong-size orders (the smallest size) from every non-English page.
- **Status:** reported to the CEO as urgent. This is theme and buy-area code, so it is not changed by Maternity.

## 3. Source risk, 31 listings (private index plus TRUSTED-SUPPLIERS.md)
- **Source in the private index:** 31 of 31.
- **Maker named in the index:** 28 of 31. The 3 unnamed are the one-size sets chocolate bandeau, ivory-pleated rosette dress and cream bustier set. They likely come from 曹县弯月, which TRUSTED-SUPPLIERS lists with "3 sets listed"; to be confirmed in the 1688 turn.
- **Maker status in the register:**
  - **Fanke** (24 listings): qualifying source under owner rule 15. Made to order; 48 h pickup does not apply.
  - **Fuenna** (2): rule 14 exception, promises 10 days.
  - **曹县孕味** (2): full gate PASS.
  - **曹县弯月** (3, likely): full gate PASS.
  - None is on the do-not-retry list.
- **Not checked today:** whether each source offer is still live. That needs 1688; the Fanke shop read is TURN step 0.

## 4. Maternity searches with impressions and no fitting listing (for the brief after Fanke)
SEO's non-Christmas gap list has no maternity rows, and Search Console is not reachable from this session. SEO has been asked for a 90-day maternity query export. Until it arrives, these are the signals already on record:
| Signal | Source | Gap type |
|---|---|---|
| Two-piece maternity sets searched in pt/sv/sk ("conjunto branco gestante", "gravidsett", "tehotensky komplet") | GSC via Merchant, 28 d | **Product:** only 5 one-size sets, none with a size range |
| "vestido blanco embarazada", "vestidos para revelación de género blanco" (es) | GSC via Merchant/SEO | Landing, not product: white versions exist, but pleated-ruffle opens on Light Blue |
| "gravidkjole jul" (no, Christmas maternity) | SEO split | Landing: red gowns exist |
| "nursing" (on-site search, 1 in 90 d) | Shopify searches | **Product:** no nursing piece (weak signal) |
| Italian maternity | SEO ranking | weak demand; do not chase |

**Provisional brief after Fanke:** two-piece maternity photoshoot sets in real sizes (S–XL or US sizes), Western style, white or ivory first. Long sleeves without tulle stay on the list, pending SEO's export.

## Desktop check of the size-guard bug (~18:00Z)
Desktop (1024 px), pl and en, dotted tulle gown: the main form pre-checks Red + US 2 and the button is enabled in BOTH languages, so desktop adds the default size in English too. No language difference on desktop; the pl/ro-only failure is the mobile sticky button ("Select size" in English only). Cart emptied after.

## Next 1688 turn adds
Confirm the maker of the 3 one-size sets (chocolate bandeau, ivory-pleated rosette dress, cream bustier set) by opening each source offer; expected 曹县弯月. Counts against the 4-page cap. Offer ids stay in the private notes.

## SEO demand table x catalog (2026-12-06 ~19:00Z), source: maternity-search-demand-2026-12-06.md
| SEO "possible gap" | Catalog today | Verdict |
|---|---|---|
| Two-piece skirt+top sets ("two piece maternity sets for photoshoot", "maternity skirt and top set", "conjunto saia e cropped gestante") | 5 one-size sets + boho lace 2-piece in US 2-26W (sized) | Real but partial gap: only 1 sized two-piece. Matches the approved brief (two-piece S-XL, Western, white/ivory first). |
| Black maternity dress ("sorte maternity-kjoler", da) | Black offered on tiered-ruffle, dotted, deep-V, puff-sleeve cloud, one-shoulder rosette, feather robe | Landing gap (da collection at 28), not product. SEO lane. |
| Christmas/party in no/sv ("gravidkjole jul" img pos 6.8, "gravidklänning jul", "gravidklänning fest") | 7 red gowns, burgundy and emerald options | Landing/wording gap, not product. Made-to-order 27-31 days means Christmas 2026 delivery is no longer realistic; do not promise it. Reuse for Valentine (red). |
| Fall / long sleeve ("fall maternity dress for photoshoot") | Long sheer sleeves on dotted, ruffled-tulle, rose-hem, tie-waist; nothing non-tulle/warm | Small product gap: a long-sleeve non-tulle (lace/knit) gown. Second brief line after two-piece sets. |
| Easter ("maternity easter dress", collection pos 20) | Pastels: pleated (lavender/yellow/mint), lavender halter, light-blue organza | Landing gap for spring; SEO/collection copy before March. |
| "pregnant padme blue dress" (27+27) | n/a | Costume/IP query; skip. |
Home page "/" ranks 10-13 for the head photoshoot queries: SEO landing work, not sourcing.
