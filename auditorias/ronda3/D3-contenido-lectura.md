# D3 — Contenido visible y experiencia de lectura

**Página:** https://tarsterminal.duckdns.org/informe-ia-2026/ — HTML en `/root/repo-informe-ia-2026/index.html`
**Fecha:** 30-nov-2026
**Método:** Chromium headless propio (Playwright 1234) por CDP, sin capturas ni lectura por visión. Viewports emulados **1280×900** y **360×740** (móvil). Todo lo que sigue sale de `getComputedStyle`, `getBoundingClientRect`, `elementsFromPoint`, muestreo de píxel sobre captura y eventos de consola/red reales. El cargador bloquea el scroll hasta que termina: se esperó su salida antes de medir.

---

## Tabla de hallazgos

| # | Qué revisé | Resultado | Evidencia (texto o medida) | Arreglo propuesto |
|---|---|---|---|---|
| 1 | Rutas y nombres de archivo en texto visible | **OK** | 0 coincidencias de `*.html`, `*.md`, `*.pdf`, `*.png`, `*.js`, `/root/`, `/home/`, `C:\`, `file://` en 116.647 caracteres de `innerText`. El único archivo enlazado es el PDF público: `informe-ia-uruguay-2026.pdf`. | — |
| 2 | Marcadores de proceso (TODO, FIXME, pendiente, borrador, «revisar») | **OK** | 0 TODO/FIXME/borrador/placeholder. «pendiente» solo aparece en `aria-label` del gráfico (*«Gráfico de pendiente»*, sentido geométrico) y «revisar» una vez en prosa legítima: «evita **revisar** el diseño de la evaluación». | — |
| 3 | Comentarios HTML que llegan al navegador | **OK** | 13 comentarios, todos estructurales: `<!-- ═══ PORTADA ═══ -->`, `<!-- ═══ CAPÍTULOS ═══ -->`, `<!--hs-->` / `<!--/hs-->`. Ninguno contiene notas, nombres de archivo ni instrucciones. | — (opcional: borrar `<!--hs-->` en el build si se quiere source limpio) |
| 4 | Atributos `data-*` visibles en el DOM | **OK** | 18 nombres (`data-source`, `data-num`, `data-peso`, `data-filtro`, `data-estado`, `data-copiar`, …). `data-source` contiene citas bibliográficas; el resto son valores de gráfico. Sin rutas ni notas. | — |
| 5 | Nombres de personas / correos internos | **OK, con confirmación pendiente** | Figuran 4 personas en «Equipo a cargo del informe»: Matías Fuster (CTO), Gustavo Rodríguez (Innovación y UX), Nicolás Corso (Gen AI), Antonio Rama (Gen AI). Único correo: `desarrollo@solcre.com` («Sugerencias o correcciones»). No hay otros nombres de equipo ni correos personales. | Confirmar con el cliente que los 4 nombres y roles son los que deben publicarse. |
| 6 | Cantidad de tooltips de fuente | **OK** | **75 elementos** `[data-source]` en el DOM (el comentario del código dice «76»: desfasado). Todos tienen `tabindex="0"`, ninguno dentro de `aria-hidden`. | Corregir el comentario `/* … 76 elementos … */` a 75. |
| 7 | Tooltips se leen completos (sin recorte) | **OK** | 75/75: `scrollHeight == clientHeight` y `scrollWidth == clientWidth`. El más largo tiene **441 caracteres** («un sistema que se propone identificar por satélite qué chacras…») y se dibuja en 340×189 px, completo. | — |
| 8 | Tooltips no se salen de la pantalla | **OK** | 75/75 dentro del viewport a 1280 (clamp `x = max(8, min(x, vw-tw-8))`) y a 360 (hoja inferior `left:12px; right:12px`, alto máximo 28 % de la pantalla). | — |
| 9 | **Tooltips que tapan el texto** | **FALLA** | Con el ancla al 45–55 % de la pantalla: **16 de 75 tapan el párrafo que se está leyendo**, **26 de 75 tapan un título** (normalmente el H2 de la sección) y **3 de 75 quedan sobre la cabecera fija**. Ejemplos medidos: «67,0 puntos» → globo 340×95 en (8, 327) sobre el propio párrafo de *Posicionamiento regional*; «22,5% de la población» → 340×114 en (397, 366); «aprobada el 21 de noviembre de 2024 por el Comité Estratégico del Sector Público para la IA y Datos» → 340×76 en (705, 404); en el Anexo B los 7 tooltips de las citas (`«Uruguay es el tercer país de América Latina…»`, `«La gobernanza de IA de Uruguay mejoró de 69,43…»`, …) tapan el texto citado. En la cabecera caen «Es una consolidación entre empresas uruguayas» (y=44), «156 nodos de atención remota, con meta de 200» (y=41) y «Microsoft AI for Good Lab» (y=8). | Causa: `posicionar()` calcula `y = r.top − th − 12` sobre el **bloque** (`p`), no sobre el ancla, y cuando el párrafo es más alto que la pantalla cae al clamp `Math.max(pad, …)` = 8. Arreglo: anclar al `el` (no al bloque), elegir lado con más espacio libre (`el.top` vs `vh − el.bottom`), y acotar a `[cab+8, vh − th − 8]`; si ningún lado alcanza, reducir a `max-width:min(320px, 60vw)` antes de partir el párrafo. |
| 10 | Tooltips con teclado | **OK** | 75/75 con `tabindex="0"`; `focus()` dispara el mismo `focusin` que usa Tab → `opacity` pasa de 0 a 0.98 y `focusout` la devuelve a 0. Se agrega `aria-describedby="tip-src"` al abrir. *(Nota de instrumento: el envío de Tab real no funciona en este headless —se probó contra un botón de control y tampoco—, así que la vía de teclado se verificó por el evento de foco, que es el que dispara Tab.)* | Sumar `Escape` para cerrar y `pointer-events:auto` si se quiere poder seleccionar/copiar la fuente. |
| 11 | Contraste — texto principal | **OK** | Cuerpo 16,5 px `rgb(79,73,73)` sobre `#FAF6F3` = **8,20:1**; sobre `#FFFFFF` = **8,82:1**. Títulos `rgb(39,37,37)` = **14,18:1** (crema) / **15,24:1** (blanco). Listas 15 px `rgb(61,56,56)` = **10,73:1**. | — |
| 12 | Contraste — textos secundarios (gris `#8C8585`) | **FALLA** | **3,62:1 sobre blanco** y **3,36:1 sobre crema**, en 11–12,5 px (umbral AA 4,5:1). Afecta a **31 grupos / 296 elementos**: «Fuente» (10 px, 81 casos), `.evid-fuente` (12,5 px, 53 casos), `.nivel-fuente` (28), pies de figura (`CENIA/CEPAL, octubre de 2026`), `.b-nom`/`.b-val` de las barras («Chile», «71,4»), `.pl-meta` («54 afirmaciones»). | Subir el token `--tinta-3` de `#8C8585` a ~`#6E6767` (≈5,2:1 sobre blanco) o usar `#6F6866` solo para texto ≥12 px. |
| 13 | Contraste — naranja `#FF6614` sobre blanco | **FALLA** | **2,93:1** (blanco `#FFF`) y **2,73:1** (crema `#FAF6F3`), medido también por píxel (fondo dominante 85–93 % del recuadro). Afecta a 19 grupos: «Leer el capítulo →», «Siguiente →» (31 casos), `.c-eti` «Posicionamiento regional», `.b-val` «67,0», `.gap-val` «22,5%», numeración «2.1», «01», «Edición». | Reservar `#FF6614` para rellenos y filetes; para texto usar `#C2410C`-`#B23A00` (≈4,6–5,2:1) o subir tamaño a ≥24 px (donde 3:1 alcanza). |
| 14 | Contraste — naranja claro `#FFA44F` | **FALLA** | **1,97:1 sobre blanco** (verificado por píxel): índices «2.1» (13 px), «01» (15 px), «B.1» (51,2 px). Incluso a 51 px el umbral es 3:1 y no llega. | Oscurecer a `#B45309` (4,9:1) o pasar esos números a `--tinta-3`; si son decorativos, marcarlos `aria-hidden` (hoy no lo están: los lee el lector de pantalla). |
| 15 | Contraste — CTA «Leer el informe ↓» y botón «Entendido» | **FALLA** | Blanco sobre `#FF6614` = **2,93:1** (`.boton`, 14 px/600) y **2,94:1** (botón del aviso móvil, 16 px). Es el botón más visible de la portada. | Texto `#272525` sobre `#FF6614` da **5,2:1** y conserva la marca (así ya están los chips N4); o fondo `#C2410C` con blanco (4,6:1). |
| 16 | Tablas a 1280 | **OK** | 6 tablas: 638 px dentro de cajas de 640 px y 740 dentro de 742. `scrollWidth == clientWidth`, sin scroll horizontal, sin desborde de viewport. | — |
| 17 | Tablas a 360 | **FALLA (parcial)** | Las 6 tablas miden 560 px dentro de una caja de 328 px: **234 px quedan ocultos** y hay que arrastrar. El contenedor tiene `overflow-x:auto` (funciona, no rompe la página: `document.scrollWidth = 360`), pero no hay sombra, degradado ni leyenda que avise que se puede desplazar; a simple vista la tabla aparece cortada. | Añadir indicador de scroll (`mask-image`/sombra al borde + texto «Desliza para ver más» visible solo <640 px) y fijar la primera columna. |
| 18 | Desborde horizontal de la página | **OK** | `document.documentElement.scrollWidth` = **1280** con viewport 1280 y **360** con viewport 360. Los únicos elementos fuera del viewport son las fotos decorativas `.foto` (sangrado a propósito, recortadas por su contenedor). | — |
| 19 | Palabras partidas | **FALLA** | A 1280, **8 cortes reales dentro de palabra** en la Tabla 2 (rondas): «Ciberseguridad» en celda de 113 px con `padding:10px 16px` → 81 px útiles para una palabra de 96 px, se parte en «Ciberseguri / dad» sin guion; igual «Múltiple», «organizacional» (de «IA organizacional»), «Automatización», «Biotecnología», «Agropecuario» (×2), «Experimental». A 360 se suma «investigadores». El cuerpo no parte palabras: los otros 29 cortes son URLs y fechas entre paréntesis (`(UR-L1208);`, `https://…`), que sí conviene que corten. | `td{hyphens:auto}` con `lang="es"` (ya está `lang="es"`) y/o `overflow-wrap:normal` en celdas cortas, o bajar el `padding` lateral a 10 px y dar `min-width` a esa columna. |
| 20 | Títulos huérfanos | **OK** | 59 `h2`/`h3` en el DOM (53 visibles): el chequeo de «salto al siguiente bloque de texto» no marcó ninguno suelto; los 7 avisos del barrido corresponden a títulos dentro de paneles laterales fijos (`.dg`), que tienen su contenido en el mismo panel. Ninguno queda como último elemento de su contenedor ni seguido de una figura/tabla sin texto. | — |
| 21 | Contador de progreso de lectura | **OK (con observación de a11y)** | `#progreso` escala 0 → **0,250** → **0,500** → **1,000** en 0 / 25 / 50 / 100 % del recorrido, y `#actual` anuncia la sección («2.4 · Casos de uso sectoriales»). No expone `role="progressbar"` ni `aria-valuenow`. | Añadir `role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="<n>"` al span. |
| 22 | Aviso «Mejor en una pantalla grande» (≤820 px) | **OK** | Texto completo: «Este informe fue diseñado para verse en computadora: tiene videos y recorridos que avanzan con el scroll. En el celular se lee completo, pero para la mejor experiencia te recomendamos abrirlo en una PC.» Caja 328×422, botón «Entendido» 280×52 y **primero en el orden de tabulación** (`idxBoton: 0` de 244 tabbables), con `:focus-visible` y `outline: solid`. | Texto de apoyo `#cgOkNota` cambia a «Todo listo para leer» mientras el botón sigue bloqueando: conviene decir «Toca Entendido para entrar». |
| 23 | Errores de consola y de red | **OK** | **0** `console.error`/`warn`, **0** `Runtime.exceptionThrown`, **0** respuestas HTTP ≥400 en carga + recorrido completo con rueda hasta el final, a 1280 y a 360 (3 recorridos). 0 imágenes rotas (`naturalWidth === 0`); 8/8 videos con `readyState 4` a 1280. | — |
| 24 | Bloqueo de lectura por el cargador | **FALLA (experiencia)** | `html.cargando` (scroll bloqueado, `overflow:hidden`) se quita recién a los **8,32 s** con `loadEventEnd` a 3,27 s; el artículo no se puede mover hasta entonces. | Reducir el tope: cerrar en cuanto fuentes + primer video estén listos, o a 2,5–3 s como máximo, y dejar el resto cargando en segundo plano. |

