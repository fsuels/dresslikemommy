# Merchant batch 34 (2026-12-06, before 19:16Z; clock times first written here were estimates, corrected): Mommy summer vs winter (28 days), Daddy growth, Daddy readbacks

Read-only. No Shopify or Merchant writes.
- Chrome: test profile, used only while the rotation said WAIT. One tab, closed afterwards.
- **Source:** Merchant Analytics → Products, last 28 days (Nov 8 – Dec 5), all countries, Traffic = All. Paid ads ended 2026-09-28, so all clicks are organic.
  - Impressions pass: the top 4,000 offers by impressions, down to the "<20" rows.
  - Clicks pass: every offer with ≥1 click (903 offers, 1,092 clicks).
- **Matching offers to listings:** offer titles were matched to listing titles in all locales, with fuzzy matching for older titles. 4 wrong matches were fixed by hand. After that, ~0.1% of clicks stay unmatched.
- **Caveat:** impressions count only offers with ≥20 impressions, so listing totals are lower bounds. Clicks are complete.

## 1. Mommy & Me, last 28 days, by product type

| Type | Listings with data | Impressions | Clicks | Click rate |
|---|---|---|---|---|
| Pajamas (sleepwear hold: no title promotion) | 29 | 21,801 | 156 | 0.72% |
| **Knitwear (sweaters, cardigans)** | 13 | 3,753 | 58 | **1.55%** |
| Dresses and sets (mostly spring/summer) | 60 | 15,295 | 90 | 0.59% |
| Swimwear | 25 | 733 | 26 | n/a (impressions under-counted) |
| **Mommy total** | | 41,582 | 330 | 0.79% |

- **Winter (pajamas + knitwear): 25,554 impressions / 214 clicks.**
- **Warm-weather (dresses, sets, swim): 16,028 impressions / 116 clicks.**

**Reading:**
- Knitwear converts best: about 2.6× the dresses' click rate. But it gets the fewest impressions, because only 11 knit listings are active and 6 of them launched Sep 27–30.
- The dresses still draw 15K impressions at the lowest click rate.

### 10 Mommy winter listings with the most impressions (active)

| Listing | Impressions | Clicks | Click rate | Type |
|---|---|---|---|---|
| peach-sweetheart pajamas | 1,772 | 2 | **0.11%** | pajamas |
| little-sheep-meadow pajamas | 1,768 | 10 | 0.57% | pajamas |
| polar-adventure pajamas | 1,695 | 21 | 1.24% | pajamas |
| blue-gingham-collar pajamas | 1,558 | 13 | 0.83% | pajamas |
| rainbow-hearts pajamas | 1,395 | 16 | 1.15% | pajamas |
| tomato-gingham pajamas | 1,057 | 10 | 0.95% | pajamas |
| charcoal-leopard-lace pajamas | 1,024 | 6 | 0.59% | pajamas |
| fluttering-butterflies pajamas | 981 | 6 | 0.61% | pajamas |
| confetti-dots pajamas | 924 | 12 | 1.30% | pajamas |
| charcoal-cream-collar sweaters | 871 | 8 | 0.92% | knitwear |

**Knitwear on its own** (impressions / clicks / click rate):

| Listing | Impressions | Clicks | Click rate |
|---|---|---|---|
| charcoal-cream-collar | 871 | 8 | 0.92% |
| red-lace-bow | 769 | 5 | 0.65% (lowest knit) |
| burgundy-ruffle | 598 | 9 | 1.51% |
| black-and-white-stripe | 384 | 6 | 1.56% |
| argyle-wool | 309 | 3 | 0.97% |
| red-cable-cardigan | 275 | 6 | 2.18% |
| navy-gingham-bow | 146 | 7 | 4.79% |
| navy-pearl-gingham | 77 | 4 | 5.19% |
| cream-heart | 32 | 5 | 15.6% |
| red-diamond-knit (new 12-05) | <20 per offer | 2 | n/a |
| heart-button cardigan-dress (new 11-26) | <20 per offer | 2 | n/a |
| burgundy-heart-knit (new 12-05) | no data yet | | |

**Note:** argyle-wool and red-diamond-knit are also among the listings where child sizes reach Google as "Adult" (batch 32). The age-group fix that waits for Frank's yes covers them.

### 10 Mommy listings with impressions but 0 clicks (active; title or photo candidates)

