# Daddy & Me image alt scan, 2026-12-06 (REPORT ONLY, nothing written)

CEO order: scan only; no image-field writes before the 12-26 Merchant read. CEO approves the list after that read.

Scope: 48 in-scope Daddy listings (dynamic-duo, Top Dad and cow-print trunks left out), 239 images, 4,780 translated alt texts in 20 languages. Fixed patterns, each checked against the product type (swim / tee+onesie / button-up shirt / knit).

| locale | issue | count | severity |
|---|---|---|---|
| cs | swim=generic (review) | 6 | low (acceptable, optional) |
| da | onesie=jumpsuit | 12 | fix |
| de | onesie=romper (Strampler is a footed romper; Body is right) | 11 | fix |
| nl | button-up=shirt (review) | 16 | low (acceptable, optional) |
| pt-BR | onesie=jumpsuit | 12 | fix |
| pt-BR | swim=briefs | 22 | fix |
| sv | tee=sweater word | 5 | fix |

Total 84 alt texts on 24 listings. Fix-severity: 62; low/optional: 22.

Not found (0 hits): translated slogans, stock wording (i lager / в наличии / auf Lager / på lager / op voorraad / varastossa), ru «плавки», pl «śpioszki/kombinezon», fr «grenouillère», nl «boxpak», sv «sparkdräkt», sv «tröja» on button-up shirts.

Prepared swaps: alt-scan.json, one row per alt (media id, locale, old, swap). Word swaps are: da heldragt → body; de Strampler → Body (Stramplers → Bodys); pt-BR macacão → body and sungas → shorts de banho; sv tröja/tröjor → t-shirt/T-shirts on tees; cs plavky → plavkové šortky (optional); nl shirt → overhemd on button-ups (optional).
pt-BR «sungas» rows flagged needs_agreement_check (all 22): the feminine adjectives after «sungas» must become masculine (e.g. «azuis e amarelas» → «azuis e amarelos»). The whole sentence is rewritten at write time and read before it is written.

Write plan after the CEO yes (post 12-26): translationsRegister on key alt per MediaImage with the current digest; readback; tables/body untouched; Calidad sample of 5.