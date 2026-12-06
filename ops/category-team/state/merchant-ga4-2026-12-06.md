# GA4 / Shopify analytics reads: Italy paid, organic landing pages, free-listing countries, title test (2026-12-06)

Read-only. Chrome test profile, one own tab, closed. Sources:
- GA4 property 330266838 (data to Dec 4).
- Shopify analytics (ShopifyQL via the Shopify connector).
- Merchant 513542500.

No Ads or billing pages opened.

## 1. Italy paid-search sessions: who and which campaign (GA4, Nov 7–Dec 4, Country = Italy)
| Session campaign | Source / medium | Sessions | Revenue attributed |
|---|---|---|---|
| **DLM_IT_SEARCH_NATIVE_IT_EXACT_015_TEST_20260519** | **google / cpc** | **275** | $68.79 (1 key event) |
| (organic) | google / cpc | 3 | $0 |

- It's **Google Ads, not Microsoft**: no bing/msclkid rows.
- The campaign name matches the Google Ads campaign with ID 23866684201 (Italy Search, created 2026-05-19).

Where those 275 sessions land:

| Page | Sessions |
|---|---|
| /it/collections/mommy-and-me | 194 (189 + 4 + 1 query-string variants) |
| /it/collections/pajamas | 42 |
| /it/collections/matching-outfits | 33 |
| /it/collections/couples, /dresses, /matching-family-christmas-outfits, /sundresses | 1 each |
| (not set) | 1 |

- By day, last 7 days: Nov 28 1, Nov 29 4, Nov 30 5, Dec 1 4, Dec 2 6, Dec 3 5, Dec 4 5.
- Frank's action: pause that Google Ads campaign in the Google Ads account.

## 2. Is organic working? (Shopify sessions, referrer = search, `utm_medium` not cpc)
Same counting as TRAFFIC_PULSE.md (search-referrer sessions, cpc-tagged sessions removed).

| Window | Search sessions | per day | Carts | Reached checkout | Completed checkout |
|---|---|---|---|---|---|
| 2026-11-29 → 12-05 | **2,886** | 412.3 | 172 (6.0%) | 30 | 12 |
| 2026-11-22 → 11-28 | 1,606 | 229.4 | 120 (7.5%) | 16 | 6 |
| Change | **+80%** | | +43% | +88% | +100% (6 → 12) |

> **Correction (later the same day):** these totals include bot sessions. With Shopify's `human_or_bot_session = 'human'` filter:
>
> | Week | Human search sessions | Carts | Reached checkout | Completed |
> |---|---|---|---|---|
> | 11-29 → 12-05 | 2,036 | 165 | 29 | 12 |
> | 11-22 → 11-28 | 1,377 | 118 | 15 | 5 |
>
> - Human sessions grew **+48%**, not +80%. Bots went from 229 to 850 sessions, mostly US desktop.
> - The human cart rate held: 8.6% → 8.1%.
> - Completed checkouts: 12 vs 5.
> - TRAFFIC_PULSE counts the same way, so it carries this bot inflation too (routine owner, not my file).

**Verdict: UP.**
- Search sessions are up 80% week on week, and completed checkouts doubled (6 → 12).
- Cart rate fell (7.5% → 6.0%) because a lot of the new traffic lands on zero-cart foreign home pages (/nl, /ja, /da, /pt).
- 15 cpc-tagged sessions were removed this week.
- **Caveat:** Italian Google Ads clicks that carry only a gclid (no UTM) still count as "search" in Shopify. GA4 counts about 30 of them this week, mostly /it/collections/mommy-and-me, so that page's organic number is a bit high.

Top 20 landing pages, 11-29 → 12-05 (sessions / carts / reached checkout / completed), with the previous week's sessions:

| # | Landing page | This week | Previous week sessions |
|---|---|---|---|
| 1 | / | 55 / 8 / 2 / 0 | 45 |
| 2 | /nl | 40 / 0 / 0 / 0 | 12 |
| 3 | /it/collections/mommy-and-me | 29 / 0 / 0 / 0 | 42 |
| 4 | /products/nordic-yoke-family-matching-sweaters | 27 / 4 / 1 / 1 | 21 |
| 5 | /it/collections/matching-outfits | 27 / 2 / 1 / 1 | 16 |
| 6 | /ro/collections/matching-family-christmas-outfits | 24 / 5 / 0 / 0 | 15 |
| 7 | /nl/collections/christmas-sweaters | 23 / 2 / 0 / 0 | 9 |
| 8 | /products/christmas-reindeer-family-matching-sweaters | 22 / 2 / 1 / 1 | 8 |
| 9 | /ja | 21 / 0 / 0 / 0 | <8 |
| 10 | /collections/sweaters | 21 / 4 / 1 / 1 | 18 |
| 11 | /da | 21 / 0 / 0 / 0 | 13 |
| 12 | /it/collections/sweaters | 20 / 2 / 0 / 0 | 9 |
| 13 | /ja/blogs/news/sibling-matching-christmas-outfits | 17 / 0 / 0 / 0 | 8 |
| 14 | /collections/swimsuits | 17 / 0 / 0 / 0 | 13 |
| 15 | /products/red-plaid-family-matching-tops | 17 / 2 / 0 / 0 | <8 |
| 16 | /products/nordic-heart-reindeer-family-matching-sweaters | 16 / 2 / 0 / 0 | <8 |
| 17 | /products/tiered-ruffle-tulle-off-shoulder-maternity-gown | 16 / 1 / 0 / 0 | <8 |
| 18 | /ro/blogs/news/christmas-matching-family-pajamas | 14 / 0 / 0 / 0 | <8 |
| 19 | /pt | 14 / 0 / 0 / 0 | 14 |
| 20 | /cs/collections/matching-family-christmas-outfits | 13 / 1 / 0 / 0 | 16 |

"<8" means not in the previous week's top 30, whose cut-off was 8.

What moved it:
- Christmas product and collection pages (nordic-yoke, christmas-reindeer, red-plaid tops, NL/IT sweaters, RO Christmas).
- Foreign home pages (/nl, /ja, /da).

Leaks:
- /nl, /ja, /da and /pt home pages: 96 sessions, 0 carts.
- Swimsuits: 17 sessions, 0 carts (off season).
- RO Christmas collection: 5 carts, 0 checkouts.

Weekly totals (all search, cpc not removed): week of 11-16: 265*; 11-23: 1,675; 11-30: 2,575. *The 11-16 week is partial in this query and not comparable.

## 3. Free-listing visitors by country (GA4, Nov 7–Dec 4, Session campaign = "Shopping Free Listings")
Merchant's traffic page has no country split. GA4 counts free-listing clicks as the "Shopping Free Listings" campaign, which gives a close stand-in for clicks (active users):

| Country | Free-listing users | Merchant delivery shown today | Store estimate (calendar days) | Shorter in Google? |
|---|---|---|---|---|
| United States | 735 | 6-7 days | 12-19 | **yes** |
| **Canada** | **235** | 5-6 days | 19-29 | **yes, the biggest gap** |
| **Australia** | **172** | 9-15 business days | no estimate (off the store map) | can't compare; the store gives none |
| **Mexico** | **80** | 5-6 days | 19-26 | **yes** |
| United Kingdom | 57 | 9-15 business days | 12-19 (= 9-14 business) | about equal |
| Switzerland 23, Japan 9, Romania 8, Germany 7, Poland 7 | | | | |

- **For Frank's decision 1:** the top 3 countries after the US are Canada, Australia and Mexico. Canada and Mexico see Google promise 5-6 days while the store says 19-29 / 19-26. That's the largest mismatch in the account, bigger than the US.
- **Australia:** gets real free-listing traffic but has no store estimate. The shipping packet leaves it unchanged at 9-15 business days. Worth a store estimate (SEO/theme owner).

## 4. Title-suffix test: Merchant read 2026-12-06 ~03:34Z (SEO saved 03:22Z)
| Handle | Merchant US English title now | Synced? |
|---|---|---|
| red-striped-cuff-daddy-and-me-sweaters | "Red Striped Cuff Matching Daddy & Me Sweaters Child 6-12 Months / Red" | **yes** (updated 10 min before) |
| santa-tree-delivery-family-matching-sweaters | "… – Santa Tree Delivery \| Dress Like Mommy Child 2 Years / Red" | not yet |
| reindeer-string-lights-family-matching-sweaters | "… – Reindeer Lights \| Dress Like Mommy Child 2 Years / Navy" | not yet |
| blue-plaid-reindeer-family-matching-pajamas | "… – Blue Plaid Reindeer \| Dress Like Mommy Child 2 Years / Blue" | not yet |
| doodle-christmas-tree-family-matching-sweatshirts | "Doodle Tree Christmas Sweatshirts \| Dress Like Mommy Child 6-12 Months / Cream" | not yet |

- US Spanish santa-tree was already synced at 03:30Z.
- Next: re-read all 5 in Merchant, then Google Shopping from about 2026-12-07 03:30Z, and send the before/after to SEO and the CEO.

## 5. US organic funnel: phone vs desktop (last 14 days, Nov 21 – Dec 4/5)
### GA4 Purchase journey (users), Country = United States, Session default channel group = Organic Search, Nov 21–Dec 4
| Device | Session start | View product | Add to cart | Begin checkout | Purchase |
|---|---|---|---|---|---|
| Phone | 203 | 105 (52%) | **9 (9% of viewers)** | 1 | 0 |
| Desktop | 79 | 43 (54%) | 7 (16% of viewers) | 1 | 1 |
| Tablet | 6 | 3 | 0 | 0 | 0 |
| **Total** | 288 | 151 | 16 | 2 | 1 |

### Shopify, same scope (human sessions only, search referrer, cpc removed, US, Nov 22–Dec 5)
| Device | Sessions | Bounced | Carts | Reached checkout | Completed |
|---|---|---|---|---|---|
| Phone | 595 | 299 (50%) | 65 (10.9%) | 14 | 4 |
| Desktop | 320 | 213 (67%) | 12 (3.8%) | 4 | 2 |
| Tablet | 8 | 2 | 1 | 0 | 0 |

