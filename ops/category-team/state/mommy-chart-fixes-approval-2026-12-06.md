# Mommy & Me chart fixes: approval packet (2026-12-06)

Owner: Experto Mommy & Me. Asked for by the CEO. **Nothing below has been changed.** Each item needs an owner yes because it edits English chart text or picker labels on a live listing.

**Source of the faults:** the live Calidad audit at `ops/category-team/state/quality-live-catalogue-audit-2026-12-05.md`, lines 143-147. The values are an Admin readback from 2026-12-06.

**What counts as maker evidence here:** no maker chart image is stored on any of the four listings; I checked all media on each.
- The only maker data on file is what the import kept: the variant SKUs (some carry the maker's original size code) and the measurements already in the chart.
- Where a fix needs maker numbers we don't have, the packet says so. Those numbers come from the 1688 offer on my next 1688 turn; no number is invented.

**After an owner yes, the same process applies to every item:**
1. Save the before-state.
2. Make an English edit that changes labels only (measurements stay byte-identical).
3. Re-register all 20 translations through the label repair.
4. Refresh the picker translations.
5. Run the closeout and read back the live mobile page.
6. Calidad signs.

---

## 1. ring-accent-mommy-and-me-swimsuits (ACTIVE, 11 sessions in 28 days)

**Fault:**
- The description has no size chart at all.
- The child picker labels use "T" codes: Child 2-3T, 3-4T, 4-5T, 6-8T, 8-10T, 10-12T. Our convention is "Child N Years".

**Maker evidence:**
- The SKUs carry the same codes, for example `…-Size:Child 2-3T;Color:Orange;`. So the T labels are the maker's own codes.
- No maker measurements are on file, so no chart can be written yet without inventing numbers.

**Before (picker Size):** `Mother S, Mother M, Mother L, Mother XL, Child 2-3T, Child 3-4T, Child 4-5T, Child 6-8T, Child 8-10T, Child 10-12T`

**After (picker Size), step A, labels only:** `Mother S, Mother M, Mother L, Mother XL, Child 2-3 Years, Child 3-4 Years, Child 4-5 Years, Child 6-8 Years, Child 8-10 Years, Child 10-12 Years`

**Step B, chart (needs maker numbers first):**
- Add a chart with the columns `Size | Height (cm / in) | Weight (kg / lbs) | Bust (cm / in) | Waist (cm / in) | Hips (cm / in)`.
- It gets one row per picker value above, filled only from the maker chart I read on the 1688 offer.
- Until then, the listing keeps its current text.

**My recommendation:** yes to step A now. Step B follows my 1688 turn and comes back as an exact before/after addendum.

## 2. mommy-and-me-french-halter-neck-tiered-dress-white-cotton-silk-sleeveless-a-line-beach-dress (ACTIVE, 0 sessions in 28 days)

**Fault:**
- The picker and the chart use the maker's height codes as size names (90cm … 160cm).
- The adult sizes read "S (Adult Normal Version)" / "S (Adult Extended Version)" instead of "Mother …".
- The chart rows are lowercase ("S (adult normal version)"), so they don't match the picker exactly.

**Maker evidence:**
- The chart itself is from the maker: child lengths 64 → 99 cm and bust 58 → 84 cm, in steps.
- The "Extended" version is the same bust as "Normal" but 5 cm longer, for example S 115 vs 120 cm length.
- The "90cm" codes are the child heights.

**Before (picker):** `90cm, 100cm, 110cm, 120cm, 130cm, 140cm, 150cm, 160cm, S (Adult Normal Version), M (Adult Normal Version), L (Adult Normal Version), S (Adult Extended Version), M (Adult Extended Version), L (Adult Extended Version)`

**After (picker and chart first column, identical):** `Child 1-2 Years, Child 2-3 Years, Child 4 Years, Child 5-6 Years, Child 7-8 Years, Child 9-10 Years, Child 11-12 Years, Child 13-14 Years, Mother S Regular Length, Mother M Regular Length, Mother L Regular Length, Mother S Long Length, Mother M Long Length, Mother L Long Length`

- The child labels use the same top-of-band height mapping the CEO set for lavender tonight: 90 → 1-2, 100 → 2-3, 110 → 4, 120 → 5-6, 130 → 7-8, 140 → 9-10, 150 → 11-12.
- 160 cm extends the series to 13-14. That one is my inference: owner, confirm.

**Chart change:**
- Insert a `Height (cm)` column after `Size`. Child rows get 90 … 160 (the old labels, kept as data). Mother rows stay empty.
- Length and Bust stay untouched.

**My recommendation:** yes. This is the same treatment as lavender, which Calidad already accepted.

## 3. navy-orange-floral-mommy-and-me-dresses (ACTIVE, 4 sessions in 28 days)

**Fault:**
- The picker sells 7 child sizes, but the chart has only 6 child rows. **Girl 6-7 Years has no row**: anyone who buys it gets no measurements.
- The labels also say "Girl" where our convention says "Child".

**Maker evidence:**
- Seven distinct child SKUs exist, from `…034969-01` (5-6) through `…034985-01` (8-9), with 6-7 = `…034970-01`. So the maker sells 7 sizes.
- The chart's six rows step 10 cm in height (80-90 … 130-140) and 5 cm in length (58 … 83). A 6-7 row cannot be slotted in from these numbers alone: the row is missing at the maker-chart level, and it needs the maker chart.

**Before (picker Size, child part):** `Girl 2-3 Years, Girl 3-4 Years, Girl 4-5 Years, Girl 5-6 Years, Girl 6-7 Years, Girl 7-8 Years, Girl 8-9 Years`

**Before (chart child rows):** `Girl 2-3 Years | 58 / 22.8 | 56 / 22.0 | 80-90`, `Girl 3-4 Years | 63 / 24.8 | 60 / 23.6 | 90-100`, `Girl 4-5 Years | 68 / 26.8 | 64 / 25.2 | 100-110`, `Girl 5-6 Years | 73 / 28.7 | 68 / 26.8 | 110-120`, `Girl 7-8 Years | 78 / 30.7 | 72 / 28.3 | 120-130`, `Girl 8-9 Years | 83 / 32.7 | 76 / 29.9 | 130-140`

**After, step A (labels only, picker and chart):** replace "Girl " with "Child " in all 7 picker values and all 6 chart rows. For example, `Girl 2-3 Years` becomes `Child 2-3 Years`. The ages are unchanged here.

**Step B (needs the maker chart):**
- Add the missing `Child 6-7 Years` row with the maker's numbers.
- Re-check every child row's age against its height by the CEO mapping. Today 80-90 is labelled 2-3, where the mapping says 1-2. The ages may be shifted by one row, which is exactly what the maker chart will settle.
- **Interim option if the owner prefers:** set the Girl 6-7 Years variants to 0 inventory until the row exists. That is a stock change, so it needs a separate yes.

**My recommendation:** yes to step A now, and step B after my 1688 turn.

## 4. cow-print-mommy-and-me-swimsuits (ACTIVE, 2 sessions in 28 days)

**Fault:**
- The picker says "Adult S–XL", but the chart says "Mother S–XL", so the picker values are not found in the chart.
- The child labels use lowercase "years".

**Maker evidence:**
- The SKUs carry the maker's codes `Size:Adult S` and `Size:Child 2-3T`.
- The chart's measurements (heights, weights, bust/waist/hips) are already on the listing and stay as they are.

**Before (picker Size):** `Adult S, Adult M, Adult L, Adult XL, Child 2-3 years, Child 4-5 years, Child 6-8 years, Child 8-10 years, Child 10-12 years`

**After (picker Size):** `Mother S, Mother M, Mother L, Mother XL, Child 2-3 Years, Child 4-5 Years, Child 6-8 Years, Child 8-10 Years, Child 10-12 Years`

**Before (chart child labels):** `Child 2-3 years … Child 10-12 years`

**After (chart child labels):** `Child 2-3 Years … Child 10-12 Years`. The Mother rows are already correct and the measurements are untouched.

**My recommendation:** yes. This is a pure label alignment with no maker data needed.

---

**Owner decision needed:** one yes or no per item (1A, 2, 3A, 4). Items 1B and 3B come back after my 1688 turn, with the maker numbers.
