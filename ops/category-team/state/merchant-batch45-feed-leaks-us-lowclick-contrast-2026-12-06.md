# Merchant batch 45 (2026-12-06, ~20:50–21:30Z): sourcing-text leaks in the feed, US low-click listings, weakest thumbnails

No writes.
- **Shopify:** Admin API reads.
- **Merchant:** read in the Chrome test profile (testhqfinds, verified), while the rotation said WAIT. One tab, closed afterwards.
- **Merchant Reports API:** refused with 403, "insufficient authentication scopes". I didn't re-authorise it; I used the Merchant Analytics page instead.
- **Images:** first images scored in memory from the store's own CDN. No files saved.

## Pick
1. **Leaks: none reached Google.** No action needed.
2. **The US low-click queue is mostly season and price, not listing errors.**
   - **Summer sets in December:** 12 of the 20 are summer or beach sets, which I don't expect to recover before spring. Leave them; no expert time on them now.
   - **Maternity gowns:** the 5 gowns are where effort can move clicks. They are pale, low-contrast studio shots priced at $114–151.
   - Everything else is single listings.
3. **Weakest thumbnails are all maternity.** All 15 are pale gowns on grey studio backgrounds. That makes a maternity thumbnail pass (stronger background or first-image choice) the 12-26 candidate. It falls inside the media freeze, so it doesn't start before 12-26.

## 1. Sourcing-text leaks: what Google received

**Where Google's text comes from:** the offer title and description are the **search title and search description** (meta_title, meta_description) in every language. That's confirmed again today on 2 offers:
- playful-graphic sv (SEK_544800865): description = sv search description, Approved;
- playful-graphic en (US): description = en search description, Approved.

So body text, where both of today's leaks sat, never reaches the feed. The hi listing also has no Hindi feed offer at all.

**What I scanned:**
- **Listings:** all **357 active listings**.
- **Languages:** English plus **all 20 store languages**: 14 with feed offers (cs, da, de, el, es, fi, fr, it, nl, no, pl, pt-BR, ro, sv) and 6 storefront-only (ar, he, hi, ja, ko, ru).
- **Fields:** title, search title, search description and body.
- **Coverage:** every listing has a search title and description in every feed language (0 missing). So no offer falls back to body text.

| Leak kind searched | Feed-facing hits (search title / description) | Body or title hits | Note |
|---|---|---|---|
| Chinese characters outside ja | 0 | 0 | |
| Yuan prices (¥, 元, CNY, RMB, yuan) | 0 | 0 | |
| Marketplace or platform names | 0 | 0 real | 37 Polish «temu» means "this/that" |
| Offer-ID-length numbers (11+ digits) | 0 | 0 | URLs excluded |
| Supplier or vendor words, 20 languages; plus the `supplier-note` rule from `check_listing_claims.py` | 0 | 0 | |
| Cost, margin, profit words | 0 | 0 real | Italian «a coste» = ribbed, French «à l'avance», Romanian «margine» = edge/hem |
| note / source / TODO lines | 0 | 0 real | es/pt «todo» = all. 2 English bodies have shopper-facing "Styling note:" and "Size note:", which are fine |
| Supplier hosts in links | 0 | 0 | |

**Result: 0 leaks in any feed-facing field, and 0 left in any body.** Family's two fixes (sv playful-graphic, hi blue-stripe) were body-only, and neither field type reached Google.

**Correction (~21:37Z): "0 left in any body" was wrong.**
- The scan matched raw text without decoding HTML entities. Some translated bodies store whole sentences as entities (e.g. Greek `&omicron;`), so notes there were invisible to it. Family found one first: an internal fibre note in the Fabric bullets of skyfade, ivory-linen, ocean-dot (el, ru) and picnic-plaid (pl, ru).
- Re-scan, decoded, live: 55 bodies contain entity-encoded text, mostly el/ru summer sets. Further finds, sent to Family: ocean-dot ru Print line says "in the supplied images" (note leak); the ru Print label is «Распечатать» ("print out") on 9 Family sets.
- **The feed result stands:** no search title or search description in any language is entity-encoded, so nothing reached Google.
- Future leak scans must decode entities (`html.unescape`) before matching.

