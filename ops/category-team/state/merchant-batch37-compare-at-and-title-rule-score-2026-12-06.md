# Merchant batch 37 (2026-12-06, before 19:16Z; clock times first written here were estimates, corrected): compare-at vs the +$10 rule; rule 1 scored on every active knit and sweatshirt

Read-only. No Shopify or Merchant writes.
- **Data:** Shopify Admin API read of all 357 active products (variant price and compare-at, product and SEO titles).
- **Impressions and clicks:** the batch 34 pull (28 days, Nov 8 – Dec 5, all countries, free listings). Impressions count only offers with ≥20, so they are lower bounds.

## 1. Compare-at that is not price + $10

Checked per variant. A listing counts as "ok" only if every variant's compare-at equals its price + $10.

| Team | Active | All +$10 | Below +$10 | Mixed (some +$10) | Above +$10 | Some variants none | No compare-at | Not +$10 |
|---|---|---|---|---|---|---|---|---|
| Family | 146 | 51 | 29 | 34 | 3 | 5 | 24 | **95** |
| Mommy | 112 | 41 | 36 | 4 | 2 | 4 | 25 | **71** |
| Daddy | 51 | 7 | 0 | 1 | 1 | 5 | 37 | **44** |
| Maternity | 31 | 31 | | | | | | 0 |
| Couples | 8 | 8 | | | | | | 0 |
| Siblings | 9 | 9 | | | | | | 0 |
| **Total** | **357** | **147** | **65** | **39** | **6** | **14** | **86** | **210** |

**The 12 Christmas print sweaters (Family): every variant is +$5 or +$6** (christmas-reindeer +$5/+$7). Shopping shows them as "14% OFF".
- reindeer-string-lights, santa-tree-delivery, santa-tree-topper, polar-bear, jingle-bells-santa, santa-hat-reindeer, christmas-stocking, reindeer-row, nordic-reindeer, candy-cane-reindeer, nordic-heart-reindeer, christmas-reindeer.
- santa-and-friends sweatshirts: +$4.83 / +$7.28.

**Where the rest sit:**
- **Below +$10:** mostly the +$5/+$6 batch of late-September listings: Family summer sets and Halloween pajamas, Mommy pajamas (16, under the sleepwear hold) and Mommy summer dresses.
- **Mixed:** mostly Family summer sets and tops at +$5 to +$13. nordic-yoke has a few variants at +$1.36 to +$3.32, and its other variants are +$10.
- **No compare-at at all:** older listings: Daddy cotton shirts and swim trunks (37), Mommy swimsuits (17), Family slogan tees (24). They show no strike-through price at all.
- **All +$10:** Maternity, Couples and Siblings, and the new knitwear (red-cable, burgundy-trim, navy-cable, red-lace-bow and others).

**Read before asking Frank:**
- The batch 36 signal (14% vs 20% OFF) is weak and untested.
- On Google, a strike-through price should be a real earlier selling price. Raising compare-at only to make a bigger badge risks a misleading-price problem and Google's sale-price rules.
- The Christmas sweaters have about 19 selling days left.
- **My pick: no compare-at change for Christmas.** The one question for Frank: "Is price + $10 still the rule for new listings only, with old listings left as they are?" No change by me.

## 2. Rule 1 scored on all 82 active knit, cardigan and sweatshirt listings

- **Scored title:** the SEO/search title. Google shows it (santa-tree-delivery, burgundy-trim, red-cable-cardigan read on Shopping in batch 36), with "| Dress Like Mommy <size / colour>" on the Merchant offer.
- **Pass:** a colour word in the first 3 words and a knit or pattern word in the first 4.
- **Partial:** colour first without a knit word, or pattern first without a colour.
- **Fail:** starts with the category ("Matching Family…", "Brother and Sister…", "Sibling Christmas Outfits…"), or a design or motif with no colour or knit word.

