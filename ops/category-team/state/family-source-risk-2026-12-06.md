# Family Matching source and SKU risk (read-only, 2026-12-06, asked by the CEO)

Data: Shopify ACTIVE products with custom.category1 = "Family Matching" (146). Landing-page sessions for the last 90 days (ShopifyQL, top 1,000 landing paths, so the smallest listings may read 0). Units from orders in the last 90 days, cancelled orders excluded (counts only: no order numbers, no customer data). "Source" = a supplier reference in the private index (`~/.config/dresslikemommy/source-index.tsv`, never committed) or a supplier link in the listing file. No links or offer ids in this file.

## 1. No source on record

- **50 of 146** active Family listings: 1919 of 5721 sessions (34%), 44 of 211 units (21%).
- together-heart has its maker offer in the Family Matching private 1688 list (role file, not the index): add it to the index; it is not a lost source.

### No source AND sold in the last 90 days (the real exposure), most units first

| Units 90d | Sessions 90d | Listing | Listed |
|---|---|---|---|
| 12 | 58 | tropical-palm-floral-family-matching-shirt-and-dress-set | 2026-03-07 |
| 7 | 26 | tropical-meadow-family-matching-set | 2026-04-23 |
| 5 | 116 | elegant-matching-family-outfits-light-blue-halter-dresses-casual-t-shirt-set-for-summer | 2024-10-20 |
| 5 | 87 | together-heart-family-matching-sweaters | 2026-09-02 |
| 4 | 58 | blue-tropical-floral-family-matching-beach-dress-and-shirt-set | 2026-03-07 |
| 4 | 32 | sunshine-daisy-family-matching-set | 2026-06-09 |
| 2 | 143 | family-matching-cable-knit-sweaters-heart-embroidered-unisex-pullovers | 2024-12-17 |
| 2 | 66 | tropical-floral-family-matching-shirt-and-dress-outfit-set | 2026-03-07 |
| 2 | 43 | matching-family-striped-cardigans-navy-and-red-heart-embroidery-knit-sweaters-for-mom-dad-and-kids | 2024-10-20 |
| 1 | 39 | gradient-ombre-family-matching-outfits-pink-blue-t-shirts-with-white-shorts-set | 2024-10-27 |

### No source, 0 units, 30+ sessions in 90 days

christmas-knit-family-matching-hats (81), matching-family-beach-outfits-holiday-palm-tree-print-summer-dresses-shorts-set (73), vibrant-rainbow-family-matching-outfits-striped-t-shirts-and-yellow-overalls-set-for-family-outings (58), family-matching-t-shirt-set-with-colorful-heart-brushstroke-design (54), cute-dinosaur-family-matching-t-shirts-what-are-you-doing-hug-design (53), matching-family-minimalist-heart-t-shirt-set-simple-love-design-in-4-colors (51), willow-wildflower-family-matching-set (49), cute-family-matching-cartoon-t-shirts-sun-cloud-plant-design-in-5-colors (43), matching-family-yellow-beach-outfits-summer-vacation-dresses-shorts-set (42), tropical-matching-family-beach-outfits-colorful-leaf-print-summer-dresses-shorts-set (42), love-grows-family-matching-t-shirts-watering-can-plant-design (41), colorful-i-love-family-matching-t-shirts-set-for-the-whole-family (41), matching-family-love-balloon-t-shirt-set-heart-love-design-in-4-colors (36), family-matching-red-cable-knit-cardigans-elegant-heart-button-design (34), beautiful-rainbow-family-matching-t-shirts-colorful-sunshine-design (33), eternal-love-family-matching-t-shirts-colorful-heart-design (33), matching-family-beach-outfits-with-floral-dresses-and-shorts (32), sunset-ombre-family-matching-set (32), family-matching-original-remix-encore-t-shirt-set-fun-family-outfits-for-all-ages (31)

## 2. SKUs shared between different ACTIVE listings

| Listings | Shared SKUs | Units 90d | Source | Risk |
|---|---|---|---|---|
| 4 tropical sets: tropical-floral, tropical-palm-floral, blue-tropical-floral beach set, beach-outfits-with-floral-dresses | the same 18 boy-shirt SKUs in all 4 | 2 / 12 / 4 / 0 | none | If the 4 prints differ, an order can be filled with the wrong shirt. Check the 4 boy-shirt photos against one another first. |
| cable-knit heart pullovers, red cable-knit cardigans, oversized heart-patch sweaters | 31 and 14 SKUs | 2 / 0 / 0 | none | Three different garments share SKUs: an order can be filled with the wrong garment. |
| tropical-meadow set, blue-striped set, white-lace Mommy & Me dresses | 22 (meadow/striped) and 8 (each with white-lace) | 7 / 0 / (Mommy) | none | Two different sets share 22 SKUs, and their prefix (DLM-VCF-...) does not match either design name, so they were probably copied from another listing. 7 meadow units sold with them. |

## 3. Recommendation

1. Shared SKUs first: they can send the wrong item on a live order. Make every listing's SKUs unique (a SKU write, CEO yes + Merchant before/after because SKUs feed Google ids), starting with tropical-meadow (7 units) and tropical-palm-floral (12 units).
2. Sources: for the 10 sold-without-source listings, find each maker in the next 1688 turns by image search of the hero, most units first (tropical-palm-floral, tropical-meadow, light-blue halter set, blue-tropical-floral). Add together-heart to the index now (no 1688 needed).
3. Stock on these listings is a hand-set number and cannot warn when a source dies, so a dead source shows only as a cancelled order.
