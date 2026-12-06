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

## Follow-up 2026-12-06 22:49:56–57Z (`writes_el_nl_ko_followup.json`)
- 5 fields, read back 5/5. SEO cleared them and Merchant got before and after notices.
  - el pink-wrap meta_description: English «mommy and me» → «μαμά και κόρη».
  - nl pink-blue-tulle meta_title → «Tulerokken voor mama en dochter» (SEO wording).
  - nl green-botanical-ruffle meta_title → «Botanische jurken voor mama en dochter».
  - ko blue-baroque meta_title (repeated «원피스» removed) + meta_description, sent together. The English source has the same repetition and was not touched (Frank's).

## Calidad fix (§93)
- tie-shoulder ko title: «엄마와 딸» → «엄마와 아이». The body says child, not daughter: the guard had matched a hidden HTML match. Re-audit of every daughter-form row against the visible body text found no other case. `writes_calidad_fix.json`.