- Before the bot filter, US desktop showed 1,204 sessions. 884 of those (73%) were bots, so any desktop number without the human filter is wrong.
- GA4 counts far fewer users than Shopify has sessions, likely because of consent/ad blockers. GA4 gives the step ratios; Shopify gives the volumes.

**Biggest drop on phones: product view → add to cart.**
- GA4: 105 phone users viewed a product and 9 added to cart, so 91% left at that step. On desktop it's 84%.
- Shopify shows the same: 10.9% of phone sessions add to cart, while 50% bounce on the first page.
- After the cart the numbers are tiny: 14 phone checkouts and 4 completed (Shopify). That's the second leak, but with too few sessions to name a cause.
- Owner: theme/PDP (not Merchant). Candidates to check on a phone:
  - the size picker and add-to-cart button above the fold;
  - the delivery line (19-29 days on the store vs 6-7 promised by Google);
  - the price shown against the "free shipping" claim.

### 5 product pages with the most views and fewest carts (GA4 Ecommerce purchases, US organic, Nov 21–Dec 4)
| # | Product | Items viewed | Added to cart | Shopify US human organic landings (phone) / carts |
|---|---|---|---|---|
| 1 | Nordic Reindeer Family Matching Sweaters (snowflake knit) | 24 | **0** | below top 40 |
| 2 | Nordic Heart Reindeer Family Matching Sweaters (navy jacquard) | 12 | **0** | 9 / 1 |
| 3 | Jolly Crew Family Matching Pajamas | 11 | **0** | 16 / 2 |
| 4 | Red Plaid Family Matching Tops | 9 | **0** | 14 / 2 |
| 5 | Dotted Tulle Off-Shoulder Maternity Gown | 7 | **0** | 7 / 0 |

- For comparison, from the same report:
  - Nordic Yoke: 12 views → 3 carts.
  - Christmas Reindeer: 11 → 2.
  - Cream Heart cardigans: 8 → 4 carts → 2 bought ($57.98).
- US organic total: 348 items viewed, 44 added to cart, 7 bought, $186.93.
- Small samples: this ranks the pages to inspect, it doesn't prove a cause.
- Next step for the category owners: on the 5 pages, compare a phone screenshot against Nordic Yoke / Cream Heart. Check price, first photo, size range and the delivery line.

## 6. Site search terms (28 days, Nov 8 – Dec 5)
- **Source:** Shopify `searches`. That's the store's own search box, and it's the authoritative log.
- **Not checked:** GA4 `view_search_results`. With volume this low, it wouldn't change the answer.
- **Volume:** 36 searches in 28 days, almost no one uses the search box. Only 2 returned nothing: "discount code" and "returns".

| What shoppers typed | Times | Do we sell / surface it? |
|---|---|---|
| long sleeve floral dress, floral dress, floral maxi dress, puff sleeve (floral) dress, short sleeve (maxi) dress, long sleeve dress | 11 | Mommy & Me dresses: yes, results returned |
| sweater, family matching sweaters, striped fleece pullovers, sweatsuit | 6 | yes |
| pyjamas, pijamas, pyžama, matching christmas pijamas | 4 | yes (pajamas); the misspellings still returned results |
| hawaiian family set, teen hawaiian dress, men's & boys cotton hawaiian shirt, family matching beach dress, bikini, swim | 6 | yes, off season |
| **discount code** | 1 | **no result**. There's no discount; a page answer (FAQ) could help |
| **returns** | 1 | **no result**. The search doesn't surface the returns policy page |
| nursing, robe, black leggings, baby, new year, denim shirts | 6 | **gaps**: we don't sell nursing tops, robes or leggings. "new year" and "baby" got results but probably not a matching collection |
| pizza, welsh dinosaur, a Russian swimwear query | 3 | noise |

- **Takeaway:** search is not a sales lever at this volume.
- **Only fix worth doing:** make "returns" and "discount code" land on the policy/FAQ pages (theme/search owner).
- **Product gaps seen once each:** nursing, robe, leggings, New Year outfits. Not enough demand to source.

## 7. Title-suffix test
Read planned for 2026-12-07 03:30Z (Merchant English + Spanish, then Google Shopping display), as in section 4.

## 8. Weak vs strong product pages on US phones, organic (14 days)
### GA4: Pages and screens, US + mobile + Organic Search, Nov 21–Dec 4. Event counts are for events that fired on that page
| Page | Views | Users | Avg engagement time | scroll (90%) | view_item | add_to_cart | outbound click | user_engagement |
|---|---|---|---|---|---|---|---|---|
| nordic-heart-reindeer (weak) | 12 | 6 | 22s | 0 | 12 | 0 | 0 | 8 |
| dotted-tulle gown (weak) | 11 | 5 | 30s | 0 | 7 | 0 | 0 | 3 |
| red-plaid tops (weak) | 8 | 5 | 18s | 2 | 8 | 0 | 0 | 5 |
| nordic-reindeer (weak) | 1 | 1 | 0s | 0 | 1 | 0 | 0 | 0 |
| **nordic-yoke (strong)** | 10 | 6 | **1m 03s** | 1 | 9 | **2** | 0 | 8 |
| cream-heart cardigans (strong) | 3 | 3 | 41s | 0 | 3 | 0 | 0 | 3 |

### Shopify, human sessions that landed on the page (US, phone, search, cpc removed, Nov 22–Dec 5)
| Landing page | Sessions | Bounced | Avg session | Pages/session | Carts | Reached checkout |
|---|---|---|---|---|---|---|
| nordic-yoke (strong) | 22 | 9 (41%) | 4m 08s | 2.4 | 4 | 1 |
| red-plaid tops | 14 | 6 (43%) | 1m 14s | 2.1 | 2 | 0 |
| nordic-heart-reindeer | 9 | 6 (67%) | 41s | 1.8 | 1 | 0 |
| dotted-tulle gown | 7 | 4 (57%) | 5m 14s | 1.9 | 0 | 0 |
| cream-heart cardigans | 3 | 2 | 10s | 1.3 | 0 | 0 |
| nordic-reindeer | 2 | 2 | 0s | 1.0 | 0 | 0 |

### What GA4 can and cannot say
- **Tracked events:** page_view, view_item, scroll, user_engagement, click (outbound), add_to_cart, begin_checkout, add_payment_info, purchase, search, view_search_results, form_start, form_submit.
- **Not tracked:** `select_item`, size-chart opens, image swipes, variant picks. So "which event fires before exit" can't be answered beyond view_item.
- On all 6 pages the last event before exit is **view_item** (or page_view). No add_to_cart, except nordic-yoke (2).
- **scroll** fires at 90% depth only. It's 0–2 everywhere: on long phone PDPs almost nobody reaches the bottom, strong pages included. So scroll doesn't separate weak from strong.

### Read (small samples: 1–22 sessions per page; direction, not proof)
- **Time on page separates them:**
  - nordic-yoke: about 1 minute in GA4 and 4 minutes per session in Shopify.
  - Weak Christmas pages: 18–30 seconds, 41 seconds for nordic-heart-reindeer.
  - Shoppers leave the weak pages fast, from the first screen. They aren't reading and then rejecting.
- **The dotted-tulle gown is different:**
  - It holds attention for a long time (5 minutes per session) but gets no cart.
  - Likely price/fit/delivery hesitation on a high-ticket gown, not a first-screen problem.
- **Nordic Reindeer** got almost no US phone organic traffic. Its 24 GA4 item views came from other countries/devices, so it isn't a US-phone problem.
- **For Calidad's phone check:** compare the first screen of nordic-heart-reindeer and red-plaid against nordic-yoke:
  - first photo
  - price and compare-at
  - size range visible
  - delivery line
  - add-to-cart button above the fold
- **To make this measurable next time** (theme owner, would need approval): track `select_item`/variant pick and size-chart opens as GA4 events.

## 9. The bot sessions (Shopify `human_or_bot_session = 'bot'`, search referrer, Nov 29 – Dec 5)
- **850 bot sessions.** 714 (84%) are one pattern:
  - US desktop, referrer "google", 705 of 714 bounced, 2 carts.
  - Landing pages: 670 product pages, 16 home, 14 blog, 13 collection.
  - Spread over hundreds of products, about 5–8 sessions each, one pageview each.
  - Cities are data-centre locations (Ashburn 35, Dallas 22, Ponder 16, none 238).
- **Timing:** it started on **Dec 1**. US desktop bot sessions per day:
  - Nov 22–30: 7–73 a day.
  - Dec 1–5: 132, 101, 120, 169, 142.
- **What it is:** a crawler that sends a Google referrer, most likely a price/product monitor or scraper; a Google product crawler is also possible. It doesn't buy and doesn't hurt sales.
- **The rest:** about 136 small bot sessions (India, Russia, Israel, Mexico, Singapore), noise.
- **All bot sessions by referrer, per week:** search 287 → 223 → 823; direct 123 → 193 → 246.
- **Recommendation (no settings changed):**
  - **Ignore in reports:** every traffic number should use `human_or_bot_session = 'human'`. That's now written into ORGANIC_ENGINE.md and TRAFFIC_PULSE.md (commit f5ab5ce).
  - GA4 already mostly excludes them: GA4 sees about 290 US organic users vs about 1,000 Shopify sessions.
  - **Don't block.** Blocking by referrer or user agent risks blocking Googlebot or Google's Merchant crawler, which feeds free listings. Shopify already classifies these sessions as bots.
  - **Re-check on Dec 12:** if it grows past about 500 a day or starts hitting cart/checkout, raise it with Shopify support.

