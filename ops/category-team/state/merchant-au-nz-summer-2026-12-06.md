# Merchant read 2026-12-06 ~19:00Z: summer sets in Australia and New Zealand, carted-but-unsold sets, AU summer search terms

Read-only. No writes anywhere. Sources:
- Shopify Admin: markets, price lists, delivery profile, and ShopifyQL sessions/sales, 90 days.
- Merchant Center (test profile): item pages for US and AU feed labels, data sources, shipping policies, Analytics → Products, 28 days, read in the page with no download.
- Search Console: Australia, 3 months.
- One Google Shopping search. It came back as the US view, so it is not an Australian view.

## 1. Australia and New Zealand

### Australia: summer sets are approved, showing, and get more than their share of clicks
- **Feed.** Australia has its own source: "Shopify App API", feed label AU, English, prices in AUD. All 6 AU offers read are Approved, have 0 issues and list "Countries: Australia": Sky Blue, Sunset Ombre, Coastal Blue Stripe, Ivory Linen and Willow Wildflower, plus Sky Blue Mother S.
- **Free listings in Australia, 28 days.** The account total is 52.19K impressions and 115 clicks (0.22%).
  - The summer sets, counted among the top 500 Australian offers by impressions plus the top 500 by clicks, have at least 2,599 impressions and 22 clicks (0.85%). That is about 4x the Australian average.
  - The summer sets get 19% of Australian free clicks.
  - Per set (impressions / clicks):

    | Set | Impressions | Clicks |
    |---|---|---|
    | Sky Blue | 195 | 7 |
    | Sunlit Floral | 71 | 4 |
    | Rainbow Stripe | 107 | 2 |
    | Fresh Blue Plaid | 318 | 1 |
    | Tropical Meadow | 189 | 1 |
    | Blue Striped | 170 | 1 |
    | Sunshine Daisy | 122 | 1 |
    | Ivory Linen | 76 | 1 |
    | Ivory Stripe Cargo | 61 | 1 |
    | Willow Wildflower | 21 | 1 |
    | Pink Horizon | 155 | 0 |
    | Skyfade | 150 | 0 |
    | Sunset Ombre | 143 | 0 |
    | Trail Plaid | 142 | 0 |
- **Store visits from Australia to summer sets, 90 days (Shopify).**
  - 86 landings, 12 sessions with a cart, 3 reached checkout, **0 orders**.
  - Search-referred: Bluebell Meadow 8 visits / 3 carts, Sky Blue 12 / 2, Sunset Ombre 3 / 2 (1 checkout), Coastal Blue Stripe 2 / 1 (1 checkout), Picnic Plaid 5 / 1 (1 checkout).
  - Australians do buy from the store overall: November had 306 sessions, 42 carts, 10 checkouts and 5 orders (A$561 net).
- **Price.**
  - The Shopify Australia price list is the converted USD price **+20%**, then rounded.
  - Australian sale prices in Google run about A$1.86–1.88 per US$1:

    | Set | US sale price | AU sale price |
    |---|---|---|
    | Coastal Blue Stripe | US$21.99 | A$41 |
    | Ivory Linen | US$24.99 | A$47 |
    | Sky Blue | US$31.99 | A$60 |
    | Sunset Ombre | US$32.99 | A$62 |
    | Willow Wildflower | US$35.99 | A$67 |
  - A true Australian Google Shopping view was **BLOCKED**: Google served the US view (USD sellers) to this browser.
  - The same search in the US view ("family matching outfits summer") showed 31 matching cards: median US$19.99 per piece, middle half US$16.99–25.13, mostly Etsy (17) and PatPat (9).
  - Our US prices are US$21.99–35.99 per piece before the +20%, so in Australia we sit above that range. This goes to Frank's January price review with Mexico. I'm not changing prices.
