# Unidad diaria Merchant, 2026-12-05 (lectura; un cambio en Shopify)

Merchant 513542500, perfil `test` verificado. Listados gratuitos.

## 1. Estado (corte 3-dic, leído al 4-dic ~19:47 hora cuenta)
Aprobadas 252.792 / limitadas 8.092 / no aprobadas 606 / revisión 0 (total 261.490).
Motivos (ofertas; 8.601 con aviso): falta envío en algunos países 8.468 (impacto medio, <5 clics); sin precio 91; sin disponibilidad 51; moneda no admitida 32; moneda de envío 10; página no disponible 7; animales vivos 7; imagen rota 1. Los avisos de precio, disponibilidad, animales vivos e imagen rota venían del rastreo "Online store" el 27-nov; hoy no se reabrió ningún ejemplo.
28 días: 1.030 clics (+54%), 469.680 impresiones, 11 compras orgánicas, CTR 0,2%. Por país (clics, lectura de pantalla): US 810, CA 143, AU 112, GB 96.
Top por clics (suma por título, 1.021 de 1.030): Nordic Yoke 26 (+14 bajo el título nuevo "Nordic Knit"), Sky Blue Stripe sweatshirts 17, Polar Mommy & Me 15, Tiered Ruffle maternity 15, Ruffled Tulle Off-Shoulder 13, Blue Gingham 13, Grapevine 12, Confetti Dots 11, Reindeer Row 11, Fleece hoodies 10.

## 2. `brush-heart-love-family-matching-sweatshirts` (activada 5-dic 00:45Z)
En el feed: oferta US `shopify_US_9607550926945_51272365768801` aprobada, actualizada hace 3 h, precio 44,99 / oferta 34,99 (= Shopify), color, talla, género, condición, enlace correcto, 84 variantes con foto, 10 fotos.
Faltaban/estaban mal: edad (42 tallas de niño salían "Adulto 13+"), material, patrón ("Solid" en un diseño de corazón). Sin GTIN (no aplica).

## 3. Un arreglo (hecho)
Edad por variante en las 42 tallas de niño (18 toddler, 24 kids). Lectura en Shopify: 0 pendientes. Estado anterior: `dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-12-05-merchant-brush-heart-age-group/before.json`; vuelta atrás `python3 ops/scripts/fix_variant_age_group.py --rollback <ese archivo>`.
Efecto esperado: la ficha entra en búsquedas infantiles. No medible con las cifras de hoy (la ficha aún no tiene clics); remedir la oferta en Merchant el 7-dic (Age group = Toddler/Kids) y los clics a los 28 días.
Honesto: ningún arreglo de datos mueve hoy más de unos pocos clics; Merchant da <5 clics al arreglo de envío.

## Pendiente que decide el dueño/CEO (no tocado)
- Edad en las demás tallas de niño: hoy 322 variantes en 14 productos como adulto (incluye Sky Blue Stripe, 17 clics = nº 2). Sigue en `_OWNER.md` desde el 26-nov; la app bloqueó el comando en bloque.
- Envío BG/HR/MT, quitar IN/IL/KR: paquete en `merchant-fix-packet.md`; es una escritura en Merchant (CEO).
- Oportunidad: Navidad Alegre (5.139 impresiones, 6 clics) y Jolly Crew (1.541, 8) tienen muchas impresiones y pocos clics: foto/título por probar.

## Cola del CEO, unidad 1 (top vendidos 60 días, Shopify, sin Chrome: rotación BUSY)
Ventas 6-oct a 5-dic: 365 unidades en 85 productos (lista completa en `merchant-top-sellers-60d-2026-12-05.tsv`). Top: Nordic Yoke 40, Christmas Reindeer 32, Nordic Heart Reindeer 15, Tropical Palm Floral 12, Cream Heart cardigans 12.
Revisados los 20 primeros (lectura): los 20 activos, con categoría Google correcta, condición, foto en 100% de variantes, color y talla como opciones. Faltan solo: material (los 20; Shopify no tiene campo de material que lea Google en estos productos y 8 descripciones ni nombran tela), etiqueta de temporada custom_label_2 (7 productos: Tropical Palm, Cream Heart, Dad&Son Green Stripe, Tropical Meadow, Vintage Cottage, Bunny pajamas), género por variante parcial en Dad&Son Green Stripe (4/9). GTIN: ninguno (no aplica, hechos a medida).
No escribí nada: ningún dato verdadero que falte mueva clics (material y etiquetas no se muestran al comprador; género/edad ya están). Etiquetas de temporada = decisión de CEO (no son hechos).

## Cola CEO, unidad 4 (productos nuevos/reagrupados; Shopify, sin Chrome)
Auditados 78 productos activos de las colecciones Couples (73) y Siblings Matching Outfits (17). Los 17 de etiqueta Couples/Couples-T-shirts son 17 ARCHIVADOS (no están en el feed; no tocados). Los 12 de Siblings y brush-heart: categoría, tipo de producto, edad, género y condición completos.
Cambio (Shopify): condition=new en 9 productos familiares activos que no lo tenían y gender=unisex en 8 (viejos camisetas/cárdigans/sets); 15 valores. Antes (todo vacío): `dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-12-05-merchant-family-condition-gender/before.json`. Lectura Shopify: 9/9 correctos. Re-medir: ofertas en Merchant el 7-dic.
Pendiente (necesita Chrome): confirmar aprobación US en Merchant de los nuevos; etiqueta de temporada (custom_label_2) falta en ~10 productos (decisión CEO). Pijamas familiares: 11 productos con 0 fotos ligadas a variante (un solo color; no es defecto).

