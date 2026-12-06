# Mommy & Me: hi/ko title alignment, ranks 21+ (2026-12-06)

CEO request: align translated titles and search titles with the bodies corrected today, ranks 21 and below, highest traffic first.

- Scope: 54 active non-pajama Mommy & Me listings; hi and ko `title` + `meta_title`; 150 fields.
- Change: literal "Mom and Me" calque replaced with the body's form.
  - hi «माँ और मैं» → «माँ-बेटी» (body says daughter) or «माँ-बच्चे» (body says child or names no daughter).
  - ko «엄마와 나» → «엄마와 딸» or «엄마와 아이», same rule.
  - Nothing else in the strings changed.
- Excluded: pajamas, navy-gingham-bow, pink-resort, argyle, cream-heart, heart-button, navy-pearl-gingham.
- Checks:
  - drift guard against live value
  - meta_title ≤65 with core ≤46
  - readback 150/150 value == new, outdated false
- Approvals and notices:
  - SEO cleared all 54 for hi/ko (no measure).
  - Merchant told before and after.
  - Write window: 2026-12-06T22:46:47Z–22:47:49Z.
- Held: 3 el/nl fields await SEO.
- `writes.json`: before/after per field.