- **Delivery.**
  - The Merchant AU shipping policy is "free standard shipping, 9–15 days, Australia" (2 entries, both complete).
  - The AU offers also carry A$0 shipping in the feed. The item's shipping calculator notes that Merchant shipping policies don't apply to this product. So the 9–15 days may not be what Google shows; I couldn't confirm the delivery text from a US browser.
  - The store gives no Australian delivery estimate (Australia is outside the store's delivery map, from the earlier shipping read).
  - Shopify shipping is free (Epacket zone includes AU).

### New Zealand: no feed
- **Feed.** None of the 33 Merchant data sources targets New Zealand.
  - In Shopify, NZ sits in the "International" market (USD).
  - That market's Google source (USD_544866401) targets only Mexico and El Salvador, and it shows "Needs update".
  - Merchant has no NZ shipping policy.
  - Shopify does ship to NZ for free (Rest of world).
- **Traffic anyway.** Merchant Analytics still shows NZ at 2.57K impressions and 4 clicks in 28 days, across 139 offers.
  - The top 50 are Christmas pajamas and gowns from other feeds. There is no summer set among them.
  - Shopify shows 0 New Zealand search visits to summer sets in 90 days.
- **What's missing for NZ:**
  1. A Google feed targeting NZ: add NZ to the Google & YouTube app markets, or the International source's countries.
  2. An NZ shipping policy in Merchant.
  3. Optionally a local price.

  Each is a Google/Merchant write and needs Frank's yes. It's worth little: NZ is about 5% of Australia's impressions.

## 2. Summer sets with the most carts and no order (90 days, all countries)
Picked by sessions with a cart and 0 orders:

| Set | Visits | Carts | Checkouts |
|---|---|---|---|
| Sky Blue | 46 | 5 | 0 |
| Sunset Ombre | 34 (incl. /es) | 4 | 1 |
| Coastal Blue Stripe | 30 | 3 | 2 |
| Ivory Linen | 58 | 3 | 0 |
| Willow Wildflower | 49 | 2 | 1 |

Picnic Plaid and Pink Horizon tie with Willow on carts (2 carts, 1 checkout each).

All 5 are **Approved with 0 issues in both the US and AU feeds**, and in stock. Age group is right on every variant read: Toddler on child sizes, Adult on Mother.

| Set | Color sent | Pattern | Material | Note |
|---|---|---|---|---|
| Sky Blue | blue/white | Solid | — missing | |
| Sunset Ombre | Pink/Blue/Green | — missing | — missing | |
| Coastal Blue Stripe | blue/white | — missing (it's a stripe) | — missing | |
| Ivory Linen | green/white | — missing | — missing | The set is called "Ivory" and its pattern metafield says "Solid Ivory", but its Shopify colour list is Green + White. Worth a photo check by Family Matching. |
| Willow Wildflower | **— missing** | — missing | — missing | No colour list in Shopify at all |

**Reading.**
- Nothing in the feed blocks these sets.
- The gaps (colour on Willow; pattern and material on all 5) cost filter and attribute matches, not approval.
- Fabric is set in Shopify on Tropical Meadow and Bluebell Meadow, but not on these 5.
- The drop happens after the cart: 7 of these 17 carts reached checkout. That points to checkout cost or shipping time, not the listing. Shopify doesn't show why a checkout was abandoned.

## 3. Australian summer searches (Search Console, Australia, 3 months)
- Queries containing "summer": 15 queries, 324 impressions, 5 clicks.

  | Query | Impressions | Clicks |
  |---|---|---|
  | matching family christmas outfits summer | 256 | 4 |
  | matching family summer outfits | 16 | 0 |
  | matching summer outfits | 12 | 0 |
  | summer matching outfits | 11 | 0 |
  | matching family outfits summer | 10 | 0 |
  | family matching summer outfits | 4 | 1 |
- The same period's Australian head terms:

  | Query | Impressions | Clicks |
  |---|---|---|
  | family matching outfits | 845 | 11 |
  | matching family outfits | 653 | 7 |
  | mum and daughter matching outfits | 102 | 4 |
  | matching family outfits australia | 50 | 2 |
- Australia totals for the period: 315 clicks and 13.6K impressions.

## Recommendation
1. **Australia = Christmas in summer.** The Australian summer search is really a Christmas search: 256 of 324 summer impressions are "matching family christmas outfits summer". SEO should treat it as one unit for Australian summer Christmas (summer sets + Christmas, "mum" spelling).
2. **Fill colour and material on the summer sets** (Family Matching, Shopify product data). Willow first, then fabric on all 34, then pattern for these 5 (packet D). It's cheap, and these are the sets with clicks and carts.
3. **Australia's +20% price list** joins Mexico in Frank's January price review. List only.
4. **New Zealand:** hold. It needs a feed, a shipping policy and Frank's yes, and the audience is small. Revisit if Australia converts.