## 10. Add-to-cart rate by product (Shopify, human sessions, Nov 8 – Dec 5, all countries and channels)
- **Method:**
  - Shopify's analytics API has no product-view metric, so "views" = human sessions that **landed** on the product page.
  - All language paths are merged (/it/products/x + /products/x).
  - Rate = sessions with a cart addition / landing sessions.
- **Scope:** 34 products have 20+ landing sessions: 1,348 sessions, 164 carts, 12.2% on average.

**Top 10**
| # | Product | Expert | Sessions | Carts | Rate |
|---|---|---|---|---|---|
| 1 | let-it-snow-family-matching-pajamas | Family Matching | 34 | 10 | 29.4% |
| 2 | classic-red-plaid-family-matching-pajamas | Family Matching | 28 | 8 | 28.6% |
| 3 | burgundy-trim-crew-daddy-and-me-sweaters | Daddy & Me | 26 | 7 | 26.9% |
| 4 | buffalo-plaid-tree-family-matching-pajamas | Family Matching | 31 | 8 | 25.8% |
| 5 | santa-tree-topper-family-matching-sweaters | Family Matching | 29 | 6 | 20.7% |
| 6 | grapevine-mommy-and-me-pajamas* | Mommy & Me | 32 | 6 | 18.8% |
| 7 | nordic-yoke-family-matching-sweaters | Family Matching | 122 | 22 | 18.0% (11 reached checkout) |
| 8 | red-plaid-family-matching-tops | Family Matching | 40 | 7 | 17.5% |
| 9 | navy-cable-crew-daddy-and-me-sweaters | Daddy & Me | 35 | 6 | 17.1% |
| 10 | nordic-heart-reindeer-family-matching-sweaters | Family Matching | 80 | 12 | 15.0% |

\*grapevine-mommy-and-me-pajamas was ARCHIVED in Shopify at my Dec 6 read (its Merchant offers return 404). The sessions are probably from before it was archived. Mommy & Me should check: a page that converts this well might be worth bringing back if the source still has it.

**Bottom 10**
| # | Product | Expert | Sessions | Carts | Rate |
|---|---|---|---|---|---|
| 1 | pleated-ruffle-tulle-v-neck-maternity-gown | Maternity | 28 | 0 | 0.0% |
| 2 | elegant-matching-family-outfits-light-blue-halter-dresses-… (summer) | Family Matching | 27 | 0 | 0.0% |
| 3 | tiered-ruffle-tulle-off-shoulder-maternity-gown | Maternity | 96 | 2 | 2.1% |
| 4 | teddy-bear-siblings-christmas-sweaters | Siblings | 39 | 1 | 2.6% |
| 5 | polar-adventure-mommy-and-me-pajamas | Mommy & Me | 29 | 1 | 3.4% |
| 6 | dotted-tulle-off-shoulder-maternity-gown | Maternity | 46 | 2 | 4.3% |
| 7 | matching-mommy-me-orange-print-swimsuit | Mommy & Me | 22 | 1 | 4.5% |
| 8 | willow-mist-mommy-and-me-dresses | Mommy & Me | 20 | 1 | 5.0% |
| 9 | nordic-hearts-siblings-christmas-sweaters | Siblings | 20 | 1 | 5.0% |
| 10 | santa-and-friends-family-matching-sweatshirts | Family Matching | 31 | 2 | 6.5% |

**Read:**
- Christmas pajamas and plain sweaters convert best (18–29%).
- Tulle maternity gowns convert worst (0–4%).
  - tiered-ruffle is the 2nd-biggest landing page in the store, with 96 sessions and 2 carts.
  - For a high-price gown a low rate is expected, but 0–4% against 15% for ruffled-tulle (same category) says it's the pages, not the category.
- Two sibling Christmas sweaters land at 2.6–5%, while the family versions of similar designs sit at 15–18%. Check the price per person and the size range on the sibling pages.
- nordic-heart-reindeer is 15% across all traffic. Its weakness is US phones only (section 8).

## 11. Dotted-tulle maternity gown: who the long, cart-less sessions are (Shopify human landings, 28 days)
| Country | Device | Source | Sessions | Bounced | Avg session | Pages/session | Carts |
|---|---|---|---|---|---|---|---|
| US | phone | search | 13 | 9 | 3m 06s | 1.5 | 0 |
| US | phone | direct | 9 | 7 | 13s | 1.7 | 0 |
| Canada | phone | direct | 7 | 7 | 0s | 1.0 | 0 |
| Canada | phone | search | 5 | 3 | 1m 19s | 3.6 | 1 |
| Guyana | phone | direct | 1 | 0 | 14m 34s | 11 | 1 |
| Australia, Germany, India, Canada desktop | | | 5 | 4 | | | 0 |

- **Phones only.** 40 sessions in 28 days, 2 carts (Canada search, Guyana).
- **Two groups:**
  - Most visitors leave in seconds: 30 of 40 bounced, including all 7 Canada direct and 7 of 9 US direct.
  - A few stay many minutes and look at several pages.
  - So the "5 minutes" average comes from a handful of long readers, not from typical visitors.
- **Size chart / delivery text:** not tracked.
  - GA4 has no size-chart, variant or "delivery text seen" event (event list in section 8).
  - Shopify sessions have no page-element data.
  - Whether the long readers opened the size chart can't be read. The page does show the delivery estimate ("12-16 days" in every language, same snippet as the cart).
- **For Maternity:**
  - The fast leavers suggest the first phone screen doesn't match what they searched or clicked (price or first photo).
  - The long readers without a cart suggest hesitation on fit or size (pregnancy sizing) or on delivery time against a photoshoot date.
  - The data can't tell which.
  - Cheapest test: a clear "fits through 9 months / bump-friendly sizing" line and the delivery date near the price.

## 12. Cart → checkout: where carts stop (Shopify human sessions, 28 days)
**The cart is a drawer**, not a page: theme setting `cart_type = drawer`. Adding to cart opens the drawer, and its checkout button goes straight to checkout.

**Can't split drawer vs checkout button:**
- Shopify only records "reached checkout".
- GA4 has no `view_cart` event (only add_to_cart → begin_checkout).
- So every cart that didn't reach checkout stopped in the drawer, or left the site after adding.

**By device and source (carts → reached checkout → completed)**
| Device / source | Carts | Reached checkout | Completed | Cart→checkout |
|---|---|---|---|---|
| Phone, search | 403 | 49 | 16 | **12%** |
| Desktop, search | 94 | 21 | 10 | 22% |
| Phone, direct | 177 | 60 | 31 | 34% |
| Desktop, direct | 48 | 28 | 8 | 58% |

**By country, search traffic**
| Country | Carts | Reached checkout | Completed | Cart→checkout |
|---|---|---|---|---|
| United States | 143 | 30 | 12 | 21% |
| Canada | 58 | 9 | 5 | 16% |
| Australia | 30 | 7 | 2 | 23% |
| Mexico | 14 | 4 | 1 | 29% |
| **Romania** | **47** | **2** | 0 | **4%** |
| **Italy** | **32** | **3** | 1 | **9%** |
| Czech Republic | 23 | 4 | 1 | 17% |
| **United Kingdom** | **22** | **1** | 0 | **5%** |
| Greece | 17 | 2 | 0 | 12% |
| Poland | 14 | 0 | 0 | 0% |
| Netherlands | 14 | 1 | 1 | 7% |
| Switzerland | 11 | 0 | 0 | 0% |
| Denmark / Sweden | 19 | 1 | 1 | 5% |

**Pattern:**
- **Europe:** 199 carts → 14 checkouts (**7%**).
- **US / Canada / Australia / Mexico:** 245 carts → 50 checkouts (**20%**).
- **Phone shoppers from search** are the weakest group. Direct visitors (returning, mostly US) reach checkout 3–5× more often.

**Shipping cost / delivery:**
- The drawer shows the same thing in every language: "Free shipping" plus "Estimated delivery: 12-16 days" (locale string, same in ro/it/cs/el/pl/de).
- There is no shipping-cost difference in the drawer that could explain the European gap. Free shipping is absorbed; no rates show before checkout.

**Likely causes to test (hypotheses, not shown by data):**
1. European shoppers see the price in their currency in the drawer, but the checkout button may lead to a different currency, duties or an unsupported country. Romania especially: 47 carts and 2 checkouts.
2. Low-intent "save for later" adds by foreign-language visitors arriving from blog and collection pages.

**Next check (Calidad, read-only, no purchase):** on a phone with a Romanian and an Italian route, add a product and tap checkout. Record what the drawer and the first checkout screen show (currency, country list, any error).

## 13. Search Console queries for teddy-bear-siblings-christmas-sweaters (Web, 28 days to Dec 4; asked by Siblings)
- **Totals:** all language versions, page contains the handle: 26 clicks, 2.51K impressions, 1% CTR, average position 3.4. There are 131 queries.
- **By page:**
  - /de: 9 clicks, 825 impressions.
  - /it: 5 clicks, 311 impressions.
  - /ro: 5 clicks, 214 impressions.
  - US free-listing URLs (`utm_content=sag_organic`): 5 clicks.
- **Top queries:**

  | Query | Clicks | Impressions |
  |---|---|---|
  | geschwister weihnachtspullover | 3 | 218 |
  | weihnachtspullover geschwister | 1 | 240 |
  | sibling christmas outfits | 2 | 98 |
  | sibling matching christmas outfits | 0 | 76 |
  | matching sibling christmas outfits | 0 | 74 |
  | geschwister pullover weihnachten | 0 | 43 |
  | weihnachtspullover kinder geschwister | 0 | 36 |
  | pulovere asortate craciun | 1 | 25 |

- **Intent:**
  - Almost every query asks for **sibling / children's** Christmas sweaters.
  - Adult or family wording is rare: "pulovere craciun familie" 8 impressions, "pulover craciun familie" 4, "matching family christmas tops" 1, "weihnachtspullover familie" 1, "christmas jumper family matching" 1.
  - Only one query names the design: "weihnachtspullover teddybär", 1 impression.
