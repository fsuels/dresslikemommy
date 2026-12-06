# Merchant batch 41 (2026-12-06, read 19:33–19:45Z): Swedish «i lager» fixes and happy-faces colours

Read-only. No Shopify or Merchant writes.
- **Shopify:** Admin API read of the sv translations.
- **Merchant:** item pages, Chrome test profile, while the rotation said WAIT. One tab, closed afterwards.
- **Source list:** Siblings' false-friend scan (CEO notes, 2026-12-06).

## 1. Swedish offers (feed label SEK_544800865, language sv)

Google's sv offer uses the **search title and search description** (meta fields), not the product title or body. So title and body edits change the storefront page, but not the Shopping text.

| Listing | Owner | Shopify sv now | Merchant sv offer | Issues |
|---|---|---|---|---|
| tiered-ruffle-tulle-off-shoulder gown | Maternity | title and body say «i flera lager» | description «tyllvolanger i flera lager», updated 3 min before the read | **Limited** (2 issues, both ads-only, below) |
| deep-v-tiered-ruffle-tulle gown | Maternity | title and body say «i flera lager» | description «kjol av tyll i volanglager», no «i lager» | **Limited** (same 2 ads-only issues) |
| burgundy-trim-crew | Daddy | search description fixed | description «fåll i flera lager» | Approved, 0 |
| tropical-palm-floral set | Family | body says «i flera lager» | description clean | Approved, 0 |
| blue-striped set | Family | body says «i flera lager» | description clean | Approved, 0 |
| blue-monstera-citrus tops | Family | body says «bära lager på lager» (fixed 19:30:59Z, commit 03fd228). **Correction:** my 19:33Z note that «lägga på lager» remained was wrong; my search for «på lager» matched the correct phrase «lager på lager» | offer text has no «lager» | Approved, 0 |

**What "Limited" means on the gowns:**
- "Over capacity for Shopping ads (CSS program), limits visibility in Sweden" is account-wide. It also shows on happy-faces sv, which nobody edited.
- "Personalized advertising: personal hardships" is the known maternity ads-only flag (batch 33).
- **Neither comes from the wording change, and neither affects free listings.**

**One leftover on the tiered gown:** a feed label (custom label, ads-only) still reads «volanger i lager». Shoppers don't see it. Maternity can change it at 12-26 with the alts, if they want.

**ru:** there are no ru offers in the feed, so the beach set «В наличии» fix can only be checked on the storefront.

## 2. happy-faces colours (Family's fix at 19:20:21Z), en-US

| Variant | Colour Google shows | Status |
|---|---|---|
| Child 6-12 Months / Brown – Mom & Girl | **Brown – Mom & Girl** | Approved, 0 issues |
| Child 6-12 Months / Cream – Mom & Girl | **Cream – Mom & Girl** | Approved, 0 issues |

**Fixed:** before the fix, Cream showed as Beige.
- The sv offer now shows colour "beige/brown", the reference list rather than the variant colour. It's not wrong.
- **Both happy-faces child variants go to Google as Adult (13+).** That's the same age-group problem as the 8 new listings. happy-faces is already in the staged fix (32 rows in the age-group plan).

## Not read this batch
- Family es/de (19:17Z) and pl/ro/it (19:25Z) body writes. Merchant's offers show the search description, not the body, so body edits can't move feed text. Spot-checking for new disapprovals is **NOT RUN**; it goes into the 03:30Z read.