| Score | Listings | Christmas: imp. / clicks / rate | Everyday: imp. / clicks / rate |
|---|---|---|---|
| Pass | 11 | none | 1,031 / 24 / **2.33%** |
| Partial | 17 | none | 5,162 / 64 / 1.24% |
| Fail, starts with category | 42 | 44,409 / 99 / 0.22% | 5,508 / 148 / **2.69%** |
| Fail, motif first | 12 | 5,606 / 18 / 0.32% | 490 / 2 / 0.41% |

### Correction to batch 36 rule 1
- Among everyday knits and sweatshirts, the titles that start with the category click **at least as well** as colour-first titles: 2.69% vs 2.33%. nordic-yoke (3.79%), sky-blue-stripe (3.04%) and navy-cable-crew (3.17%) all start with "Matching Family…" or "Father and Son…".
- Google rewrote sky-blue's display title to put the design first by itself. So the gap in batch 36 is mostly **product type** (Christmas character prints vs everyday knits), not title order.
- **Rule 1 should be downgraded from a rule to a hypothesis:** keep using it on new listings, since it costs nothing, but don't expect it to move clicks alone. The nordic+polar test is the proof; until then, rules 2 and 3 carry the evidence.

### Candidate list for after the nordic+polar test (nothing written)

**A. Christmas prints, starting "Matching Family Christmas Sweaters – <design>"** (12; 44,409 impressions / 99 clicks):

| Listing | Imp. | Clicks | Status |
|---|---|---|---|
| reindeer-string-lights | 11,161 | 13 | in 03:30Z suffix test |
| nordic-reindeer | 6,930 | 9 | the nordic+polar test, change side |
| santa-tree-delivery | 5,920 | 1 | in 03:30Z suffix test |
| santa-tree-topper | 4,959 | 4 | candidate |
| reindeer-row | 2,845 | 15 | candidate |
| candy-cane-reindeer | 2,531 | 7 | candidate |
| polar-bear | 2,508 | 2 | the nordic+polar test, change side |
| christmas-reindeer | 2,392 | 27 | candidate (best Christmas rate, 1.13%; low priority) |
| nordic-heart-reindeer | 1,760 | 11 | candidate |
| christmas-stocking | 1,553 | 7 | test control |
| santa-hat-reindeer | 1,544 | 2 | candidate |
| jingle-bells-santa | 1,942 | 1 | **excluded**: top-5 page and test control; title starts with the design already |

**Timing:** the test reads 7 days after the write. That puts any rollout near Dec 20–22, about 3 selling days before Christmas. **The realistic value is small this season.** Better to learn from it for next year's Christmas listings.

**Siblings Christmas, motif or category first:** teddy-bear 1,134 / 5, nordic-hearts 959 / 6, red-truck 618 / 2. Same timing caveat.

**B. Everyday knits and sweatshirts starting with the category** (30; 5,508 impressions / 148 clicks, already 2.69%). **Low priority:** they click well now.
- Don't touch the top performers: nordic-yoke, sky-blue-stripe, navy-cable-crew.
- If rule 1 is confirmed, the ones worth trying first by impressions are:
  - together-heart 503 / 2
  - red-cable-knit heart cardigans 322 / 1
  - duck-parade 312 / 2
  - good-luck-smile 168 / 1
  - one-big-star 147 / 0
  - moon-and-star 89 / 0
- The Valentine pair (little-heart 151 / 3, red-heart 69 / 4) shouldn't be touched before Valentine traffic is read.

**C. Motif-first everyday titles** (pom-pom-star 490 / 2, hats 953 / 4): low click rate, but the cause is more likely the product than the title.

## Recommendation
1. **Compare-at:** no change for Christmas. One question to Frank: "Is price + $10 still the rule for new listings only, with old listings left as they are?" A one-off raise risks Google's sale-price rules for a weak, untested signal.
2. **Rule 1:** call it a hypothesis, not a rule, until the nordic+polar read. Rules 2 (first-image contrast) and 3 (solid or simple-pattern everyday knits) stay. The best evidence is that everyday knits click 2.3–2.7% whatever the title order, and Christmas prints 0.2–0.3% whatever the title order.
3. **The candidate list** is ready, but the useful window is next year's Christmas listings and the everyday group only if the test is clearly positive.
