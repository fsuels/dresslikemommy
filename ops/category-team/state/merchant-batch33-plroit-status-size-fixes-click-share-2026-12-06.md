# Merchant batch 33 (2026-12-06, before 19:16Z; clock times first written here were estimates, corrected): pl/ro/it status, today's size-label fixes, click share by category

Read-only. No Shopify or Merchant writes.
- Chrome: test profile, used only while the rotation said WAIT. One tab, closed afterwards.
- Source: Products → Needs attention, Countries filter set to one market at a time, Marketing methods: All, Prioritized fixes off.

## 1. Free-listing status: Poland, Romania, Italy

| Market | Issue | Offers | Effect on free listings |
|---|---|---|---|
| Poland | Over capacity for Shopping ads (CSS program) | 4.7K (28.2%) | None. It's an ads-capacity limit, and paid ads are ended. Offers show as "Limited" because of it. |
| Romania | Over capacity for Shopping ads (CSS program) | 4.53K (27.2%) | None (ads-only) |
| Romania | Mismatched currency in shipping information | 3, **Not approved** | Those 3 aren't shown in Romania |
| Romania | Missing product price | 1, **Not approved** | Not shown |
| Italy | Over capacity for Shopping ads (CSS program) | 3.84K (23.1%) | None (ads-only) |

- **No other disapprovals or warnings in pl/it.** Google rates every card "Low impact (below 5 clicks)".
- **The 4 Romanian disapprovals are pages Google crawled itself ("Found by Google"), not our feed offers.**
  - Their titles have no "| Dress Like Mommy" variant pattern, and one reads "… | Îmbracă-te ca Mami". So the price or currency comes from Google reading the page.
  - Mismatched currency (all Mommy & Me):
    - "Pijamale Fairy Tale Messenger pentru mamă și copil — set cu mâneci scurte" (pajama, under the hold)
    - "Costume de baie mamă și fiică tropicale, cu fermoar — Set din două piese cu guler înalt" (tropical-zip swimsuits)
    - "Bikini tropicale roz mamă și fiică — Bikini halter cu volane"
  - Missing price (Family): "Seturi asortate pentru familie - Crem | Îmbracă-te ca Mami".
  - The feed copies of these listings are the ones that serve, so this costs at most a duplicate. Nothing for owners to fix in listing data.
- **The 5 listings per market losing the most impressions to an issue:** none in pl or it. The only issue there is ads capacity, which doesn't touch free listings. In ro, the only free-listing losses are the 4 crawled duplicates above, all rated low impact. **No owner action.**
- **Side observation, not checked further:** the crawled Romanian page title reads "Îmbracă-te ca Mami", so the brand name looks translated on the ro storefront page title. The feed brand stays "Dress Like Mommy". Worth one look by whoever owns the theme's ro page title (SEO), to keep the brand untranslated.

## 2. Today's size-label fixes: no new disapprovals, item groups unchanged

| Fix (owner) | Sample read | Merchant result |
|---|---|---|
| Daddy sv «Bebis» → «Baby» (18:34–18:35Z) | big-trouble Baby 9-12 / Svart; pizza-slice Baby 6-9 / Svart; striped-tie Baby 6-9 / Svart (SEK) | All three carry «Baby … månader», age group Infant, updated 4–5 minutes before the read. Striped-tie: **Approved**. Big-trouble and pizza-slice: **Limited**, the only issue being the Swedish CSS ads capacity |
| Daddy it «Bebè» (earlier today) | batch 28: 3/3 | Live |
| Daddy ja/ko | n/a | ko has no feed offers; ja offers are crawled only. Storefront-only |
| Daddy hi (in progress) | pending write times | hi **does** reach the feed (IN offers). Daddy told; readback after write times |
| Family he/ar/ru (ivory-stripe-cargo) | batch 29 | No he/ar/ru offers in Merchant. Storefront-only |
| Family striped cardigans it/sv | batch 32 | it «Bebè 0-6 mesi» Approved (Infant); sv «Baby 1-2 år» Approved (Toddler) |
| Mommy pl ranges («lata» → back to «lat») | cream-heart Dziewczynka 2-3 / 3-4 lat (PLN) | **Approved**, 0 issues, Toddler |
| Maternity nl | dotted-tulle Rood / US 2 (EUR, nl) | "Zwangerschapsjurk van tule met stippen \| Dress Like Mommy Rood / US 2". **Approved**, updated 7 minutes before the read. The 1 attention item is the known ads-only issue |

**Item groups:** every sampled offer keeps its `shopify_US_<product>_<variant>` ID, so groups are unchanged. That's inferred: Merchant doesn't display item_group_id.

## 3. Click share by category, free listings (all countries)
"Last 7 days" in Merchant is still Nov 29–Dec 5 (today's data isn't in yet), the same window as batch 28. So these are batch 28's per-listing totals, shown as shares.

| Category | Nov 29–Dec 5 clicks | Share | Nov 22–28 clicks | Share | Change in share |
|---|---|---|---|---|---|
| Family Matching | 167 | 47.7% | 127 | 47.2% | +0.5 pt |
| Mommy & Me | 99 | 28.3% | 98 | 36.4% | **−8.1 pt** |
| Maternity | 43 | 12.3% | 27 | 10.0% | +2.3 pt |
| Daddy & Me | 38 | 10.9% | 16 | 5.9% | **+4.9 pt** |
| Siblings | 3 | 0.9% | 1 | 0.4% | +0.5 pt |
| Couples | 0 | 0% | 0 | 0% | n/a (8 listings, new) |
| **Total** | **350** | | **269** | | +30% clicks |

- Pajamas across teams: 85 vs 75 clicks.

**Reading:**
- **Growing:** Daddy (+138% clicks, spread across sweaters, shirts and tees) and Maternity (+59%).
- **Holding share as it grows:** Family, carried by sweaters.
- **Flat in clicks, so its share falls:** Mommy. The losses are its summer dresses (green-botanical, ruffle-hem) and two pajamas.

## Recommendation
1. **Point experts at growth:**
   - Daddy: keep feeding sweaters and shirts.
   - Mommy: move effort from summer dresses to winter (cardigans, sweaters, Valentine).
   - Maternity: is rising, so keep up the gown work.
2. **pl/ro/it need no listing fixes.** Every real issue there is ads capacity or a crawled duplicate.
3. **Optional check for SEO:** the ro storefront page title shows the brand as "Îmbracă-te ca Mami".
4. **Next:** Daddy's hi readback after write times; age-group readback after Frank's yes; the 03:30Z read.

**Correction (batch 34):** matching-family-striped-cardigans (8 vs 1 clicks) is a Family listing, not Daddy. Corrected shares: Family 175 (50.0%) vs 128 (47.6%); Daddy 30 (8.6%) vs 15 (5.6%), +100% not +138%. Also, hi is **not** in the feed (no hi offers on Daddy's tees); Daddy's hi change is storefront-only.