## Cola CEO: etiquetas, género y sesión Chrome (2026-12-05)
**Escrito en Shopify (autorizado por el CEO):** custom_label_2 de temporada en 10 productos (Summer: Tropical Palm, Green Stripe, Tropical Meadow, tropical-floral outfit set; Fall: Cream Heart, Bunny, cable-horse, striped cardigans, cable-knit heart, oversized heart patch). Género male en 5 tallas Child de Green Stripe. Lectura: 0 diferencias. Antes (todo vacío): `dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-12-05-merchant-season-labels-greenstripe-gender/before.json`. Remedir 2026-12-07 en Merchant (campo Labels de la oferta).
**Sin etiqueta (no hay temporada comprobable):** Vintage Cottage pajamas, 6 camisetas familiares (hearts/love), blue-apricot heart tops, red cable cardigans.
**Material: NO escrito.** Google lo toma del atributo de categoría `shopify.fabric` (lista de objetos meta) y la tienda no tiene entradas de tela. Telas que dicen las descripciones: algodón (Santa&Friends, Tropical Meadow, Smiley, Little Heart, Vintage Cottage, Sky Blue Stripe, Bunny), poliéster (Christmas Reindeer, Plaid Reindeer, Rainbow Hearts), acrílico (Nordic Heart Reindeer, Jingle Bells, Ho Ho Santa, Reindeer Row). Sin tela en la descripción: Nordic Yoke, Tropical Palm, Cream Heart ("suave"), Green Stripe, Burgundy Trim, Together Heart. Crear las entradas de tela es otro cambio: espera sí del CEO.
**Chrome (perfil test verificado):** diagnóstico gratuito, EE. UU.: 47 ofertas no aprobadas (precio 34, disponibilidad 15, página no disponible 2), todas con título en árabe, hebreo o ruso: copias del rastreo "Online store", impacto bajo (<5 clics). Los precios existen en Shopify: no se arregla allí. Global igual que el 3-dic: envío 8,47 K, precio 90, disponibilidad 50.
brush-heart-love: oferta US ya muestra Age group Toddler (1–5), Gender Unisex, Condition New, etiquetas family matching/fall; aprobada. Verificado.
**Unidad 3 (impresiones altas, clics bajos):** leído solo el primer tramo del informe (orden por impresiones). Ivory Stripe Cargo 10,7 K / 0 clics, Fresh Blue Plaid 7,6 K / 0, Tropical Meadow 6,7 K / 0, Scarlet Blossom 2,3 K / 0, Terracotta Tile 2,1 K / 0 (todos de verano, sin demanda en diciembre); Navidad Alegre 4,6 K / 2, Que Nieve 2,7 K / 0, Plaid Reindeer 2,6 K / 0. Causa NO demostrada: hipótesis (verano fuera de temporada; ofertas de talla Father/Infantil como imagen). Sin revisión de foto ni precio frente a competencia: pendiente.
Pendiente: 2 (resto de "limitadas", motivo de envío), 5, 6, tabla completa de 20 de la unidad 3.

## Material: DESCARTADO (CEO 2026-12-05) — no reintentar
Google lee el material de `shopify.fabric` (lista de objetos meta, definición 663617633). La API no devuelve esa definición ni deja crear entradas (`metaobjectCreate`: sin definición `shopify--fabric`; `standardMetaobjectDefinitionEnable`: Record not found). Solo se puede desde el selector «Tela» del admin, producto a producto. Efecto esperado en clics ~0. No se escribió nada.

## Invierno / San Valentín: impresiones altas, clics bajos (Chrome, 28 días, lectura)
Informe de rendimiento, 466 ofertas con impresiones suman 211 productos. Navideños con muchas impresiones y casi sin clics (impresiones / clics): Navidad Alegre y Bendecida pijamas 5.375 / 5; Plaid Reindeer pajamas 4.376 / 2; Suéteres navideños Renos nórdicos 3.661 / 0; Papá Noel con cascabeles 2.534 / 1; Pijamas Pueblo nevado 2.493 / 0; Reno con luces 2.290 + 2.284 / 0; Pijamas Tres árboles 2.285 / 0; We Are Family rojo 2.930 / 2. CTR de este grupo ≈0,05% frente a 0,2% de toda la tienda. Los de verano (Ivory Stripe 19.889 / 1, Scarlet Blossom 12.470 / 0, Skyfade, Bluebell...) son fuera de temporada: sin acción. No vi productos de San Valentín con impresiones apreciables (aún no hay en el top).
Causa: NO demostrada. Probé la foto: en las ofertas españolas (MX, precio en USD) la foto de variante es la 1.ª o la 2.ª del producto y los más vendidos (Nordic Yoke usa la 5.ª) no siguen un patrón; la foto no explica la diferencia. Lo único visible es que el título de cada oferta termina en una talla suelta («Adulto XL / Azul marino», «Father XL») y que la mayoría de impresiones son de ofertas por talla en español para México. Hipótesis para el dueño (título/precio, no tocado): probar título corto sin talla y precio en MXN (MXN no se puede activar: ver markets-currency). Nada cambiado.
Pinterest: `check_pinterest_feed_grouping.py --strict` = 0 FAIL, 3 WARN (exportaciones viejas por variante). Estado vivo de la fuente Pinterest y de Microsoft: no leído (requiere Chrome y sesión de esas cuentas).
Item 6 (BG/HR/MT, IN/IL/KR): el paquete ya existe en `merchant-fix-packet.md` y `_OWNER.md`; no se cambió ningún ajuste de envío ni mercado.

## Vestidos de maternidad (CEO, 2026-12-05, Shopify sin Chrome)
**Nuevo `puff-sleeve-ruffle-cloud-high-slit-maternity-gown`:** activo, 98 variantes (7 colores × 14 tallas US 2–US 26W). Categoría Google Maternity Dresses, género female, edad adult, condición new, etiquetas 0–4, color y talla como opciones, foto propia en cada uno de los 7 colores (7 fotos distintas, 98/98 variantes con foto), color-pattern (5 entradas cubren los 7 colores), tela y género de categoría puestos. Nada faltaba: no se escribió nada.
**Los 31 productos de maternidad activos** (26 vestidos + 5 conjuntos): misma categoría, female/adult/new, temporada "All Season", foto por variante 100%, tela y género de categoría iguales. Única incoherencia: el conjunto boho de 2 piezas tenía tipo "Maternity Dresses" y los otros 4 conjuntos "Maternity Dress Sets". Cambiado tipo de producto y custom_label_4 a "Maternity Dress Sets" (verdad: es un conjunto). Colecciones sin cambio (new-arrivals, maternity). Antes: `dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-12-05-merchant-maternity-gowns-consistency/before.json`. Efecto en clics ≈0 (coherencia de datos).
Sin tocar (solo internos, no los ve el comprador): custom_label_1 repetido ("Cloud Ruffle" en el nuevo y el sirena; "Ruffle Collar" en dos), tallas con otro formato en lavender (S (US 4)) e ivory (One Size).
**Chrome:** rotación BUSY (siblings, desde 14:11Z): sin confirmación en Merchant ni clics de 28 días de los vestidos. Pendiente para el próximo hueco libre.

