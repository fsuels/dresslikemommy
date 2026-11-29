# Calidad V140 — barrido de regresión de fin de jornada — 2026-11-27 (~12:05-12:25Z)

## Veredicto: no vi regresiones del tema. Una avería de fotos, transitoria y probablemente de Shopify.

## Hallazgos por gravedad
1. **Fotos en blanco (alta mientras dura).** CDN respondió 502 a varias fotos. Pasos: móvil US, /products/little-heart-family-matching-sweatshirts → Adult → M → Black: foto principal en blanco (solo texto alternativo); «Add this piece to bag»: miniatura rota en cajón y /cart. Visto 12:08-12:17Z. En las páginas cargadas después (DE, ES, escritorio, incluida esa ficha en /es) no detecté imágenes rotas; no repetí el color Black. No encontré incidencia publicada por Shopify (una búsqueda web).
2. **Verificación, no tienda:** otra sesión cambió el país del navegador compartido a NZ entre mi ficha y el cajón (cajón en NZD). Recargando con ?country=US todo volvió a cuadrar.

## Comprobado sin fallos
- US móvil: portada, family-sweaters, 2 fichas, añadir, cajón, /cart, quitar y deshacer (deshacer verificado con clic por script; mis dos toques llegaron fuera de los 5 s del aviso), buscador, menú (primer nivel), pie.
- /de y /es: portada, colección, ficha, carrito. Escritorio /: portada, colección, ficha, carrito.
- Precios y moneda tarjeta = ficha = carrito. Entrega: US 9-16 dic y DE/ES 16-23 dic, igual en ficha y carrito.
- Navidad: fecha 2 dic solo en US (banner y colección «Order by Wed, Dec 2 for estimated Christmas arrival»; ficha y carrito navideños «Estimate: order by Wed, Dec 2 to arrive by Wed, Dec 23. Not a guarantee.»); DE/ES línea neutra sin fecha. Artículos no navideños no muestran la línea en ficha ni carrito.
- Sin desbordes, texto sin traducir detectado, errores Liquid ni errores de consola de la tienda.

## Límites
Migas: enlaces presentes, no pulsados. Pie sin desplegar. En /de y /es añadí al carrito por petición, no por botones. Sin pago ni campos escritos.
24 cargas, todas role main y 200. Además hice unas 150 peticiones directas a fotos del CDN para diagnosticar; la última tanda recibió 429 y paré ahí. Carrito vacío, país US (como lo encontré), vista normal.

## Pausa pedida por el CEO (sin cargas a tienda ni CDN hasta al menos 12:50Z, a la espera de aviso)
- Las fotos en blanco o rotas desde las 12:05Z NO cuentan como regresión: con 429 y 502 mezclados, el CEO lo atribuye a límite de tráfico del CDN a esta máquina (lo está contrastando desde otra red). Mis ~150 peticiones de diagnóstico a fotos pudieron contribuir. Esto corrige «probablemente de Shopify».
- El cambio de país a NZ fue el Experto SEO verificando la portada.

## Fila nueva de portada (833b49b), parcial
- Repo y tema publicado (Admin, solo lectura): templates/index.json publicado = origin/main; se conservan hero_banner_main, seasonal_christmas, category_icons, curated_product_grid_main y home_guides sin cambios; solo se añade mom_daughter_row tras el hero.
- Colección mommy-and-me, 4 primeros (orden manual): Cream Heart cardigans, Heart Button set, Burgundy Ruffle cardigans, Navy Sprig: activos, con inventario, ninguno pijama.
- Visto antes de la pausa: US móvil y escritorio, fila tras el hero con esos 4 y «Kids from / Adults from», sin desborde; /es («Mamá e hijos») y /de («Mama & Kind») con título traducido tras el hero.
- Pendiente: precios de las tarjetas en /es, salto de carga, AU sin fila ni hueco.

## Reanudación (12:51-12:54Z) — fotos normales: sí; fila 833b49b: PASA
- Todas role main, móvil 375, ?preview_theme_id=. Ficha little-heart: 12 respuestas de imagen 200, 16 cargadas, 0 rotas (las demás aún diferidas); color Black no repetido. Portadas US/AU/ES: todas las respuestas de imagen registradas 200.
- US: fila «Mommy & Me» tras el hero, 4 tarjetas, «Kids from / Adults from» como el resto, «View all»; CLS acumulado 0,00002 y posiciones iguales a los 4 s (sin salto).
- AU: sección presente con 0 px y vacía; la siguiente empieza donde empezaría la fila (11 px tras el hero, la misma separación que en US/ES): sin hueco visible.
- /es: «Mamá e hijos», «Ver todo», 4 tarjetas «Niños y niñas desde / Adultos desde» en euros como el resto; sin desborde. Los nombres largos se cortan con «…» a dos líneas.
- Secciones de portada presentes en los tres países (hero, fila, destacado, fichas, tarjetas, guías).
4 cargas + restauración; país US (como lo encontré; moneda USD verificada), carrito vacío.
