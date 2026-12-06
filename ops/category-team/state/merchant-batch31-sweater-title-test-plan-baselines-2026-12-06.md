# Merchant batch 31 (2026-12-06, about 18:25–18:45Z): sweater design-first title test, draft pairs, split, baselines

Read-only. No Shopify or Merchant writes.
- Chrome: test profile, used only while the rotation said WAIT. One tab, closed afterwards.
- Shopify: Admin API reads of the SEO fields and size options.
- Decision rule (CEO): option A is the candidate, decided after the 03:30Z read. The English search title is a CEO call case by case, and is never changed on a top-5 page by impressions.

## 1. Draft design-first English pairs (proposal; Family asked to OK or edit)
Limits: title ≤65 with the brand; description ≤155; no stock, speed, review or bestseller words. The facts come from the current descriptions and the live size options.

**Current (read 18:24Z):**

| Listing | Title | Title length | Description length |
|---|---|---|---|
| polar-bear | "Matching Family Christmas Sweaters – Polar Bear \| Dress Like Mommy" | 66 | 130 |
| jingle-bells-santa | "Jingle Bells Santa Family Matching Sweaters, Green \| Dress Like Mommy" | **69** | **156** |
| christmas-stocking | "Matching Family Christmas Sweaters – Stockings \| Dress Like Mommy" | 65 | 128 |
| nordic-reindeer | "Matching Family Christmas Sweaters – Nordic Reindeer \| Dress Like Mommy" | **71** | 137 |

Bold = over the limit.

**Proposed:**

| Listing | Title (length) | Description (length) |
|---|---|---|
| polar-bear | "Polar Bear Matching Family Christmas Sweaters \| Dress Like Mommy" (64) | "Polar bears in Santa hats with a tree and gifts on red family Christmas sweaters. Thick knit in kids sizes 4-12 years and adults S/M to XL/2XL." (143) |
| jingle-bells-santa | "Jingle Bells Santa Family Christmas Sweaters \| Dress Like Mommy" (63) | "A waving Santa and Jingle Bells lettering on green family Christmas sweaters. Acrylic knit for kids 2-7 and adults S-3XL; one size per person." (142) |
| christmas-stocking | "Christmas Stocking Matching Family Sweaters \| Dress Like Mommy" (62) | "Red Christmas stockings and white snowflakes on green family sweaters. Acrylic knit in kids sizes 2-7 years and adults XXS-3XL; one size per person." (148) |
| nordic-reindeer | "Nordic Reindeer Family Christmas Sweaters \| Dress Like Mommy" (60) | "White reindeer across a red chest, framed by navy bands with white snowflakes. Nordic jacquard knit for kids 2-7 and adults XXS-3XL." (139; Family's fact edit, 18:5xZ) |

Family's fact-check (18:5xZ):
- polar, jingle and stocking: OK.
- nordic: description reworded. The reindeer sit on the red chest, and the snowflakes are on the navy bands.
- Family can't write English fields. If the CEO approves, the CEO names the writer, and Family then aligns es/de/fr.

**Size ranges** (from the live options):
- polar-bear: Child 4-5 to 10-12 Years; Adult S/M to XL/2XL.
- jingle-bells-santa: Child 2 to 6-7 Years; Adult S to 3XL.
- christmas-stocking and nordic-reindeer: Child 2 to 6-7 Years; Adult XXS to 3XL.

**Fabric:** nordic-reindeer has 3 fibres in shopify.fabric, so its description says no fibre, under the full-blend rule.

**Undo:** write the "current" text above back.

## 2. Top-5 pages by impressions (SEO's answer, Search Console last 28 days as of 2026-12-06, web, all countries)
1. / — 24,713
2. **/products/jingle-bells-santa-family-matching-sweaters — 6,299 impressions, 9 clicks**
3. Christmas sweaters guide (blog) — 4,079
4. minimalist-heart t-shirt set — 3,801
5. summer outfits (blog) — 2,310

**Result:** jingle-bells-santa is #2, so it is **excluded from any change**. It can still serve as an unchanged control. The other 3 are far outside the top 5: polar-bear isn't in the first 1,000 page rows, stocking's English page isn't listed, and nordic is #435 with 44 impressions.

**Note:** jingle's current title (69) and description (156) stay over the limits; that's accepted, because the top-5 rule wins.

## 3. Baselines (Merchant Analytics → Products; customer country = United States; Traffic = All; product ID contains the listing's ID)
"(+n)" = rows Google reports as "<20" without a number; each adds 1–19 impressions.

**28 days (Nov 8 – Dec 5, 2026):**

| Listing | en-US impressions / clicks | es-US impressions / clicks |
|---|---|---|
| polar-bear | 267 (+10) / 0 | 1,446 (+6) / 2 |
| jingle-bells-santa | 1,104 (+13) / 1 | 347 (+17) / 0 |
| christmas-stocking | 25 (+20) / 0 | 1,731 (+16) / 2 |
| nordic-reindeer | 1,130 (+16) / 3 | 991 (+19) / 1 |

**Last 7 days (Nov 29 – Dec 5, 2026):**

| Listing | en-US impressions / clicks | es-US impressions / clicks |
|---|---|---|
| polar-bear | 164 (+4) / 0 | 432 (+2) / 2 |
| jingle-bells-santa | 350 (+5) / 0 | 237 (+12) / 0 |
| christmas-stocking | 0 (+10) / 0 | 548 (+6) / 0 |
| nordic-reindeer | 266 (+10) / 0 | 267 (+9) / 0 |

**Correction to batch 29:** batch 29 read only the first 50 rows. With 100 rows per page, the es-US 28-day totals are nordic 991 (not 745) and stocking 1,731 (not 1,632). The other figures are unchanged. The conclusion still holds: Spanish carries most of these sweaters' US impressions.

## 4. Split: which 2 change, which 2 are controls (revised after SEO's top-5 answer)
The title change touches only **English** offers, so the pairs are matched on en-US impressions.
- **Change:** nordic-reindeer (en 1,130 in 28 days; 266 in 7 days) and polar-bear (267; 164).
- **Controls:** jingle-bells-santa (1,104; 350; top-5 page, so never changed) and christmas-stocking (25; ~0).
- **Superseded:** the first draft (change jingle + polar) is replaced, because jingle is a top-5 page.
- **Why not my batch-30 idea (polar + stocking):** stocking gets almost no English US impressions, so changing it would measure nothing.
- **Matched pairs:** jingle ↔ nordic (the two high-English listings); polar ↔ stocking (the two low-English ones).
- **Extra control:** each listing's es-US offers keep their Spanish title. A rise in English but not in Spanish on the same listing points at the title, not the season.
- **Read:** 7 days after the write, same filters. Compare en-US impressions, clicks and CTR change, test vs control. Clicks are tiny (0–3 per listing per week), so treat the impression share and the design word showing in Google's Shopping cards as the main signal, with clicks as supporting evidence only.
- **Season caveat:** the 7-day window falls in the last shipping weeks before Christmas, and every sweater rises or falls together then. That is why the controls matter.

## Status
- Proposal only. Nothing written.
- SEO answered: jingle is excluded from change. Pending: Family's OK on the polar and nordic wording.
- The 03:30Z suffix-removal read comes next, and decides whether this goes to the CEO for a yes.