## Cola nocturna del CEO (2026-12-06 ~00:30-02:00 UTC)
**Bloqueo (decide el dueño):** la corrección de edad por variante (357 tallas de niño en 19 productos que Google muestra como «Adulto 13+»; 220 kids, 128 toddler, 9 infant) fue denegada dos veces por el control de permisos de la app (catálogo entero y solo las 5 fichas nuevas). Plan y estado anterior listos: `dresslikemommy-growth-2026/02_AUDIT_PACKETS/2026-12-06-merchant-catalogue-attributes/age_group_plan.json`. Se ejecuta con `python3 ops/scripts/fix_variant_age_group.py --out <before.json> --apply` cuando Frank lo apruebe; vuelta atrás `--rollback <before.json>`. Incluye Duck Parade 49, Bunny Bear 42, Make Life Sweet 42, One Big Star 42, Happy Faces 32, Scribble Heart 24, Panda 18, Hooray Sun 16, Doodle Tree 16, Argyle cardigans 15, Pure Joy 8, San Francisco 7, Sky Blue Stripe 7, Navy Raglan family 7, Red Diamond mommy/family/daddy 7+7+7, Burgundy Heart 7, Puppy pajamas 4.
**1. Diez fichas nuevas (Merchant, oferta US leída una a una):** las 10 aprobadas. Categoría, tipo, género, color, talla, patrón, grupo (id de producto), foto principal y foto por variante correctos. Fallo: tallas de niño como Adult en navy-raglan family, red-diamond mommy&me/family/daddy&me y burgundy-heart (= bloqueo). Siblings (cable-knit, navy-raglan) muestran 1-2 años como Kids, no Toddler (menor). Red Diamond: Merchant dice Polyester y la descripción «viscose-blend»: el experto de categoría debe decir cuál es verdad. Vestido nuevo: solo aviso de «publicidad personalizada» (solo anuncios), gratis sin efecto.
**2. Sets de verano / camisetas de corazón:** en Google el género llega por la categoría de Shopify (target-gender: 348/348), comprobado en oferta (tie-shoulder Child = Female). Lo que falta de verdad es la edad de niño (bloqueo) y la condición (109 productos sin `condition`; las ofertas salen sin campo Condition). Condición = new no escrita: misma aprobación del dueño.
**3. Auditoría catálogo (348 productos, 8.181 variantes):** categoría 348/348, tipo 348/348, color de Shopify 292 (los 56 restantes reciben color por la opción Color salvo 55 sin opción, que salen con el color de la categoría, p. ej. Fresh Blue Plaid «Blue/White»), tela 204/348, target-gender 348, foto por variante 8.165/8.181 (faltan 8 gorros navideños y 8 Puppy pajamas). Patrón: no existe campo en Shopify; Google lo pone desde el color («Solid»). Nada escrito (bloqueo).
**4. EE. UU., 28 días, 500 ofertas con más impresiones (89.086 imp., 161 clics):** Patrones: (a) 9 sets de verano fuera de temporada, impresiones sobre todo en ofertas «Shirt / Father XL» (Ivory Stripe 10.839/1, Fresh Blue Plaid 5.347/1, Scarlet Blossom 4.906/0, Tropical Meadow 4.095/0, Skyfade 2.145/0, Terracotta 1.985/0, Trail Plaid 849/0, Bluebell 562/0); (b) 16 ofertas en español vistas en EE. UU. (Que Nieve 2.439/2, We Are Family 1.016/1, Calcetín 961/2, Navidad Alegre 844/0, Reno de Cuadros 842/1, Pueblo Nevado 766/0, Oso Polar 743/0, Reno en Luces 673/0, Árbol cuadros 664/1, Fair Isle 659/2, Hilera Renos 596/2, Tres árboles 565/0, Reno nórdico 547/0, Pueblo nevado 534/0, Equipo Alegre 491/0); (c) inglés: Snowy Village 2.740/1, Powder Blue 782/2, Deep-V gown 765/0, Nordic Reindeer 738/2, Jingle Bells 595/1, Lamb pajamas 549/0. Causa no demostrada en ninguno; el título en Merchant es el título SEO («… | Dress Like Mommy») + variante. Ninguno se arregla con atributos. Recomendación: no tocar títulos ahora (verano fuera de temporada, español no es título inglés).
Vestidos (antes, EE. UU., 28 días, solo ofertas del top 500): Ruffled Tulle 925/8, Deep-V 765/0, Lavender 565/3, Tiered Sheer-Waist 551/4, Dotted 511/1, Cream set 459/0, Ruffle V-Neck 424/0, Tiered Ruffle 344/6, Sheer Collar 341/0, Cloud Sleeve 327/4, Floral Cape 306/2, Pleated 275/0, Chocolate set 269/1.
**5. Avisos (gratuitos, todos los países):** falta envío 8.698; sin precio 75; sin disponibilidad 38; moneda no admitida 33; moneda de envío 9; animales vivos 6; página no disponible 5. Salvo envío, son copias del rastreo en otros idiomas: nada que arreglar en Shopify. Envío = paquete BG/HR/MT.
**6. Fotos:** 348 fotos principales revisadas en hojas de contacto: todas con modelo/escena; ninguna plana, collage ni texto añadido. Dudosas: swirl-print-mommy-and-me-swimsuits (torso sin cara, fondo gris), christmas-knit-family-matching-hats (primer plano de gorros: correcto para gorros).

