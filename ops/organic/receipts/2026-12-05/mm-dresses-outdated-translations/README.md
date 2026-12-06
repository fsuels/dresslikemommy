# Mommy & Me night queue, units 1 and 2 (2026-12-05)

**Ranking.** I ranked the active mommy-and-me listings by 90-day landing sessions, cart sessions and orders, using ShopifyQL `FROM sessions GROUP BY landing_page_path` and `FROM sales GROUP BY product_title`. The result is in rank-90d.json.

**Audit of the top 15 dresses and all 12 knits.**
- Every listing opens on a mother-and-daughter photo that shows the whole garment; I checked the 15 dress heroes on a contact sheet.
- Every variant has a photo, and no alt text is empty.
- Every listing has a size chart.

**Gaps fixed.** Translations had gone outdated because the English text changed after they were written. That covered 6 dresses (bodies on navy-sprig, green-botanical, willow-mist and ocean-bloom; meta titles on willow-mist and ruffle-hem; meta description on floral-smocked) and 10 knits (bodies and meta titles).
- **Tool:** `ops/scripts/codex_fill_missing_translations.py` with `--types Product --keys body_html,meta_title,meta_description --include-outdated` (ChatGPT-app Codex), plus two prompt rules: meta titles keep the local word for "matching", and meta descriptions stay at 155 characters or fewer.
- **Length rule:** where a meta title ran over 70 characters, I dropped " | Dress Like Mommy".
- **Checks before registering:** each body's tables, numbers, paragraphs and list items matched the English, and every meta title had the matching word.
- **Registered:** 140 dress translations and 275 knit translations.
- **Readback:** 415/415 current, 0 outdated. The checker also flagged 7 bodies, and both are expected, not errors:
  - Arabic navy-sprig: the store's size-label repair writes "Child 2 Years" as عمر سنتين ("two years"), with no digit.
  - 6 Japanese knit bodies: Japanese writes English number words as digits ("9サイズ").
- **Rollback:** call translationsRegister with the values in before.json.

**Example.** The old Spanish Green Botanical text said the chart gave shoulder measurements. The English no longer lists them, and the new Spanish text no longer says it.

**Not changed (out of scope: English descriptions).** The picker labels on blue-watercolor ("Child 1 years") and elegant-beige (lowercase "years") match their English chart rows. The lavender listing uses raw codes (100cm…150cm, S/M/L). Relabelling any of them means editing the English chart, so they are held for the CEO.
