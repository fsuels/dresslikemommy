# Mommy & Me: sweep of outdated product translations (2026-12-06)

**Scope.** All 112 active mommy-and-me listings. I collected every body, meta title and meta description that Shopify flags as outdated: 43 fields on 34 listings, mostly swimsuits and summer dresses, 799 locale strings in all.

**Method.** codex_fill_missing_translations --include-outdated (ChatGPT-app Codex), with the matching-word rule for meta titles and a 155-character cap on meta descriptions.
- Where a meta title ran over 70 characters, I dropped " | Dress Like Mommy" (166 strings).
- Before registering, I checked every body's tables, numbers, paragraphs and list items against the English, and every meta title for the matching word: 0 problems.

**Result.**
- **Registered:** 799 translations.
- **Readback:** 799/799 current, 0 outdated. The checker also flagged 4 Arabic bodies; all four use the store's Arabic size label عمر سنتين ("two years", no digit), which is correct.
- **Rollback:** call translationsRegister with the values in before.json.