## Lote 2 del CEO (2026-12-06 ~02:00-03:00 UTC, lectura; nada cambiado)
**1. Tela:** tabla `ops/category-team/state/merchant-fabric-gap-2026-12-06.tsv` (144 productos sin `shopify.fabric`, por experto, con la tela que dice la descripción en inglés). family-matching 61 (39 «maker evidence needed»), mommy-and-me 61 (32), daddy-and-me 22 (11). 62 con tela declarada.
**2. Deep-V vs Ruffled Tulle (Merchant, oferta US, título/foto/precio):** mismo formato de título (título SEO + «| Dress Like Mommy» + color/talla), precio casi igual (136,99 vs 140,99 con tachado), ambos foto de estudio. Diferencia visible: Ruffled muestra embarazo claro y bata de volantes dramática (look «maternity photoshoot»); Deep-V muestra de frente un vestido de baile de tul escalonado azul que parece de graduación/quinceañera. Causa más probable (no demostrada; Merchant no da búsquedas por producto): Deep-V sale en búsquedas de vestidos de fiesta donde el comprador no está embarazada. Arreglo propuesto para Maternity: foto de variante = la de exterior de perfil con la barriga visible (hoy 2.ª miniatura) y probar 28 días.
**3. Pinterest (sesión abierta, lectura):** distribución: aprobados 148,9 K, limitados 28,7 K («información de producto con 7 días de atraso», solo orgánico), no aprobados 538 (sin stock). Fuentes Shopify (US × 21 idiomas) se ingieren a diario (en: 5-dic 14:44Z, antes de casi todas las fichas nuevas: entran en la próxima ingesta). El atraso de 28,7 K coincide con la fuente «DLM Cloudflare Grouped Feed» (28.078) = pausa del Worker pendiente del dueño. 3 fuentes «Paid Parent» de 210 siguen ingiriéndose (de la época de pago). La lista de productos no muestra filas (fallo de la interfaz): estado por ficha nueva no leído. `check_pinterest_feed_grouping.py --strict`: 0 FAIL, 3 WARN viejos. **Microsoft:** pide inicio de sesión: parado (sesión del dueño).
**4. Ofertas en español en EE. UU.:** idioma `es`, etiqueta de feed `US` (países: United States), fuente API de la app; enlace `/es/products/...?country=US&currency=USD`. Causa: el idioma español está publicado en el mercado de EE. UU. de Shopify y la app envía una oferta por idioma publicado. Otra copia con etiqueta `USD_544866401` va a El Salvador y México. No cambiado (sin permiso read_markets en el token; ajuste de Mercados = dueño/CEO).
**5. Gorros navideños:** oferta US actualizada hace minutos; imagen principal «en proceso» en Merchant (Shopify 8/8 variantes con foto). Re-mirar en la próxima lectura. Puppy pajamas: 0/8 variantes con foto → Mommy & Me.

## Lote 3 del CEO (2026-12-06, lectura; nada cambiado)
**1. 12 fichas nuevas:** las 10 de ayer aprobadas US (ver arriba). nordic-yoke-couples-sweaters y navy-raglan-daddy-and-me-sweatshirts (creadas 00:26-00:29Z): ya en Merchant, «Under review», fotos «in progress»; navy-raglan daddy: Child 1-2 sale Adult (mismo bloqueo de edad). Precio Shopify correcto (54,99 / 64,99). Re-mirar tras la revisión.
**2. Temporada, muchas impresiones y <0,5% clics (EE. UU., 28 d) frente al mejor del mismo tipo:**
- Navidad familia (11): Snowy Village 2.740/1, Nordic Reindeer 738/2, Jingle Bells 595/1 y, en español, Let It Snow 2.439/2, We Are Family 1.016/1, Stockings 961/2, Joyful Merry Blessed 844/0, Plaid Reindeer 842/1, Polar Bear 743/0, Reindeer Lights 673/0, Fair Isle 659/2. Mejor del tipo: Nordic Yoke 786/15 (1,9%), Rainbow Hearts 476/5, Blue Gingham 827/4.
  Diferencia visible: (a) título: los 11 empiezan igual «Matching Family Christmas Sweaters/Pajamas – <diseño>»; Google corta el título y en la cuadrícula todos se leen iguales; los mejores llevan el diseño delante («Rainbow Hearts Mommy & Me Pajamas», antes «Nordic Yoke Family Sweaters»). (b) foto: los 11 usan la misma escena (familia de 4 en rojo/verde frente al árbol); Nordic Yoke es exterior otoñal, tonos neutros, se distingue. Precio igual o menor que los mejores (32,99-35,99 vs 34,99-49,99): no es precio.
  Arreglo (título SEO en inglés = paquete para CEO/dueño): diseño primero. Ver propuesta exacta en el mensaje al CEO; prueba en 6 de 11 (control los otros 5), remedir 14 días.
- Vestidos: Deep-V 765/0 (foto de perfil con barriga, ya enviado a Maternity), Dotted Tulle 511/1, Cream Sheer set 459/0, Ruffle V-Neck 424/0, Sheer Collar 341/0, Pleated 275/0 vs Ruffled Tulle 925/8, Tiered Ruffle 344/6. Por debajo de ~500 impresiones 0 clics no es significativo (se esperaban ~2). Títulos ya llevan el diseño delante; diferencia = foto (estudio de frente vs textura dramática y barriga de perfil).
**3. Precios:** Merchant «Pricing» no da sugerencias ni referencias para la cuenta (sin GTIN, productos propios): no hay dato de competitividad.
**Extra:** aviso Google: desde el 31-ene-2027 imágenes <500×500 no se muestran; 1,52 K ofertas afectadas. En Shopify solo 4 productos activos tienen una imagen <500 px (vibrant-rainbow overalls, blue-tropical-floral beach, blue-stripe shirts, red-resort mommy&me): el resto son copias del rastreo/archivados.

