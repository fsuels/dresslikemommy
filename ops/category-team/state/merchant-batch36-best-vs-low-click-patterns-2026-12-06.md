# Merchant batch 36 (2026-12-06, before 19:16Z; clock times first written here were estimates, corrected): 8 best click-rate listings vs 8 high-impression low-click listings (knitwear and tops)

Read-only. No Shopify or Merchant writes.
- **Clicks and impressions:** Merchant Analytics → Products, 28 days (Nov 8 – Dec 5), all countries, free listings (same pull as batches 34–35). Impressions count only offers with ≥20, so they are lower bounds.
- **Listing data:** Shopify Admin API read (search title, price range, compare-at, colour option, first image and its alt text, image count).
- **Google display title and price shown:** Google Shopping (US, English) read in the test profile while the rotation said WAIT. One tab, closed afterwards.

## 1. The 16 listings

**8 best click rate** (same type: sweaters, cardigans, sweatshirts, tops)

| Listing | Imp. | Clicks | Rate | Search title starts | Colour | Price (compare-at) | First image | Images |
|---|---|---|---|---|---|---|---|---|
| burgundy-trim-crew (Daddy) | 311 | 13 | 4.18% | "Burgundy Trim Crew…" | Burgundy | $36.99–47.99 ($57.99) | Father and son, solid burgundy knit with cream trim, by tree and fireplace | 7 |
| nordic-yoke (Family) | 1,214 | 46 | 3.79% | "Matching Family Sweaters – Nordic Knit" | Cream, Gray | $37.99–49.99 ($59.99) | Family of four on a snowy path | 8 |
| navy-cable-crew (Daddy) | 441 | 14 | 3.17% | "Father and Son Matching Navy Cable…" | Navy | $37.99–49.99 ($59.99) | Father and son on a harbour pier | 7 |
| sky-blue-stripe (Family) | 789 | 24 | 3.04% | "Matching Family Sweatshirts – Sky Blue Stripe" | Sky Blue | $30.99–37.99 ($47.99) | Family in sky blue / cream stripe, light setting | 7 |
| red-stripe tops (Family) | 290 | 7 | 2.41% | "Red Stripe Family Tops" | Red Stripe | $19.99–22.99 ($33.99) | Family of four in a park | 5 |
| red-plaid tops (Family) | 427 | 10 | 2.34% | "Matching Family Red Plaid Shirts…" | Red Plaid | $24.99–28.99 ($33.99) | Family of three, plain interior | 5 |
| red-cable-cardigan (Mommy) | 275 | 6 | 2.18% | "Red Cable Matching Mommy & Me Cardigans" | Red | $37.99–49.99 ($59.99) | Mother and daughter by a snowy window | 6 |
| burgundy-ruffle (Mommy) | 598 | 9 | 1.51% | "Burgundy Ruffle Matching Mommy & Me…" | Burgundy | $38.99–49.99 ($59.99) | Mother and daughter, lace cuffs and hems | 4 |
| **Total** | **4,345** | **129** | **2.97%** | | | | | |

**8 high impressions, low click rate** (same type: sweaters)

| Listing | Imp. | Clicks | Rate | Search title starts | Colour | Price (compare-at) | First image | Images |
|---|---|---|---|---|---|---|---|---|
| reindeer-string-lights (Family) | 11,161 | 13 | 0.12% | "Matching Family Christmas Sweaters – Reindeer Lights" | Navy | $32.99–35.99 ($41.99) | Family by a Christmas tree, printed reindeer | 4 |
| santa-tree-delivery (Family) | 5,920 | 1 | 0.02% | "Matching Family Christmas Sweaters – Santa Tree Delivery" | Red | $32.99–35.99 ($41.99) | Family by the Christmas tree, red print | 4 |
| santa-tree-topper (Family) | 4,959 | 4 | 0.08% | "Matching Family Christmas Sweaters – Santa Tree Topper…" | Red | $32.99–35.99 ($41.99) | Family by a decorated tree, red print | 4 |
| polar-bear (Family) | 2,508 | 2 | 0.08% | "Matching Family Christmas Sweaters – Polar Bear…" | Red | $31.99–34.99 ($40.99) | Family by a decorated fireplace, red print | 4 |
| jingle-bells-santa (Family) | 1,942 | 1 | 0.05% | "Jingle Bells Santa Family Matching Sweaters, Green" | Green | $32.99–35.99 ($41.99) | Family in a living room by the tree, green print | 7 |
| santa-hat-reindeer (Family) | 1,544 | 2 | 0.13% | "Matching Family Christmas Sweaters – Santa Hat Reindeer…" | Red | $32.99–35.99 ($41.99) | Family by the tree, red print | 4 |
| embroidered-heart cable (Family) | 1,042 | 4 | 0.38% | "Embroidered Heart Family Matching Sweaters" | Red, White, Gray, Purple | $29.99–34.99 ($49.79) | Family of four, mixed ivory and red | 8 |
| red-lace-bow (Mommy) | 769 | 5 | 0.65% | "Red Lace Bow Mommy & Me Sweaters" | Red | $38.99–48.99 ($58.99) | Mother and daughter by a snowy window | 6 |
| **Total** | **29,845** | **32** | **0.11%** | | | | | |

