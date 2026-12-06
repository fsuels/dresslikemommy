# Mommy & Me night queue, unit 4 (2026-12-05)

**Audit.** I audited the top 25 of the remaining 63 active mommy-and-me listings, ranked by 90-day sessions, carts and orders. The results are in audit-top25.json.
- Every listing has a photo on every variant, no empty alt text, a size chart, and a 9:16 lifestyle first photo.

**Fixed.** Translations had gone outdated after English edits on 9 listings: rainbow-hearts, confetti-dots, blue-gingham-collar, tomato-gingham, charcoal-leopard-lace and red-panda pajamas, the one-shoulder and orange-print swimsuits, and the pink-blue tulle skirts. That covered bodies and two swimsuit meta descriptions.
- **Method:** codex_fill_missing_translations --include-outdated, with tables, numbers, paragraphs and list items checked against the English before registering.
- **Registered:** 202 translations.
- **Readback:** 202/202 current. The checker also flagged 2 Arabic bodies; both use the store's Arabic size label عمر سنتين ("two years", no digit), which is correct.
- **Rollback:** call translationsRegister with the values in before.json.

**Held (fixing them needs an English chart edit, out of scope).** Picker labels with lowercase "years" on the one-shoulder, orange-print and tropical-floral swimsuits.

leads.md holds the five leads for the next 1688 turn.