## Lote 4 del CEO (2026-12-06, solo lectura)

**1. Lista para SEO: US, 28 días, temporada (sin Navidad), impresiones/clics, título SEO actual.** «GEN» = empieza con frase genérica.
| # | Handle | Impr. | Clics | Título SEO | |
|---|---|---|---|---|---|
| 1 | deep-v-tiered-ruffle-tulle-maternity-gown | 1130 | 1 | Deep-V Tiered Ruffle Tulle Maternity Gown | |
| 2 | nordic-yoke-family-matching-sweaters | 992 | 17 | Matching Family Sweaters – Nordic Knit | GEN |
| 3 | ruffled-tulle-off-shoulder-maternity-gown | 982 | 9 | Ruffled Tulle Off-Shoulder Maternity Gown | |
| 4 | powder-blue-mommy-and-me-set | 863 | 2 | Powder Blue Mommy & Me Set | |
| 5 | blue-gingham-collar-mommy-and-me-pajamas | 827 | 4 | Blue Gingham Collar Mommy & Me Pajamas | |
| 6 | dotted-tulle-off-shoulder-maternity-gown | 775 | 3 | Dotted Tulle Off-Shoulder Maternity Gown | |
| 7 | little-sheep-meadow-mommy-and-me-pajamas | 747 | 0 | Lamb Mommy & Me Pajamas — Matching Set | |
| 8 | polar-adventure-mommy-and-me-pajamas | 711 | 5 | Polar Mommy & Me Pajamas — Matching Set | |
| 9 | tiered-tulle-sweetheart-sheer-waist-maternity-gown | 629 | 5 | Tiered Tulle Sheer-Waist Maternity Gown | |
| 10 | lavender-halter-mesh-maternity-gown | 610 | 4 | Lavender Halter Mesh Maternity Gown | |
| 11 | rainbow-hearts-mommy-and-me-pajamas | 609 | 8 | Rainbow Hearts Mommy & Me Pajamas | |
| 12 | ruffle-tulle-v-neck-tie-waist-maternity-gown | 598 | 0 | Ruffle Tulle V-Neck Maternity Gown | |
| 13 | pleated-ruffle-tulle-v-neck-maternity-gown | 569 | 1 | Pleated Ruffle V-Neck Maternity Gown | |
| 14 | tiered-ruffle-tulle-off-shoulder-maternity-gown | 531 | 7 | Tiered Ruffle Tulle Maternity Gown | |
| 15 | sheer-tulle-ruffle-collar-maternity-gown | 508 | 0 | Sheer Tulle Ruffle-Collar Maternity Gown | |
| 16 | charcoal-leopard-lace-mommy-and-me-pajamas | 501 | 1 | Charcoal Leopard Lace Mommy & Me Pajamas | |
| 17 | confetti-dots-mommy-and-me-pajamas | 486 | 6 | Confetti Dots Mommy & Me Pajamas | |
| 18 | tomato-gingham-mommy-and-me-pajamas | 481 | 1 | Tomato Gingham Mommy & Me Pajamas | |
| 19 | willow-mist-mommy-and-me-dresses | 479 | 1 | Willow Mist Mommy and Me Matching Dresses | |
| 20 | cream-sheer-top-bustier-skirt-maternity-photoshoot-set | 459 | 0 | Cream Sheer Top & Skirt Maternity Set | |
| 21 | pure-joy-heart-family-matching-hoodies (probable; Merchant «Family Matching Hoodies - Fleece») | 459 | 6 | Matching Family Hoodies – Pure Joy Heart | GEN |
| 22 | pom-pom-star-family-matching-sweaters | 456 | 0 | Pom-Pom Star Matching Family Sweaters | |
| 23 | sky-blue-stripe-family-matching-sweatshirts | 453 | 9 | Sky Blue Stripe Matching Family Sweatshirts | |
| 24 | floral-tulle-cape-slit-maternity-gown | 435 | 2 | Floral Tulle Cape Slit Maternity Gown | |
| 25 | ruffle-slit-off-shoulder-maternity-gown | 432 | 1 | Ruffle Slit Off-Shoulder Maternity Gown | |
| 26 | charcoal-cream-collar-mommy-and-me-sweaters | 380 | 3 | Charcoal Cream Collar Matching Mommy & Me Sweaters | |
| 27 | cloud-sleeve-ruffle-tulle-slit-maternity-gown | 375 | 4 | Cloud Sleeve Ruffle Tulle Maternity Gown | |
| 28 | (Merchant «Mommy and Me Matching Sets - Black White Striped»; no está entre los activos) | 373 | 2 | — | GEN |
| 29 | family-matching-cable-knit-sweaters-heart-embroidered-unisex-pullovers | 363 | 0 | Family Matching Sweaters - Embroidered Heart | GEN |
| 30 | peach-sweetheart-mommy-and-me-pajamas | 352 | 0 | Peach Mommy & Me Pajamas — Matching Set | |
| 31 | polka-dot-mommy-and-me-dresses | 346 | 0 | Polka Dot Mommy and Me Dresses in Pink or White | |
| 32 | fluttering-butterflies-mommy-and-me-pajamas | 340 | 0 | Butterfly Mommy & Me Pajamas — Set | |
| 33 | ivory-cascade-mommy-and-me-set | 339 | 1 | Ivory Cascade Mommy & Me Set | |
| 34 | (Merchant «Family Matching Shirts - Matching Style»; no está entre los activos) | 319 | 0 | — | GEN |
| 35 | chocolate-bandeau-draped-skirt-maternity-photoshoot-set | 269 | 1 | Chocolate Bandeau & Skirt Maternity Set | |
| 36 | pink-resort-ruffle-mommy-and-me-dresses | 269 | 0 | Pink Mommy and Me Dresses | (débil: sin diseño) |
| 37 | cute-matching-mom-and-daughter-cartoon-pajama-set-fun-and-cozy-sleepwear | 262 | 2 | Mommy and Me Pajama Sets - Cartoon Print | GEN |
| 38 | bloom-puff-sleeve-fishtail-maternity-gown | 252 | 4 | Bloom Puff-Sleeve Fishtail Maternity Gown | |
| 39 | feather-trim-deep-v-maternity-robe-gown | 235 | 0 | Feather Trim Deep-V Maternity Robe Gown | |
| 40 | red-lace-bow-mommy-and-me-sweaters | 199 | 1 | Red Lace Bow Mommy & Me Sweaters | |
Fuente: informe de rendimiento Merchant (top 1.000 ofertas US, suma por producto; «<10» = 5); títulos SEO leídos en Shopify 2026-12-06. Algunos productos aparecen con dos títulos Merchant por cambios de título dentro de la ventana.

