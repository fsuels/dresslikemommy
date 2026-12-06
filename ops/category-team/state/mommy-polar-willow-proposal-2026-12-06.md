# polar-adventure and willow-mist: phone read against cream-heart (2026-12-06)

Owner: Experto Mommy & Me. Asked for by the CEO after Merchant's add-to-cart table (Nov 8–Dec 5, landing sessions):
- polar: 29 sessions → 1 cart (3.4%)
- willow-mist: 20 sessions → 1 cart (5%)
- store average: 12.2%
- cream-heart is the benchmark: 8 views → 4 carts.

**Nothing below the "Proposals" line has been changed.**

## Phone read (375 px, live 2026-12-06, plus an Admin readback)

| Check | cream-heart | polar-adventure | willow-mist |
|---|---|---|---|
| Hero (#1) | pair in a garden | pair on a bed, full first fold | pair by a lake |
| #2 / #3 | winter pair / flat lay | pair on outdoor steps / flat lay | garden pair / flat lay |
| Price line | Kids from $24.99 · Adults from $32.99 | Kids from $35.99 · Adults from $39.99 | Kids from $31.99 · Adults from $34.99 |
| Size run | Baby 1-2 … Child 8-9, Mother S–2XL | Child 2 … 9-10, Mother S–XL | Child 4 … 12, Mother S–L |
| Picker labels | convention OK | convention OK | convention OK; colour White preselected = hero colour |
| Alt text | OK, 20 languages | OK, 20 languages | OK, 20 languages |
| Related list | Mommy & Me knits | Mommy & Me knits (no pajamas; sleepwear hold respected) | summer Mommy & Me dresses |
| **First line of description** | **"Each size is one cardigan. Choose one for mom and one for your child. Other clothes in the photos are not included."** | starts with fabric bullets; does not say what one size buys | starts with fabric bullets; does not say what one size buys |

**Main difference:** only cream-heart says up front that each size is one garment.
- Polar is a "set", and its photos show two people. A shopper can read "$35.99" as the price for both and be surprised at the second size.
- That fits the drop-off: views but no carts.
- This is my inference. Merchant's numbers cannot isolate it.

**Season:**
- willow-mist is a sleeveless summer sundress. 5% add-to-cart in November/December is mostly season, and no copy change fixes that.
- polar is the right season, but it is pajamas (sleepwear promotion hold: order changes only).

## Proposals (English description; each needs a CEO yes)

**P1 polar-adventure-mommy-and-me-pajamas:** insert one line at the very top of the description. All other text stays byte-identical.
- Before (first line): `<ul>` + `<li><strong>Four-layer breathable cotton gauze:</strong> …`
- After: `<p><strong>Each size is one pajama set (top and pants). Choose one for mom and one for your child.</strong></p>` + the unchanged `<ul>…`
- Evidence for "top and pants": the flat lay shows tops and pants for each size.

**P2 willow-mist-mommy-and-me-dresses:** the same kind of line at the top.
- Before (first line): `<ul>` + `<li><strong>Fabric:</strong> Lightweight woven polyester …`
- After: `<p><strong>Each size is one dress. Choose one for mom and one for your child. The hat and other items in the photos are not included.</strong></p>` + the unchanged `<ul>…`
- The flat lay is styled with a straw hat.

**After a yes, for both:**
1. Save the before-state.
2. Edit only the English.
3. Translate the new line into the 20 locales via codex (ChatGPT app).
4. Re-register the body translations through `repair_product_html_translation`, so the old text is kept and only the new line is added.
5. Run the closeout, then do a live phone readback.
6. Calidad signs.

**Not proposed:**
- **Price:** polar's $35.99 / $39.99 come from the owner's cost formula. A change needs the 1688 cost re-read, so it is not proposed without it.
- **Title:** both titles already match the convention and the season terms.
- **Photos:** Calidad closed the photo queue today. polar and willow-mist were reordered and verified.
