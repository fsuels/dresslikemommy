# Mommy & Me source and SKU risk (read-only, 2026-12-06, asked by the CEO)

Data: Shopify ACTIVE products (custom.category1 or tag "Mommy and Me"), product-page sessions for the last 90 days (ShopifyQL), units from orders since 2026-09-07 (counts only, no customer data, no order numbers). "Source" = a supplier link in the private index (`~/.config/dresslikemommy/source-index.tsv`, never committed) or in the listing file. No links or offer ids in this file.

## 1. No source on record
- **82 of 174** active listings: 2032 of 5211 sessions (39%), 72 of 247 units (29%).
- Stock: on **every** listing (with or without a source) the stock is a hand-set number (100 per size, some much higher: cream-chiffon ~4,100 per size, the 2022 swimsuits ~5,000). No listing's stock follows a supplier, so stock cannot warn that a source has died. 0 listings have untracked stock.

### No source AND sold in the last 90 days (the real exposure), most units first
| Units 90d | Sessions 90d | Listing | Listed |
|---|---|---|---|
| 12 | 59 | cream-heart-mommy-and-me-cardigans | 2024-10-21 |
| 6 | 55 | vintage-cottage-floral-mommy-and-me-pajama-set | 2026-04-20 |
| 6 | 37 | autumn-woodland-bunny-mommy-and-me-pajamas | 2026-04-21 |
| 5 | 33 | navy-sprig-mommy-and-me-dresses | 2026-08-31 |
| 4 | 32 | sunshine-daisy-family-matching-set | 2026-06-09 |
| 3 | 16 | blue-paisley-mommy-and-me-swimsuits | 2024-02-07 |
| 3 | 9 | navy-orange-floral-mommy-and-me-dresses | 2024-10-21 |
| 2 | 80 | matching-mom-child-one-shoulder-swimsuit | 2022-01-13 |
| 2 | 42 | black-and-white-stripe-mommy-and-me-sweaters | 2024-10-25 |
| 2 | 40 | polar-adventure-mommy-and-me-pajamas | 2026-04-21 |
| 2 | 33 | little-sheep-meadow-mommy-and-me-pajamas | 2026-04-21 |
| 2 | 33 | pink-resort-ruffle-mommy-and-me-dresses | 2026-06-29 |
| 2 | 31 | blue-watercolor-floral-mommy-and-me-dresses | 2024-10-26 |
| 2 | 29 | cream-chiffon-mommy-and-me-maxi-dresses | 2024-10-21 |
| 2 | 29 | ocean-bloom-mommy-and-me-dresses | 2026-06-29 |
| 2 | 25 | bamboo-garden-panda-cotton-mommy-and-me-pajamas | 2026-04-21 |
| 2 | 23 | eucalyptus-bunny-gauze-mommy-and-me-pajamas | 2026-04-21 |
| 2 | 21 | green-botanical-ruffle-mommy-and-me-dresses | 2026-06-29 |
| 2 | 20 | vibrant-rainbow-maxi-dress-set-for-mom-and-daughter-colorful-summer-matching-outfits | 2024-10-26 |
| 2 | 18 | color-block-mommy-and-me-swimsuits | 2024-02-07 |
| 2 | 17 | lavender-mommy-and-me-floral-applique-sleeveless-ruffle-dress | 2026-03-30 |
| 2 | 11 | watercolor-stripe-mommy-and-me-maxi-dresses | 2024-10-20 |
| 2 | 7 | blue-tie-dye-butterfly-mommy-and-me-dresses | 2026-04-23 |
| 1 | 22 | watercolor-bunny-garden-mommy-and-me-pajamas | 2026-04-21 |

### No source, 0 units, 30+ sessions in 90 days
cute-matching-mom-and-daughter-cartoon-pajama-set-fun-and-cozy-sleepwear (94), ladybug-dots-mommy-and-me-pajamas (73), matching-mommy-me-orange-print-swimsuit (55), ruffle-hem-mommy-and-me-dresses (44), floral-smocked-mommy-and-me-dresses (42), elegant-beige-chiffon-family-matching-dresses-mother-daughter-summer-outfits (40), red-tropical-leaf-mommy-and-me-dresses (37), coral-blossom-mommy-and-me-dresses (34), navy-gingham-bow-mommy-and-me-cardigans (33), meow-star-garden-mommy-and-me-pajamas (33), sunset-ombre-family-matching-set (32), pink-blue-tulle-mommy-and-me-skirts (31), tropical-floral-mommy-and-me-swimsuits (30)