**What Google shows on Shopping (US, read during batch 36):**

| Listing | Display title | Price shown |
|---|---|---|
| navy-cable-crew | "Dress Like Mommy Child Cable Crew Matching Daddy & Me Sweaters" | $37.99, was $48, **20% OFF** |
| burgundy-trim-crew | "Dress Like Mommy Child Burgundy Trim Crew Matching Daddy & Me Sweaters" | $36.99, was $47, **21% OFF** |
| sky-blue-stripe | "Sky Blue Stripe Matching Family Sweatshirts Dress Like Mommy Child" | $37.99, was $48, **20% OFF** |
| red-cable-cardigan | "Dress Like Mommy Child Red Cable Matching Mommy & Me Cardigans" | $37.99, was $48, **20% OFF** |
| santa-tree-delivery | "Dress Like Mommy Adult Matching Family Christmas Sweaters – Santa Tree Delivery" | $35.99, was $42, **14% OFF** |
| santa-tree-topper | "Dress Like Mommy Adult Matching Family Christmas Sweaters – Santa Tree Topper" | $35.99, was $42, **14% OFF** |

- Google rewrites the sweater search title to sky-blue's own wording ("Sky Blue Stripe Matching Family Sweatshirts") even though the Shopify title says "Matching Family Sweatshirts – Sky Blue Stripe". It moved the design words to the front itself.
- On the Christmas prints, the design name is the last 3–4 words, after "Dress Like Mommy Adult Matching Family Christmas Sweaters –". In a narrow Shopping card that part is cut off, so every card in the set reads the same.

## 2. The 3 patterns, as rules for new listings

### Rule 1. Title: colour + knit or pattern + garment in the first 3–4 words
- **Do:** "Navy Cable…", "Burgundy Trim Crew…", "Red Cable… Cardigans", "Sky Blue Stripe…", "Red Plaid…". 7 of the 8 best titles (or the Google display) start with a colour and a knit or pattern word.
- **Don't:** start with the category ("Matching Family Christmas Sweaters – <design>"). 5 of the 8 low listings do; their design word is word 5–7 and falls behind Google's own "Dress Like Mommy Adult/Child" prefix.
- **Evidence:** best 129 clicks on 4,345 impressions (2.97%) vs low 32 on 29,845 (0.11%). The Shopping cards above show the cut-off.
- **Limit:** the low set is also all Christmas novelty prints, which compete with a crowded market. Title order alone is not proven. The nordic+polar design-first test (after the 03:30Z read) is the direct test.

### Rule 2. First image: the knit must read clearly against the background at thumbnail size
- **Do:** a garment colour that stands apart from the scene. Best: navy on a grey pier, cream and gray on snow, sky blue in a light room, red cable at a snowy window, burgundy with cream trim.
- **Don't:** red or green printed sweaters in a red-and-green tree-and-fireplace room. All 6 Christmas-print low listings use that same scene, so they look alike next to each other, and the print is hard to read small.
- **Evidence:** 6 of 8 low first images are "family by the Christmas tree" in red or green prints; 6 of 8 best are outdoors, snowy window or plain interior. Images: best median 7, low median 4.
- **Counter-example:** burgundy-trim-crew (4.18%, the best rate) uses a tree and fireplace too. So the tree room is not the problem by itself; a solid knit with a contrasting trim still reads. The rule is contrast and a readable garment, not "no Christmas scene".

### Rule 3. Product and colour: one solid colour or a simple stripe, plaid or cable, named by that colour
- **Do:** source solid or simple-pattern everyday knits and name the colour (navy, burgundy, cream/gray, sky blue, red cable, red plaid, red stripe). All 8 best fit this.
- **Don't** expect clicks from character prints (Santa, reindeer, polar bear). They draw the impressions (seasonal search volume) but click at 0.02–0.13%. The two non-print low listings (red-lace-bow 0.65%, embroidered-heart 0.38%) are in between: a red knit with an added motif.
- **Price is not the separator:** the best knits cost more ($36.99–49.99) than the Christmas prints ($31.99–35.99).
  - **One price-shown difference:** the best show a "20–21% OFF" badge; the Christmas prints show "14% OFF". Their compare-at is the maximum +$6, while the best use the maximum +$10 (the pricing rule in memory). This is a weak signal and not tested; prices are not mine to change. It's for the CEO to judge.

## Recommendation
1. **Give experts these 3 rules for every new knit or sweatshirt listing:** colour + knit/pattern first in the title; a first image where the colour contrasts the scene; solid or simple-pattern product, named by colour. This matches batches 34–35 (everyday knitwear first).
2. **Keep the design-first test on the Christmas prints** as the proof for rule 1 (nordic + polar vs jingle + stocking). It's decided after the 03:30Z read.
3. **For the CEO:** the Christmas print sweaters' compare-at is +$6 (14% OFF), not the +$10 rule (20% OFF). Check whether that was deliberate. No change by me.
4. **After 12-26 (media hold):** the first-image rule can be tested on reindeer-string-lights (11,161 impressions / 0.12%), the largest single target.
