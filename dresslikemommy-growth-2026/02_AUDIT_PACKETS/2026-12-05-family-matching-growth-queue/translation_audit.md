# Translation check, 20 listings (2026-12-05)

Tool: `ops/scripts/audit_shopify_product_translation_completeness.py --handles <the 20>`, 20 locales.
- First pass found 331 issues on 15 products (40 missing, 291 outdated).
- A recheck at about 18:10Z, after the translation helper refreshed the Christmas bodies from 17:56Z, found 199.

What remains:
- **False alarm, 40 slots.** These are the 2 `mm-google-shopping` metafields on minimalist-heart (`condition` = new, `gender` = unisex). They are feed values and must not be translated.
- **Christmas sweater and pajama bodies, 3 to 7 locales each, 8 products.** The helper was rewriting them during the check, and the counts fell from 20 to 3–7. Expected to clear without action; recheck on the next turn.
- **Summer listings, body outdated in 15–20 locales:**
  - cute-dinosaur 7230423236705;
  - tropical colourful-leaf 7227378925665;
  - light-blue halter 7227379023969.
- **Meta description outdated in 18–20 locales:**
  - rainbow overalls 7229128441953;
  - minimalist heart 7230336729185;
  - red-plaid tops 7537367384161.

Not changed this turn: the translation helper is the active writer on these resources, and two writers must not touch the same field. The summer and meta-description rows go to the translation helper / Experto SEO queue. Translated titles and meta titles stay frozen until Calidad passes the current fix.