| Listing | Impressions | Type | What can change |
|---|---|---|---|
| grape-vineyard pajamas | 680 | pajamas | Photo only, after 12-26 (sleepwear hold) |
| welsh-dinosaur pajamas | 616 | pajamas | Photo only, after 12-26 |
| ivory-dot dresses | 536 | dress | Title/photo; seasonal |
| bird-chirping pajamas | 457 | pajamas | Photo only, after 12-26 |
| eucalyptus-bunny-gauze pajamas | 417 | pajamas | Photo only, after 12-26 |
| ivory-bow-back dresses | 390 | dress | Title/photo; seasonal |
| sunflower maxi dresses | 183 | dress | Summer; leave until spring |
| white-lace dresses | 156 | dress | Seasonal |
| watercolor-stripe maxi dresses | 154 | dress | Summer; leave |
| red-gingham set | 96 | set | Seasonal |

Also near-zero: **peach-sweetheart pajamas**, 1,772 impressions and 2 clicks (0.11%). It's the clearest thumbnail candidate among Mommy pajamas for after 12-26.

## 2. Daddy & Me growth (free listings, Nov 29 – Dec 5 vs Nov 22–28)

**Correction to batch 28/33:** batch 28 counted matching-family-striped-cardigans (8 vs 1 clicks) as Daddy, but it's a Family Matching listing (Family wrote its option values today).
- **Daddy:** 30 vs 15 clicks, **+100%** (not 38 vs 16, +138%).
- **Family:** 175 vs 128.

**Corrected click shares:**

| Team | Share now | Share prior week |
|---|---|---|
| Family | 50.0% | 47.6% |
| Mommy | 28.3% | 36.4% |
| Maternity | 12.3% | 10.0% |
| Daddy | 8.6% | 5.6% |
| Siblings | 0.9% | 0.4% |

**Where Daddy's growth comes from:**

| Listing | Clicks now / before | Offers that took the clicks |
|---|---|---|
| navy-cable-crew sweaters | 7 / 1 | en 6, pl 1 |
| hawaiian 100%-cotton tropical shirts | 4 / 0 | en |
| burgundy-trim-crew sweaters | 3 / 2 | en |
| green-daisy floral button-down shirts | 3 / 0 | en |
| daddysaurus tee | 3 / 0 | sv 2, fr 1 |
| charcoal-layered sweaters | 2 / 2 | en |
| red-striped-cuff sweaters | 2 / 0 | en |
| dynamic-duo swim trunks | 2 / 1 | en |
| tropical cotton shirt (short sleeve) | 2 / 0 | en, fr |
| 7 other shirts and tees | 1 each | en |

- **By product:** sweaters 15 vs 6; shirts and swim 12 vs 4; tees 4 vs 1.
- **By market** (offer title language as the proxy): English offers (US/UK/CA/AU) 31 vs 12, Swedish 2, French 4 vs 1, Polish 1. German fell 0 vs 2.
- **28-day view, Daddy winter sweaters:** navy-cable-crew 441 impressions / 14 clicks (3.2%), burgundy-trim-crew 311 / 13 (4.2%), charcoal-layered 633 / 9 (1.4%), red-cable-crew 451 / 6, red-striped-cuff 228 / 6.
  - **Daddy's sweaters have the best click rates in the store**, but few impressions.
- **Reading:** the growth is the 5 new Daddy & Me sweaters (Sep–Nov) catching English Christmas searches, plus a small off-season tail on cotton shirts. More sweater listings, rather than reworking titles, is the lever.

## 3. Daddy readbacks
- **Colour** (18:43:19Z), en-US, Baby 9-12 months: mr-fix-it is Color **Black** and bestie-heart is Color **White**. Both Approved with 0 issues, updated under a minute before the read.
- **Hindi correction:** big-trouble Baby 9-12 has 33 feed offers in 15 languages (en, es, fr, de, it, pt, nl, pl, ro, sv, da, no, fi, cs, el) and **no hi**. The India/Hindi offers seen in batch 27 are pages Google crawled on its own. **Daddy's Hindi values are storefront-only.** Daddy was told.

## Recommendation
1. **Mommy:**
   - Put the new-listing effort into knitwear (sweaters and cardigans). It has the best click rate (1.55%, up to 5% on the gingham pieces) and too few listings.
   - After 12-26, test a first-photo change on peach-sweetheart pajamas (0.11%). Titles stay untouched under the hold.
   - Leave the summer dresses until spring.
2. **Daddy:** more sweater listings. All 5 current ones click at 1.4–4.2%, and English offers carry the growth.
3. **The age-group fix** (Frank's yes) also helps here: it corrects Mommy's argyle and red-diamond knit and Daddy's two new sweaters.
