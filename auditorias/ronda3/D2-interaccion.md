# D2 — Pruebas de interacción (filtros, buscador, pestañas, carruseles, videos, teclado, móvil)

**Página:** https://tarsterminal.duckdns.org/informe-ia-2026/ · **HTML:** `/root/repo-informe-ia-2026/index.html`
**Método:** Chrome headless vía CDP (`Runtime.evaluate`, `Input.dispatchKeyEvent`), viewport 1280×577 y 360×740 (mobile, dSF 2). Sin capturas: todo se midió con `getBoundingClientRect`, `getComputedStyle` y estados del DOM. La pestaña se puso en primer plano (`Page.bringToFront`) porque estando oculta Chrome no dispara `scroll` ni `requestAnimationFrame` y los carruseles parecen congelados (falso positivo).
**Fecha:** 30-nov-2026. **No se modificó ningún archivo del repo**; los parches se validaron inyectando CSS en runtime y quitándolo después.

---

## Tabla de resultados

| # | Qué probé | Cómo lo reproduzco | Resultado | Evidencia | Arreglo propuesto |
|---|---|---|---|---|---|
| 1 | Filtros del Anexo A: 5 chips | Abrir Anexo A (`#anexo-a .pl-boton`), clic en cada `.chip`; contar `.evid` con altura > 0 | **OK** | Todas 54 · Confirmado 33 · Verificado 15 · Parcial 5 · No verificable 1. Idéntico a 1280 y a 360 px. `aria-pressed` y `.activo` se mueven con el chip correcto | — |
| 2 | Buscador: ILIA / CENDIA / Google | Escribir en `.matriz-barra input` (evento `input`) y contar filas visibles | **OK** | ILIA → 7 filas (todas con «ILIA»), CENDIA → 3, Google → 3. Al vaciar, vuelven las 54 | — |
| 3 | Buscador: sin resultados | Escribir `zzzz` | **FALLA (media)** | Quedan **dos mensajes distintos y simultáneos**: «No hay afirmaciones que coincidan con ese filtro.» (`.matriz-vacio`, inyectado por JS) y «Ninguna afirmación coincide con ese filtro.» (`.matriz-vacia`, línea 1641). Ambos `display:block`, apilados (h=79 y h=107 px) | Dejar **una** sola fuente de verdad: conservar el `<p class="matriz-vacia">` y el primer bloque JS (2458-2474, el que normaliza acentos) y **eliminar el segundo script** (2548-2594) que inyecta `.matriz-vacio`. Validado: ocultando `.matriz-vacio` queda un solo aviso (y quitando el segundo script se mantiene también la búsqueda sin tildes) |
| 4 | Buscador: acentos | Buscar `formación` y luego `formacion` | **FALLA (media)** | `formación` → 1 fila; `formacion` → 0 filas (y los dos avisos del punto 3). Causa: hay **dos implementaciones** del filtro; la primera normaliza (`norm()`, líneas 2462-2465) y la segunda (2548-2594) usa `toLowerCase()` sin normalizar y además escribe `style.display='none'`, que gana sobre la primera | Quedarse con la versión que normaliza y **usar una sola**: el mismo `norm()` en el buscador de la línea 2539, o eliminar ese segundo script |
| 5 | Pestañas N1–N4 de B.1…B.7 (28 botones) | Abrir Anexo B, en cada bloque clic en sus 4 `[role=tab]`; medir los 4 `.nivel` | **FALLA (crítica)** | Los 28 botones cambian `aria-selected`, `tabindex` y el `hidden` del panel, **pero los 4 paneles siguen renderizados a la vez**: en B.1 las alturas son 289/368/289/289 px en los 4 clics (idénticas siempre). Causa: `.nivel{display:grid}` (línea 733) pisa el `display:none` que el navegador aplica a `[hidden]`; la única regla que lo corrige es `@media print` (línea 986). Resultado: cada bloque muestra N1+N2+N3+N4 concatenados (contenido cuadruplicado) y las pestañas no hacen nada visible | Añadir en pantalla `.nivel[hidden]{display:none}` (y dejar el `!important` solo dentro de `@media print`). Validado en runtime: con esa regla, B.1 pasa a mostrar **1** panel y el clic en N2 cambia el contenido |
| 6 | Pestañas: contenido vacío o duplicado | Igual que 5, midiendo `innerText.length` de cada panel | **OK (contenido)** / **FALLA (duplicación visual, punto 5)** | Los 28 paneles tienen contenido propio (446–1139 caracteres; ninguno < 40). No hay textos repetidos entre N1–N4, pero se ven los 4 juntos | Ver 5 |
| 7 | Pestañas: teclado | Foco en N1 de B.1, `ArrowRight` | **OK** | Selección pasa a N2, `hidden` 1011, foco en el índice 1, anillo 2 px | — |
| 8 | Semántica de las pestañas | Inspeccionar atributos | **FALLA (baja)** | Los paneles `.nivel` no tienen `role="tabpanel"`, ni `id`, ni `aria-controls`/`aria-labelledby`; los `[role=tab]` no tienen `id` ni `aria-controls`. Un lector de pantalla anuncia «tab» sin relación con su panel | Añadir `id` a tabs y paneles, `aria-controls` en el tab y `role="tabpanel" aria-labelledby` en el panel (el JS de la línea 2489 ya tiene el índice) |
| 9 | Carruseles: botones anterior/siguiente | Buscar controles dentro de los 4 `.hs` | **FALLA (media)** | **No existe ningún botón** en Equipo (4 fotos), Cifras (7), Tensiones (3) ni Indicadores (7): `0` botones por carrusel. El único «avance» es el scroll de la página; `.hs-flecha` es un `span` decorativo (`tabindex=-1`) y el pie solo tiene contador + barra + «Seguí bajando →» | Si se quiere cumplir el requisito: dos `<button>` con `aria-label="Anterior/Siguiente"` que muevan la pista (en modo fijo, desplazar el scroll de la página `h._dist/(n-1)`; en móvil, `pista.scrollBy`). Si el diseño es solo scroll, documentarlo y quitar la expectativa |
| 10 | Carruseles: contador vs tarjeta al frente | Scroll de 2301 a 3551 px (Equipo) y de 4966 a 8866 (Cifras), leyendo `.hs-cuenta` y qué `.hs-panel` cruza el centro | **FALLA (media)** | El contador va **una tarjeta adelantado** y llega al total antes de tiempo. Equipo: en y=2651 dice «2 / 4» con la foto 1 al centro; en y=3201 dice «4 / 4» con la **foto 3** al centro (la 4 nunca se centra: `translate` máximo −851 px la deja en x=821). Cifras: en y=7666 dice «6 / 7» con la tarjeta 5 al centro; en y=8266 dice «7 / 7» con la 6 al centro; al final (y=8866) «7 / 7» y ninguna al centro | Calcular el índice por la tarjeta que cruza el centro (igual que el `findIndex` de la prueba) en vez de `Math.round(p*(total-1))+1` (línea 2191), o alinear el cálculo de `p` con la posición real de cada panel |
| 11 | Carrusel en móvil (360) | Scroll vertical dentro de `#equipo`; intento de `pista.scrollLeft` | **OK (avance) / detalle** | A 360 px el carrusel sigue en modo fijo (`hs-fijo`) y **la pista no se desliza con el dedo**: `scrollLeft` queda en 0 porque la pista va con `overflow:visible` y `transform`. El avance es por scroll vertical (1/4 → 2/4 con la tarjeta 2 al centro → 3/4 con la 3). No hay swipe ni botones | Si se esperaba swipe en móvil, desactivar `hs-fijo` bajo 700 px y dejar la pista con `overflow-x:auto` + `scroll-snap` |
| 12 | Videos: los 8 cargan | Scroll a cada sección con `<video>`; leer `readyState`, `error`, `duration` | **OK** | 8/8 con `readyState=4`, `error=null`, duración 10 / 7,9 / 10 / 10 / 5 / 10 / 7,9 / 10 s (portada, introducción, posicionamiento, casos, estudiantes, infraestructura, percepción, conclusión) | — |
| 13 | Videos: arrancan y pausan | `video.play()` en portada y en un lateral; leer `currentTime` a 1 s | **FALLA (baja / por diseño)** | Los 7 videos «cinemagraph» están **scrubbeados por el scroll**: se inicializan en pausa y el bucle rAF (líneas 2442-2445) reescribe `currentTime` según `--pp`. En la portada, tras `play()` (resuelve OK) `currentTime` sigue en 0 y `readyState` cae a 1; el avance solo ocurre al scrollear (pp 0,38 → t=3,82; pp 0,77 → t=7,67). El video en bucle de Introducción sí reproduce solo (t 5 → 6,96 → 0,5 al reiniciar) | Ninguno de los 8 tiene `controls`: si se esperaba play/pausa de usuario hay que añadirlo; si son fondos decorativos, el comportamiento es correcto y conviene no prometer «play/pause» |
| 14 | Teclado: foco visible en controles | `Tab` real por cabecera, chips, buscador, pestañas | **OK (mayoría)** | Enlaces, `#abrirMenu`, chips, pestañas y enlaces de capítulo: `outline: 2px solid rgb(255,102,20)`. Buscador: `box-shadow` interior 2 px naranja. `Enter` (con `text='\r'`) y `Espacio` activan los chips (33 filas) | — |
| 15 | Teclado: foco en citas `[data-source]` | Foco en un `span[data-source]` de B.1 | **FALLA (baja)** | 75 elementos con `tabindex="0"`; el foco deja `outline:none` y `background-color` transparente (la regla `[data-source]:focus{background:var(--c-accent-glow)}` no aplica el color). Solo aparece el globo `::after` (opacity 1), que sí es visible pero no es un anillo de foco | Cambiar a `[data-source]:focus-visible{outline:2px solid var(--naranja-vivo)}` y revisar por qué el `background` computa transparente |
| 16 | Teclado: foco dentro de anexos cerrados | Foco en `#anexo-a .pl-boton`, luego `Tab` | **FALLA (alta)** | Anexo A cerrado: el primer `Tab` entra al chip «Todas 54» (y siguen Confirmado, Verificado…). El chip mide 37 px pero está **detrás del encabezado** (`elementFromPoint` devuelve `.pl-boton`): foco invisible. Hay **8 tabulables** en A y **16 en B** con la sección cerrada (`.pl-cuerpo` mide 0 px pero sus hijos siguen en el flujo y son enfocables) | Poner `inert`/`aria-hidden="true"` al `.pl-cuerpo` mientras esté cerrado (y quitarlo al abrir), o `visibility:hidden` para sacarlo del orden de tabulación |
| 17 | Móvil 360: desborde horizontal | `Emulation.setDeviceMetricsOverride(360×740, mobile)`, medir `documentElement.scrollWidth` en inicio, introducción, Anexo A, Anexo B, equipo, panorama, discusión, Anexo C, referencias | **OK** | `scrollWidth = 360` en todas las secciones (y con los anexos abiertos). Única pieza más ancha: una `TABLE` de 560 px dentro de `.table-wrap` con scroll horizontal propio (no desborda el documento) | — |
| 18 | Móvil: acceso al informe | Cargar a 360 px | **OK con fricción (baja)** | Aparece el aviso «Mejor en una pantalla grande» con botón **Entendido**; antes hay que esperar la precarga (barra al 99 %, «Terminando de cargar…»). Al pulsar Entendido, el informe queda navegable y sin desborde | Aceptable; conviene que el botón no dependa de descargar los 8 videos (~45 MB) en móvil |