- **Verdict:** the "searchers want adult or family sizes" hypothesis is **not supported**. Google sends the right intent: siblings, kids, German first.
- **The loss is after the click:**
  - German phones: 12 sessions, 0 carts, 75% bounce.
  - That matches the European cart → checkout gap in section 12. Both point at what a European phone shopper sees: price in EUR, delivery date against Christmas, sizes 2 to 7-8 years.

## 14. Why European carts don't reach checkout: four splits (Shopify human sessions, search, Nov 8 – Dec 5)
- **Regions:**
  - EU: RO IT CZ UK GR PL NL CH DK SE DE FR ES PT BE AT IE FI NO HU SK SI HR LT LV EE BG LU.
  - AM: US CA AU MX NZ.
- **The CEO's phone test (Dec 6):** /ro and /it checkouts work, with the right currency, language and preselected country, and no error.

| Split | Europe cart → checkout | US / CA / AU / MX | Explains the 7%? |
|---|---|---|---|
| **All** | 233 carts → 18 (8%) | 247 → 50 (20%) | (gap to explain) |
| (a) Week of 11-09 | 55 → 6 (11%) | 47 → 8 (17%) | |
| (a) 11-16 | 54 → 3 (6%) | 58 → 13 (22%) | |
| (a) 11-23 | 56 → 3 (5%) | 65 → 12 (18%) | |
| (a) 11-30 → 12-05 | 67 → 6 (9%) | 67 → 17 (25%) | **No.** The after-Christmas line went live on 2026-12-05 (commits fde7d5c and 0786225, 13:15–13:29 EST), and Europe was at 5–11% every week before it. |
| (b) Christmas landing page | 79 → 6 (8%) | 60 → 15 (25%) | **No.** The same 8% for Christmas and non-Christmas pages. |
| (b) Non-Christmas landing page | 154 → 12 (8%) | 187 → 35 (19%) | |
| (c) Phone | 189 → 12 (6%) | 195 → 34 (17%) | **Partly.** Phones are worse in both regions, but Europe is about half of the Americas on each device. |
| (c) Desktop | 44 → 6 (14%) | 48 → 15 (31%) | |
| (d) Products per cart | 1.15 average | 1.13 average | **No.** Same basket size. A per-session 1-vs-2+ split isn't available in Shopify's session data; only the average is. |

- (b) uses the landing page as a proxy because Shopify sessions don't record cart contents. "Christmas" = landing path contains christmas, reindeer, santa, snow, jolly, nordic or xmas.

**What explains it:** none of the four splits.
- The gap is **region-wide and constant**: every week, Christmas or not, phone or desktop, same basket size.
- So it's something every European shopper sees before tapping checkout, or a lower buying intent among European visitors. It isn't one product, one device or the new line.
- What the drawer shows in every language: "Free shipping" and the dated delivery estimate. The CEO saw 24–31 Dec on /ro, which is longer than the US estimate.
- Local payment methods (no iDEAL, Klarna or BLIK; card, PayPal, Google Pay, USDC only) are seen only after reaching checkout, so they can't explain not reaching it. They may still hurt completion: Europe has 18 checkouts → 7 completed.

**Romania's 47 carts are real people.**
- About 15 different cities, 1–4 carts each: Bucharest 7 (desktop 4, phone 3), Timișoara 4, Miercurea-Ciuc 3, Ploiești, Slatina, Suceava, Brașov and Târgoviște 2 each, others 1.
- Mostly phones, 1–2.5 minutes and 2–3.6 pages per session.
- 1–4 carts a day spread from Nov 10 to Dec 5.
- They land on /ro/collections/matching-family-christmas-outfits (15 carts), /ro/collections/family-pajamas (9) and sweatshirts (4).
- No bot pattern.

**Recommendation:**
1. **Keep the after-Christmas line.** It isn't the cause (the gap predates it by 4 weeks), and it's truthful.
2. **Treat Europe as a delivery-expectation and intent problem, not a bug.** The one region-wide difference before checkout is the delivery estimate.
   - Cheapest decisive check (Calidad, read-only): screenshot the drawer's delivery line for the same product on /ro, /it and /de against the US.
   - If Europe shows a window of about 3 weeks or more against about 2 for the US, the estimate is the leading suspect.
   - The only real fix is a faster European shipping option, which is a Frank decision (money).
3. **Don't move effort from US phones to Europe yet.** The US/Americas phone leak (195 carts → 34, 17%) is the same order of size and in markets where checkout completion is better. Lifting either to 25% adds about 15 checkouts a month.

## 15. Europe: shown delivery estimate vs real transit, and where checkouts stop (2026-12-06, read-only)
Source: Shopify Admin orders since 2026-09-06 (Oct 7 → Dec 5 have orders) and abandoned checkouts since 2026-11-22. Counts only; no order numbers, names or tracking numbers kept.

### 15a. Shown estimate vs real transit
- **Store shows** (dlm-transit-map + 5 days handling): most of Europe 19-26 days; NL/SE/DK/BE 17-22; GB 12-19; US 12-19.
- **Real delivered dates: Shopify has none for Europe.** Every European fulfillment (all YunExpress) has `deliveredAt` empty; no carrier delivery events reach Shopify for EU parcels. Only 5 US orders show delivered: 13-16 days order → delivered, inside the US window 12-19.
- **Handling (order → fulfillment created), 22 fulfilled European orders:** 3 days ×4, 4 ×5, 5 ×5, 6 ×2, 7, 9, 12, 15, 16. Median 5, which is exactly what the estimate assumes; 4 of 22 (18%) took 9-16 days.
- **Open now (Dec 6):** 8 European orders unfulfilled; GB (Nov 30) and IT (Dec 1) are past 5 days.
- **Answer:** I cannot show real EU transit shorter than the estimate from our data. Handling matches the 5 days; the transit part is the BuckyDrop/YunExpress line quote, not measured.
- **Recommendation:** keep the European estimate unchanged for now (shortening it without proof risks a false promise in Christmas week). To measure real transit, the delivered dates must come from YunExpress tracking for the ~20 shipped EU parcels (Oct-Nov); that is a read of tracking numbers on the carrier site and needs a yes because it uses customer-linked numbers. If it shows EU transit under 14 days, cut 3-5 days from the EU windows.

### 15b. Europe checkout → completed (18 → 7): where they stop
- Shopify only records an abandoned checkout once the buyer has typed contact details. Since Nov 29, 2 European abandoned checkouts were recorded (DK Dec 5, IT Nov 29), both with a full shipping address; earlier FR Nov 28 and LV Nov 25 the same.
- So of the ~11 European non-completers in the week, about 2 got past the address and stopped at the delivery/payment step; **about 9 left on the first checkout screen before typing an email or address.**
- Shopify does not record shipping-step vs payment-step for those 2, and GA4's add_payment_info is not split by country in the standard funnel.
- **Recommendation:** the leak is at the first checkout screen, i.e. a "look and leave" after seeing the checkout (total, currency, delivery date), not at payment. No payment fix is needed. The cheapest test is Calidad's: open checkout from /it and /ro and check what the first screen shows (currency, delivery date, any non-local language). Caveat: small numbers (11 people), and some may have finished in another session.

### 15c. Real European transit from carrier tracking (2026-12-06, read-only, CEO yes)
- **Source:** YunExpress public tracking page (Chrome test profile, no login, no CAPTCHA). Scope: 21 European/GB parcels from orders Oct 12 – Nov 27. Order dates come from Shopify. Counts and days only.
- **Results:** 14 delivered, 6 still in transit (3 BE, 1 DK, 1 CZ, 1 GB; all from orders Nov 17-27), 1 not found (NO).

| Country | Delivered | Order → delivered (days) | Store shows |
|---|---|---|---|
| CZ | 4 | 24, 18, 19, 15 | 19-26 |
| IT | 2 | 20, 11 | 19-26 |
| GR | 1 | 11 | 19-26 |
| SK | 1 | 15 | not in map (fallback) |
| FI | 1 | 18 | 19-26 |
| SE | 1 | 24 (16 days of handling) | 17-22 |
| NL | 1 | 11 | 17-22 |
| DK | 1 | 13 | 17-22 |
| GB | 2 | 14, 11 | 12-19 |

- **EU without GB, 12 parcels:**
  - Order → delivered: 11-24 days, median 16.5.
  - 7 of 12 arrived before the low end of the window we show.
  - Orders Nov 10-24 (7 parcels incl. GB): median 13 days.
- **Carrier leg** (YunExpress pickup → delivered): 3.7-16.6 days, median about 8. Our map assumes 14-21 for most of the EU.
- **Slow tail:**
  - 2 of 12 took 24 days (one had 16 days of handling).
  - One BE order from Nov 17 was handed over only on Dec 2 and was still at the China airport on Dec 6.
- **Answer:** real transit is shorter than shown.
  - Main EU group (19-26): about 3 days shorter at the median overall, about 6 days on November orders.
  - NL/DK (17-22): 4-6 days shorter (1 parcel each).
  - GB: matches.
- **Recommendation:**
  - Cut the main EU group from 19-26 to 15-22 (transit map 14-21 → 10-17) and NL/DK/BE/SE from 17-22 to 14-20 (12-17 → 9-15). Leave GB.
  - Under 15-22, 10 of 12 delivered parcels fall inside or earlier, and 2 arrive later (24 days).
  - This is a theme/estimate change in Christmas week, so Frank or the CEO decides. The after-Christmas line moves with it.

## 16. US phones: the 5 products that lose the most carts (2026-12-06, read-only)
**Sources** (Nov 8 → Dec 5):
- GA4 item report, Country = United States AND Device = mobile, all channels.
- Shopify sessions, US + Mobile + human, by landing product page.

**Caveats:**
- GA4 counts items, not carts. A family set adds 3-5 items to one cart.
- GA4's standard item report has no "checked out" step, so this is added → purchased.
- Total US phone: 2,384 items viewed, 525 added, 53 purchased (10%).

