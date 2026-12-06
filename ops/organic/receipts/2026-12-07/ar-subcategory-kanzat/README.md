# ar custom.subcategory: "Sweaters" → «كنزات», "Family Sweaters" → «كنزات للعائلة» (single writer: Experto Daddy & Me, by CEO decision 2026-12-07)

**Gates:**
1. Merchant confirmed in writing that no feed reads custom.subcategory; it shows only in the cart drawer.
2. Each owner gives OK for their own rows (list: daddy-ar-subcategory-fix-handles-per-owner-2026-12-07.md in the notes folder).
3. Only the ar translation of that metafield changes.

**Rollback:** a jsonl in ~/.config/dresslikemommy/rollback/, outside the repo.

**Plan:** 91 listings: Family 50, Mommy 32, Daddy 5, Siblings 4.

**This file, part 1:** Daddy 5/5 written and read back. The other owners' rows are appended after each owner's OK.

**Part 2:** Siblings 4/4 and Family 39/39 written after each owner's OK; all read back. writes.json now holds 48 rows (Daddy 5, Siblings 4, Family 39). Mommy 32 wait for the owner's OK.

**Incident (part 2):** Family asked to exclude 11 ARCHIVED listings (hoodies, sweatshirts, not sweaters). The exclusion list did not reach the script (zsh passed it as one argument), so those 11 were written about 23:53Z. All 11 were restored byte-exact to their before values (2 keep a trailing space) by 23:54:59Z and read back; the rollback jsonl holds both the writes and the restores. Listed in excluded-written-and-reverted.json. The script now takes exclusions from a file. Family will fix the English value on those 11 rows.
