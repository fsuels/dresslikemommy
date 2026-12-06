# cream-heart: what the CEO needs to pull from BuckyDrop (asked 2026-12-06)

**Why:**
- cream-heart is the top Mommy & Me seller: 6 orders and 12 units in the scorecard window (vendor-scorecard-2026-12-05.md).
- It is listed since 2024-10-21. No maker is on record; it is from the era of the gone 玺召 knit shop.
- The unit costs in Shopify are flat placeholders, exactly 50% of price: child $12.50, mother $16.50. They are not real costs, and the parcel weights in Shopify are 0. So the real landed cost is unknown, and any real cost above those placeholders puts it over 50%.

**Current prices (Shopify, read 2026-12-06):**

| Size | Sizes | Price | Compare-at | 50% line (landed must be ≤) | 35% net check |
|---|---|---|---|---|---|
| Child | Baby 1-2 Y, Child 2-3 Y … 8-9 Y (8 sizes) | $24.99 | $34.99 | $12.50 | see below |
| Mother | S, M, L, XL, 2XL (5 sizes) | $32.99 | $42.99 | $16.50 | see below |

## Pull list (BuckyDrop, read-only)
Find the past cream-heart orders under Orders, filtered by the product, and open each one. Record one row per order.

1. **Item cost per size, in CNY:** the purchase price BuckyDrop paid the 1688 seller for each size in that order, child sizes and mother sizes separately. Say whether it is per piece, and note any size surcharge on the larger sizes.
2. **Domestic shipping, in CNY:** the seller-to-warehouse charge on the same order.
3. **Parcel weight in kg, as weighed at the warehouse,** and which sizes were inside the parcel. One child + one mother cardigan is the usual order; a weight per piece is best if BuckyDrop shows it.
4. **International freight paid, in USD:** the shipping line actually charged for that parcel. Also record the channel name (e.g. YunExpress US clothing air mail) and the destination country.
5. **Any other fees on the order:** service fee, packing, value-added services, in USD or CNY.
6. **Source status:** is the 1688 product still linked and live in BuckyDrop's product mapping, and what is its current price for the same sizes. That shows whether the cost has moved since the order.
7. **Dates:** when the order was paid and when it shipped from the warehouse, to check the 48 h dispatch.

## Where it goes
- Order numbers, the 1688 link, the shop name and offer ids stay out of the repo. Put them in `~/.config/dresslikemommy/` (source-index.tsv for the offer, a private note for orders).
- In the repo, record only: the maker name, the per-size CNY cost, weight, freight and the computed landed %.

## How I will compute it (once the numbers are in)
- Landed per piece (USD) = (item CNY + domestic CNY share) / 7.11 + freight USD share + fees share.
- Freight and domestic are split across the pieces in the parcel, by weight if per-piece weight is known, otherwise evenly.
- Landed % = landed / price. Gate: ≤ 50%.
- Net % = (price − landed − Shopify fees ≈ 2.9% + $0.30) / price. Gate: ≥ 35%.

**Decisions this unlocks:**
- If landed is over 50%: move the price to the house formula (sale = (CNY cost + domestic) / 7.11 × 4.2, compare-at +$10). That is a price change, so it needs the owner's yes.
- Or find a cheaper maker for the same design: Block A of the 1688 turn list (image search from the listing's own maker photos).
- Also replace the Shopify unit-cost placeholders with the real cost and set the real weight. That is admin data, not customer-facing.
