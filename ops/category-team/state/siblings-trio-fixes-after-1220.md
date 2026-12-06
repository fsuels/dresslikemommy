# Christmas trio: fixes to apply AFTER the 2026-12-20 SEO readout (read-only list, 2026-12-06)
Listings: teddy-bear, red-truck, nordic-hearts siblings Christmas sweaters. CEO: nothing written before the readout; a write refused on 2026-12-06 is not retried before then; English, prices, photos, product page untouched. Search title + description always written together (<=65 with brand / <=155).

## A. Body (exact sentence -> proposed)
- nl (x3): "voor het snoeien van bomen," -> "voor het optuigen van de kerstboom," (snoeien = pruning)
- nl (x3): "Kies op hoogte met behulp van onderstaande tabel." -> "Kies de maat op basis van de lengte van je kind in de tabel hieronder." (hoogte = altitude)
- pt-BR (x3): "para aparar árvores, manhã de Natal e fotos de família." -> "para montar a árvore, a manhã de Natal e as fotos em família." (aparar = prune)
- es (x3): "Cuidados: Seguir la etiqueta de cuidado cosida en cada suéter." -> "Cuidados: Sigue las instrucciones de la etiqueta cosida en cada suéter."
- fr (x3): "Suivre l'étiquette d'entretien cousue dans chaque pull." -> "Suivez les consignes de l'étiquette d'entretien cousue dans chaque pull."
- it (x3): "Seguire l'etichetta di cura cucita in ogni maglione." -> "Segui le istruzioni sull'etichetta cucita in ogni maglione."
- de (x3): "Dem in jeden Pullover eingenähten Pflegeetikett folgen." -> "Beachten Sie die Hinweise auf dem eingenähten Pflegeetikett."

## B. Size-chart table (check_size_chart_tables.py: 5 findings)
- ar (x3): header "الصدر/الصدر (سم)" (chest written twice) -> "الصدر (سم)"
- teddy-bear no: header "Sleeve (cm)" left in English -> "Ermelengde (cm)"; teddy-bear sv: "Sleeve (cm)" -> "Ärmlängd (cm)"
Rule: change only those header cells; every number and row stays byte-identical; re-run the auditor after.

