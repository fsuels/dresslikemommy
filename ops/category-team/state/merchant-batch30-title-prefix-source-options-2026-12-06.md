# Merchant batch 30 (2026-12-06, about 18:20–18:35Z): where "Dress Like Mommy Adult …" comes from, title shapes, options

Read-only. No Shopify or Merchant writes. Chrome: test profile, used only while the rotation said WAIT. One tab, closed afterwards.

## 1. Source of the prefix: Google's own display title, not what we send
**What Merchant received** (polar-bear, en-US, variant Adult S/M / Red; item page "Product details"):
- Title: **"Matching Family Christmas Sweaters – Polar Bear | Dress Like Mommy Adult S/M / Red"**. That is the Shopify SEO title plus the variant title, appended by the Shopify app.
- Separate attributes:
  - Brand = "Dress Like Mommy"
  - Age group = "Adult (13+ years old)"
  - Gender = Unisex
  - Size = "Adult S/M"
  - Color = Red
- **What we send has no prefix.** The SEO title has "Dress Like Mommy" only as the suffix, and the variant ("Adult S/M / Red") is at the end.

**What Google displays** (Shopping tab, gl=us): **"Dress Like Mommy Adult Matching Family Christmas Sweaters – Polar Bear"**.
- Google has removed our "| Dress Like Mommy" suffix and the variant (size/colour).
- It has put **brand + age group** in front of the title.

**Settings** (Products → Automations, "Product data optimizations"):
- On: Image improvements, Price updates (6.79K optimized), Availability updates, Condition updates.
- Off: Shipping updates.
- **There is no title setting on this page.** There is nothing to switch off for titles.
- Data sources: Shopify App API (Merchant API), one primary source per feed label and language, plus "Found by Google" (crawled, 1,834 products).
- No supplemental source and no rule is in place. Nothing we added creates the prefix.

**Conclusion:** the prefix comes from Google's own display title, assembled from our brand and age_group attributes. It isn't in our data, and it isn't a Merchant setting we can turn off. Confidence: high on "not in our data" (read directly); medium on how Google picks the order (see §2).

## 2. The same prefix doesn't appear everywhere: two shapes, side by side
Read on the Google Shopping tab (gl=us), queries "nordic yoke family matching sweaters" and "rainbow hearts mommy and me pajamas", plus the 4 sweater queries from batch 29.

| Shape | Example on Google (full text in the card) | Listings seen with it |
|---|---|---|
| **A: our title first**, brand + age group at the end | "Matching Family Sweaters – Nordic Knit Dress Like Mommy Child" | nordic-yoke (**top-clicked**, 17 clicks this week), Nordic Half Zip, Cable Horse, Vintage Argyle |
| **B: brand + age group first** | "Dress Like Mommy Adult Matching Family Christmas Sweaters – Polar Bear" | polar-bear, jingle-bells-santa, stocking, nordic-reindeer, navy-reindeer, reindeer-lights |
| **B, cut harder** | "Dress Like Mommy Child Mommy & Me Pajamas" (the design words "Rainbow Hearts" are gone) | rainbow-hearts (top riser, 13 clicks this week) |

**Reading:**
- Google chooses the shape per card.
- On the 6 Christmas sweaters it puts brand + age group first, so the grid shows only "Dress Like Mommy Adult Matching Famil…".
- On the best-clicked sweater the design words still come first ("Matching Family Sweaters – Nordic Kn…").
- rainbow-hearts gets clicks despite shape B. Its photo (pastel rainbow-heart print) carries the design, so the title isn't the only lever.
- I can't see why Google picks A or B. Each card mixes Adult and Child variants. Shape A cards showed "Child"; shape B cards showed "Adult" on the sweaters. That's a pattern, not proof.

## 3. Options to get the design word first without touching the storefront English product title (proposal only; each is a Merchant or SEO write, so Frank decides)

| Option | What it is | What it touches | How it's undone | Notes |
|---|---|---|---|---|
| **A. English SEO title, design first** (Shopify meta_title, e.g. "Polar Bear Family Christmas Sweaters \| Dress Like Mommy") | A team field the experts already edit; the Shopify app sends it as the Google title | Google title for all en offers of the listing; the page's browser/SEO title and Google web-search snippet. **Not** the visible product title on the page. | Write the old SEO title back (it's in this file and git history) | Simplest. Even if Google still puts the brand first, the design word moves up to the 4th–5th word ("Dress Like Mommy Adult Polar Bear Fa…"). The 03:30Z suffix test covers a related change on the same field. |
| **B. Supplemental data source** (Google Sheet/file with `id` + `title` for the chosen offers) | A second source in Merchant that overrides `title` for listed offer IDs | Only the offers listed (one row per variant per feed; ~30 rows per sweater for en-US) | Delete the supplemental source; titles fall back to the Shopify app's on the next update | Precise, but every variant ID must be listed and kept up to date when variants change. Doesn't change the storefront or SEO. |
| **C. Attribute rule on the Shopify App API source** (e.g. "if item group = shopify_US_9473017643105, set title = …", or prepend the design word) | A rule inside Merchant's data-source settings | Matching offers only, in that source/feed label | Delete or turn off the rule | No per-variant list, but rules sit unseen in Merchant, apart from Shopify. Risk that a later team edit in Shopify gets silently overridden. |
| **D. Turn off Google's rewrite** | n/a | n/a | n/a | **Not available.** Automations has no title switch. Google's display title can't be turned off from this account. |

**My pick: A.** It's the field we already manage, it's reversible in one write, and it keeps one source of truth (Shopify). Merchant-side overrides (B, C) would hide the title outside Shopify, where the experts can't see it.
- **Order:** wait for the 03:30Z suffix-removal read.
- **Then:** if Frank agrees, change the en SEO title on 1–2 sweaters first (e.g. polar-bear, stocking) and compare clicks after 7 days against the other two.

## 4. ivory-stripe-cargo readback after Family's writes
- **he/ar/ru Size labels (18:12Z):** no he/ar/ru offers exist in Merchant (batch 29). So no Google effect.
- **pl/ro SEO pair (18:18:37Z)**, read at about 18:22Z on variant Dress / Child 1-2 Years:
  - pl (PLN_544800865): "Rodzinny zestaw w paski ecru z szortami cargo | Dress Like Mommy Sukienka / Dziecko 1-2 lat". **Limited**: the only issue is "Over capacity for Shopping ads (CSS)" in Poland. Updated 2 minutes before the read.
  - ro (RON_544800865): "Set asortat pentru familie cu dungi ivoriu | Dress Like Mommy Rochie / Copil 1-2 ani". **Approved**, 0 issues. Updated 3 minutes before the read.
- **Item group:** unchanged, `shopify_US_7536341024865`; the offer IDs keep the product ID.
- **Side note for Family**, same grammar point Mommy is fixing on cream-heart: the pl size value reads "Dziecko 1-2 **lat**". With a range ending in 2/3/4, Polish uses "lata".
