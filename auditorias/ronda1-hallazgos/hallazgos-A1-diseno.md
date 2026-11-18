# Auditoría de diseño — «Inteligencia Artificial en Uruguay 2026»

**Objeto:** https://tarsterminal.duckdns.org/informe-ia-2026/ (HTTP 200, 361.611 B) · HTML idéntico en `/root/pub-ia-sync/index.html`
**Alcance:** diseño y presentación (contraste, tipografía, responsive, media, accesibilidad, consistencia). **No** se audita contenido ni datos — eso está en `AUDITORIA-INFORME-IA-2026.md`.
**Fecha:** 18 de noviembre de 2026 · **Sólo lectura:** no se modificó ningún archivo del sitio.

## Instrumento

Chromium headless manejado por CDP sobre la página **real** (no sobre el HTML estático):

| Qué se midió | Cómo |
|---|---|
| Contraste | `getComputedStyle` + composición de la cadena de fondos con alfa, **y** muestreo de píxel sobre `Page.captureScreenshot` del rect de cada elemento (fondo dominante = moda de los píxeles a >90 de distancia del color de texto). Los casos «texto blanco sobre blanco» del CSS se resolvieron por píxel: eran texto sobre la foto del hero. |
| Jerarquía | `fontSize`/`fontWeight` computados sobre los 64 encabezados y los 1.564 elementos con texto. |
| Responsive | `Emulation.setDeviceMetricsOverride` a 360/420/768/1024/1440 px; `scrollWidth` vs `clientWidth`; rects fuera del viewport con poda de ancestros que recortan; **prueba de causa** desactivando `::after` y remedindo. |
| Media | Atributos DOM de las 27 `<img>` y 8 `<video>`; `curl` de los 48 URLs de assets (46 reales). |
| Accesibilidad | 22 pulsaciones reales de `Tab` vía `Input.dispatchKeyEvent` leyendo `outline`/`box-shadow` del `activeElement`; `Emulation.setEmulatedMedia` para `prefers-reduced-motion`; `PerformanceObserver` de `layout-shift`. |
| Tablas | Rect y `overflow` del contenedor a 360 px. |

> El scroll por `window.scrollTo` no mueve esta página (scroll-jacking); donde hizo falta bajar se usó `Input.dispatchMouseEvent` con `deltaY`. Los hallazgos que no dependen de scroll se midieron por coordenadas de página.

## Resumen

**18 hallazgos** — 🔴 4 alta · 🟠 7 media · 🟡 7 baja

- **188 elementos de texto** por debajo del mínimo WCAG de contraste (de 1564 auditados). Cuatro causas de color, no ciento ochenta y ocho errores.
- **30 tamaños de fuente** y 5 pesos: no hay escala, hay un continuo de `clamp()`.
- **Scroll horizontal en todo el escritorio** (40–103 px) causado por un solo componente: el tooltip de fuentes.
- **17 colores** en uso que no existen en la paleta declarada.
- Lo que **sí** está bien: foco visible en el 100% de los enfocables, `alt` en las 27 imágenes, cero assets 404, cero enlaces vacíos o «clic aquí», `lang` correcto, sin `tabindex` positivo, y libretas de anclas sin saltos de nivel.

## Tabla de hallazgos