---

## Tooltips: conteo y comportamiento

| Métrica | Valor medido |
|---|---|
| Elementos `[data-source]` en el DOM | **75** (el comentario del código dice 76) |
| Con `tabindex="0"` | 75 / 75 |
| Abren con `focus` (equivalente a Tab) | 75 / 75 (`opacity` 0 → 0.98; `focusout` → 0) |
| Abren con cursor (`mouseover`) | 75 / 75 (probado por evento real; el movimiento de mouse por CDP no aterriza en este headless, sí `elementFromPoint` sobre el span) |
| Cortados / fuera de pantalla | **0 / 75** |
| Texto truncado dentro del globo | **0 / 75** (el más largo: 441 caracteres, 340×189 px) |
| Tapan el párrafo que se lee | **16 / 75** |
| Tapan un título (h2/h3) | **26 / 75** |
| Quedan sobre la cabecera fija | **3 / 75** |
| Tapan el ancla que los abre | 0 / 75 |

Los tres que se suben a la cabecera, con su texto exacto y su `y`: «Es una consolidación entre empresas uruguayas» (44 px), «156 nodos de atención remota, con meta de 200» (41 px), «Microsoft AI for Good Lab» (8 px) — todos dentro de `.tip-src` con `z-index:120` sobre la cabecera (`z-index:50`), así que tapan el logo y «Descargar PDF».