| # | Product (owner) | Items viewed / added / purchased | Shopify cart sessions → checkout → order (landing on it) | Recommendation |
|---|---|---|---|---|
| 1 | nordic-yoke-family-matching-sweaters (Family Matching) | 115 / **101** / 4 | 9 → 2 → 1 | Biggest leak by far: 1 in 5 of all US phone item adds. Phone-test a 4-person cart (2 colours, Adult + Child sizes): check each line shows colour and size, and the total ($150-200). Sizes say "Adult S-4XL", not Mother/Father like our other listings; check that shoppers can tell which adult size to pick. |
| 2 | christmas-knit-family-matching-hats (Family Matching) | 17 / 21 / 0 | – | Add-on that is dropped when the sweater is dropped. No fix on its own; fixing #1 fixes this. |
| 3 | classic-red-plaid-family-matching-pajamas + a Spanish-named family pajama item ("Pijamas navideños a juego…") (Family Matching) | 16 / 9 / 0 and 14 / 12 / 0 | – | Find which listing sends the Spanish item name to US shoppers. A Spanish title in an English cart looks like a different shop; the cart should show the shopper's language. |
| 4 | Daddy & Me crew sweaters: burgundy-trim, red-cable, navy-cable (Daddy & Me) | 39/13/3, 45/11/2, 20/4/0 | 4 → 1 → 0, 3 → 0, 3 → 0 | 28 items added, 5 bought. A pair is about $85. Show the pair total near the add button (one line), and check the Father size picker on phones. |
| 5 | blue-tropical-floral-family-matching-beach-dress-and-shirt-set (Family Matching) | 17 / 11 / 0 | – | Summer item in December, and its options are Type (T-Shirt/Dress) × Size including Boy/Girl/Mother/Father: 21 variants out of 42 combinations, so many choices are dead ends. Check the option combinations; low priority off-season. |

**Note:** the reindeer sweaters convert well on phones: christmas-reindeer 18 added / 15 bought, reindeer-row 9 / 3, nordic-heart-reindeer 12 / 3. The leak is product-specific, not phone-wide.

### 16a. Measured changes on 2026-12-06: start times for clean before/after reads
Times are UTC.
- Source: the peer's report, or Shopify `updatedAt`. `updatedAt` is the last edit to the product, so it is an upper bound for the change.