**2. DE, GB, CA, AU (28 días).**
| País | Impr. | Clics | CTR | Compras | Top ofertas (impr./clics) |
|---|---|---|---|---|---|
| GB | 62,7 K | 100 | 0,2% | 0 | Jolly Crew pijama 1.220/0; Plaid Reindeer 1.180/2; luego conjuntos de verano (Scarlet Blossom, Skyfade, Lavender Hydrangea ~950-1.070, 0 clics) |
| AU | 51,5 K | 114 | 0,2% | 1 | Navidad domina (Plaid Reindeer 2.630/0, Let It Snow 1.040/0, Blue Plaid Reindeer 1.010/2, Jolly Crew 861/1); en AU es verano |
| CA | 34,5 K | 151 | 0,4% | 3 | Pijamas Navidad con título francés 334/0 y 136/0; conjuntos verano ~110-130/0; Nordic Reindeer 117/0 |
| DE | <2,8 K | — | — | — | 681 ofertas; Red Cable Knit cardigans 93/0; vestidos con título alemán 35/0, 32/0 |
Rechazos/envío: el único aviso masivo es «falta envío en algunos países» y sus países son BG/HR/MT/IN/IL/KR (paquete del dueño); en DE/GB/CA/AU no hay rechazos ni faltas de envío relevantes (lectura 11-27: GB 1, AU 2, CA 2 no aprobadas).

**3. Atributos opcionales.**
| Atributo | ¿Lo enviamos hoy? | Vía sin código (app Google & YouTube) | Qué haría falta |
|---|---|---|---|
| age_group | Sí (producto + variante `mm-google-shopping.age_group`) | Sí | Corrección de 357 tallas niño = espera el sí de Frank |
| gender | Sí (`shopify.target-gender` 348/348) | Sí | Nada |
| condition | Sí en parte | Sí (`mm-google-shopping.condition`) | condition=new en 109 = espera el sí de Frank |
| size_system / size_type | No | Sí (`mm-google-shopping.size_system`, `size_type`) | Valores US / regular por producto (bajo impacto) |
| material | Sí en 204/348 (`shopify.fabric`) | Sí | 144 sin tela (lista tsv a expertos); conflicto Red Diamond Polyester vs viscose-blend |
| pattern | Sí («Solid» desde `shopify.color-pattern`) | Sí | Revisar que estampados no salgan «Solid» (p. ej. Nordic Yoke) |
| product_highlight / product_detail | No | No: la app no los manda | Fuente suplementaria en Merchant (hoja Google) = ajuste de Merchant, reversible; recomendar solo si SEO lo pide |

**4. Relecturas en Merchant (US, 2026-12-06).**
- Gorros (Tree Stripe / Adult Hat): aprobado; foto principal aún «In progress» (procesando); edad Adult correcta para esa talla.
- nordic-yoke-couples: en revisión, imágenes procesando; Unisex/Adult correcto.
- navy-raglan-daddy (Child 1-2 Years): en revisión, imágenes procesando; edad Adult = error (bloqueo edad).
- red-diamond-knit-siblings: en revisión, imágenes procesando; edad Kids correcta; material Polyester (mismo conflicto de tela).

## Lote 5 del CEO (2026-12-06, borradores y lecturas; nada escrito en Merchant ni Shopify)

**1. Borrador fuente suplementaria (product_highlight + product_detail).** Archivo: `ops/category-team/state/merchant-supplemental-highlights-draft-2026-12-06.tsv` (820 filas = todas las variantes de los 30 productos; 2-4 destacados por producto + detalle «General:Fabric:<tela>»). Solo datos de la descripción inglesa en vivo (tela, diseño, tallas, colores); sin plazos, stock, reseñas ni «más vendido». Nota: Little Sheep, Peach, Powder Blue, Willow Mist y Polka Dot son de verano (estaban en la lista de impresiones).
- **Riesgo leído hoy:** el ID de oferta es el mismo `shopify_US_<producto>_<variante>` en los 33 país/idioma (p. ej. Canadá fr, Alemania de). Un suplementario sin límite pondría los textos en inglés en ofertas en francés, alemán, etc. Por eso hay que limitarlo a idioma inglés y etiqueta de feed US.
- **Añadir (dueño o yo con su sí):** Merchant → Products → Manage product sources → Add supplemental product source → Google Sheets (subir el tsv a una hoja nueva) → idioma «English», etiqueta de feed «US» → enlazar solo a la fuente «Shopify App API» → Create. Comprobar a las 24 h: una oferta US (Deep-V) muestra los destacados; la misma variante en Canadá fr o Alemania de NO.
- **Quitar:** Manage product sources → pestaña Supplemental → la fuente → Delete source. Los atributos desaparecen en la próxima actualización; la fuente principal no cambia.

**2. Canadá.** Leído el Nordic Yoke Child 1-2 Gray: hay oferta en inglés para Canadá (CA$55 / antes CA$70, aprobada) y otra en francés (mismo precio, aprobada). Las 33 ofertas de esa variante usan el mismo ID; el idioma viene de los idiomas publicados en el mercado Canadá de Shopify (en + fr). Qué ve un canadiense anglófono: Google elige la oferta del idioma de la búsqueda/navegador, así que debe ver la inglesa (según la regla de Google, no probado en una búsqueda real). Que las francesas lideren el informe de impresiones indica que las búsquedas en francés tienen menos competencia, no que falte la inglesa. Nada cambiado.