---

## Resumen por gravedad

**Crítica (1)**
- **Pestañas N1–N4 sin efecto visible (28/28).** `.nivel{display:grid}` anula `[hidden]`; cada bloque B.1–B.7 muestra sus cuatro niveles apilados y las pestañas solo cambian ARIA. Es el defecto más visible de la página y explica por sí solo la sensación de «contenido duplicado». Arreglo de una línea + validación hecha.

**Alta (2)**
- **El foco de teclado entra en los anexos cerrados** (8 controles en A, 16 en B): se tabula a elementos invisibles, sin anillo, con el encabezado encima.
- **Contadores de carrusel descuadrados (1280 px)**: van una tarjeta adelantados y alcanzan «N / N» con la penúltima tarjeta al frente (Equipo 4/4 con la foto 3; Cifras 7/7 con la 6).

**Media (3)**
- **Sin botones anterior/siguiente** en ninguno de los 4 carruseles (solo scroll).
- **Dos mensajes de «sin resultados»** a la vez en el Anexo A.
- **Búsqueda sin normalización de acentos** (`formacion` ≠ `formación`) por dos scripts de filtro en conflicto.

**Baja (4)**
- Pestañas sin `role="tabpanel"`/`aria-controls`; buscador sin nombre accesible (solo `placeholder`).
- 75 citas `[data-source]` enfocables sin anillo de foco.
- Videos sin controles y `play()` anulado por el scrub (si se esperaba control de usuario).
- Precarga de ~45 MB antes de mostrar el informe; en móvil exige un clic extra en «Entendido».

