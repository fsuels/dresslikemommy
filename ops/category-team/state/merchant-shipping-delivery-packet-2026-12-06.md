# Paquete: plazo de entrega de Google igual al de la tienda (Merchant 513542500)

Estado: LISTO PARA DECIDIR. No aplicado. Necesita el sí de Frank (es una escritura en Merchant). Antes leído 2026-12-06 ~03:00Z (perfil Chrome test). Cifras de la tienda: SEO vía CEO, 2026-12-06.

## Por qué
Google promete hoy plazos más cortos que la tienda. El caso peor es EE. UU.: Google dice 6-7 días y la tienda 12-19 días naturales. Si el cliente ve una fecha en Google y otra al pagar, se pierde confianza y Google puede marcar el envío como incorrecto.

## Cómo calcula la tienda (estimador en vivo, según SEO)
Estimado visible = tránsito + 5 días de preparación + días de fabricación del producto. Son días naturales; si termina en domingo, pasa al lunes.

| Grupo | Tránsito (naturales) | Estimado mostrado (naturales) |
|---|---|---|
| US, GB | 7-14 | 12-19 |
| DE, FR, IT, ES, CZ, PL, RO, NO, FI, GR, CH, MX | 14-21 | 19-26 |
| NL, SE, DK, BE | 12-17 | 17-22 |
| CA | 14-24 | 19-29 |
| Países fuera del mapa (AT, AU, NZ, IE, PT, SK, LT, LV, LU, CY, SV…) | — | sin fecha |

## Antes (Merchant hoy)
36 políticas, todas gratis y «Complete»:
- Europa + AU + NZ + SV: preparación 3-3 + tránsito 6-12 = 9-15 días hábiles.
- CA y MX: 5-6 días.
- US: 6-7 días.
- Hora de corte 12:00 AM; zona horaria vacía (AT y RO abiertos).

## Después propuesto
Merchant cuenta días hábiles (lun-vie); la tienda cuenta días naturales. Conversión: naturales × 5/7, redondeado hacia arriba. Preparación 3-3 días hábiles en todas; el tránsito es el total menos 3.

| Grupo | Total tienda (naturales) | Total Merchant (hábiles) | Preparación | Tránsito nuevo | Antes |
|---|---|---|---|---|---|
| US (2 políticas), GB (2) | 12-19 | 9-14 | 3-3 | **6-11** | US 6-7 total; GB 9-15 |
| DE, FR (2), IT, ES, CZ, PL, RO, NO (2), FI, GR, CH, MX | 19-26 | 14-19 | 3-3 | **11-16** | 9-15 (MX 5-6) |
| NL, SE, DK, BE | 17-22 | 13-16 | 3-3 | **10-13** | 9-15 |
| CA (2) | 19-29 | 14-21 | 3-3 | **11-18** | 5-6 |
| Fuera del mapa (AT, AU, NZ, IE, PT, SK, LT, LV, LU, CY, SV) | sin fecha | sin cambio | 3-3 | 6-12 (igual) | 9-15 |

Además, en todas las políticas: **zona horaria de corte = America/New_York** (hoy vacía). La hora de corte (12:00 AM) no cambia.

Límites:
- Productos con días de fabricación (vestidos de maternidad a medida, etc.) suman días en la tienda que Merchant no ve. Para cubrirlos habría que crear una etiqueta de envío por producto; no se incluye aquí.
- Recomendación sobre los países fuera del mapa: dejarlos como están. Cambiarlos sin dato de la tienda sería inventar.

Efecto esperado: los anuncios gratuitos mostrarán fechas algo más largas (EE. UU. pasa de «6-7 días» a «9-14 días hábiles»). Puede bajar un poco el CTR, pero quita el riesgo de una promesa falsa y de un aviso de Google por envío incorrecto. Para Navidad: un pedido en EE. UU. del 6 dic llega, según la tienda, entre el 18 y el 25 dic.

## Pasos (cuando Frank diga sí)
1. Merchant → Products & store → Shipping and returns → Shipping policies.
2. Para cada política de la tabla: icono lápiz → «Delivery times» → poner tránsito mín/máx (lun-vie) y preparación 3-3, zona horaria de corte America/New_York → Continue → Save.
3. Leer de vuelta: la columna de tiempo debe mostrar el total nuevo de cada grupo. Revisar en 24 h que no salgan avisos nuevos de envío en una oferta US, DE y NL.

## Volver atrás
Mismo camino. Valores de «Antes»: Europa/AU/NZ/SV con tránsito 6-12 y preparación 3-3; CA/MX y US con sus valores anteriores, que se anotarán abriendo cada política justo antes de cambiarla (solo se vio el total). Zona horaria vacía si Merchant lo permite. No toca productos ni precios.

## Nota de stock
pom-pom-star-family-matching-sweaters está a 0 (fuente retirada). Debería salir «agotado» en el feed tras la próxima ingesta; lo compruebo entonces.