## Contrastes medidos (1280×900, texto visible con color propio)

| Elemento | Texto | Fondo real | Tamaño | Ratio | AA |
|---|---|---|---|---|---|
| Cuerpo | `rgb(79,73,73)` | `#FAF6F3` | 16,5 px | **8,20:1** | OK |
| Cuerpo sobre tarjeta | `rgb(79,73,73)` | `#FFFFFF` | 16,5 px | **8,82:1** | OK |
| Títulos | `rgb(39,37,37)` | `#FAF6F3` | 23–28 px | **14,18:1** | OK |
| Listas / datos | `rgb(61,56,56)` | `#FAF6F3` | 15 px | **10,73:1** | OK |
| Pie de figura `.fig-label` | `rgb(204,71,0)` | `#FFFFFF` (píxel 97 %) | 13 px | **4,70:1** | OK (límite) |
| Fuentes y metadatos | `#8C8585` | `#FFFFFF` | 10–12,5 px | **3,62:1** | **FALLA** |
| Fuentes sobre crema | `#8C8585` | `#FAF6F3` | 11–12 px | **3,36:1** | **FALLA** |
| Naranja de acento | `#FF6614` | `#FFFFFF` | 11–16 px | **2,93:1** | **FALLA** |
| Naranja de acento sobre crema | `#FF6614` | `#FAF6F3` | 11,5 px | **2,73:1** | **FALLA** |
| Números de índice | `#FFA44F` | `#FFFFFF` | 13–51,2 px | **1,97:1** | **FALLA** |
| CTA «Leer el informe ↓» | `#FFFFFF` | `#FF6614` | 14 px/600 | **2,93:1** | **FALLA** |
| Botón «Entendido» (móvil) | `#FFFFFF` | `#FF6614` | 16 px | **2,94:1** | **FALLA** |

**Balance:** 1.477 elementos de texto medidos → **532 (36 %) por debajo de AA**, agrupados en 56 combinaciones: 30 del gris `#8C8585`, 19 del naranja `#FF6614`, 4 del naranja claro `#FFA44F`, 2 del `#CC4700` y 1 del verde `#2E7D4F`. El texto de lectura (cuerpo, títulos, listas) está bien; lo que falla es la capa de metadatos y los acentos de color.

---

## Notas de método y límites

- El navegador del arnés compartido no puede scrollear esta página por `scroll-behavior:smooth` + pestaña en segundo plano; todas las medidas se hicieron en Chromium headless propio con emulación de viewport y rueda real, que es lo que ve un visitante.
- Los ratios se calcularon componiendo alfa de color y de fondos ancestros, y los seis casos dudosos se re-midieron **por píxel** sobre captura (fondo dominante del recuadro) para descartar fondos pintados por pseudo-elementos. Los resultados coincidieron con el CSS.
- No se modificó ningún archivo del sitio. Artefactos de esta ronda en `/root/revision-informe-ia/ronda3/` (`cdp.js`, `medir.js`, `medir2.js`, `ttsec.js`, `probe_*.json`, `m1280.json`, `m360.json`, `t360.json`, `shots/`).