**3. Línea base 13 fichas nuevas (impresiones/clics = 0 a 2026-12-06; remedir 2026-12-19, US 28 días por producto).**
| Ficha | Categoría | Estado Merchant US 12-06 |
|---|---|---|
| puff-sleeve-ruffle-cloud-high-slit-maternity-gown | Maternity | aprobada |
| cable-knit-siblings-matching-sweaters | Siblings | aprobada |
| navy-raglan-siblings-matching-sweatshirts | Siblings | aprobada |
| navy-raglan-family-matching-sweatshirts | Family | aprobada (edad niño = adult, bloqueo) |
| red-diamond-knit-mommy-and-me-sweaters | Mommy & Me | aprobada (edad, bloqueo) |
| burgundy-heart-knit-mommy-and-me-sweaters | Mommy & Me | aprobada (edad, bloqueo) |
| red-diamond-knit-couples-sweaters | Couples | aprobada |
| navy-raglan-couples-sweatshirts | Couples | aprobada |
| red-diamond-knit-family-matching-sweaters | Family | aprobada (edad, bloqueo) |
| red-diamond-knit-daddy-and-me-sweaters | Daddy & Me | aprobada (edad, bloqueo) |
| nordic-yoke-couples-sweaters | Couples | en revisión |
| navy-raglan-daddy-and-me-sweatshirts | Daddy & Me | en revisión (edad, bloqueo) |
| red-diamond-knit-siblings-matching-sweaters | Siblings | en revisión |
Comparar por diseño reutilizado (Red Diamond ×5, Navy Raglan ×4, Nordic Yoke couples vs family, Cable Knit siblings).

**4. Salud Merchant (Resumen, 12-06 ~01:00Z, todas las formas de mostrar):** aprobadas 211 K (+5,25 K en 7 días), limitadas 60,7 K (+12,7 K), no aprobadas 1,25 K (+617), en revisión 209. Avisos principales: falta envío en algunos países 8,74 K; sin precio 75; sin disponibilidad 38 (lectura de esta noche). Clics totales 28 días 6,06 K (+57%). Sin explicar: el salto de +12,7 K limitadas (el envío solo explica 8,7 K); revisar en la próxima lectura.

## Lote 6 del CEO (2026-12-06, solo lectura)

**0. Borrador suplementario actualizado:** fuera Little Sheep, Peach, Powder Blue, Willow Mist y Polka Dot (verano); dentro chocolate-bandeau set, bloom-puff-sleeve gown, feather-trim robe gown, red-lace-bow MM sweaters y autumn-woodland-bunny MM pajamas. 30 productos, 862 filas. Espera el sí de Frank (solo inglés + US).

**1. Causa de las +12,7 K limitadas (Merchant → Products → View history, 28-nov 03:03 vs 5-dic 19:55):**
- Todo el salto está en anuncios de Shopping, no en fichas gratuitas: «Over capacity for Shopping ads (in CSS program)» pasó de 39,99 K a 51,97 K productos (Austria y 23 países más de la UE). Es un límite de cuántos productos pueden ir a anuncios de Shopping en países CSS. No tenemos anuncios activos: no afecta a ventas ni a tráfico gratis.
- Con el filtro «Free listings»: limitadas 7.880 → 8.343 (+463), y la causa es solo «falta envío en algunos países» (8,13 K → 8,63 K; Bulgaria y 3 más). Aprobadas gratis 246,1 K → 261,0 K (+14,9 K) porque las fichas nuevas se multiplican por países e idiomas (total 254,6 K → 270,1 K).
- No es una fuente concreta ni un idioma nuevo: la fuente es la misma (Shopify App API) y el crecimiento sigue a las fichas nuevas.

**2. De dónde sale el +57 % de clics (28 días):** el total de 6,06 K = 1,06 K clics en fichas de producto (+59,7 %) + 5 K clics orgánicos a páginas de la tienda que no son producto (+56,9 %; 858,6 K impresiones, 11 compras, USD 1,33 K).
- Páginas que más ganaron (orgánico web): /ro/ colección Navidad familia +50 (+357 %), /cs/ colección Navidad familia +49 (+169 %), /nl/ colección +48 (+436 %), portada /nl +44 (+367 %), /el/ blog +36 (+257 %), /it/ colección +36 (+277 %). Las más visitadas: portada 147, cs Navidad familia 78, ro Navidad familia 64, nl christmas-sweaters 59, it matching-outfits 57, it sweaters 56. Google premia las colecciones traducidas de Navidad y suéteres en Europa.
- Fichas de producto que más ganaron: Ruffled Tulle Off-Shoulder gown +5 (desde 0), Burgundy Trim Crew Daddy & Me +4 (desde 0), Charcoal Leopard Lace MM +4 (desde 0), Grapevine MM nightgowns +4 (+400 %), Nordic Yoke family +4. Bajó: Blue Plaid Reindeer family pajamas −5 (de 5 a 0).
- Tendencia de búsqueda US (Merchant): «family christmas pajamas» +60,9 %, «matching christmas pajamas» +44,8 %.

**3. Las 3 en revisión (relectura ~02:00Z):** red-diamond-knit-siblings ya **aprobada** con foto; nordic-yoke-couples y navy-raglan-daddy siguen en revisión (ninguna rechazada).

## Lote 7 del CEO (2026-12-06 ~02:30Z, solo lectura): Google vs tienda en RO, CZ, NL, IT, GR, PL, DE

Muestras: Nordic Yoke Child 1-2 Gray (suéter) y Polar MM pajamas Child 2 (pijama). Google = ofertas en Merchant + política de envío de Merchant; tienda = página de producto `/<idioma>/products/...?country=XX` en Chrome (perfil test); carrito leído solo en RO.