**OK verificado**: los 5 filtros con sus números exactos (54/33/15/5/1), búsqueda ILIA/CENDIA/Google, restauración al vaciar, las 7 pestañas responden a flechas, los 8 videos cargan sin error, el video en bucle reproduce, foco visible en enlaces/botones/chips/input/pestañas, y **cero desborde horizontal a 360 px** en todas las secciones.

---

## Notas de método (para reproducir)

1. **Pestaña en primer plano**: si el documento está `hidden`, Chrome no emite `scroll` ni ejecuta `rAF`; los carruseles parecen no moverse y `Input.dispatch*` da timeout. Hay que llamar `Page.bringToFront` antes de medir scroll.
2. **Enter con CDP**: sin `text='\r'` un `<button>` no recibe clic (falso positivo comprobado con un botón de control). Con `text` funciona.
3. **Filtros y buscador**: se disparan con `input.dispatchEvent(new Event('input',{bubbles:true}))`; el chip, con `.click()`.
4. **Móvil**: el override de métricas se aplica **después** de navegar (se pierde al recargar); el aviso de pantalla chica hay que cerrarlo con `#cgOk`.
5. El renderer de este Chrome headless se cayó dos veces tras sesiones largas con la página y los 8 videos cargados (pestaña a `about:blank`). No se pudo atribuir a la página; se menciona para que otra ronda no lo confunda con un fallo del sitio.
