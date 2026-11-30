# D1 — Navegación y enlaces (probados como un visitante)

**Página:** https://tarsterminal.duckdns.org/informe-ia-2026/ · **HTML:** `/root/repo-informe-ia-2026/index.html` (idéntico al servido: md5 `0037893581cbea64d5bcc779114390b2` en ambos)
**Método:** Chromium headless vía CDP (`browser_exec`: `Runtime.evaluate` para clics y lectura del DOM; `Page.bringToFront` para que el scroll suave corra). Viewport 1280×577 y 390×844 (mobile). Sin capturas: todo se midió con `getBoundingClientRect`, `getComputedStyle` y el estado del DOM. Los destinos externos se verificaron con `web_extract` y `curl`.
**Fecha:** 30-nov-2026. **No se modificó ningún archivo del repo ni del servidor.**

> **Aviso de método (evita un falso positivo):** la herramienta de prueba antepone `🐴 ` a `document.title` en **todas** las pestañas (también en `example.com`). El `<title>` real se leyó del HTML servido y del `fetch()` del propio documento; el emoji no es de la página.

---

## Tabla de resultados

| # | Qué probé | Cómo lo reproduzco | Resultado | Evidencia | Arreglo propuesto |
|---|---|---|---|---|---|
| 1 | Inventario de anclas internas | `document.querySelectorAll('a[href^="#"]')` y `[...document.querySelectorAll('[id]')]` | **OK** | 132 enlaces, 46 hashes únicos, **0 hashes sin `id`**, **0 `id` duplicados**, 0 `href="#"` vacíos. Todos los `id` de destino existen en el DOM | — |
| 2 | Los 132 enlaces internos, uno por uno (clic real + medición tras el scroll) | Clic en `document.querySelectorAll('a[href^="#"]')[i]`; esperar a que `scrollY` se estabilice; comparar `target.getBoundingClientRect().top` con `#cabecera.getBoundingClientRect().bottom` | **OK (129/132)**; los 3 restantes son `#inicio` (correctos) | `cabBottom=64`, `scroll-padding-top=72`. De los 129 destinos de sección, **122 aterrizan a `top=72`** (8 px por debajo de la barra; nada tapado) y **7** (los bloques `#b1`…`#b7` del Anexo B) a `top=152`, también visibles. Los 3 `#inicio` (logo, botón ↑ y «Volver al inicio`) dejan `scrollY=0`, que es el comportamiento correcto: en la portada la cabecera es translúcida (`rgba(255,255,255,.055)`) | — |
| 3 | Cabecera, logo `a.marca → #inicio` | Desde una sección (`#panorama`), clic en `.marca` | **OK** | `scrollY: 4027 → 1902 → 345 → 26 → 0`; hash `#inicio` | — |
| 4 | Cabecera, «En cifras» `→ #panorama` | Desde la portada, clic en `.acciones a[href="#panorama"]` | **OK** | `scrollY=4027`, `#panorama.top=72`, `cabBottom=64` | — |
| 5 | Cabecera, «Anexos» `→ #anexo-a` | Clic en `.acciones a[href="#anexo-a"]` | **OK** | `scrollY=41311`, `top=72`; el acordeón se abre solo: `#anexo-a.className = "cap cap--anexo cap--plegable abierto listo"` y se ve «Matriz de evidencia y validación» | — |
| 6 | Menú «Capítulos»: las 20 entradas, **con el menú abierto** | `#abrirMenu.click()`, luego clic en cada `#menu .menu-grilla a`; comprobar que el menú se cierra | **OK (20/20)** | Las 20 aterrizan a `top=72`. Al cerrar: `#menu.className="menu"`, `body.className="js"`, `aria-expanded="false"`. `Escape` también cierra (`class="menu"`, `aria-expanded="false"`) | — |
| 7 | Riel lateral derecho (9 enlaces) | Clic en cada `#riel a` | **OK (9/9)** | `top=72` en los 9 | — |
| 8 | Índice: las 20 filas del `<ol class="indice">` | Clic en cada `#indice ol.indice > li > a`, leyendo el destino | **OK (20/20)** | Equipo, En pocas palabras, 1, 2, 2.1–2.8, 3, 4, 5, Anexo A, Anexo B, Anexo C, Glosario, Referencias: **las 20 a `top=72`**. La etiqueta de cada fila coincide con el `data-titulo` de su sección | — |
| 9 | Cobertura del índice: ¿están los 19 capítulos y los 3 anexos? | Comparar las 20 filas con el CONTENIDO del PDF (`pdftotext`) y con las 22 `<section id>` | **OK (19/19 + Equipo)** | El PDF lista **19 entradas** (En pocas palabras, 1, 2, 2.1–2.8, 3, 4, 5, Anexo A, B, C, Glosario, Referencias); la web tiene esas **19 una por una** más «Equipo a cargo del informe» (front matter) = 20 filas. Los **3 anexos están** y llevan a su sección. No hay ninguna sección del documento fuera del índice | — |
| 10 | Enlaces del cuerpo fuera del índice (44): 7 tarjetas «Leer el capítulo →», 17 letras A–U de Referencias, enlaces a anexos desde el texto | Clic en cada `a[href^="#"]` fuera de cabecera/menú/riel/cap-nav y de las 20 filas del índice | **OK (44/44)** | Los 64 de la zona «cuerpo» incluyen las 20 filas del índice (probadas en #8); los 44 restantes, todos a `top=72`. Las 7 tarjetas apuntan a secciones coherentes con su fuente (CENIA→2.1, PwC→2.4, Factum→2.8, ANII→2.7, Ceibal→2.6). Las 17 letras (`#ref-a`…`#ref-u`) caen en la primera entrada de esa letra (p. ej. `#ref-a` → «Adams, R., Adeleke, F., et al. (2026)…») | — |
| 11 | «Anterior / Siguiente»: los 35 enlaces de los 18 `nav.cap-nav` | Clic en cada `a.prev`/`a.next`; comparar la etiqueta `<b>` con el `data-titulo` del destino | **OK (35/35)** | 35/35 aterrizan a `top=72`; **35/35 etiquetas coinciden** con el título de la sección destino. El primer capítulo no tiene «Anterior» y Referencias cierra con «Siguiente → Portada» | — |
| 12 | Cadena completa «Siguiente», de Introducción a Portada | Desde `#introduccion`, 18 clics consecutivos en el `a.next` de la sección actual | **OK (18/18 saltos)** | introduccion→resultados→2.1→2.2→2.3→2.4→2.5→2.6→2.7→2.8→discusion→4→5→Anexo A→Anexo B→Anexo C→Glosario→Referencias→inicio. Todos a `top=72`; el último a `top=0` (portada) | — |
| 13 | Botón «Volver arriba» (`a#arriba`) | Bajar a `scrollY=5000`; leer estilo del botón; clic | **OK** | En la portada: `opacity:0`, `pointer-events:none` (no estorba). Tras bajar: `class="arriba ver"`, `opacity:1`, `pointer-events:auto`, caja 44×44 en x=1218,y=515. Clic → `scrollY: 5000→4398→1047→85→3→0` | — |
| 14 | Anclas a anexos plegados con la página ya cargada (`#anexo-b`, `#anexo-c`) | Clic en el enlace; comprobar clase del acordeón | **OK** | Abre el anexo (`abierto listo`) y aterriza a `top=72`; el contenido queda visible, no solo el encabezado | — |
| 15 | Anclas profundas dentro de anexos plegados (`#b1`…`#b7`, `#ac-*`) | Clic en `#b3` / `#ac-modelo` desde el texto | **OK** | Abre el Anexo B/C y aterriza a `top=130` / `top=72`; el bloque queda entero bajo la barra | — |
| 16 | Navegación con el botón Atrás/Adelante del navegador | Panorama → Anexo A; `history.back()`; `history.forward()` | **OK** | back: `#panorama`, `y=4027`, `top=72`; forward: `#anexo-a`, `y=41311`, `top=72` | — |
| 17 | **Enlace profundo en una carga completa (link compartido, pestaña nueva, F5 sobre una sección)** | Abrir `https://tarsterminal.duckdns.org/informe-ia-2026/#discusion` en pestaña nueva (o estar en `#panorama` y pulsar F5); esperar a que termine el cargador | **FALLA (alta)** | La página **llega al ancla y se queda ahí ~3 s** (`y=28444`, `#discusion.top=72` entre t=3,1 y 6,1 s) y, al salir el cargador, **vuelve sola a la portada en 1,5 s**: `y=0` con el hash intacto y `#discusion.top=28680`. Repetido en **6 de 6 cargas completas** (`#discusion`, `#panorama` ×2, `#b3` ×2, F5 en `#panorama`). Secuencia medida en `#b3`: `y=46393` en t=4,1 s → `24653` → `5351` → `492` → **`0`** en t=7,6 s. El usuario que abre un enlace compartido termina en la tapa, no en la sección | En `index.html:2389`, dentro de `salir()` del cargador, el `scrollTo(0, 0)` pisa el scroll al fragmento. Mínimo y aditivo: `if (!location.hash) scrollTo(0, 0);` y, si hay hash, reaplicarlo después de quitar `cargando`: `requestAnimationFrame(() => document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView())`. Validar con carga fría de `#discusion`, `#b3` y `#anexo-c`, y comprobar que la portada limpia sigue abriendo en `y=0` (ver «Detalle de la falla P1») |
| 18 | Ancho de celular (390×844) | `Emulation.setDeviceMetricsOverride` 390×844 mobile; clic en `a[href="#discusion"]` | **OK** | `--cab=52`, `scroll-padding-top=60`; el destino aterriza a `top=60` (8 px bajo la barra). Sin desborde horizontal en la navegación | — |
| 19 | Enlaces externos (4 URL, 5 anclas) | `web_extract` sobre cada URL + revisión del `href` en el HTML | **OK (4/4 destinos)** | `solcre.com/es/` → «Staff Augmentation TI y Desarrollo de Software \| Solcre» ✔ · `doi.org/10.5294/edu.2024.27.3.2` → «Uso de inteligencia artificial en estudiantes de enseñanza superior uruguaya» (Umpiérrez, Pérez, Cabrera) ✔ · `gub.uy/uruguay-innova/...` → «Se lanzó el Instituto Vidart…», 07/09/2026 ✔ · `elobservador.com.uy/...` → «El nuevo Centro Nacional de Inteligencia Artificial abrió tres llamados…», 1-oct-2026 ✔ | — |
| 20 | Enlaces externos: forma de apertura | Leer atributos `target`/`rel` | **FALLA (baja / UX)** | `gub.uy` y `elobservador` abren en pestaña nueva (`target="_blank" rel="noopener"`). **No** lo hacen el DOI («ver estudio», línea del párrafo de Umpiérrez) ni los dos `www.solcre.com` (portada y pie): al pulsarlos el lector pierde el informe y el punto de lectura | Añadir `target="_blank" rel="noopener"` a los 3, o dejarlos en la misma pestaña a propósito y marcarlo visualmente como salida |
| 21 | Descarga del PDF | Clic/HEAD a `informe-ia-uruguay-2026.pdf` | **OK** | `200`, `application/pdf`, 6.494.659 bytes; el `<a>` tiene `target="_blank" rel="noopener"` y `title` | — |
| 22 | Título de la pestaña | `<title>` del HTML servido y del DOM | **OK** | «Inteligencia Artificial en Uruguay 2026 \| Solcre» (48 caracteres), **un solo `<title>` en el `<head>`**, idéntico en HTML y DOM; coincide en palabras con el `<h1>` y con la edición | — |
| 23 | Meta descripción | `meta[name=description]` | **OK** | «Inteligencia Artificial en Uruguay (2026): un ecosistema en tensión. Segunda edición del informe de Solcre Technology Solutions.» — 128 caracteres, una sola etiqueta, coherente con la página | — |
| 24 | Open Graph / Twitter | Leer `og:*`; HEAD de la imagen | **OK** | `og:url` = URL real; `og:image` = `…/og-mapa.jpg`, `200 image/jpeg`, **1200×630** (coincide con `og:image:width/height`); `og:type=article`, `og:locale=es_UY`; `twitter:card=summary_large_image` | — |
| 25 | Canonical | Buscar `link[rel=canonical]` | **Observación (baja)** | No existe. Con `og:url` correcto no rompe nada, pero si el informe se sirve también por otro host/ruta no hay URL canónica declarada | Añadir `<link rel="canonical" href="https://tarsterminal.duckdns.org/informe-ia-2026/">` |
| 26 | Pie: «Volver al inicio ↑» | Clic en el enlace del pie | **OK** | `scrollY → 0`, hash `#inicio` (igual que el botón flotante) | — |
| 27 | (Fuera de alcance, detectado al pasar) Contador de fuentes | Leer `.pl-meta` y `.dg-gran` de Referencias; contar los `<p>` de `.refs` | **Observación (contenido)** | El encabezado plegado dice **«70 fuentes»** y el panel lateral dice **«71 fuentes citadas»**; el listado real tiene **70** entradas (A5, B6, C7, D3, E8, F7, G1, I3, J2, L2, M6, N1, O1, P7, R2, S5, U4). El «71» está mal | Cambiar el `71` de `.dg-gran` por `70` |
| 28 | (Fuera de alcance) Nombre accesible del `h1` | `document.querySelector('h1').textContent` | **Observación (baja, a11y)** | `h1` = `<span>Inteligencia</span><span>Artificial</span><span>en Uruguay</span>`; el `textContent` resulta «InteligenciaArtificialen Uruguay» (sin espacios entre líneas). Un lector de pantalla puede unir las palabras | Añadir un espacio real entre los `span` (`</span> <span>`) o un `aria-label="Inteligencia Artificial en Uruguay"` en el `h1` |

---

## Detalle de la falla P1 — los enlaces profundos se pierden al cargar

**Qué ve el visitante.** Abre un enlace compartido a una sección (o recarga con F5 estando en una sección): el informe arranca en esa sección y, cuando el cargador termina de salir, la página **sube sola hasta la portada**. La barra de direcciones conserva `#discusion`; el contenido está arriba. No hay error ni aviso.

**Causa exacta.** `index.html:2389`, en el `salir()` del cargador:

```js
const salir = () => {
  cargador.classList.add('sale');
  scrollTo(0, 0);              // ← línea 2389: pisa el scroll al fragmento
  document.documentElement.classList.remove('cargando');
  medir(); alMover();
  setTimeout(() => { vivo = false; cargador.remove(); }, 1100);
};
```

El navegador hace el scroll al `#hash` durante el parseo/primer layout, **antes** de que terminen las descargas y las fuentes (el cargador dura ~6–8 s en frío). Cuando `salir()` corre, `scrollTo(0,0)` mueve la página al inicio. Además, con `html{scroll-behavior:smooth}` (línea 43) el regreso se ve como un desplazamiento de ~1,5 s, no como un salto: por eso el destino aparece un instante y luego «se va».

**Agravante.** El script de anexos plegables ya resuelve el caso (`desdeHash`, líneas 2541-2545: abre el anexo y hace `scrollIntoView`), pero su scroll también queda anulado por el mismo `scrollTo(0,0)`.

**Arreglo propuesto (mínimo y aditivo).**

```js
const salir = () => {
  cargador.classList.add('sale');
  if (!location.hash) scrollTo(0, 0);       // el reset solo tiene sentido en la portada
  document.documentElement.classList.remove('cargando');
  medir(); alMover();
  if (location.hash) requestAnimationFrame(() => {   // reafirmar el ancla tras el cargador
    const el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (el) el.scrollIntoView();
  });
  setTimeout(() => { vivo = false; cargador.remove(); }, 1100);
};
```

**Cómo verificar el arreglo (criterios).**
1. Carga fría de `/#discusion`, `/#panorama`, `/#b3`, `/#anexo-c` → a los 10 s, `scrollY` en el destino (`top=72`; `#b3` en 130) y nunca en 0.
2. Carga de la URL limpia → sigue abriendo en `scrollY=0`.
3. F5 estando en `#panorama` → se queda en `#panorama`.
4. Clic normal en el índice, el menú y «Siguiente» → sin cambios (`top=72`).

---

## Resumen

**Elementos ejercitados:** **132 enlaces internos** (46 hashes únicos, cada uno clicado al menos una vez), de los cuales **20 del menú** y **20 del índice** se volvieron a probar con la interfaz abierta; **35 enlaces Anterior/Siguiente** + una **cadena completa de 18 saltos**; **4 URLs externas** (5 anclas) verificadas por contenido; botón Volver arriba; Atrás/Adelante; ancho de celular; título, meta descripción y OG. Total: **190 activaciones de enlaces** (132 + 20 + 20 + 18) más las pruebas puntuales y 6 cargas completas con hash.

**Resultado:** 129/132 enlaces internos perfectos (los 3 restantes son `#inicio`, correctos); **0 anclas rotas**; **0 secciones tapadas por la barra fija** (72 px de aterrizaje con barra de 64; 60 con barra de 52 en móvil); índice completo (19/19 entradas del PDF + Equipo); 35/35 etiquetas de capítulo correctas.

**Fallas por gravedad**

- **Alta (1):** los enlaces profundos se pierden en toda carga completa (link compartido, pestaña nueva, F5). Determinista: 6/6. Causa y parche en `index.html:2389`. Es el único defecto de navegación funcional encontrado.
- **Media (0).**
- **Baja (2):** el DOI y los dos `solcre.com` abren en la misma pestaña (se pierde el punto de lectura); falta `<link rel="canonical">`.
- **Observaciones fuera de alcance (2):** «71 fuentes» cuando hay 70; `h1` sin espacios entre líneas para lectores de pantalla.

**Lo que no es un defecto (falsos positivos descartados):** el `🐴` del título lo agrega la herramienta de pruebas; el scroll «congelado» que aparece si la pestaña está en segundo plano es del entorno (Chrome no corre `rAF`), no de la página; y el aterrizaje a `top=0` de los tres enlaces a `#inicio` es el comportamiento pedido (portada).

---

## Notas de método (para reproducir)

1. **Pestaña en primer plano:** sin `Page.bringToFront`, Chrome no ejecuta `rAF` y el `scroll-behavior:smooth` de la página no avanza: los clics cambian el hash pero `scrollY` queda en 0. Fue el primer falso positivo de esta ronda.
2. **Esperar el asentamiento, no un tiempo fijo:** tras cada clic hay que sondear `scrollY` hasta que se repita 3 veces (~0,2 s) porque el desplazamiento suave dura hasta ~1,5 s en saltos largos.
3. **El cargador tarda 6–8 s en frío** (`#cargador` existe hasta ~8,7 s de `performance.now()`); cualquier prueba de scroll debe hacerse después, salvo que se esté probando justamente la carga (punto 17).
4. **Medición de cobertura:** `top` del destino contra `#cabecera.getBoundingClientRect().bottom` (64 en escritorio, 52 en móvil), no contra 0. `top ≥ cabBottom` ⇒ no está tapado.
5. Los JSON crudos de esta ronda están en `/root/.hermes/cache/scratch/` (`final_anchors.json`, `indice.json`).