## 2. SKUs shared by different ACTIVE listings (whole store)
- 45 active listings share at least one SKU with another listing, in 13 groups. Nothing was changed: renaming SKUs can break the BuckyDrop links.

| Shared SKUs | Listings |
|---|---|
| 20 | matching-mom-child-one-shoulder-swimsuit, mom-child-matching-two-piece-swimsuit |
| 18 | blue-tropical-floral-family-matching-beach-dress-and-shirt-set, matching-family-beach-outfits-with-floral-dresses-and-shorts, tropical-floral-family-matching-shirt-and-dress-outfit-set, tropical-palm-floral-family-matching-shirt-and-dress-set |
| 17 | family-matching-cable-knit-sweaters-heart-embroidered-unisex-pullovers, family-matching-red-cable-knit-cardigans-elegant-heart-button-design |
| 14 | family-matching-cable-knit-sweaters-heart-embroidered-unisex-pullovers, family-matching-oversized-heart-patch-sweaters-trendy-streetwear-style, family-matching-red-cable-knit-cardigans-elegant-heart-button-design |
| 14 | blue-striped-family-matching-set, tropical-meadow-family-matching-set |
| 10 | matching-mom-child-one-shoulder-swimsuit, matching-mommy-me-sunflower-print-swimsuit |
| 10 | matching-mom-child-one-shoulder-swimsuit, matching-mommy-and-me-hollow-out-bikini |
| 9 | dynamic-duo-father-and-son-matching-swim-trunks-family-beachwear-set, matching-dad-and-son-pink-orange-chevron-swim-trunks |
| 9 | daddy-baby-bestie-heart-matching-t-shirt-onesie-set-adorable-father-and-child-outfit, daddy-baby-matching-daddysaurus-and-babysaurus-t-shirt-set-fun-dinosaur-dad-and-baby-outfit, daddy-me-beer-monster-milk-monster-matching-t-shirt-set, daddy-me-matching-family-t-shirt-set-heartfelt-father-child-bond-outfit, father-and-baby-matching-ctrl-c-ctrl-v-t-shirt-set-copy-and-paste-duo, father-and-baby-matching-pizza-slice-t-shirts-whole-pizza-slice-set, father-baby-matching-big-trouble-and-little-trouble-t-shirt-onesie-set-playful-family-outfit, father-baby-mr-fix-it-mr-broke-it-matching-t-shirt-onesie-set-perfect-gift-for-handy-dads, father-baby-player-1-and-player-2-matching-t-shirt-onesie-set-perfect-gamer-dad-gift, father-child-matching-striped-tie-t-shirt-set-dad-and-baby-toddler-outfits, top-dad-and-top-son-matching-t-shirt-onesie-set-inspired-family-outfit |
| 8 | autumn-woodland-bunny-mommy-and-me-pajamas, bamboo-garden-panda-cotton-mommy-and-me-pajamas, blue-tie-dye-butterfly-mommy-and-me-dresses, eucalyptus-bunny-gauze-mommy-and-me-pajamas, fluttering-butterflies-mommy-and-me-pajamas, good-night-song-of-the-sea-mommy-and-me-pajamas, grape-vineyard-mommy-and-me-pajamas, ladybug-dots-mommy-and-me-pajamas, little-pear-mommy-and-me-pajamas, little-sheep-meadow-mommy-and-me-pajamas, meow-star-garden-mommy-and-me-pajamas, peach-sweetheart-mommy-and-me-pajamas, polar-adventure-mommy-and-me-pajamas, red-panda-mommy-and-me-pajamas, summer-puppies-mommy-and-me-pajamas, vintage-cottage-floral-mommy-and-me-pajama-set, welsh-dinosaur-mommy-and-me-pajamas, white-rosette-mommy-and-me-dresses |
| 8 | blue-striped-family-matching-set, tropical-meadow-family-matching-set, white-lace-mommy-and-me-dresses |
| 2 | autumn-woodland-bunny-mommy-and-me-pajamas, bamboo-garden-panda-cotton-mommy-and-me-pajamas, blue-tie-dye-butterfly-mommy-and-me-dresses, eucalyptus-bunny-gauze-mommy-and-me-pajamas, fluttering-butterflies-mommy-and-me-pajamas, good-night-song-of-the-sea-mommy-and-me-pajamas, grape-vineyard-mommy-and-me-pajamas, ladybug-dots-mommy-and-me-pajamas, little-pear-mommy-and-me-pajamas, little-sheep-meadow-mommy-and-me-pajamas, meow-star-garden-mommy-and-me-pajamas, peach-sweetheart-mommy-and-me-pajamas, polar-adventure-mommy-and-me-pajamas, red-panda-mommy-and-me-pajamas, summer-puppies-mommy-and-me-pajamas, vintage-cottage-floral-mommy-and-me-pajama-set, welsh-dinosaur-mommy-and-me-pajamas |
| 1 | autumn-woodland-bunny-mommy-and-me-pajamas, bamboo-garden-panda-cotton-mommy-and-me-pajamas, eucalyptus-bunny-gauze-mommy-and-me-pajamas, fluttering-butterflies-mommy-and-me-pajamas, good-night-song-of-the-sea-mommy-and-me-pajamas, grape-vineyard-mommy-and-me-pajamas, ladybug-dots-mommy-and-me-pajamas, little-pear-mommy-and-me-pajamas, little-sheep-meadow-mommy-and-me-pajamas, meow-star-garden-mommy-and-me-pajamas, peach-sweetheart-mommy-and-me-pajamas, polar-adventure-mommy-and-me-pajamas, red-panda-mommy-and-me-pajamas, summer-puppies-mommy-and-me-pajamas, vintage-cottage-floral-mommy-and-me-pajama-set, welsh-dinosaur-mommy-and-me-pajamas |