**Not scanned:**
- custom labels (ads-only, not shown to shoppers);
- image alt text.

## 2. US free listings: the 20 non-Christmas listings with the most impressions and a click rate under 0.5%

**Source:** Merchant Analytics, Products, Customer country = United States, last 28 days, all traffic. Ads have been off since 09-28, so this is organic.
- **Impressions** are summed from offer rows with 20 or more impressions. Rows under 20 show "<20" and aren't counted, so impressions are a slight undercount and click rates slightly high.
- **Clicks** are complete: all 436 US offers with a click, 546 clicks.
- **Rows were rolled up to listings by hand.** Titles were matched by hand because about half the rows still carry earlier titles.

**What shoppers see:**
- **Title:** every row shows the feed title "<search title> | Dress Like Mommy <variant>". Google's US card may rewrite it; that's NOT READ (no US Shopping view this batch).
- **Price:** the sale price shown on the offer; compare-at prices are not listed here.

**New observation:** US shoppers are also shown **Spanish-language offers** (Christmas pajamas and sweaters with es titles). The es source isn't only Mexico and El Salvador.

| # | Listing (owner) | US impr. | Clicks | Rate | First image (thumbnail) | Price | Likely cause (one line) |
|---|---|---|---|---|---|---|---|
| 1 | ivory-stripe-cargo set (Family) | 5,845 | 1 | 0.02% | family of 4, ivory stripes and cargo shorts, sunny terrace | $19.99–29.99 | Summer outfit in December |
| 2 | skyfade set (Family) | 3,910 | 0 | 0% | family on a beach, purple ombre | $21.99–41.99 | Beach look in December |
| 3 | fresh-blue-plaid set (Family) | 2,908 | 1 | 0.03% | family at a doorway, blue gingham, shorts | $28.99–31.99 | Summer set out of season |
| 4 | scarlet-blossom set (Family) | 2,391 | 0 | 0% | red floral shirt and dresses, stone street | $23.99–31.99 | Summer floral out of season |
| 5 | tropical-meadow set (Family) | 1,684 | 0 | 0% | green tropical print, white village | $21.99–27.99 | Summer print out of season |
| 6 | terracotta-tile set (Family) | 1,664 | 0 | 0% | tile print by the sea | $22.99–29.99 | Summer print out of season |
| 7 | deep-v-tiered-ruffle-tulle gown (Maternity) | 1,344 | 1 | 0.07% | red tiered gown, grey studio | $136.99 | Price for a photoshoot gown (unverified against US competitors) |
| 8 | trail-plaid set (Family) | 1,126 | 0 | 0% | tan plaid shirts with cargo shorts | $28.99–31.99 | Shorts in December; plaid fits the season, shorts don't |
| 9 | powder-blue set (Mommy) | 1,002 | 2 | 0.20% | mother and daughter by the sea, flutter tops | $32.99–43.99 | Seaside summer look |
| 10 | bluebell-meadow set (Family) | 869 | 2 | 0.23% | blue floral dresses, street | $23.99–32.99 | Summer floral |
| 11 | little-sheep-meadow pajamas, "Lamb" (Mommy) | 807 | 2 | 0.25% | cream lamb print on a cream sofa | $32.99–35.99 | Pale on pale, low-contrast thumbnail |
| 12 | pleated-ruffle V-neck gown (Maternity) | 756 | 3 | 0.40% | pale blue tulle, grey studio | $139.99 | Price, plus the 4th-weakest thumbnail of 357 |
| 13 | ruffle-tulle V-neck tie-waist gown (Maternity) | 723 | 0 | 0% | pale blue tulle robe, grey studio | $133.99 | Price, plus the 6th-weakest thumbnail |
| 14 | sheer-tulle ruffle-collar gown (Maternity) | 714 | 0 | 0% | fuchsia robe, grey studio | $150.99 | Highest gown price; the colour is strong, so price is the likely cause |
| 15 | ivory-linen set (Family) | 658 | 0 | 0% | ivory vests by the sea | $24.99–27.99 | Summer linen |
| 16 | willow-mist dresses (Mommy) | 628 | 1 | 0.16% | white tie-strap dresses by a lake | $31.99–34.99 | Summer dress |
| 17 | ruffle-slit off-shoulder gown (Maternity) | 620 | 2 | 0.32% | fuchsia off-shoulder, grey studio | $113.99 | Price |
| 18 | embroidered-heart cable-knit sweaters (Family) | 615 | 2 | 0.33% | family of 4 indoors, red and cream knits | $29.99–34.99 | In season, but the everyday knits click at 1.5–2.6%. Material is blank on Google, and the title is generic. **Worth an expert look** |
| 19 | charcoal-leopard-lace pajamas (Mommy) | 587 | 1 | 0.17% | dark charcoal pajamas on a dark bed | $34.99–39.99 | Dark on dark: the print and lace collar vanish at thumbnail size |
| 20 | sky-blue set (Family) | 573 | 1 | 0.17% | ombre tees and dress, coastal path | $19.99–31.99 | Summer set |

