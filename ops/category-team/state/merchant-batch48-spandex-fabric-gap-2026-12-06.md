# Merchant batch 48 (2026-12-06, ~21:00Z): spandex is missing from the fabric list

Read-only (Shopify Admin reads plus the batch 45 text snapshot). No writes.

## Pick
**The store's fabric list has no Spandex (elastane) entry**, so no listing can send the full blend to Google when the real fabric contains spandex.
- **Fix:** add one fabric entry, Spandex, then each owner adds it to their own listings. Adding the entry changes nothing by itself.
- **Gate:** it's a store write that ends up in Google's Material field, so it's a CEO/Frank decision. I did not write it.
- **Couples' new draft double-heart-couples-sweatshirts** (95% cotton / 5% spandex) should get Cotton + Spandex **before** the CEO activates it.

## Fabric entries that exist now (10)
Polyester, Cotton, Denim, Faux leather, Silk, Viscose, Acrylic, Modal, Nylon, Wool. There is no Spandex, Elastane or Lycra.

## Active listings whose English body names spandex but whose fabric field leaves it out (13)
| Owner | Listing | Fabric field now | Body says |
|---|---|---|---|
| Family | double-heart-family-matching-sweatshirts | Cotton | 95% cotton, 5% spandex |
| Family | pumpkin-ghost-family-matching-pajamas | Polyester | 95% polyester, 5% spandex |
| Family | sunshine-stripe-family-matching-tops | Cotton | 95% cotton, 5% spandex |
| Mommy | matching-mom-child-one-shoulder-swimsuit | Nylon | 82% nylon, 18% spandex |
| Mommy | matching-mommy-and-me-hollow-out-bikini | Nylon | 82% nylon, 18% spandex |
| Mommy | matching-mommy-me-orange-print-swimsuit | Polyester | polyester and spandex |
| Mommy | matching-mommy-me-sunflower-print-swimsuit | Polyester | polyester and spandex |
| Mommy | mom-child-matching-two-piece-swimsuit | Nylon | nylon and spandex |
| Mommy | chic-mother-daughter…floral-cover-up swimsuit set | Nylon | nylon and spandex blend |
| Mommy | flower-accent-mommy-and-me-swimsuits | Nylon | nylon and spandex blend |
| Mommy | ring-accent-mommy-and-me-swimsuits | Nylon | nylon and spandex blend |
| Mommy | tie-shoulder-mommy-and-me-swimsuits | Nylon | nylon and spandex blend |
| Siblings | cozy-fleece-siblings-matching-pajamas | Polyester | fleece with 7% spandex |

**Caution:** the body is the evidence here only because the owners wrote these blends from the supplier's composition line. Each owner should still confirm the blend at the source before adding Spandex, under the full-blend rule.

**Order:** the Couples draft first, before activation; then the 3 Family listings (2 are in season: double-heart, pumpkin-ghost is past season); the 9 swimsuits can wait for spring.

**Readback after a write:** one en-US offer should show Material "cotton/spandex" (or similar), Approved, no new issue.

## CEO decision (~21:04Z)
- **Yes** to one Spandex fabric entry. Couples creates it while building its draft and sends me BEFORE and AFTER.
- Family double-heart sweatshirts: Cotton + Spandex only after Family confirms the blend from its sourced record.
- The 9 swimsuits wait for spring. The 2 pajama listings (pumpkin-ghost, cozy-fleece) stay untouched under the sleepwear hold.
- My readback: one en-US offer after the first **active** listing changes (Material shows spandex; Approved; no new issue).

## Couples AFTER (~21:01Z), my readback
- New fabric entry **Spandex**, ID 675423944801, linked to Lycra (TaxonomyValue/1007), which is the closest value Shopify has. The fabric list now has 11 entries.
- Draft double-heart-couples-sweatshirts: fabric = Cotton + Spandex, status DRAFT. Not in the feed.
- Open question for the first live read: does Google show Material as "spandex" (our label) or "lycra" (the linked value)?