## 3. Source recovery for the 58 with no source and 0 units in 90 days (2026-12-06, read-only)

How: repo search (ops/listings, old Shopify exports and audit packets from 2026-04, private sourcing notes, git history of deleted files) by handle, old title and SKU. Product photos are regenerated, so image names gave nothing. Offer links went to the private index only.

- **Found: 23 of 58.**
  - 21 come from the product's own variant record in the 2026-04 Shopify exports, which still carried the supplier link (the tag leak cleaned up on 2026-04-30). Confidence high that this was the source; whether it is **still live** is unknown (not re-read on 1688).
  - 2 (navy-raglan, burgundy-heart-knit) are the same offer as their Siblings twins already in the index: shop 四喜. Confidence high.
- **Not found: 35 of 58.** 3 of them have a weak lead (one mention in an audit CSV), stored in the index as LEAD ONLY with confidence low.
- No shop names in the old exports, so the shop is "not recorded" except for 四喜.

| Sessions 90d | Listing | Found | Shop | Confidence |
|---|---|---|---|---|
| 94 | cute-matching-mom-and-daughter-cartoon-pajama-set-fun-and-cozy-sleepwear | yes | not recorded | high (old export variant record) |
| 73 | ladybug-dots-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 55 | matching-mommy-me-orange-print-swimsuit | yes | not recorded | high (old export variant record) |
| 44 | ruffle-hem-mommy-and-me-dresses | no | — | — |
| 42 | floral-smocked-mommy-and-me-dresses | no | — | — |
| 40 | elegant-beige-chiffon-family-matching-dresses-mother-daughter-summer-outfits | yes | not recorded | high (old export variant record) |
| 37 | red-tropical-leaf-mommy-and-me-dresses | no | — | — |
| 34 | coral-blossom-mommy-and-me-dresses | no | — | — |
| 33 | navy-gingham-bow-mommy-and-me-cardigans | yes | not recorded | high (old export variant record) |
| 33 | meow-star-garden-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 32 | sunset-ombre-family-matching-set | no | — | — |
| 31 | pink-blue-tulle-mommy-and-me-skirts | no | — | — |
| 30 | tropical-floral-mommy-and-me-swimsuits | no | — | — |
| 28 | pastel-watercolor-mommy-and-me-dresses | no | — | — |
| 27 | chic-mother-daughter-two-piece-swimsuit-family-matching-swimwear-in-vibrant-colors | no | — | — |
| 27 | geometric-print-mommy-and-me-swimsuits | no | — | — |
| 24 | fluttering-butterflies-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 23 | pink-tropical-mommy-and-me-swimsuits | no | not recorded | low lead only |
| 23 | flower-accent-mommy-and-me-swimsuits | no | — | — |
| 23 | chic-mother-daughter-matching-swimsuit-set-with-floral-cover-up-family-beachwear-collection | no | — | — |
| 23 | good-night-song-of-the-sea-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 22 | leopard-ruffle-mommy-and-me-swimsuits | no | — | — |
| 22 | summer-puppies-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 22 | red-panda-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 21 | sunshine-yellow-mommy-and-me-maxi-dresses | no | — | — |
| 21 | peach-sweetheart-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 20 | ring-accent-mommy-and-me-swimsuits | no | — | — |
| 20 | black-floral-mommy-and-me-maxi-dresses | yes | not recorded | high (old export variant record) |
| 19 | mom-child-matching-two-piece-swimsuit | yes | not recorded | high (old export variant record) |
| 19 | matching-mommy-me-sunflower-print-swimsuit | yes | not recorded | high (old export variant record) |
| 19 | blue-baroque-mommy-and-me-swimsuits | no | — | — |
| 19 | pink-halter-mommy-and-me-dresses | yes | not recorded | high (old export variant record) |
| 18 | tie-shoulder-mommy-and-me-swimsuits | no | — | — |
| 17 | red-botanical-mommy-and-me-swimsuits | no | — | — |
| 17 | red-tropical-mommy-and-me-swimsuits | no | — | — |
| 17 | ruffle-top-mommy-and-me-swimsuits | no | — | — |
| 17 | sunflower-mommy-and-me-maxi-dresses | no | — | — |
| 16 | leopard-mesh-mommy-and-me-swimsuits | no | — | — |
| 16 | swirl-print-mommy-and-me-swimsuits | no | — | — |
| 15 | white-rosette-mommy-and-me-dresses | yes | not recorded | high (old export variant record) |
| 14 | animal-ruffle-mommy-and-me-swimsuits | no | — | — |
| 14 | pink-wrap-mommy-and-me-bikini-set | no | — | — |
| 13 | abstract-print-mommy-and-me-swimsuits | no | — | — |
| 13 | blue-bow-mommy-and-me-dresses | yes | not recorded | high (old export variant record) |
| 13 | grape-vineyard-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 12 | tropical-zip-mommy-and-me-swimsuits | no | — | — |
| 12 | pastel-mermaid-mommy-and-me-swimsuits | no | — | — |
| 12 | vibrant-print-mommy-and-me-maxi-dresses | no | — | — |
| 12 | scarlet-ruffle-mommy-and-me-set | no | — | — |
| 11 | mommy-and-me-french-halter-neck-tiered-dress-white-cotton-silk-sleeveless-a-line-beach-dress | no | not recorded | low lead only |
| 10 | matching-mommy-and-me-hollow-out-bikini | yes | not recorded | high (old export variant record) |
| 10 | rainbow-trim-mommy-and-me-swimsuits | no | — | — |
| 9 | bird-chirping-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 8 | welsh-dinosaur-mommy-and-me-pajamas | yes | not recorded | high (old export variant record) |
| 7 | puppy-good-night-mommy-and-me-fleece-pajamas | no | — | — |
| 5 | cow-print-mommy-and-me-swimsuits | no | not recorded | low lead only |
| 1 | navy-raglan-family-matching-sweatshirts | yes | 四喜 | high (same offer as the Siblings twin) |
| 1 | burgundy-heart-knit-mommy-and-me-sweaters | yes | 四喜 | high (same offer as the Siblings twin) |

### Draft proposal (not done)
- Rule from the CEO: untraced AND no visits AND no sales in 90 days.
- **0 listings qualify.** Every untraced listing had at least 5 sessions in 90 days (the lowest: cow-print 5, puppy-good-night 7, rainbow-trim 10).
- Nothing to move to draft under this rule. Optional, if the CEO wants a looser rule later: the untraced 2024-02 swimsuits with under 15 sessions in 90 days (animal-ruffle, abstract-print, tropical-zip, pastel-mermaid, rainbow-trim, cow-print) are out of season with no source. Their stock is hand-set, so an order would have no maker to buy from.
- puppy-good-night (built 2026-12-01, sleepwear hold): its maker is not in the repo or the private notes. The builder should add it to the index.