| ID | Sev. | Dónde | Qué está mal | Prueba (medida) |
|---|---|---|---|---|
| **A1-01** | 🔴 ALTA | Global: numeración de índice, etiquetas de tarjeta, links entre capítulos, valores de… | El naranja vivo --naranja-vivo (#FF6614) se usa como color de TEXTO en tamaños 11–16,5 px sobre fondo blanco o crema. Ratio medido 3,42:1, muy por debajo del mínimo 4,5:1 para texto normal (WCAG… | getComputedStyle(document.querySelector('#indice ol.indice li.cap a span.n')).color -> 'rgb(255, 102, 20)'; fondo compuesto #FFFFFF; ratio WCAG = 3.42:1 (necesita 4.5). Confirmado por… |
| **A1-02** | 🔴 ALTA | Anexo B (#b1..#b7): .capa-num a 51,2 px; .i-num a 15 px; índice de capas .dg-capas a>i a 13,5… | --naranja-claro (#FFA44F) como texto sobre blanco da 2,15:1. En los .capa-num (51,2 px, peso 800) el umbral aplicable es 3:1 para texto grande y tampoco lo cumple; en los .i-num de 15 px debería… | getComputedStyle(document.querySelector('#b1 header span.capa-num')) -> fontSize '51.2px', color 'rgb(255, 164, 79)', fondo #FFFFFF, ratio = 2.15:1 (necesita 3.0). Muestreo de píxel… |
| **A1-03** | 🔴 ALTA | Badges .dg-nivel del diagrama de niveles (N3, N4), botón primario 'Leer el informe ↓' del hero… | Texto blanco sobre naranja: sobre #FFA44F da 1,97:1 (N3 'Estructuras e incentivos') y sobre #FF6614 da 3,42:1 (N4 y el botón de 14 px). Ninguno llega a 4,5:1 y el badge N3 tampoco a 3:1. El estado… | getComputedStyle(document.querySelectorAll('.dg-nivel')[2]) -> color 'rgb(255,255,255)', backgroundColor 'rgb(255,164,79)', ratio 1.97:1. Para el botón: a.boton ('Leer el informe ↓'… |
| **A1-04** | 🟠 MEDIA | .chip (pestañas N1–N4 del anexo B), .hs-cuenta / .hs-ayuda del bloque de cifras, .dg-tit… | --tinta-3 (#8C8585) sobre el crema --crema (#FAF6F3) da 4,28:1 y no alcanza 4,5:1. Sobre blanco da 4,64:1: pasa por 0,14, margen que cualquier antialiasing o cambio de fondo rompe. Se usa en 11–12,5… | getComputedStyle(document.querySelector('.chip:not(.activo) i')).color -> 'rgb(140, 133, 133)', fondo #FAF6F3, ratio 4.28:1 (<4.5). Sobre blanco: 4.64:1. Muestreo de píxel confirma… |
| **A1-05** | 🔴 ALTA | Todo el documento. Origen: [data-source]::after (tooltip de fuente) en los 76 spans con… | Los tooltips de fuente son pseudo-elementos de hasta 340 px centrados sobre su contenedor y con opacity:0, pero ocupan layout: generan scroll horizontal en todo el sitio de escritorio. El documento… | document.documentElement.scrollWidth - clientWidth = 40 px @1280, 47 px @1440, 73 px @1024, 103 px @768 (0 px @360 y @420). Prueba de causa: inyectar '.entra… |
| **A1-06** | 🟠 MEDIA | Las 6 tablas (.table-wrap > table) a 360 px de ancho. | Todas las tablas miden 560 px dentro de un contenedor de 328 px con overflow-x:auto: quedan 232 px (41% del ancho de la tabla) fuera de la vista y no hay sombra, degradado ni indicador de que se… | @360px: div.table-wrap clientWidth = 326, scrollWidth = 560; table.getBoundingClientRect().width = 560; parentW = 328; diferencia 232 px. Idéntico en las 6 tablas. El wrapper no tiene… |
| **A1-07** | 🟠 MEDIA | #panorama (H2 'En pocas palabras' 40 px con H3 'El informe en siete cifras' 46,08 px)… | El rango tipográfico no sigue la jerarquía del documento: hay H3 más grandes que el H2 que los contiene y títulos de tarjeta casi del tamaño del título de sección. La vista no distingue «sección» de… | @1440: getComputedStyle('#panorama h2.titulo').fontSize = '40px' y getComputedStyle('#panorama .hs--cifras h3').fontSize = '46.08px' (H3 > H2). @360: 28 px vs 32 px (misma inversión)… |
| **A1-08** | 🟠 MEDIA | Todo el documento: 30 tamaños de fuente distintos, 5 pesos, 2 familias. | No hay escala tipográfica: los clamp() generan tamaños continuos y aparecen 7 tamaños fraccionarios (10,5 / 11,5 / 12,5 / 13,5 / 14,5 / 15,5 / 16,5 px) que no se distinguen a simple vista pero rompen… | Recuento sobre todos los elementos con texto visible: fontSize distintos = 30 -> [10, 10.5, 11, 11.5, 12, 12.5, 13, 13.5, 14, 14.5, 15, 15.5, 16, 16.5, 17, 18, 19, 20, 22, 24, 26, 28… |
| **A1-09** | 🟠 MEDIA | Familia .hs-panel (21 tarjetas de los carruseles horizontales) y las .dg-* del panel lateral. | La misma familia de tarjeta tiene 4 paddings distintos y 2 radios distintos según la instancia, más dos fondos (blanco y un marrón #2B2320 que no está en la paleta). A simple vista las tarjetas… | getComputedStyle sobre los 21 .hs-panel: padding-top ∈ {0, 34, 40, 44} px, padding-left ∈ {0, 34, 42, 52} px, border-top-left-radius ∈ {22, 24} px, backgroundColor ∈ {rgb(255,255,255)… |
| **A1-10** | 🟡 BAJA | Badges de estado: .dg-nivel, .chip, .i-num, .hs-eti, .c-eti, .t-eti, .capa-num. | Siete badges que cumplen la misma función visual (etiqueta chica) con geometrías incompatibles: radio 8 px vs 30 px vs 0, padding 8/10 vs 8/14 vs 0, y color de texto repartido entre #CC4700, #FF6614… | getComputedStyle: .dg-nivel -> padding 8px 10px, radius 8px, 12px/600, 4 fondos (#FFEBDD, #FFD2B0, #FFA44F, #FF6614). .chip -> padding 8px 14px, radius 30px, 13px/600, fondo #272525 o… |
| **A1-11** | 🟡 BAJA | Colores computados en uso contra las variables :root: 17 colores fuera de paleta. | La paleta declara 20 variables pero la página usa 30 colores. Los estados del semáforo (#2E7D4F, #E7F5EC, #A85A00, #FFF1E0), un azul (#3F5366, #E9EEF3), negro puro (#000000) y el marrón de tarjeta… | Recuento de getComputedStyle color/backgroundColor/borderColor sobre todos los elementos de texto contra las 20 variables :root: 17 colores sin token. Los más usados: #2E7D4F (97… |
| **A1-12** | 🟠 MEDIA | Inicio del documento (no existe), con 215 elementos enfocables y 21 <nav>. | No hay enlace «saltar al contenido». Para llegar al informe por teclado hay que atravesar el encabezado fijo, el menú de capítulos y los 21 bloques de navegación. Es el fallo de accesibilidad más… | Búsqueda de anchors cuyo texto empiece por 'saltar/ir al/skip' -> 0 resultados. document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]') filtrado por visibilidad ->… |
| **A1-13** | 🟡 BAJA | Menú de capítulos (#menu > div.menu-int > div.menu-cab > h2) y hero (h1). | El primer encabezado del documento es un H2 ('Capítulos') del menú lateral y el H1 aparece después, en el hero. Para un lector de pantalla el documento arranca en nivel 2 y el título real llega… | Secuencia de niveles en orden de DOM: [2, 1, 2, 2, 3, 2, 3, ...]. El H2 inicial es '#menu>div.menu-int>div.menu-cab>h2' ('Capítulos', 28 px); el H1 ('Inteligencia Artificial en… |
| **A1-14** | 🟠 MEDIA | Las 6 tablas del informe (posicionamiento, ecosistema, casos de uso, anexo C). | Ninguna tabla tiene <caption> ni atributo scope en las cabeceras. Sin scope, un lector de pantalla no puede asociar el valor con su columna al recorrer una celda: el <th> existe pero no declara si… | Recuento por tabla: caption = false en 6/6; th con scope = 0 en 6/6 (hay 4, 5, 3, 2, 2 y 3 <th>, todos sin scope). |
| **A1-15** | 🟡 BAJA | Las 27 <img> del documento (miniaturas del menú, retratos del equipo, fotos de capítulo). | Ninguna imagen declara width/height y el CSS global es sólo 'img{display:block;max-width:100%}', sin aspect-ratio: no hay reserva de espacio antes de que llegue el archivo y el layout depende de que… | [...document.images].filter(i=>!i.getAttribute('width')//!i.getAttribute('height')).length = 27 de 27. Única regla CSS sobre img: 'img { display: block; max-width: 100%; }'… |
| **A1-16** | 🟡 BAJA | Los 8 <video class='foto'> de portada, introducción y capítulos, y sus 8 posters. | Los videos suman 36 MB y el de portada solo pesa 6,9 MB; los posters 1,2 MB. Sólo el poster de portada tiene <link rel=preload>. No hay alternativas por ancho ni cartel de carga: en móvil el hero… | du -ch img/*.mp4 -> 36M total (portada 6,9M, infraestructura 6,6M, posicionamiento 5,2M, percepcion 4,7M, futuro 4,6M, casos 4,0M, estudiantes 2,0M, introduccion 1,5M); posters 1,2M… |
| **A1-17** | 🟡 BAJA | Anexo B (#b1..#b7) y celdas de tabla: 272 elementos de texto a 10–10,5 px. | Hay 263 elementos a 10 px y 11 a 10,5 px: en móvil, con la página al 100%, el texto de fuentes, notas y celdas queda por debajo del mínimo legible cómodo (12 px). Combinado con --tinta-3 sobre crema… | Recuento por fontSize: 10px -> 263 elementos, 10.5px -> 11. Ubicación por contenedor: div.cap-cuerpo 54, #b6 23, #b4 21, #b5 21, #b3 20, #b1 19, #b2 19, #b7 19, .table-wrap 9. En las… |
| **A1-18** | 🟡 BAJA | @media (prefers-reduced-motion:reduce) y los revelados .entra / .crono-hito / .l. | La regla de movimiento reducido sólo pone las duraciones a 0,01 ms, pero el estado oculto (.js .entra:not(.visible){opacity:0}) sigue dependiendo de que IntersectionObserver agregue .visible. Si el… | CSS: '@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}...}' sin ninguna regla sobre .entra. En cambio… |

## Detalle

### A1-01 — ALTA

**Dónde.** Global: numeración de índice, etiquetas de tarjeta, links entre capítulos, valores de gráficos. 127 elementos.

**Qué está mal.** El naranja vivo --naranja-vivo (#FF6614) se usa como color de TEXTO en tamaños 11–16,5 px sobre fondo blanco o crema. Ratio medido 3,42:1, muy por debajo del mínimo 4,5:1 para texto normal (WCAG 1.4.3). Es el color con el que se jerarquizan datos secundarios, así que el problema es sistémico y no puntual.

**Prueba.** getComputedStyle(document.querySelector('#indice ol.indice li.cap a span.n')).color -> 'rgb(255, 102, 20)'; fondo compuesto #FFFFFF; ratio WCAG = 3.42:1 (necesita 4.5). Confirmado por muestreo de píxel sobre captura CDP del rect del elemento: fondo dominante rgb(255,255,255), ratio 3.42:1. Conteo sobre 1564 elementos de texto: 127 con fg #FF6614 y ratio < 4.5. Selectores afectados: #indice ol.indice a>span.n, header.cap-tit>span.num, nav.cap-nav a>span, .gap-val, .c-estado, .c-base>a, .dg-toc a>i, .pl-intro-eti. Sobre crema #FAF6F3 baja a 3.16:1 y sobre #FFF4EF a 3.14:1.

**Corrección propuesta.** Reservar #FF6614 para superficies (botones, barras), no para texto. Para texto naranja sobre claro usar --bordo (#910D0D, 8,9:1) o un naranja oscuro tipo #A2480A (5,9:1 sobre blanco). Añadir un test que calcule el ratio de cada par token-de-texto/fondo en CI.

### A1-02 — ALTA

**Dónde.** Anexo B (#b1..#b7): .capa-num a 51,2 px; .i-num a 15 px; índice de capas .dg-capas a>i a 13,5 px. 29 elementos.

**Qué está mal.** --naranja-claro (#FFA44F) como texto sobre blanco da 2,15:1. En los .capa-num (51,2 px, peso 800) el umbral aplicable es 3:1 para texto grande y tampoco lo cumple; en los .i-num de 15 px debería llegar a 4,5:1.

**Prueba.** getComputedStyle(document.querySelector('#b1 header span.capa-num')) -> fontSize '51.2px', color 'rgb(255, 164, 79)', fondo #FFFFFF, ratio = 2.15:1 (necesita 3.0). Muestreo de píxel sobre el rect: fondo dominante rgb(255,255,255), ratio 2.15:1. Mismo valor en .i-num (15px/800) y en .dg-capas i (13.5px/700). 29 elementos con fg #FFA44F por debajo del umbral.

**Corrección propuesta.** Subir el token de texto a #C2410C (4,6:1 sobre blanco) o mantener #FFA44F sólo como relleno de barras e indicadores sin texto encima.

### A1-03 — ALTA

**Dónde.** Badges .dg-nivel del diagrama de niveles (N3, N4), botón primario 'Leer el informe ↓' del hero y .chip.activo.

**Qué está mal.** Texto blanco sobre naranja: sobre #FFA44F da 1,97:1 (N3 'Estructuras e incentivos') y sobre #FF6614 da 3,42:1 (N4 y el botón de 14 px). Ninguno llega a 4,5:1 y el badge N3 tampoco a 3:1. El estado «activo» es el que queda con el texto menos legible de todo el componente.

**Prueba.** getComputedStyle(document.querySelectorAll('.dg-nivel')[2]) -> color 'rgb(255,255,255)', backgroundColor 'rgb(255,164,79)', ratio 1.97:1. Para el botón: a.boton ('Leer el informe ↓', fontSize 14px, color #FFFFFF) sobre backgroundColor 'rgb(255,102,20)' -> 3.42:1, confirmado por muestreo de píxel (fondo dominante rgb(255,102,20)).

**Corrección propuesta.** En fondos naranja usar tinta (#272525): 5,9:1 sobre #FF6614 y 8,4:1 sobre #FFA44F. Alternativa: oscurecer el relleno a #A2480A para poder mantener el blanco.

### A1-04 — MEDIA

**Dónde.** .chip (pestañas N1–N4 del anexo B), .hs-cuenta / .hs-ayuda del bloque de cifras, .dg-tit, fuentes de evidencia. 31 elementos.

**Qué está mal.** --tinta-3 (#8C8585) sobre el crema --crema (#FAF6F3) da 4,28:1 y no alcanza 4,5:1. Sobre blanco da 4,64:1: pasa por 0,14, margen que cualquier antialiasing o cambio de fondo rompe. Se usa en 11–12,5 px, el peor caso.

**Prueba.** getComputedStyle(document.querySelector('.chip:not(.activo) i')).color -> 'rgb(140, 133, 133)', fondo #FAF6F3, ratio 4.28:1 (<4.5). Sobre blanco: 4.64:1. Muestreo de píxel confirma fondo rgb(250,246,243) y ratio 4.28. 31 elementos por debajo del umbral.

**Corrección propuesta.** Bajar --tinta-3 a #7A7272 (5,4:1 sobre crema) y usarlo sólo desde 12 px; para 11 px usar --tinta-2 (#4F4949, 8,3:1 sobre crema).

### A1-05 — ALTA

**Dónde.** Todo el documento. Origen: [data-source]::after (tooltip de fuente) en los 76 spans con atributo data-source.

**Qué está mal.** Los tooltips de fuente son pseudo-elementos de hasta 340 px centrados sobre su contenedor y con opacity:0, pero ocupan layout: generan scroll horizontal en todo el sitio de escritorio. El documento mide más que el viewport en 768, 1024, 1280 y 1440 px.

**Prueba.** document.documentElement.scrollWidth - clientWidth = 40 px @1280, 47 px @1440, 73 px @1024, 103 px @768 (0 px @360 y @420). Prueba de causa: inyectar '.entra span::after{display:none!important}' y remedir -> 0 px en 768 y en 1440; con '*::before,*::after{display:none}' también 0 px. Regla en el CSS: [data-source]::after{width:max-content;max-width:min(340px,72vw);left:50%;transform:translateX(-50%)}. 76 elementos con data-source.

**Corrección propuesta.** Añadir overflow-x:clip en html y body (no hidden, para no romper position:sticky) y limitar el tooltip con max-width:min(340px,calc(100vw - 32px)) más un desplazamiento que lo mantenga dentro del viewport.

### A1-06 — MEDIA

**Dónde.** Las 6 tablas (.table-wrap > table) a 360 px de ancho.

**Qué está mal.** Todas las tablas miden 560 px dentro de un contenedor de 328 px con overflow-x:auto: quedan 232 px (41% del ancho de la tabla) fuera de la vista y no hay sombra, degradado ni indicador de que se desplaza. La primera columna —el nombre del indicador o de la startup— es justo la que queda cortada.

**Prueba.** @360px: div.table-wrap clientWidth = 326, scrollWidth = 560; table.getBoundingClientRect().width = 560; parentW = 328; diferencia 232 px. Idéntico en las 6 tablas. El wrapper no tiene tabindex, role ni aria-label (los 6 devuelven null).

**Corrección propuesta.** Añadir al wrapper tabindex='0' role='region' aria-label='<nombre de la tabla> (se desplaza horizontalmente)' y una sombra lateral en el borde con scroll. Mejor: en ≤480 px convertir las tablas de 4–5 columnas en listas de pares etiqueta/valor.

### A1-07 — MEDIA

**Dónde.** #panorama (H2 'En pocas palabras' 40 px con H3 'El informe en siete cifras' 46,08 px); #indice/#equipo ('Sobre este informe' H2 40 px con H3 46,08 px); #discusion y #conclusion (H2 lateral 34,56 px con H3 de tarjeta 26 px).

**Qué está mal.** El rango tipográfico no sigue la jerarquía del documento: hay H3 más grandes que el H2 que los contiene y títulos de tarjeta casi del tamaño del título de sección. La vista no distingue «sección» de «tarjeta» y el lector pierde en qué nivel está.

**Prueba.** @1440: getComputedStyle('#panorama h2.titulo').fontSize = '40px' y getComputedStyle('#panorama .hs--cifras h3').fontSize = '46.08px' (H3 > H2). @360: 28 px vs 32 px (misma inversión). En #discusion la barra lateral usa H2 34,56 px y las tarjetas H3 26 px: relación 1,33x, insuficiente para separar niveles. H1 = 81,92 px.

**Corrección propuesta.** Fijar la escala por nivel (H1 80 / H2 44 / H3 28 / H4 18 px, relación ≈1,57) y que ningún H3 supere el H2 de su sección. Los títulos de tarjeta que hoy son H3 de 46 px deben ser H2 si abren sección o H3 de 28 px si son tarjeta.

### A1-08 — MEDIA

**Dónde.** Todo el documento: 30 tamaños de fuente distintos, 5 pesos, 2 familias.

**Qué está mal.** No hay escala tipográfica: los clamp() generan tamaños continuos y aparecen 7 tamaños fraccionarios (10,5 / 11,5 / 12,5 / 13,5 / 14,5 / 15,5 / 16,5 px) que no se distinguen a simple vista pero rompen el ritmo vertical. Con 30 pasos ningún salto comunica jerarquía.

**Prueba.** Recuento sobre todos los elementos con texto visible: fontSize distintos = 30 -> [10, 10.5, 11, 11.5, 12, 12.5, 13, 13.5, 14, 14.5, 15, 15.5, 16, 16.5, 17, 18, 19, 20, 22, 24, 26, 28, 30, 32, 36, 44, 48, 64, 72, 192] px; fontWeight distintos = 5 (400/500/600/700/800) con frecuencias 772/21/398/474/71; font-family = 2 (Poppins, Open Sans).

**Corrección propuesta.** Definir 7 tokens (--fs-xs 12, --fs-sm 14, --fs-base 16, --fs-md 20, --fs-lg 28, --fs-xl 44, --fs-2xl 80) y prohibir fontSize fuera de la escala; que los clamp() devuelvan valores de la escala y no medios píxeles.

### A1-09 — MEDIA

**Dónde.** Familia .hs-panel (21 tarjetas de los carruseles horizontales) y las .dg-* del panel lateral.

**Qué está mal.** La misma familia de tarjeta tiene 4 paddings distintos y 2 radios distintos según la instancia, más dos fondos (blanco y un marrón #2B2320 que no está en la paleta). A simple vista las tarjetas parecen de sistemas diferentes.

**Prueba.** getComputedStyle sobre los 21 .hs-panel: padding-top ∈ {0, 34, 40, 44} px, padding-left ∈ {0, 34, 42, 52} px, border-top-left-radius ∈ {22, 24} px, backgroundColor ∈ {rgb(255,255,255), rgb(43,35,32)}, box-shadow ∈ {none, 'rgb(236,230,226) 0px 0px 0px 1px'}. Desglose: .cifra 40/42, .tension 44/52, .indicador 34/34, .miembro 0/0.

**Corrección propuesta.** Un token de padding por densidad (--card-pad: 40px 42px) y --radius-lg: 24px para las cuatro variantes; si .tension necesita más aire, que sea un modificador explícito documentado y no un valor suelto.

### A1-10 — BAJA

**Dónde.** Badges de estado: .dg-nivel, .chip, .i-num, .hs-eti, .c-eti, .t-eti, .capa-num.

**Qué está mal.** Siete badges que cumplen la misma función visual (etiqueta chica) con geometrías incompatibles: radio 8 px vs 30 px vs 0, padding 8/10 vs 8/14 vs 0, y color de texto repartido entre #CC4700, #FF6614, #FFA44F y blanco. No existe un componente «badge».

**Prueba.** getComputedStyle: .dg-nivel -> padding 8px 10px, radius 8px, 12px/600, 4 fondos (#FFEBDD, #FFD2B0, #FFA44F, #FF6614). .chip -> padding 8px 14px, radius 30px, 13px/600, fondo #272525 o transparente. .i-num -> 15px/800 sin caja, color #FFA44F. .hs-eti/.c-eti/.t-eti -> sin caja, 11,5px/700, color #FF6614.

**Corrección propuesta.** Definir .badge con dos variantes (sólido / contorno), radius 8 px y padding 6px 10px, y convertir las 7 clases actuales en alias. Los estados semánticos (verde/ámbar/rojo) deben salir de tokens de estado.

### A1-11 — BAJA

**Dónde.** Colores computados en uso contra las variables :root: 17 colores fuera de paleta.

**Qué está mal.** La paleta declara 20 variables pero la página usa 30 colores. Los estados del semáforo (#2E7D4F, #E7F5EC, #A85A00, #FFF1E0), un azul (#3F5366, #E9EEF3), negro puro (#000000) y el marrón de tarjeta (#2B2320) están hardcodeados. El sistema de color documentado no es el que se aplica, así que un cambio de marca no se propaga.

**Prueba.** Recuento de getComputedStyle color/backgroundColor/borderColor sobre todos los elementos de texto contra las 20 variables :root: 17 colores sin token. Los más usados: #2E7D4F (97 usos), #E7F5EC (86), #A85A00 (74), #FFF1E0 (71), #3F5366 (19), #000000 (13). Contrastes de esos pares: #2E7D4F/#E7F5EC 6,40:1 y #A85A00/#FFF1E0 6,50:1 (pasan).

**Corrección propuesta.** Tokenizar los estados como --ok/--ok-bg, --warn/--warn-bg, --info/--info-bg y reemplazar #000000 por --tinta. Añadir un test que falle si aparece un color literal en el CSS compilado.

### A1-12 — MEDIA

**Dónde.** Inicio del documento (no existe), con 215 elementos enfocables y 21 <nav>.

**Qué está mal.** No hay enlace «saltar al contenido». Para llegar al informe por teclado hay que atravesar el encabezado fijo, el menú de capítulos y los 21 bloques de navegación. Es el fallo de accesibilidad más costoso de la página porque afecta a todo usuario de teclado o lector de pantalla en cada visita.

**Prueba.** Búsqueda de anchors cuyo texto empiece por 'saltar|ir al|skip' -> 0 resultados. document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]') filtrado por visibilidad -> 215 enfocables. El H1 es el segundo elemento de la secuencia de tabulación y el primer enlace interno útil ('En pocas palabras') aparece recién en el tab 21 de una muestra de 22 pulsaciones reales de Tab vía CDP.

**Corrección propuesta.** Insertar como primer elemento del <body> un <a href='#panorama' class='skip'>Saltar al contenido</a> visible sólo al recibir foco, con outline de 2 px y z-index por encima de la cabecera fija.

### A1-13 — BAJA

**Dónde.** Menú de capítulos (#menu > div.menu-int > div.menu-cab > h2) y hero (h1).

**Qué está mal.** El primer encabezado del documento es un H2 ('Capítulos') del menú lateral y el H1 aparece después, en el hero. Para un lector de pantalla el documento arranca en nivel 2 y el título real llega segundo.

**Prueba.** Secuencia de niveles en orden de DOM: [2, 1, 2, 2, 3, 2, 3, ...]. El H2 inicial es '#menu>div.menu-int>div.menu-cab>h2' ('Capítulos', 28 px); el H1 ('Inteligencia Artificial en Uruguay', 81,92 px) está en '#inicio>div.portada-fija>div.portada-texto>h1'.

**Corrección propuesta.** Mover el <h1> al principio del DOM o sacar el menú del flujo de encabezados (titularlo con aria-label en un <aside role=complementary> en vez de un <h2>).

### A1-14 — MEDIA

**Dónde.** Las 6 tablas del informe (posicionamiento, ecosistema, casos de uso, anexo C).

**Qué está mal.** Ninguna tabla tiene <caption> ni atributo scope en las cabeceras. Sin scope, un lector de pantalla no puede asociar el valor con su columna al recorrer una celda: el <th> existe pero no declara si encabeza fila o columna.

**Prueba.** Recuento por tabla: caption = false en 6/6; th con scope = 0 en 6/6 (hay 4, 5, 3, 2, 2 y 3 <th>, todos sin scope).

**Corrección propuesta.** Añadir <caption> con el título de la tabla (oculto visualmente si ya hay un h3 encima) y scope='col' en los th de la primera fila, scope='row' en la primera columna cuando haga de clave.

### A1-15 — BAJA

**Dónde.** Las 27 <img> del documento (miniaturas del menú, retratos del equipo, fotos de capítulo).

**Qué está mal.** Ninguna imagen declara width/height y el CSS global es sólo 'img{display:block;max-width:100%}', sin aspect-ratio: no hay reserva de espacio antes de que llegue el archivo y el layout depende de que el contenedor tenga alto fijo. En esta corrida el CLS medido fue 0 porque .marco y .hs-panel ya fijan alto, pero la protección es accidental, no declarada.

**Prueba.** [...document.images].filter(i=>!i.getAttribute('width')||!i.getAttribute('height')).length = 27 de 27. Única regla CSS sobre img: 'img { display: block; max-width: 100%; }'. PerformanceObserver de layout-shift con buffered:true durante la carga @360px -> CLS = 0, 0 entradas registradas.

**Corrección propuesta.** Añadir width/height intrínsecos (o aspect-ratio en CSS) a las 27 img, incluidas las 23 con loading='lazy'. Servir srcset: hoy las fotos de capítulo se piden a 673x1062 px para mostrarse a 460x518.

### A1-16 — BAJA

**Dónde.** Los 8 <video class='foto'> de portada, introducción y capítulos, y sus 8 posters.

**Qué está mal.** Los videos suman 36 MB y el de portada solo pesa 6,9 MB; los posters 1,2 MB. Sólo el poster de portada tiene <link rel=preload>. No hay alternativas por ancho ni cartel de carga: en móvil el hero tarda en tener imagen aunque el video esté en preload='none'.

**Prueba.** du -ch img/*.mp4 -> 36M total (portada 6,9M, infraestructura 6,6M, posicionamiento 5,2M, percepcion 4,7M, futuro 4,6M, casos 4,0M, estudiantes 2,0M, introduccion 1,5M); posters 1,2M; img/ completa 42M. Único <link rel='preload' as='image'>: img/portada-poster.jpg. Los 8 videos tienen poster y aria-label; ninguno tiene <track>. Todos los src devuelven HTTP 200 (curl).

**Corrección propuesta.** Bajar el hero a ≤1,5 MB (H.264 con CRF alto o AV1 con fallback), servir 720p en móvil vía <source media>, precargar sólo el poster del primer viewport y diferir el resto de los videos.

### A1-17 — BAJA

**Dónde.** Anexo B (#b1..#b7) y celdas de tabla: 272 elementos de texto a 10–10,5 px.

**Qué está mal.** Hay 263 elementos a 10 px y 11 a 10,5 px: en móvil, con la página al 100%, el texto de fuentes, notas y celdas queda por debajo del mínimo legible cómodo (12 px). Combinado con --tinta-3 sobre crema (A1-04) son los dos peores casos de lectura del informe.

**Prueba.** Recuento por fontSize: 10px -> 263 elementos, 10.5px -> 11. Ubicación por contenedor: div.cap-cuerpo 54, #b6 23, #b4 21, #b5 21, #b3 20, #b1 19, #b2 19, #b7 19, .table-wrap 9. En las tablas @360 las celdas usan 11px y 12,5px.

**Corrección propuesta.** Piso de 12 px para todo texto (fuentes al pie incluidas) y 13 px para celdas de tabla; si el bloque no entra, acortar el texto y no el tamaño.

### A1-18 — BAJA

**Dónde.** @media (prefers-reduced-motion:reduce) y los revelados .entra / .crono-hito / .l.

**Qué está mal.** La regla de movimiento reducido sólo pone las duraciones a 0,01 ms, pero el estado oculto (.js .entra:not(.visible){opacity:0}) sigue dependiendo de que IntersectionObserver agregue .visible. Si el observer no dispara (error de JS, contenedor oculto, pestaña en segundo plano) el contenido queda invisible y el modo reducido no lo rescata; el @media print sí lo fuerza, lo que confirma que el riesgo existe.

**Prueba.** CSS: '@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}...}' sin ninguna regla sobre .entra. En cambio '@media print{.js .entra,...{opacity:1!important;transform:none!important}}'. Medido con Emulation.setEmulatedMedia(prefers-reduced-motion:reduce): .entra conserva opacity '0' fuera del viewport y pasa a 1 sólo cuando el observer lo marca; el span .l del H1 queda con transform matrix(1,0,0,1,0,86) y 86 px recortados hasta que corre la animación.

**Corrección propuesta.** En el bloque de reduced-motion añadir '.js .entra,.js .crono-hito,.js .l{opacity:1!important;transform:none!important;clip-path:none!important}', igual que en print, dejando el revelado como adorno opcional.

## Verificado sin hallazgo

Se comprobó y **no** se encontró problema; queda como constancia para no volver a medirlo:

| Punto | Medición |
|---|---|
| Foco visible | 22/22 elementos tabulados muestran `outline: 2px solid rgb(255,102,20)` (o `box-shadow` de 1,5 px en los que tienen fondo propio). Ninguno queda sin indicador. El naranja #FF6614 sobre blanco da 3,42:1, por encima del 3:1 que pide un indicador de foco. |
| Assets 404 | 0 de 46. Los únicos no-200 son los dos `preconnect` (`fonts.googleapis.com`, `fonts.gstatic.com`), que no son recursos. El PDF del informe también responde 200. |
| `alt` en imágenes | 27/27 con atributo. Las 19 miniaturas del menú usan `alt=""`, correcto: van dentro de un enlace que ya tiene texto. Los 8 retratos y fotos llevan descripción real. |
| Posters de video | 8/8 videos con `poster`; 8/8 con `aria-label` descriptivo; `muted` + `playsinline` en todos. |
| Enlaces | 0 con texto vacío, 0 «clic aquí», 0 `href="#"`, 0 `href` ausente. |
| Orden de tabulación | Sigue el orden del DOM; 0 elementos con `tabindex` positivo. |
| Menú cerrado | `visibility:hidden` + `opacity:0` y **0 enfocables** dentro: no hay trampa de teclado en el cajón cerrado. |
| `lang` y landmarks | `lang="es"`; 1 `<main>`; 21/21 `<nav>` con nombre accesible. |
| Saltos de nivel de encabezado | No hay saltos (ningún H2→H4). El único problema de orden es el H2 inicial del menú (A1-13). |
| Overflow a 360/420 px | 0 px. El sitio no desborda en móvil; el desborde aparece sólo de 768 px para arriba (A1-05). |
| CLS | 0,000 con 0 entradas de `layout-shift` durante la carga a 360 px (ver A1-15: la causa es que los contenedores fijan alto, no que las imágenes reserven espacio). |

## Notas de método y límites

- **Contraste:** el CSS declara 20 variables de color, pero varias se aplican con alfa (`rgba(255,255,255,.88)`) o sobre imágenes. Por eso el ratio se calculó dos veces: composición de la cadena de ancestros y muestreo del píxel renderizado. Donde discrepan se informa el valor del píxel, que es el que ve el usuario.
- **El conteo de 188** excluye 6 falsos positivos del método de cadena (texto blanco del encabezado sobre la foto del hero: el `background-image` no aporta color y la cadena caía a blanco). El muestreo de píxel los descartó.
- **No verificado:** comportamiento en Safari y Firefox (sólo se midió Chromium). En particular la enfocabilidad por teclado de los `.table-wrap` con scroll: Chromium los enfoca con `focus()` programático, pero sin `tabindex` explícito no hay garantía en otros motores.
- **No verificado:** lector de pantalla real (NVDA/JAWS/VoiceOver). Las conclusiones de ARIA salen del árbol de accesibilidad de Chromium, no de una prueba con usuario.
- Los datos crudos de cada medición están en `/root/auditoria-informe-ia/diseno/raw/` (`contrast-raw.json`, `pixel-contrast.json`, `contrast-groups.json`, `responsive.json`, `overflow.json`, `images.json`, `inventory.json`).
