# Maternity: robe/gown word swaps waiting for approval (prepared 2026-12-06)

Owner: Experto Maternity. Source: live storefront `/<locale>/products/<handle>.js` alt texts (each listing's own images only) and Admin translations, read 2026-12-06.

**Status:** nothing in this file has been applied.
- Image alts wait for the 12-26 Merchant image read (CEO rule: no image-field writes before then; the feather robe's alts also wait for its new photos).
- pl and ro alts also wait for the 12-20 pl/ro read.

**Rule:** change only the garment word. Keep every other word, colour and scene in the alt.

**Already done:**
- Feather robe page title and body in pl/it/da/no/fi/cs (5ebe3a8).
- Feather robe body in de/fr/sv/ru/el/he/nl (a30a418 and the commit that adds this file).

## 1. Feather robe: translated product title (H1) and search title still say house robe (needs CEO yes; not an image field)

Fixing a locale means writing its title, search title and search description together, keeping 65/155 characters.

| Locale | Now | Proposed word |
|---|---|---|
| de | Umstandskleid im Morgenmantelstil … | Cape-Umstandskleid … |
| fr | Robe de grossesse façon peignoir … | Robe-cape de grossesse … |
| sv | Gravidklänning i morgonrocksstil … | Gravid-capeklänning … |
| ru | Платье-халат для беременных … | Платье-накидка для беременных … |
| el | Φόρεμα εγκυμοσύνης σε στυλ ρόμπας … | Φόρεμα-κάπα εγκυμοσύνης … |
| he | שמלת היריון בסגנון חלוק … | שמלת גלימה להיריון … |
| nl | Zwangerschapsjurk in kamerjasstijl … | Cape-zwangerschapsjurk … |

Kept: es «estilo bata» (normal Spanish photo-robe term), pt-BR «estilo robe», and the ar/hi/ja/ko robe loanwords. These follow the English «robe-style gown».

## 2. Image alts, after 12-26 (and after 12-20 for pl/ro)

### A. Feather robe (feather-trim-deep-v-maternity-robe-gown): house-robe word becomes a cape word

| Locale | Alts | Exact swaps |
|---|---|---|
| pl | 10 | suknia-szlafrok → suknia-peleryna; sukni-szlafroku → sukni-pelerynie; Suknia-szlafrok → Suknia-peleryna; sukni w stylu szlafroka → sukni-peleryny |
| it | 10 | abito vestaglia / Abito vestaglia / dell'abito vestaglia → abito a mantella / Abito a mantella / dell'abito a mantella |
| cs | 10 | šatech-županu → šatech v plášťovém střihu; šaty-župan / Šaty-župan → šaty v plášťovém střihu / Šaty v plášťovém střihu; šatů ve stylu županu → šatů v plášťovém střihu (matches the body since 2026-12-06 d53df24; «s pláštěm» read as a separate cape) |
| ro | 10 | rochie-halat / Rochie-halat / rochia-halat → rochie-pelerină / Rochie-pelerină / rochia-pelerină |
| fr | 10 | robe peignoir / robe-peignoir / Robe peignoir → robe-cape / Robe-cape; «de grossesse peignoir» → «-cape de grossesse» (check each sentence) |
| sv | 10 | klänning i morgonrocksmodell / i morgonrocksstil → capeklänning |
| ru | 10 | платье-халат / Платье-халат / платье-халате / платья-халата → платье-накидка / Платье-накидка / платье-накидке / платья-накидки |
| el | 10 | τύπου ρόμπας → τύπου κάπας; φορέματος-ρόμπας → φορέματος-κάπας |
| he | 10 | שמלת חלוק / בשמלת חלוק → שמלת גלימה / בשמלת גלימה; החלוק → הגלימה |
| no | 1 | kjolen i morgenkåpestil → kjolen i kappestil (matches the body since 2026-12-06 ccfd9ad; «kåpekjole» reads as a coat dress) |
| fi | 1 | aamutakkimallisesta mekosta → viittamallisesta mekosta |

Kept: es «bata vestido», and the hi/ja/ko/ar robe loanwords.

### B. Off-shoulder robe gown (off-shoulder-sheer-tiered-ruffle-maternity-robe-gown)

The English says «robe gown»; only the house-robe words change.

| Locale | Alts | Exact swaps |
|---|---|---|
| fr | 5 | robe peignoir / robe-peignoir / Robe-peignoir / «grossesse peignoir» → robe-cape (check each sentence) |
| fi | 2 | aamutakkimallisessa raskausmekossa → viittamallisessa raskausmekossa; aamutakkimallinen tyllinen → viittamallinen tyllinen |

### C. Sheer-tulle collar gown (3 colour alts) and tie-waist gown (1 colour alt): the English source is wrong first

- The English alts say «sheer tulle maternity robe gown», but neither listing is a robe. That is an English fix, so it goes to Frank's list.
- After Frank fixes the English, the translations follow: pl tiulowym szlafroku, it in vestaglia, cs tylovém županu, ro în halat, ru фатиновом халате, el τούλινη ρόμπα, he בחלוק, es con bata de, hi ट्यूल रोब, ja チュールローブドレス, ko 튤 로브. Each becomes that language's plain word for gown or dress, 4 alts per locale.

### D. ja/ko «ガウン / 가운» on gown alts (25 listings, about 100 alts per locale)

- Same reasoning as the approved sheer-tulle title fix (cddf77e): ko 가운 reads first as bathrobe or hospital gown, and the ja gown titles already say ドレス.
- ja swaps: マタニティガウン → マタニティドレス; チュールガウン → チュールドレス; オーガンジーガウン → オーガンジードレス; サテンガウン → サテンドレス; ケープガウン → ケープドレス; …のガウン → …のドレス.
- ko swaps: 만삭 가운 → 만삭 드레스; 튤/오간자/새틴/메쉬/케이프/피시테일/오프숄더/러플 가운 → … 드레스; colour + 가운 → colour + 드레스.
- Keep the ball-gown terms ボールガウン and 볼 가운.

### E. sv bare «i lager» in alts (reads as "in stock"; same fix as the text, 2026-12-06)

- 17 alts on 4 maternity listings: deep-v-tiered-ruffle-tulle 8, off-shoulder-sheer-tiered-ruffle 6, ruffle-trim-v-neck-tiered-train 2, tiered-tulle-sweetheart-sheer-waist 1.
- Swap: a bare « i lager» becomes « i flera lager». Leave «i lager av» and «lager på lager».

## How to apply (when approved)

1. Re-scan the alts with the same storefront read.
2. Swap by exact string with count assertions; send nothing else.
3. Read back and check live in a sample of 5 per locale.
4. Send the sample to Calidad.
5. Tell Merchant the change time, because image alts feed Shopping.