| Change | Owner | Time (UTC) | Before window (store time) | After read |
|---|---|---|---|---|
| red-plaid-family-matching-tops: child sizes relabelled (Merchant age group now Kids) | Family Matching | ≤ 04:14Z (product updatedAt 04:14:01Z) | Nov 29 → Dec 5 | Dec 13 (Shopify), Dec 14 (Merchant) |
| nordic-heart-reindeer: new hero (snowy-path, full length) | Family Matching | ≤ 04:11Z (updatedAt 04:11:09Z; peer said ~04:40Z, but Shopify's last edit is earlier) | Nov 29 → Dec 5; US phones Nov 8 → Dec 5: 52 / 12 / 3 | Dec 13 / Dec 14 |
| nordic-yoke-family: new hero (snowy-path family of 4) | Family Matching | 04:16Z (peer); updatedAt 04:20:09Z | Nov 29 → Dec 5: search 30 / 4 / 1 / 1, direct 11 / 2 / 0 / 0 | Dec 13 / Dec 14 |
| siblings-matching-outfits collection reorder for Valentine (Valentine knits first, Christmas 11-17, teddy-bear/nordic-hearts 18-19, pajamas last; 21 cards) | Siblings / CEO | 04:31:59Z (peer) | Nov 29 → Dec 5 | Dec 13 |
| Theme release b86a05a: bundle tag only on the discounted cart line (drawer + /cart), /ja Japan notice, couples Valentine guide link on red-heart and nordic-yoke couples PDPs | CEO / SEO | live ~04:26Z, verified 04:28-04:29Z | Nordic Yoke US phones cart → checkout, Nov 29 → Dec 5 | Dec 13 |
| red-cable-crew-daddy-and-me: winter cover (father and son in snowy park), all 16 variants linked; old cover moved to #9 | Daddy & Me | 04:31:42Z | 28-day baseline 3 carts / 24 sessions (peer) | Dec 13 / Merchant image check Dec 14 |
| "tops" collection manual reorder | Family Matching / CEO | ≤ 04:13Z (collection updatedAt 04:13:06Z) | Nov 29 → Dec 5 | Dec 13 |

Same-day changes that can confound these reads:
- Sibling SEO titles, 03:38Z.
- Daddy & Me crew sweater edits, 04:09Z.
- Valentine tags on 3 tees, 04:06Z.
- Heart sweatshirt and half-zip relabels, 03:45-03:56Z.

## 17. Merchant status: 18 new listings + relabelled products (2026-12-06 ~04:30Z, read-only)
Method:
- One US child (or Woman) variant per product, item detail page in Merchant Center (feedLabel US).
- Plus the account "Needs attention" list.
- Chrome test profile; tab closed.

**Result: every product checked is Approved for US free listings and Shopping. None is pending or disapproved.**

| Product | US status | Age group in Merchant | Item warnings |
|---|---|---|---|
| red-plaid-family-matching-tops (relabelled) | Approved | Kids (relabel took) | none |
| nordic-half-zip-family (relabelled) | Approved | Toddler for Child 4 (took) | none |
| smiley-heart / little-heart / eternal-bliss-hearts sweatshirts (relabelled) | Approved | Toddler for Child 4 (took) | none |
| brush-heart-love, cable-knit-siblings, navy-raglan-siblings, red-diamond-knit-siblings, burgundy-heart-knit-siblings | Approved | child age group (Toddler/Kids) | none |
| navy-raglan-family, red-diamond-knit mommy-and-me / family / daddy-and-me, burgundy-heart-knit-mommy-and-me, navy-raglan-daddy-and-me | Approved | **Adult on child sizes** (part of the 365 age-group fix waiting for Frank) | none |
| couples: red-diamond-knit, navy-raglan, nordic-yoke, red-heart, nordic-half-zip, vintage-argyle (Woman sizes) | Approved | Adult (correct) | none |
| puff-sleeve-ruffle-cloud maternity gown | Approved | Adult | 1: "Personalized advertising: personal hardships", limits visibility in US. This is the pregnancy-sensitive ads policy; it affects personalised ads, not the listing. No fix. |

**Account-wide, affects every product:**
- The only prioritised fix is "Missing shipping info in some countries": 8.8K offers (3.2%) can't show in Bulgaria, Croatia and Malta, which are inside the EUR feed label but have no shipping setting.
- Some EU offers are also "Not approved: Shopping ads" by country. This is ads only; paid ads are off.
- Not product-specific.
- Fix option (Frank decision, free): add BG/HR/MT shipping or drop them from the EUR label. Low value: 3 small markets.

## 18. US queries with >100 impressions and <1% CTR that have no page built for them (GSC, last 28 days, country USA)
31 US queries meet the >100 impressions / <1% CTR bar. Most have a matching page already: family/Christmas sweaters, outfits, vacation, photo outfits, swimsuits, siblings. These 5 don't:

| Query | Impr. | Clicks | Pos. | Nearest page today |
|---|---|---|---|---|
| matching family shirts | 599 | 0 | 12.1 | /collections/family-tops (not named for shirts) |
| family matching shirts | 314 | 0 | 9.8 | same |
| matching shirts for family | 175 | 0 | 10.2 | same |
| matching family sweatsuits | 133 | 0 | 9.7 | none (siblings sweatsuit listings are still drafts) |
| family christmas sweatshirts | 119 | 0 | 8.1 | /collections/matching-family-sweatshirts (not Christmas) |

**Pick:** the "family shirts" cluster: 1,088 impressions, 0 clicks, position 10-12.
- A collection or the existing family-tops page made specifically for "Matching Family Shirts" (red plaid, red stripe, the tee sets) could reach page 1.
- Owner: SEO with Family Matching.

## 19. Spanish offers in US free listings: where they come from (2026-12-06 ~04:35Z, read-only)
- **Merchant Center data sources:** 33 product sources, all "Shopify App API". Two are for feed label US: "US, United States, English" with 8,293 offers and "US, United States, Spanish" with 8,294 offers.
- **Sample Spanish US offer:** teddy-bear siblings sweater, language es, feed label US. It is Approved, shows on free listings and Shopping, and links to the /es/ product page with country=US.
- **Cause:** Shopify Google & YouTube app → Settings → Product feed → Additional settings → "Countries and languages" → **Automatic sync On**. It copies Shopify markets and published languages. The store publishes 21 locales on one shared web presence, so the app sends the group "El Salvador, Mexico, Spain and United States: English, Spanish". The only control on that screen is "Turn off" (switch to manual selection).
- **Not the cause:** no hand-made Merchant Center feed. The US Spanish source is app-made, so deleting it in Merchant Center would be re-created by the sync.
- **Packet:** decision 4 in merchant-decisiones-frank-2026-12-06.md. Switch the app to manual and keep everything except Spanish for the US: 8,294 offers stop, the 8,293 English offers stay. Undo: turn automatic sync back on. Not chosen: removing Spanish from the US market in Shopify Markets (the web presence is shared, so MX, ES and SV would lose Spanish).
- **Not read:** status split of all 8,294 Spanish offers (only the sample); free-listing clicks for es vs en offers.

### 16a addendum: calendar confounder for the Dec 13 reads (Siblings, 2026-12-06)
- The US Christmas order-by date is about Dec 8. After it, the store tells US shoppers "Dec 17–24, may arrive after Christmas", so carts on Christmas items are expected to fall after Dec 8 whatever the reorder does.
- For the siblings reorder on Dec 13, compare the cart change of Christmas sweaters in siblings-matching-outfits (moved down) with the change of Christmas sweaters in collections that were not reordered (control). Count only the gap between the two as the reorder's effect. Split the after window at Dec 8 (Dec 6–8 before the cutoff, Dec 9–12 after).

### 19b. Cost of decision 4, status split, other countries (2026-12-06 ~04:45Z, read-only; GSC web search, last 28 days to Dec 4)
**Status of the Spanish US offers** (Merchant Center Products, filter feed label US + language es): 8,295 offers. 0 are Not approved and 0 Under review, so all are Approved. The source page said 8,294; the extra one is likely a Google-found offer.

**US traffic on /es/ pages (GSC, country USA, page contains /es/):**
| Scope | Clicks | Impressions |
|---|---|---|
| All web results on /es/ pages | 19 | 1.73K |
| ↳ Spanish-language queries (449 of 560 queries, classified by Spanish words) | 13 | ~1,260 |
| ↳ English-language queries (111) | 6 | ~470 |
| Merchant listings appearance only (what decision 4 touches) | 9 | 55 |
| Product snippets appearance | 2 | 235 |

- **What decision 4 can cost:** at most 9 clicks in 28 days. That's the whole Merchant-listings line on /es/ pages, out of 230 US Merchant-listings clicks. GSC would not split those 9 by query language, because the query table ignores the appearance filter. Once the Spanish offers are gone, Spanish searchers would still see the English offer card.
- **Caveat that matters:** most English-query impressions on /es/ pages are NOT free listings. Examples: "matching sibling christmas outfits" 0/68, "sibling matching christmas outfits" 0/67, "sibling christmas outfits" 0/58. Merchant listings on /es/ total only 55 impressions, while English queries hit /es/ pages ~470 times. Decision 4 removes the Spanish offer cards but does not stop /es/ web pages ranking for English US queries; that part is SEO's (hreflang/canonical).
- This differs from SEO's "76 of 108", which used a different filter. Both show /es/ pages winning English US impressions; only part of it is Merchant.

**Other countries (Merchant listings appearance by page language, GSC, 28 days):**
| Country | Merchant listing clicks / impressions | By page language | Verdict |
|---|---|---|---|
| Mexico | 19 / 132 | es 9/57, en 1/2 | fine: Spanish wins |
| Canada | 78 / 268 | en 18/68, fr 6/18 | fine: French is an official language |
| Switzerland | 10 / 16 | fr 3/6, en 1/3, de 0/1 | fine |
| US | 230 / 1,014 | es 9/55 on /es/ | the only mismatch |

- AU, GB and NZ get English only.
- Minor: Portugal is sent Portuguese (Brazil), not pt-PT. Merchant listings in Portugal ~0, so leave it.
- Page sums per country are partial because GSC hides some rows.
- **Seen in passing:** feed label US with language Arabic has "Not approved" offers from the crawled-site source (www.dresslikemommy.com, "found by Google"), not from the app. Not counted and not acted on.

### 16a addendum: daddy-baby-bestie heart tee/onesie cover (Daddy & Me, 2026-12-06)
- **Change:** new cover at 04:50:48Z, father holding baby, full length, 1200x2133. All 14 variants now link to it; before, they all pointed at the sleeping-baby studio image. Every variant's feed image_link changes along with the parent image. item_group_id is unchanged, so the Pinterest grouping rule still holds (shared parent, shared featured image).
- **Merchant check, next unit:** the 14 offers show the new image_link and none lands in "Image" issues or "Under review". Allow 1-3 days for the image re-crawl.
- **Before/after window:** read Dec 13 / Merchant Dec 14 with the others.
- **navy-raglan-siblings-matching-sweatshirts (Siblings, CEO order):** new hero at 04:52:31Z, a winter snowy-path photo replacing the autumn one (now #2). All 7 sizes link to it; collection card position #4. Same checks as above: Merchant image_link updated with no image issues (next unit), read on Dec 13 / Dec 14. This is a new listing from Dec 5-6, so its "before" window is short; compare against the other new sibling sweaters, not against its own history.

## 20. Week 11-29 → 12-05: checkouts that did not finish, cart-losing landing pages, repeat buyers (2026-12-06 ~05:15Z, read-only)

### 20a. The 17 search checkouts that did not finish
Shopify sessions with the human-only search filter: 28 reached checkout, 11 completed.

**By country and device:**
| Country / device | Reached checkout | Completed | Did not finish |
|---|---|---|---|
| US mobile | 9 | 4 | 5 |
| Australia mobile | 4 | 1 | 3 |
| Canada desktop | 3 | 1 | 2 |
| US desktop | 2 | 1 | 1 |
| Mexico, Greece (mobile), Czechia (desktop) | 3 | 0 | 3 |
| Brazil, Ukraine, Uzbekistan (mobile; we can't sell there) | 3 | 0 | 3 |
| NL, BE, DE, Canada mobile | 4 | 4 | 0 |

- **How far they got:** Shopify records an abandoned checkout only once contact details are typed. This week had 8 abandoned checkouts across all sources, and all 8 also had an address entered (shipping step or later). So at least 9 of the 17 left the first checkout screen without typing anything. Payment vs shipping step can't be told apart from the API.
- **One likely duplicate:** 1 of the 8 has the same product and total as a completed order 16 minutes earlier.
- **Basket value:**
  | | Count | Median | Mean | ≥ $130 |
  |---|---|---|---|---|
  | Abandoned after typing an address | 8 | $136 | $130 | 5 |
  | All orders this week (all sources) | 30 | $97 | $109 | 9 |
- **What the 8 abandoned baskets were:** big family sets of 3-5 pieces (Christmas pajamas ×3, reindeer/Nordic sweaters ×2, a family shirt set), plus one maternity gown, one tropical shirt pair and one striped tee set. Two were US shoppers checking out in Spanish.
- **Recommendation:** the leak is large multi-person Christmas baskets leaving after they see the shipping/total screen; the US checkout shows "Dec 17–24, may arrive after Christmas". For Calidad: on a US phone, add a 4-person sweater set to the cart and check that the delivery line is visible in the cart before checkout, so the date isn't a surprise at the last step. No price or checkout change proposed.

### 20b. The 5 landing pages that lose the most carts (human search, outside Nordic Yoke; carts → reached checkout)
| # | Landing page | Carts → checkout | Lost | Who |
|---|---|---|---|---|
| 1 | / (home) | 7 → 1 | 6 | US desktop 2, US/CA/DE/HR mobile 1 each |
| 2 | /ro/collections/matching-family-christmas-outfits | 5 → 0 | 5 | Romania mobile 3, desktop 1, a UK visitor 1 |
| 3 | /ro/collections/family-pajamas | 4 → 0 | 4 | Romania mobile 2, desktop 2 |
| 4 | /products/navy-cable-crew-daddy-and-me-sweaters | 4 → 1 | 3 | US mobile 3 (0 checkouts), US desktop 1 (1 checkout); plus Poland /pl 2 → 0 |
| 5 | /products/red-plaid-family-matching-tops | 3 → 0 | 3 | US mobile 2, CA mobile 1 (tie: /fr home, Canada mobile 3 → 0) |

- **Pattern:** Romania is the biggest. Across all /ro pages this week, Romanian visitors made about 12 carts and 0 checkouts. For Calidad sweep 12: on a Romanian phone (/ro, RON), add to cart and open checkout to the first screen only (no order), and check currency, shipping and the delivery line.

### 20c. Repeat buyers, last 60 days (Oct 7 → Dec 5, ShopifyQL sales by new/returning)
- 133 orders: 125 new ($13,285 gross), **8 returning ($554, 6% of orders)**.
- Returning orders by product type: sweaters 4 (family 2, generic 1, mommy & me 1), family pajamas 2, family sets 2.
- All 30 orders of the last week were from first-time customers.
- **Scoreboard line:** "Repeat buyers 60d: 8 of 133 orders (6%), mostly sweaters/pajamas; last 7 days 0 of 30."

## 21. What visitors put in the cart on the two /ro Christmas collections and the US home page (GA4, Nov 29 → Dec 5, read-only)
- **Source:** GA4 Ecommerce purchases (item name), filtered by "Landing page + query string" (contains the /ro path; exactly "/" with country United States).
- **Scope:** these counts are items added to cart (not sessions) from all traffic sources, not only organic search, so they are larger than the Shopify search-only session counts in 20b.

| Landing page | Items added | Christmas-only | All-winter | Other |
|---|---|---|---|---|
| /ro/collections/matching-family-christmas-outfits | 14 | 12 confirmed: red jacquard reindeer Christmas sweater 6, navy/white reindeer-row Christmas sweater 5, reindeer-and-lights Christmas pajamas 1 | 1: Nordic Yoke crewneck | 1 not identified (in table rows 9-11, which are all Christmas pajama titles) |
| /ro/collections/family-pajamas | 6 | 6: "Joyful Merry Blessed" pajamas 3, blue-plaid reindeer pajamas 2, snowy-village stripe pajamas 1 | 0 | 0; the non-Christmas pajamas viewed (autumn bunny, ladybug, dinosaur, rainbow hearts) got 0 adds |
| / (US home) | 9 | 0 (the Nordic heart reindeer sweater and Christmas knit hats were viewed, 0 adds) | 2: Navy Cable Crew Daddy & Me sweaters | 7: palm-tree beach set 2, swimsuits 3 (color-block, leopard, red tropical), D&M tropical swim trunks 1, pleated tulle maternity gown 1 |

**Reading:**
- **Romania:** visitors wanted Christmas pieces (18 of 20 adds confirmed Christmas, 1 all-winter, 1 not identified) and saw the "24–31 Dec, may arrive after Christmas" line. Showing all-winter designs first on /ro Christmas pages would put the 1-of-20 type on top. That may hold some visitors, but the demand there is specifically Christmas, so expect a small effect.
- **US home:** what got carted from the home page is mostly summer/swim and vacation sets (6 of 9), plus winter Daddy & Me sweaters. Christmas-only got 0 adds. A home-page reorder should keep the winter sweaters and the swim/vacation row visible rather than push Christmas-only pieces.

## 22. Couples size changes in the feed, Valentine collection baseline, image watch (2026-12-06 ~05:25Z, read-only)

### 22a. Couples sweaters: new Man L and women's XL/3XL (Shopify side, read by Admin API)
| Product | New variants (created, UTC) | Variant photo | Product-level Google fields |
|---|---|---|---|
| nordic-yoke-couples-sweaters | Man L / Cream, Man L / Gray (04:31:41Z) | matching colour photo (Cream → cream image, Gray → gray image) | gender unisex, age_group adult, condition new; category Sweaters |
| red-heart-couples-sweaters | Man L / Cream (04:31:05Z); Woman XL, Woman 3XL (05:24:05Z) | the single Cream photo | same |
| nordic-half-zip-couples-sweaters | Man L / Dark Red (04:31:23Z); Woman XL, Woman 3XL (05:24:28Z) | the single Dark Red photo | same |

- **What Google will get:**
  - Size: the Size option value ("Man L", "Woman 3XL").
  - Gender: unisex for every variant. The app sends the product-level gender; variants have no own gender metafield.
  - item_group_id: shopify_US_<product id>, unchanged, so the Pinterest grouping rule holds.
- **Disapproval risk:** none expected. unisex + adult + a free-text size is valid. Weak spot: "Man L" sent as size with gender unisex is less precise than male/female per variant. It's a relevance point, not an approval one, and the same as the existing sizes.
- **Copy mismatch for Couples (not Merchant):**
  - The meta description (global.description_tag) still says "Woman S–2XL, Man S–XL" on red-heart and nordic-half-zip, which now go to Woman 4XL.
  - The Shopify size attribute (shopify.size) lists 5 sizes.
- **Merchant read (~05:30Z, US English offers):** all 8 new variants are **Approved** with Needs attention (0), each updated 3-8 minutes after creation. Nothing would be disapproved.
  | Offer | Size received | Gender | Colour received |
  |---|---|---|---|
  | nordic-yoke Man L | Man L | Unisex | Cream / Gray |
  | red-heart Man L, Woman XL, Woman 3XL | as named | Unisex | Cream |
  | nordic-half-zip Man L, Woman XL, Woman 3XL | as named | Unisex | Red (Shopify says "Dark Red"; Google shows Red) |
  - Item group: the offer IDs follow shopify_US_<product id>_<variant id>, so the group is the shared parent; item_group_id isn't shown on the detail page and wasn't read per item.

### 22b. Valentine collection (valentines-day-matching-outfits-1, 67 products, manual sort): baseline for the Maternity move
- **Order read at ~05:25Z** (collection updatedAt 05:24:44Z):
  - Positions 23 and 24 hold tiered-ruffle-tulle-off-shoulder-maternity-gown and dotted-tulle-off-shoulder-maternity-gown. Maternity confirmed the move at 05:24:43Z (from 42 → 23 and 43 → 24; the old 23/24, red-striped-cuff D&M and cable-knit heart family sweaters, are now 25/26). Before window = up to 05:24:43Z; after window from then to the 12-20 re-measure.
  - Other maternity gowns sit at positions 44-48 and 57-62.
  - Positions 1-22: Valentine sweaters, sweatshirts and cardigans (family, mommy & me, daddy & me) plus 3 mommy & me sets.
- **Landing sessions, 14 days (Nov 22 → Dec 5, humans, Shopify):** 1 session (search), 0 carts. As a landing page the collection has almost no traffic yet, so the 12-20 re-measure must use in-site views (GA4 item list views/clicks from this collection), not landing sessions.
- **GA4 baseline, Nov 22 → Dec 5, all sources** (GA4 has no item-list-name dimension here, so "clicks to product" = product views whose page referrer is the collection):
  - Collection page views: 7 (6 English, 1 /he), 4 users.
  - Product views from the collection: 3, one each of Family Matching Sweatshirts, Matching Family Tops and Matching Family Sweaters.
  - Maternity gowns: 0 views, 0 carts.
  - Carts from the collection: 0.
- **Re-measure 12-20:** same two GA4 views for Dec 6 → Dec 19, gown product views with the collection as referrer. At this volume, anything under ~20 collection views is inconclusive. Report counts, not rates.

### 22c. Image-change watch
| Product | Change (UTC) | What changed | Check |
|---|---|---|---|
| daddy-baby-bestie-heart tee/onesie | 04:50:48Z | cover + all 14 variants re-linked | Merchant image_link updated, no image issue |
| navy-raglan-siblings-matching-sweatshirts | 04:52:31Z | hero + 7 variants re-linked | same |

### 19c. Correction to 19b (agreed with SEO, 2026-12-06)
- **Evidence (SEO):**
  - In the US /es/ page breakdown, 240 of the top 250 URLs carry utm_content=sag_organic: 1,190 of 1.33K impressions, all 16 clicks.
  - Plain /es URLs: 37 impressions, 0 clicks.
  - The teddy-bear /es feed URL: 103 impressions, position 1.2, 0 clicks; 34 of those impressions are from "matching sibling christmas outfits".
  - Site-wide, GSC labels only 401 of 6.67K sag_organic impressions as "Merchant listings".
- **Conclusion:** the appearance label is a partial subset. My 19b statement that the English-query /es impressions are "mostly NOT free listings" was wrong: they come from the Merchant feed, because sag_organic is added only by the Google & YouTube channel's offer link.
- **New cost ceiling of decision 4:** up to 16 clicks / ~1.2K impressions per 28 days, mostly from Spanish queries.
- **Benefit:** it removes the Spanish feed result from English queries. Replacement by the English offer is EXPECTED; re-measure 28 days after the switch.
- Frank's decision 4 text is updated accordingly.

### 16a addendum: family-tops collection reordered shirt-first (Family Matching, 2026-12-06T05:27:48Z)
- New first 5: blue-stripe shirts, minimalist-heart tees, red-stripe tops, red-heart raglan, denim button-ups. Then heart sweatshirts and tees; the Christmas knit sweaters now start at #16. Collection order only; nothing that feeds Google changed.
- Confounder: SEO is retitling the page "Matching Family Shirts" (time to log when it lands). This pairs with the section 18 shirts cluster (matching family shirts 599 impressions, position 12.1; family matching shirts 314; matching shirts for family 175).
- Before/after read on Dec 13 with the others:
  - Shopify: landing sessions, carts and checkouts on /collections/family-tops (search, humans), before = Nov 29 → Dec 5.
  - GA4: product views with the collection as referrer, by product type (same method as 22b).
  - GSC: the three shirts queries' page, position and CTR from Dec 14.

## 23. Calidad sweep 12, cause 1: winter listings whose sizes link to a non-cover photo (2026-12-06 ~05:45Z, read-only)

**Was the flat lay chosen on purpose?** Yes, for 7 of them, but for a test, not for the feed.
- Autopilot 425 (2026-11-29T23:24Z, receipt ops/organic/receipts/2026-11-29/sweater-variant-photo-425/before.md) moved 5 Christmas sweaters' size links from the flat lay to the family photo: polar-bear, christmas-stocking, string-lights, candy-cane, tree-delivery.
- It deliberately left 7 as flat-lay **controls**: christmas-reindeer, reindeer-row, nordic-heart-reindeer, santa-tree-topper, nordic-reindeer, santa-hat-reindeer, jingle-bells. Measurement was due from 2026-12-06 (CEO item 425b).

**What Google shows today:**
- The Google & YouTube app sends each offer's image_link = the photo linked to that size.
- Read in Merchant on santa-tree-topper (Child 2 Years): Approved, showing, main image = the single-sweater flat lay; the family photos are additional images.
- The same rule applies to the other listings below (not opened one by one).

**425b read now** (Shopify human landing sessions, all sources and languages; before = Nov 16-29, 14 days; after = Nov 30-Dec 5, 6 days):
| Group | Before sessions / carts | After sessions / carts | Cart rate before → after |
|---|---|---|---|
| 5 relinked to family photo | 39 / 5 | 24 / 2 | 12.8% → 8.3% |
| 7 flat-lay controls | 182 / 25 | 138 / 20 | 13.7% → 14.5% |
- No sign that opening sizes on the family photo helps. The numbers are small (2 carts after) and confounded: new covers were added on stocking and candy-cane on Dec 5-6. Flat-lay landings convert at least as well.

**If all sizes linked to photo #1:**
- **Merchant:** every variant's image_link changes. Google re-crawls and re-checks the image; the offer normally keeps serving the old image until the new one is processed (hours to 1-3 days). Disapproval risk is low (covers are 936x1664 or larger, no overlays), but not zero in the peak week.
- **Google Shopping image:** changes from a clean single-product flat lay to a lifestyle cover. For apparel either is allowed; flat lays are often the clearer Shopping thumbnail.
- **Pinterest:**
  - The Path-B unified feed already uses one image_link per parent group (readback: 0 parents with multiple image_link), so it is unaffected.
  - Rows from the Shopify Pinterest app follow the variant photo. Relinking would make those rows show the parent's cover, which is the cleaner match to the parent-featured image rule.
  - item_group_id does not change.

**Per listing (red-plaid tops skipped):**
| Listing | Size-linked photo now | Recommendation |
|---|---|---|
| christmas-reindeer | #4 flat lay (425 control) | Leave |
| reindeer-row | #2 flat lay (control) | Leave |
| nordic-heart-reindeer | #4 flat lay (control; cover changed today) | Leave |
| santa-tree-topper | #2 flat lay (control) | Leave |
| nordic-reindeer | #5 product shot (control) | Leave |
| santa-hat-reindeer | #3 hanging sweaters by the tree (control) | Leave |
| jingle-bells | #5 flat lay (control) | Leave |
| christmas-stocking | #2 old family photo (425 treated; new cover added at #1) | Leave; relink to #1 after Dec 25 only for tidiness |
| candy-cane-reindeer | #2 old family photo (425 treated; new cover at #1) | Same |
| burgundy-ruffle M&M | #2 mom & daughter lifestyle | Leave (already a lifestyle photo) |
| red-heart-raglan | #2 family photo; cover #1 is the tee | Leave (#2 is arguably the better Google image) |
| polar-adventure M&M pajamas | #3 folded flat lay | Relink after Dec 25 (sleepwear hold, low traffic) |
| cable-horse family tops | #5 flat sweater | Relink after Dec 25 if wanted (winter, not Christmas) |

**Recommendation:**
- Relink none now. The data doesn't show a gain, Google already shows a clean product image, and a 13-listing image change in the Christmas week adds re-processing risk.
- Re-read 425b on Dec 26 with 4 weeks of data before any store-wide rule.

### 16a addendum: red-plaid-family-matching-tops sold out (Family Matching, 2026-12-06T05:29:36Z)
- Stock went to 0 on all 22 variants at 05:29:36Z (source delisted). The product stays ACTIVE with policy DENY. At 05:30:20Z it moved from #1 to last in thanksgiving-family-outfits.
- **Effect on reads:** the red-plaid before/after in 16/16a ends at 05:29:36Z. Readings after that measure a sold-out item, not demand. Drop it from the Dec 13/14 comparisons, and from the US-phone cart-leak list.
- **Merchant check (next unit):** the 22 US offers should show availability "out of stock" with no "Mismatched availability" issue. Out-of-stock offers stop showing in free listings, which is expected.

## 24. Valentine demand: last season vs now, top 10 gaps (read-only, 2026-12-06 ~05:50Z)
Sources: Search Console (web, all countries) with query regex `valentin|heart|love|couple|pink|red |february|he and she|his and her`; free listings via the Merchant-listings search-appearance filter; Shopify Admin reads (collections, product status); live page meta read in Chrome. GA4 not re-read: the 14-day Valentine collection baseline is in §22 (7 views, 0 carts). No writes.

**Read first: last season is a weak benchmark.** Jan 1 – Feb 14 2026, the site barely showed for Valentine terms.
- Queries containing "valentin": 3 impressions, 0 clicks. URLs containing "valentin": 7 impressions (the collection had 5, at position 17.8).
- Free listings site-wide (all products): 141 impressions, 30 clicks. On heart URLs: 5 impressions, 0 clicks.
- The real volume last season was **couples shirts**: 948 impressions on couple/his-and-her queries, 0 clicks, position 68. 624 of those went to /collections/matching-couples-t-shirts (position 60.6) and 318 to /collections/couples (position 83.6).
- By category last season: couples ~948; family (heart/love tees, mostly image search) ~2.2K impressions on heart URLs, mostly the minimalist-heart tee (1,310, position 11) with 5 clicks; mommy & me Valentine 2; siblings, daddy & me and maternity Valentine 0.

**Now (last 28 days, same regex):**
- Couple/his-and-her queries: 258 impressions, 1 click, position 33.2. /collections/couples 209 at 38.3 (was 83.6). Blogs (nl/fr/en couples guides) rank 8–10 on small volume.
- /collections/matching-couples-t-shirts: **0 impressions.** All 15 products are ARCHIVED, so the page shows 0 products and the theme's thin-collection rule (fewer than 3 products) serves `noindex, follow`.
- Valentine queries: about 20 small queries, 1–15 impressions each. The Valentine collection ranks only on /de (position 45). For "valentine s day family matching kids adults" (15 impressions), the page that ranks is the blog `matching-family-valentines-day-photo-outfits` at position 23.6.
- Free listings on heart/couple URLs: 141 impressions, **40 clicks**, position 4.9. Top: rainbow-hearts M&M pajamas, oversized heart-patch sweaters, navy-red heart cardigans, nordic heart reindeer.
- Supply today: 31 active heart products (family tees, sweatshirts and sweaters; M&M cardigans and pajamas; siblings; D&M bestie). Only 6 active couples products, all sweaters. No couples tees, no couples dress-and-shirt sets.

| # | Query cluster | Last season impr / pos | Last 28 d impr / pos | Page that should win | What is missing | Recommendation | Owner |
|---|---|---|---|---|---|---|---|
| 1 | couple shirts / couples shirts / couple shirt | 151 / ~64 | absent | /collections/matching-couples-t-shirts | No page: 15/15 products archived → noindex (no products) | Source 3+ couples tees or sweatshirts with a Valentine heart; the page re-indexes on its own once 3 are live. Otherwise point its menu links to /collections/couples. | Couples (sourcing), CEO |
| 2 | couple t shirts / couples t shirts / couple t shirt / couples t shirt | 97 / ~55–63 | absent | same | same | same as #1 | Couples |
| 3 | matching shirts for couples / matching couple shirts | 85 / ~64 | absent | same | same | same as #1 | Couples |
| 4 | couples matching outfits / matching couple outfits / couple matching outfits | 99 / ~88 | 59 / 37–44 | /collections/couples | Weak rank (page 4); only 6 live couples products, all winter sweaters; no Valentine item at the top | Couples puts red-heart-couples-sweaters first and adds 2–3 Valentine couples items before Jan 1. SEO adds "Valentine's Day" to the couples intro in the theme fallback snippet. | Couples, SEO |
| 5 | matching outfits for couples (+ "online") | 57 / ~88 | 24 / ~50, 1 click | /collections/couples | same as #4 | same as #4 | Couples, SEO |
| 6 | matching clothes for couples / couples matching clothes | 38 / ~85 | 13 / ~38 | /collections/couples | same as #4 | same as #4 | Couples |
| 7 | matching dress and shirt for couples / shirt and dress for couples | 28 / ~74 | absent | none | No product type (his shirt + her dress set) | Couples checks sourcing for a red or heart shirt-plus-dress set. Lower priority than tees. | Couples |
| 8 | his and hers matching t shirts / his and hers outfits | 5 / 75 | 12 / 37 (outfits) | /collections/couples | No tees; the SEO title already says "His and Hers" | Covered by #1 and #4 | Couples |
| 9 | valentine family matching kids adults / family valentines shirts / matching family valentine outfits | 1 / 11 | 16 / 14–23 (blog ranks) | /collections/valentines-day-matching-outfits-1 | Wrong page ranks (blog, position 23.6); the collection itself does not rank in English | SEO: a link from the first screen of the blog to the collection with the anchor "family Valentine's outfits"; collection H1/intro uses "matching family Valentine outfits" (theme fallback snippet). | SEO |
| 10 | mommy and me valentine outfits / pajamas, mom and me valentines pajamas | 2 / 13–58 | 5 / 21–36 | Valentine collection (an M&M section) or rainbow-hearts-mommy-and-me-pajamas | No M&M Valentine landing; the PJ offer already wins free-listing clicks | Mommy & Me puts rainbow-hearts pajamas and the cream-heart cardigans near the top of the Valentine collection; SEO adds a "mommy and me Valentine" line to the intro. | Mommy & Me, SEO |

Outside Valentine, picked up by the regex: "pink and blue shirt" (121 impressions, position 4.2, 0 clicks) → the gradient ombre family tee. It is a gender-reveal intent, not Valentine. "i love family shirts" now ranks at 3.7 (32 impressions), up from 34.5. Neither is a gap.

**My call:** the Valentine lever is couples tees (#1–3). Last season that was the only Valentine-adjacent demand that reached us in volume, and today we have no page for it. Second is getting the Valentine collection to rank in English instead of the blog (#9). Family/M&M heart offers already win free-listing clicks at position ~5, so they need no feed work. **Limits:** our last-season impressions show only where we ranked, not the size of the market. The 16-month GSC window covers that season, but the site was weak then. All numbers are GSC estimates; the regex is broad and "love" also matched Romanian "pulover" queries, which I filtered out.
- **Re-measure:** Jan 10 (first Valentine weeks), same regex, same breakdowns.

## 25. Valentine feed attributes + post-sync checks (read-only, 2026-12-06 ~06:00Z)
- **Heart offers in free listings (28 d):** 141 impressions, 40 clicks. Top 10 by clicks: rainbow-hearts M&M PJ 10, navy-red striped heart cardigans 5, nordic-heart-reindeer 4, nordic-hearts siblings 3, red cable heart-button cardigans 3, oversized heart-patch 3, cream-heart M&M 3, together-heart 2, cable-knit heart pullovers 1, pure-joy hoodies 1. What Google receives for each is in the annex of merchant-valentine-attributes-packet-2026-12-06.md.
- **Findings:** pattern = Solid on every heart knit (from the Shopify colour metaobjects). The cable-knit heart pullovers send colour = Gray on all 64 variants, including Red/White/Purple (product colour metafield lists only Gray; cause unconfirmed). Pure-joy 6-12 months arrives as age Adult (decision 2). Custom labels are Ads-only, so no effect on free listings.
- **Post-sync image_link (Merchant main image read visually):**
  - All Approved, 0 issues: cream-heart M&M (19 min), navy-gingham-bow (20 min), red-cable-cardigan (7 min) and red-lace-bow (7 min) show the snowy-window winter pair. Bestie heart (7 min) shows the dad + baby heart cover. red-heart couples (3 min) and red-diamond couples (14 min) show their couple covers.
  - Close-ups and removed gallery photos are additional images only; not read.
- **Availability:**
  - red-plaid tops (Girl 1-2 Years): Out of stock, Approved, 0 issues, no mismatch.
  - New couples sizes: Approved, In stock, 0 issues. Checked red-heart Woman 3XL, half-zip Woman XL (Red) and nordic-yoke Woman 3XL Gray.
- **Packet for Frank:** merchant-valentine-attributes-packet-2026-12-06.md (A: fix the cable-knit colour; B: pattern=Heart supplemental for 24 products/848 offers; C: clearer colours). Nothing uploaded.