| País | Google suéter | Tienda suéter | Google pijama | Tienda pijama | Envío Google | Envío tienda |
|---|---|---|---|---|---|---|
| RO | RON 220 | 220,00 lei | RON 205 (ro y en) | **208,00 lei** | Gratis, 9-15 días | Incluido; llega 24-31 dic, «puede llegar después de Navidad» |
| CZ | CZK 1.000 | 1.000 CZK | **CZK 939 (cs) / 936 (en)** | **947 CZK** | Gratis, 9-15 días | Incluido; 24-31 dic + aviso Navidad |
| PL | PLN 183 | 183,00 PLN | PLN 172 (limitada) | **173,00 PLN** | Gratis, 9-15 días | Incluido; 24-31 dic + aviso |
| NL | €41,95 | €41,95 | €38,95 | €38,95 | Gratis, 9-15 días | Incluido; 22-28 dic + aviso |
| IT | €41,95 | €41,95 | €38,95 | (EUR, no abierta) | Gratis, 9-15 días | Incluido; 24-31 dic + aviso |
| GR | €41,95 (limitada) | €41,95 | €38,95 | (EUR, no abierta) | Gratis, 9-15 días | Incluido; 24-31 dic + aviso |
| DE | €41,95 | €41,95 | €38,95 | €38,95 | Gratis, 9-15 días | Incluido; 24-31 dic + aviso |
Carrito RO: suéter 220 + pijama 208 = 428 lei, cobra en RON (la moneda sí se puede cobrar). Carrito vaciado después (estaba vacío).

**Desajustes que pueden hacer que el comprador se vaya:**
1. **Plazo de entrega (el más grave, 7 países):** Google promete envío gratis en 9-15 días (desde hoy: 15-21 dic, antes de Navidad). La tienda dice 24-31 dic (NL 22-28) y avisa «puede llegar después de Navidad». El comprador que piensa en Navidad ve en la tienda que no llega. La política de Merchant (9-15 días) no coincide con el estimador de la tienda (~18-25 días). Arreglo = ajuste de Merchant (tiempo de entrega de la política, reversible) o revisar el estimador de la tienda; decisión del dueño/CEO.
2. **Precio del pijama en monedas no-euro:** Google muestra 1-1,5 % menos que la tienda (RO 205 vs 208, CZ 936/939 vs 947, PL 172 vs 173). Las ofertas del pijama no se actualizan desde el 26-29 nov; las del suéter (5 dic) coinciden. Causa probable: Shopify convierte RON/CZK/PLN con tipo de cambio diario y la app solo reenvía cuando cambia el producto. Riesgo: rechazo por «precio no coincide» y desconfianza. Opciones: precios fijos en esos mercados o forzar resincronización (ambas son escrituras).
3. Impuestos: ni Google ni la tienda dicen nada de IVA; en la UE se asume incluido. No se comprobó el pago (exige dirección).
4. Menor: el pijama no muestra el aviso «puede llegar después de Navidad» con las mismas fechas que el suéter.

## Paquete envío + tamaño de la deriva de precios (2026-12-06 ~03:10Z, solo lectura)
- Paquete: `merchant-shipping-delivery-packet-2026-12-06.md`. Corrección al lote 7: el 9-15 de Google es en **días hábiles** (preparación 3 + tránsito 6-12, lun-vie), o sea ~17-25 dic para un pedido de hoy, no 15-21 dic. El desajuste con la tienda (24-31 dic) sigue, pero es de ~1 semana en el inicio. Zona horaria de la hora de corte vacía en las políticas abiertas (AT, RO).
- Deriva de precio, pijama Polar (ofertas sin actualizar desde 26-29 nov) vs precio actual de Shopify por país: RON 205→208 (+1,5 %), CZK 936-939→947 (+0,9-1,2 %), SEK 429→436 (+1,6 %), DKK 287→290 (+1,0 %), NZD 67→68 (+1,5 %), PLN 172→173 (+0,6 %). Sin deriva: GBP, AUD, CAD, CHF (precios fijos) y EUR. La deriva solo pasa en las monedas con conversión automática.
- Tamaño: no se puede contar con exactitud sin exportar la lista de productos de Merchant (descarga de archivo = pide permiso). La fecha de actualización de Shopify no sirve de indicador: el pijama se editó el 1-dic y la app no reenvió la oferta. Muestras: suéter actualizado el 5-dic (sin deriva); pijama 26-29 nov; ofertas CA/GB de verano 30 nov.

## Pinterest: 13 fichas nuevas y regla de agrupación (2026-12-06 ~03:30Z, solo lectura)
- `check_pinterest_feed_grouping.py --strict`: 0 FAIL, 3 WARN (los mismos avisos históricos de mayo), salida 0. Ojo: solo mira instantáneas de feed de mayo; no incluye las fichas nuevas.
- Ingesta Pinterest (hora EST): Shopify (US, en) última 5-dic 9:44 AM, antes de crear las 3 de esta noche (~7:25 PM EST); (US, it) procesando a las 8:20 PM. Las 13 entran en la próxima ingesta diaria de cada idioma. La lista de productos de Pinterest sigue sin mostrar filas (límite de la interfaz), así que la agrupación no se puede leer allí.
- Shopify (canal Pinterest): las 13 publicadas en Pinterest. La fuente de Shopify agrupa por producto (un padre por ficha).
- Imagen por variante frente a la foto principal del padre: 10 de 13 usan una sola imagen = la principal (cumplen). **No cumplen la parte «imagen principal del padre en cada fila»**: el vestido Cloud (7 fotos, una por color, regla del dueño «foto por color»), cable-knit siblings (5 fotos) y nordic-yoke-couples (2 fotos; la principal no es la de ninguna variante).
- Decisión pendiente (CEO/dueño): la regla de Pinterest choca con «foto por color» en fichas multicolor. Opciones: aceptar imágenes por variante en la fuente nativa de Shopify (la regla se escribió para nuestras propias filas por variante), o servir esas fichas solo por el feed agrupado con la imagen del padre.
