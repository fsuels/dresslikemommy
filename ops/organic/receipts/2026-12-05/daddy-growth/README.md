# Daddy & Me growth unit 2026-12-05 (expert daddy-and-me)

Scope: the 64 active products of /collections/daddy-and-me (84 members). Numbers: 30-day landing-page sessions, cart sessions and checkout sessions from ShopifyQL (`FROM sessions ... GROUP BY landing_page_path`), and 30-day orders by product from `FROM sales`. Search Console has no per-product rows for these listings in the repo (the striking-distance list holds only collection and article pages). File: rank-and-audit-before.json.

Audit result (before): every active listing has a size chart table and a photo for each colour, and every listing is in both daddy-and-me and daddy-me. Gaps:
1. Translated descriptions outdated: 5 Daddy and Me knit sweaters (20/20 languages each), 10 dad-son swim trunks (15-20 each), and family sweaters owned by family-matching (not touched).
2. Merchant gender and age_group missing on 44 dad-son shirts, tees and swim trunks.
3. First photo: the pizza t-shirt opened on the dad alone.

Fixes applied (Admin token, readback done):
1. Knit sweater descriptions, 100 translations (5 products x 20 languages). Cause: the English size chart dropped three all-"-" columns (10 to 7); the translations still carried them. The empty columns were removed and the translation re-registered against the current English digest, only where the result matches English exactly in table rows x columns, the number in every cell, the paragraph count and the numbers in the text. No wording changed. Readback: 100/100 outdated=false. Before: translations-before.json. Rollback: translationsRegister with the before value.
2. Merchant attributes on 44 products: mm-google-shopping gender=male, age_group=adult (same values as the live Daddy and Me sweaters). Before: merchant-before.json (all empty). Readback: merchant-readback.json, 44/44. Rollback: metafieldsDelete on those two keys.
3. Pizza t-shirt: the photo of dad with baby, both in the shirt (was position 3), moved to first. Before and after order: media-before.json, media-after.json. Rollback: productReorderMedia back to order_before.

Not changed:
- Swim trunk descriptions (192 translations): the table shape already matches English, so the outdated flag comes from another English edit. These need a real translation pass, which is blocked for me: the only tool (poll_shopify_product_translations.py --force-refresh) also rewrites translated titles and meta titles, which are frozen. The French chart there translates "Length" as "Stature" (garment length shown as body height): a translation error to fix in that pass.
- Prices, titles, English descriptions, theme: untouched.
- Live storefront check: not run (shell storefront fetches answered 429 earlier today for another expert; Admin readback only).
