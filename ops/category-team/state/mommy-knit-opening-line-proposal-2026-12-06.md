# Mommy & Me winter knits: "Each size is one …" as the opening line (proposal for Frank, 2026-12-06)

Owner: Experto Mommy & Me. Asked for by the CEO. **Nothing has been changed.** English description lines belong to Frank. Readback: Admin, 2026-12-06.

## Why this matters

cream-heart is our best Mommy & Me converter: 8 views → 4 carts. It opens its description with:
> Each size is one cardigan. Choose one for mom and one for your child. Other clothes in the photos are not included.

- The photos show mom and child together, so without that line a shopper can read the price as the price for both.
- navy-gingham-bow and black-and-white-stripe already open the same way.
- The 9 knits below say it only near the size chart, about 75% of the way down. That is never in the phone's first screens. Their current sentence there is: "Each size is one knit sweater; the pants in the photos are not included."
- Whether the line itself causes the higher add-to-cart rate is my inference; the numbers cannot isolate it.

## Proposal: add one line at the very top (everything else stays byte-identical)

The format is the same as cream-heart: `<p><strong>…</strong></p>`, inserted before the existing first `<ul>` or `<p>`.

| # | Listing (handle) | Garment (from photos/title) | Exact line to add at the top |
|---|---|---|---|
| 1 | red-cable-cardigan-mommy-and-me-sweaters | cardigan | Each size is one cardigan. Choose one for mom and one for your child. Other clothes in the photos are not included. |
| 2 | navy-pearl-gingham-mommy-and-me-sweaters | cardigan | Each size is one cardigan. Choose one for mom and one for your child. Other clothes in the photos are not included. |
| 3 | burgundy-ruffle-mommy-and-me-sweaters | cardigan | Each size is one cardigan. Choose one for mom and one for your child. Other clothes in the photos are not included. |
| 4 | argyle-wool-mommy-and-me-cardigans | cardigan | Each size is one cardigan. Choose one for mom and one for your child. Other clothes in the photos are not included. |
| 5 | red-lace-bow-mommy-and-me-sweaters | pullover sweater | Each size is one sweater. Choose one for mom and one for your child. Other clothes in the photos are not included. |
| 6 | charcoal-cream-collar-mommy-and-me-sweaters | pullover sweater | Each size is one sweater. Choose one for mom and one for your child. Other clothes in the photos are not included. |
| 7 | red-diamond-knit-mommy-and-me-sweaters | pullover sweater | Each size is one sweater. Choose one for mom and one for your child. Other clothes in the photos are not included. |
| 8 | burgundy-heart-knit-mommy-and-me-sweaters | pullover sweater | Each size is one sweater. Choose one for mom and one for your child. Other clothes in the photos are not included. |
| 9 | heart-button-mommy-and-me-cardigan-dress-sets | set: cardigan + dress | Each size is one set with a cardigan and a dress. Choose one for mom and one for your child. Other clothes in the photos are not included. |

**Already correct (no change):** cream-heart, navy-gingham-bow, black-and-white-stripe.

**Not included:**
- **navy-sprig-mommy-and-me-dresses** is a summer dress shown with a separate grey cardigan. It is not a winter knit, and whether the cardigan is sold with it needs its own truth check first.
- **Pajamas** are under the sleepwear hold.

## Side notes (no change proposed here)

- On the 4 cardigans (#1–#4), the existing size-chart sentence says "one knit sweater". That is true, since a cardigan is a knit sweater, but if Frank wants it consistent, the same edit can change it to "one knit cardigan".
- black-and-white-stripe still uses "Girl 2-3 years …" in the picker. Our convention is "Child 2-3 Years". That is a label-only fix of the kind the CEO authorized for navy-orange (3A). I'm flagging it for the CEO.

## After Frank's yes (per listing)

1. Save the before-state.
2. Insert the line (English only).
3. Translate the new line into the 20 locales via codex (ChatGPT app).
4. Re-register the body translations, so the existing translated text is kept and only the new line is added.
5. Run the closeout.
6. Do a live phone readback.
7. Calidad signs.
