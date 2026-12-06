# Merchant batch 2026-12-06 (night): pajama title writes, Couples in free listings, CTR by country

Read-only. No Merchant Center or Shopify writes. Sources:
- Shopify Admin: the global.title_tag metafield timestamps and the 8 Couples listings.
- Repo receipts and git history.
- Merchant item pages, US English, on the test profile.
- Merchant Analytics → Performance → Countries: last 7 days (Nov 29–Dec 5) vs the 7 before (Nov 22–28), read in the page with no download.

## 0. Child 13-14 Years
- Settled as **adult**. Source: Google's age_group page (https://support.google.com/merchants/answer/6324463): kids = 5-13 years, adult = "13 years old or more".
- Merchant's own item pages also show the adult label as "Adult (13+ years old)".
- Map file merchant-batch18 corrected. Siblings got the same value and the full size map in Spanish. Daddy's red-heart draft already has adult and was read back 13/13.

## 1. The 4 Mommy pajama SEO titles
| Handle | Before | After | Written (title_tag updatedAt) |
|---|---|---|---|
| vintage-cottage-floral-mommy-and-me-pajama-set | …Pajamas \| Short-Sleeve Set | …Pajamas \| Dress Like Mommy | 2026-12-06T02:40:17Z |
| bird-chirping-mommy-and-me-pajamas | …Pajamas \| Short-Sleeve Set | …Pajamas \| Dress Like Mommy | 02:40:29Z |
| good-night-song-of-the-sea-mommy-and-me-pajamas | …Pajamas \| Set | …Pajamas \| Dress Like Mommy | 02:40:41Z |
| summer-puppies-mommy-and-me-pajamas | …Pajamas \| Short-Sleeve Set | …Pajamas \| Dress Like Mommy | 02:40:53Z |

- **Who wrote them:** Experto SEO (organic unit "Pajama SEO tails").
- **Receipt:** ops/organic/receipts/2026-12-06/pajama-seo-title-tails.json. It lists the before and after titles and says 20 translations were kept with 0 errors. It was recorded in commit 6052bb3 at 03:08Z, and the SEO state line reads "4 pajama SEO title tails fixed".
- **Scope:** English SEO title only. The product titles and translations were not touched.
- **Effect in Google:** the free-listing title loses "Short-Sleeve Set" / "Set" and gains the brand.
- Whether 02:40Z came before or after the "pajama search fields untouched today" instruction is for the CEO to judge from its own log.

## 2. Couples: why 0 clicks
- **They are brand new.** All 8 Couples listings were created and published between 2026-12-05 21:03Z and 2026-12-06 07:52Z:
  - Dec 5: red-diamond and navy-raglan.
  - Dec 6, 00:41–01:44Z: nordic-yoke, nordic-half-zip, red-heart and vintage-argyle.
  - Dec 6, 07:52Z: red-cable-crew and red-striped-cuff.
- **Merchant Analytics has no data for them yet.** Its last day is Dec 5. A title filter "Couples" over 28 days returns no rows.
  - So the 0 clicks in last week's table means "not yet measured", not "showing and ignored".
- **Approval: all 8 Approved in the US, 0 issues, In stock.** The feed was updated about an hour before my read. Each one is adult and unisex in Google, with the new SEO titles already live.

| Listing | Google colour | Google material |
|---|---|---|
| red-diamond | Red | not shown (3 in Shopify) |
| navy-raglan | **beige/blue/red** (no Color option; color-pattern has 3 entries) | not shown (2) |
| nordic-yoke | Cream | Viscose |
| red-heart | Cream | not shown (4) |
| nordic-half-zip | Red (variant "Dark Red") | Viscose |
| vintage-argyle | Brown | not shown (4) |
| red-cable-crew | Red | Viscose |
| red-striped-cuff | Red | Viscose |

- **Observed:** the 4 listings with one material show it in Google. The 4 with 2–4 materials show no Material line at all.
  - This contradicts my earlier "keep at most 3" advice: even 2 or 3 materials showed nothing here.
  - Material is optional and not an approval issue. Next step (read-only) is to check one older live multi-material listing, so the checklist line can be corrected if needed.
- **navy-raglan:** shoppers filtering by colour see "beige/blue/red" for a navy sweatshirt. That's a Couples data item to fix: a Color option, or mm-google-shopping.color "Navy".
- **When to re-read:** Couples impressions and clicks on 2026-12-09 or 2026-12-10, together with the 18 new listings.

## 3. Free-listing CTR by country, Nov 29–Dec 5 vs Nov 22–28
| Country | Impressions | Prev | Clicks | Prev | CTR | Prev CTR | Google-attributed purchases |
|---|---|---|---|---|---|---|---|
| United States | 60.5K | 37.0K | 181 | 126 | 0.30% | 0.34% | 2 (2) |
| Canada | 12.6K | 7.4K | 49 | 48 | 0.39% | 0.65% | 0 (2) |
| Australia | 15.4K | 12.7K | 37 | 35 | 0.24% | 0.28% | 1 (0) |
| United Kingdom | 26.7K | 8.8K | 25 | 22 | 0.09% | 0.25% | 0 |
| **Mexico** | **44.9K** | 26.5K | **14** | 16 | **0.03%** | 0.06% | 0 |
| Poland | 1.25K | 0.56K | 10 | 1 | 0.80% | 0.18% | 0 |
| Switzerland | 0.87K | 0.66K | 9 | 8 | 1.03% | 1.20% | 0 |
| Others (10 countries) | 7.3K | 3.1K | 25 | 6 | | | 0 |
| **Total** | **169.5K** | 96.5K | **350** | 262 | **0.21%** | 0.27% | 3 |

28 days (Nov 8–Dec 5): Mexico 109.3K impressions / 67 clicks (0.06%) vs US 169.7K / 546 (0.32%).

Reading:
- **Mexico is the biggest drag:**
  - It has 26% of last week's impressions but 4% of clicks.
  - Its CTR is one tenth of the US's, and it got worse as impressions grew 69%.
  - No purchase was attributed to Mexico in 28 days.
  - This fits the earlier price check: Mexico offers show MX$652–711 against pajama neighbours at MX$177–531.
- **Without Mexico**, CTR still fell from 0.35% to 0.27%.
- **The United Kingdom is the second drag:** impressions tripled to 26.7K while clicks barely moved (0.09%).
  - The UK has no price-list evidence in this read. The CEO may want the UK priced alongside Mexico in the January review before treating Mexico alone as the cause.
- **US clicks** grew 44% at a stable CTR.

## Recommendation
1. **To Frank, January price review:** Mexico takes 26% of free-listing exposure for 4% of clicks (0.03% vs 0.30% in the US), with pajamas priced above every neighbouring card. Evidence table above. Add the UK as the second line to check.
2. **Couples:** nothing is broken. Re-read on Dec 9–10. Couples fixes navy-raglan's colour on Shopify (its own data).
3. **Title test read** stays at 2026-12-07 03:30Z.

## Correction (2026-12-06 late)
- navy-raglan's Google colour "beige/blue/red" is correct, as Couples checked: the body is cream, only the raglan sleeves are navy, and the collar is red. "Navy" in the title describes the sleeves.
- This is not a data gap, and nothing changes.