## C. Search pairs (52 language rows fail: title over 65, brand missing, description over 155, or US size '2T' in the description)
Write each row's title and description together; replace '2T' with the local '2 years' form; keep the brand suffix ' | Dress Like Mommy'.
| listing | lang | problems | current search title | desc length |
|---|---|---|---|---|
| teddy-bear | ar | 2T | سترات عيد الميلاد للأشقاء بنقشة الدببة | Dress Like Mommy | 146 |
| teddy-bear | da | 2T | Julesweatre med bamser til søskende | Dress Like Mommy | 146 |
| teddy-bear | de | no brand, mt 67, md 156 | Geschwister-Weihnachtspullover mit Teddybär – Partnerlook 2–8 Jahre | 156 |
| teddy-bear | el | mt 71, 2T | Χριστουγεννιάτικα πουλόβερ με αρκουδάκια για αδέλφια | Dress Like Mommy | 113 |
| teddy-bear | fi | 2T | Nallekuvioiset jouluneuleet sisaruksille | Dress Like Mommy | 105 |
| teddy-bear | fr | mt 66 | Pulls de Noël avec oursons pour frères et sœurs | Dress Like Mommy | 123 |
| teddy-bear | he | 2T | סוודרים לחג המולד עם דובונים לאחים ולאחיות | Dress Like Mommy | 138 |
| teddy-bear | it | mt 71 | Maglioni natalizi con orsetti per fratelli e sorelle | Dress Like Mommy | 143 |
| teddy-bear | ko | 2T | 형제자매 테디베어 크리스마스 스웨터 | Dress Like Mommy | 85 |
| teddy-bear | nl | mt 66, md 160, 2T | Kersttruien met teddybeer voor broers en zussen | Dress Like Mommy | 160 |
| teddy-bear | no | 2T | Julegensere med bamse til søsken | Dress Like Mommy | 124 |
| teddy-bear | pl | md 158, 2T | Świąteczne swetry z misiami dla rodzeństwa | Dress Like Mommy | 158 |
| teddy-bear | ro | mt 73 | Pulovere de Crăciun cu ursuleți pentru frați și surori | Dress Like Mommy | 134 |
| teddy-bear | ru | mt 72 | Рождественские свитера с мишками для братьев и сестёр | Dress Like Mommy | 151 |
| teddy-bear | sv | 2T | Jultröjor med nallebjörnar för syskon | Dress Like Mommy | 133 |
| red-trucks | ar | mt 66, 2T | سترات عيد الميلاد للأشقاء بنقشة الشاحنة الحمراء | Dress Like Mommy | 151 |
| red-trucks | cs | mt 70 | Vánoční svetry pro sourozence s červeným náklaďákem | Dress Like Mommy | 144 |
| red-trucks | da | 2T | Juletrøjer til søskende med rød lastbil | Dress Like Mommy | 153 |
| red-trucks | de | mt 69 | Geschwister-Weihnachtspullover mit rotem Lastwagen | Dress Like Mommy | 148 |
| red-trucks | el | mt 78, md 159 | Χριστουγεννιάτικα πουλόβερ με κόκκινο φορτηγάκι για αδέλφια | Dress Like Mommy | 159 |
| red-trucks | es | mt 67, md 157 | Suéteres navideños con camión rojo para hermanos | Dress Like Mommy | 157 |
| red-trucks | fi | mt 66 | Punainen kuorma-auto -jouluneuleet sisaruksille | Dress Like Mommy | 155 |
| red-trucks | fr | mt 71 | Pulls de Noël avec camion rouge pour frères et sœurs | Dress Like Mommy | 141 |
| red-trucks | he | 2T | סוודרים לחג המולד לאחים ואחיות עם משאית אדומה | Dress Like Mommy | 134 |
| red-trucks | it | mt 76, md 158 | Maglioni natalizi con camion rosso per fratelli e sorelle | Dress Like Mommy | 158 |
| red-trucks | ko | 2T | 빨간 트럭 무늬 남매 크리스마스 스웨터 | Dress Like Mommy | 90 |
| red-trucks | nl | mt 73, 2T | Kersttruien met rode vrachtwagen voor broers en zussen | Dress Like Mommy | 154 |
| red-trucks | no | md 156, 2T | Julegensere til søsken med rød lastebil | Dress Like Mommy | 156 |
| red-trucks | pl | mt 73 | Świąteczne swetry z czerwoną ciężarówką dla rodzeństwa | Dress Like Mommy | 146 |
| red-trucks | pt-BR | mt 70 | Suéteres de Natal com caminhão vermelho para irmãos | Dress Like Mommy | 138 |
| red-trucks | ro | mt 76 | Pulovere de Crăciun pentru frați și surori cu camion roșu | Dress Like Mommy | 154 |
| red-trucks | ru | mt 83 | Рождественские свитера с красным грузовиком для братьев и сестёр | Dress Like Mommy | 155 |
| red-trucks | sv | 2T | Jultröjor för syskon med röd lastbil | Dress Like Mommy | 102 |
| nordic-hearts | ar | 2T | سترات عيد الميلاد للأشقاء بقلوب إسكندنافية | Dress Like Mommy | 133 |
| nordic-hearts | cs | mt 70 | Vánoční svetry pro sourozence se severskými srdíčky | Dress Like Mommy | 121 |
| nordic-hearts | da | 2T | Julesweatre til søskende med nordiske hjerter | Dress Like Mommy | 145 |
| nordic-hearts | de | no brand | Geschwister-Weihnachtspullover mit Herzen – Partnerlook 2–8 Jahre | 148 |
| nordic-hearts | el | mt 82, 2T | Χριστουγεννιάτικα πουλόβερ για αδέλφια με σκανδιναβικές καρδιές | Dress Like Mommy | 129 |
| nordic-hearts | es | mt 74 | Suéteres navideños con corazones nórdicos para hermanos | Dress Like Mommy | 140 |
| nordic-hearts | fi | mt 72 | Sisarusten jouluneuleet pohjoismaisella sydänkuviolla | Dress Like Mommy | 126 |
| nordic-hearts | fr | mt 71 | Pulls de Noël à cœurs nordiques pour frères et sœurs | Dress Like Mommy | 128 |
| nordic-hearts | he | mt 71, 2T | סוודרים לחג המולד לאחים ולאחיות בדוגמת לבבות נורדיים | Dress Like Mommy | 132 |
| nordic-hearts | hi | mt 78 | भाई-बहनों के लिए नॉर्डिक दिल के डिज़ाइन वाले क्रिसमस स्वेटर | Dress Like Mommy | 135 |
| nordic-hearts | it | mt 77 | Maglioni natalizi con cuori nordici per fratelli e sorelle | Dress Like Mommy | 141 |
| nordic-hearts | ko | 2T | 북유럽 하트 패턴 남매 크리스마스 스웨터 | Dress Like Mommy | 76 |
| nordic-hearts | nl | mt 72, 2T | Kersttruien met Noordse hartjes voor broers en zussen | Dress Like Mommy | 147 |
| nordic-hearts | no | 2T | Julegensere til søsken med nordiske hjerter | Dress Like Mommy | 147 |
| nordic-hearts | pl | mt 76, 2T | Świąteczne swetry z nordyckimi serduszkami dla rodzeństwa | Dress Like Mommy | 150 |
| nordic-hearts | pt-BR | mt 70, 2T | Suéteres de Natal com corações nórdicos para irmãos | Dress Like Mommy | 144 |
| nordic-hearts | ro | mt 78 | Pulovere de Crăciun pentru frați și surori cu inimi nordice | Dress Like Mommy | 136 |
| nordic-hearts | ru | mt 91 | Рождественские свитера со скандинавскими сердечками для братьев и сестёр | Dress Like Mommy | 146 |
| nordic-hearts | sv | 2T | Jultröjor för syskon med nordiska hjärtan | Dress Like Mommy | 150 |

## Size-hint labels (added 2026-12-06 PM24, CEO; do NOT write before 12-20)
- Romanian: on the three trio listings the size hint already shows for every size (read 2026-12-06), so no Romanian label change is needed.
- Polish 3-4 years: the size hint is missing on teddy-bear, nordic-hearts and red-truck. The labels match the selector exactly. Experto Calidad is diagnosing it (notes: siblings-pl-size-hint-strings-2026-12-06.md); apply whatever data fix Calidad finds, if any, after 12-20.
- 2026-12-06 PM27 (Calidad diagnosis, CEO yes): pl size-table label 'Dziecko 3-4 lata' -> 'Dziecko 3-4 lat' on teddy-bear, nordic-hearts and red-truck (1 cell each; single ages '2 lata'/'4 lata' stay). The pl size hint for 3-4 comes back with it. Apply after 12-20, together with the other trio fixes.
