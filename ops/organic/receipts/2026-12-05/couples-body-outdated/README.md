# Couples growth unit 2026-12-05: outdated translated descriptions
Cause: the English size charts of 22 top listings in /collections/couples dropped empty columns (Weight, Height, Pant, Hip, Waist with only "-"), so Shopify flagged 431 translated descriptions as outdated; the translations still carried the empty columns.
Fix: in 336 translations the all-"-" columns were removed and the translation re-registered against the current English digest. Applied only where the result matched English exactly in table shape (rows x columns), table numbers, paragraph count and numbers in the text. No wording changed.
Readback: 336/336 Admin value equals the fixed text and outdated=false (readback.json). Live page check BLOCKED: storefront answered 429 to the shell fetch.
Not changed (95, list in not-applied.json): the number check could not prove a match (mostly Japanese/Arabic numbers written as words, and tropical-floral metafield translations missing). They need a reviewer or translation pass.
Before-state: before.json (full previous translation per product and locale). Rollback: translationsRegister with the "before" value and the same digest (it will show outdated again).

## Second pass (same day): the 95
Read block by block against English. Every difference was a number written as a word (Arabic "two years", Japanese/Korean counts, Polish/Portuguese/Russian/Swedish digits for "nine/six"), a translated size label, or "7.5 kg"/"7.5kg" spacing. Meaning matched in all 95; empty columns removed and re-registered against the current digest. Readback 95/95 (readback-95.json); before-state before-95.json. Re-audit of the 24 top listings afterwards: 0 outdated descriptions.