**Queue by owner (my pick first):**
- **Maternity (5 gowns, #7, 12, 13, 14, 17):** the most fixable block.
  - Price review goes to Frank's January price review. It's a price, so it's Frank's decision, not an expert's.
  - The first-image pass waits until after 12-26.
  - Strongest evidence: ruffled-tulle off-shoulder has the same grey studio but is darker and more saturated, and clicks at about 1% (11 of 1,123).
- **Family (#18 embroidered-heart sweaters):** the one in-season listing. Needs:
  - the real material from the supplier (already on Family's 1688 list);
  - a check of the title against the everyday knits that click well (nordic yoke at 2.1%).
- **Mommy (#11 lamb pajamas, #19 charcoal-leopard pajamas):** both need a first image with more contrast; that waits until after 12-26.
- **Summer sets (12 listings):** no action. Re-check in March, when the season turns.

## 3. For the 12-26 list: the 15 weakest first-image thumbnails

**Method:**
- Every active listing's first image was scaled to 240 px and scored by luminance contrast (RMS); the median of all 357 is 0.215.
- Strongly coloured images are left out (colourfulness over 0.25). On screen, the fuchsia sheer-tulle gown reads clearly despite a low RMS score.
- I looked at all 15 in a thumbnail grid. All are pastel or nude gowns on light-grey studio backgrounds.

| # | Listing (all Maternity) | Contrast (RMS) |
|---|---|---|
| 1 | ruffle-collar-organza off-shoulder gown | 0.078 |
| 2 | champagne-tulle puff-sleeve bow gown | 0.079 |
| 3 | ruffle-cloud 3D-bodice tulle gown | 0.080 |
| 4 | pleated-ruffle-tulle V-neck gown | 0.089 |
| 5 | one-shoulder rosette cape chiffon gown | 0.089 |
| 6 | ruffle-tulle V-neck tie-waist gown | 0.093 |
| 7 | satin statement puff-sleeve ruffle-train gown | 0.093 |
| 8 | lavender halter mesh gown | 0.096 |
| 9 | rose-hem tulle off-shoulder gown | 0.105 |
| 10 | floral-tulle cape slit gown | 0.108 |
| 11 | ruffle-trim V-neck tiered-train gown | 0.116 |
| 12 | boho lace off-shoulder 2-piece set | 0.116 |
| 13 | ruffled-tulle off-shoulder gown | 0.121 |
| 14 | ivory floral-lace top and tiered-skirt set | 0.121 |
| 15 | feather-trim deep-V robe gown | 0.122 |

**Next weakest outside maternity** (in case the CEO wants the list spread across owners):

| Listing | Owner | Contrast |
|---|---|---|
| white-rosette dresses | Mommy | 0.128 |
| ivory-dot dresses | Mommy | 0.132 |
| polar-adventure pajamas | Mommy | 0.134 |
| coastal-blue-stripe set | Family | 0.134 |
| daddy-baby-bestie tee and onesie | Daddy | 0.135 |

**Caution:** a low thumbnail score is not proof of low clicks.
- #13 (ruffled-tulle off-shoulder) clicks at about 1% in the US.
- The test should be one gown first: an alternative first image with a darker or coloured background. Read US clicks over 14 days before changing more.
- Media changes wait until after 12-26, under the standing freeze.
