# Auditoría A4 · Estructura y navegación
## Informe «Inteligencia Artificial en Uruguay 2026» (Solcre) — landing + PDF

**Objeto:** https://tarsterminal.duckdns.org/informe-ia-2026/ (HTML 361.611 B, servido 200) y `informe-ia-uruguay-2026.pdf` (56 págs., 6.278.280 B, 200 application/pdf).
**Fecha:** 18-nov-2026 · **Alcance:** arquitectura de información, jerarquía de encabezados, anclas y enlaces (con código HTTP real), metadatos y compartición, índice vs. secciones reales, paridad web/PDF y estructura accesible. Sólo lectura.
**Copia local verificada idéntica al servidor:** `diff` entre `/root/pub-ia-sync/index.html` y el HTML descargado → 0 líneas de diferencia.

## Conteo

| Severidad | Hallazgos |
|---|---|
| alta | 3 |
| media | 9 |
| baja | 8 |
| **total** | **20** |

## Resumen de hallazgos

| ID | Sev. | Hallazgo |
|---|---|---|
| A4-01 | alta | Las ocho subsecciones del capítulo 2 (2.1 a 2.8) están marcadas como <h2>, al mismo nivel que "Resultados" y q… |
| A4-02 | alta | El capítulo 2 no contiene su contenido: #resultados es una apertura de 1.602 caracteres (título + lead + "Cómo… |
| A4-03 | alta | El contenido de los cinco bloques plegables (Anexo A, B, C, Glosario, Referencias) sigue siendo enfocable con… |
| A4-04 | media | La sección "Equipo a cargo del informe" no tiene h2: su único encabezado es un h3, aunque en el índice y en el… |
| A4-05 | media | En los cinco apéndices el encabezado visible es un <h2 class="pl-h"> que envuelve un <button> y cuyo texto inc… |
| A4-06 | baja | Cada apéndice tiene dos h2 con el mismo texto: el del botón plegable y otro dentro del cuerpo, oculto por .cap… |
| A4-07 | baja | La sección "Conclusión" contiene dos h2 con el mismo texto: uno en la apertura fija (div.apertura-fija) y otro… |
| A4-08 | media | No hay enlace de salto al contenido y <main> no tiene id, con un header fijo de 64 px y 21 <nav>. Un usuario d… |
| A4-09 | media | Las seis tablas de datos no tienen <caption> ni <th scope>, de modo que no se anuncian como tabla titulada y l… |
| A4-10 | media | La sección Referencias se presenta como "las fuentes citadas, en formato APA 7, con enlace cuando está disponi… |
| A4-11 | media | El PDF de 56 páginas no tiene índice navegable: la página 2 lista los capítulos sin números de página, sin enl… |
| A4-12 | media | Entre "Conclusión" y "Anexo A" hay un bloque con h2 propio, "Para profundizar" (id="anexos"), que no figura en… |
| A4-13 | media | "Sobre este informe" es un segundo h2 dentro de la misma sección del índice (#indice), sin entrada propia en e… |
| A4-14 | media | Falta <link rel="canonical">. La página se sirve igual en /informe-ia-2026 y /informe-ia-2026/ y no declara cu… |
| A4-15 | baja | Las etiquetas de Twitter/X están incompletas: hay twitter:card y twitter:image, pero no twitter:title ni twitt… |
| A4-16 | baja | Los dos enlaces a solcre.tech (portada y pie) redirigen a la versión en inglés del sitio: el informe en españo… |
| A4-17 | baja | 14 de las 56 páginas del PDF no llevan folio, y son justamente las aperturas de capítulo y de anexo (más la po… |
| A4-18 | baja | El índice del PDF y el de la web no coinciden: el PDF no lista "Equipo a cargo del informe" (que en la web es… |
| A4-19 | baja | El primer encabezado del documento es un h2 ("Capítulos", del menú modal) y aparece antes del h1 en el orden d… |
| A4-20 | baja | El id del apartado 2.6 está cortado a mitad de palabra: `los-estudiantes-uso-real-y-efecto-sobre-la-evalu` (48… |

---

## 1. Método y comandos

```bash
# HTML servido == HTML local
curl -sS https://tarsterminal.duckdns.org/informe-ia-2026/ -o live.html
diff <(sed 's/$//' /root/pub-ia-sync/index.html) <(sed 's/$//' live.html) | wc -l   # → 0

# Encabezados, ids, anclas, metadatos y tablas (BeautifulSoup 4.15)
python3 extract.py   # vuelca meta/link/title + los 64 encabezados en orden
python3 ids.py       # 80 ids, duplicados y los 132 href="#…" con su estado

# Enlaces externos, uno por uno
for u in …; do curl -sSL -o /dev/null -w '%{http_code} %{num_redirects} %{url_effective}' "$u"; done

# PDF
pdfinfo informe-ia-uruguay-2026.pdf        # 56 págs., A4, Chrome/Skia
pdftotext -layout … pdf.txt                # páginas separadas por \f
python3 -c "from pypdf import PdfReader; …" # outline, /Annots
```

Medición en navegador real (CDP, Chrome headless): alto del header, `scroll-padding-top`, posición del destino tras cargar con hash, número de enfocables dentro de los acordeones cerrados.

## 2. Jerarquía de encabezados (64 en orden de aparición)

`h1` 1 · `h2` 29 · `h3` 30 · `h4` 4 · sin `h5`/`h6`. No hay saltos de nivel en la secuencia (ningún h2→h4), pero sí dos problemas de fondo: **las subsecciones 2.x están en h2** y **el primer encabezado del documento es un h2**.

| # | Nivel | Texto | Sección | Marcas |
|---|---|---|---|---|
| 000 | h2 | Capítulos | #menu |  |
| 001 | h1 | Inteligencia Artificial en Uruguay | #inicio |  |
| 002 | h2 | Índice de contenidos | #indice |  |
| 003 | h2 | Sobre este informe | #indice | 2.º H2 DE LA SECCIÓN |
| 004 | h3 | Equipo a cargo del informe | #equipo | H3 EN SECCIÓN SIN H2 |
| 005 | h2 | En pocas palabras | #panorama |  |
| 006 | h3 | El informe en siete cifras | #panorama |  |
| 007 | h2 | Introducción | #introduccion |  |
| 008 | h2 | Resultados | #resultados |  |
| 009 | h3 | Cómo leer las cifras de este informe | #resultados |  |
| 010 | h2 | Posicionamiento regional | #posicionamiento-regional |  |
| 011 | h2 | Marco institucional y regulatorio | #marco-institucional-y-regulatorio |  |
| 012 | h2 | Ecosistema emprendedor | #ecosistema-emprendedor |  |
| 013 | h2 | Casos de uso sectoriales | #casos-de-uso-sectoriales |  |
| 014 | h2 | Formación de talento | #formacion-de-talento |  |
| 015 | h2 | Los estudiantes: uso real y efecto sobre la evaluación | #los-estudiantes-uso-real-y-efecto-sobre-la-evalu |  |
| 016 | h2 | Inversión en infraestructura | #inversion-en-infraestructura |  |
| 017 | h2 | Percepción pública y ética | #percepcion-publica-y-etica |  |
| 018 | h2 | Discusión | #discusion |  |
| 019 | h3 | Tres tensiones | #discusion |  |
| 020 | h3 | Preparación sin retorno | #discusion |  |
| 021 | h3 | Regulación asincrónica | #discusion |  |
| 022 | h3 | Infraestructura sin I+D | #discusion |  |
| 023 | h2 | Qué observar en los próximos doce meses | #que-observar-en-los-proximos-doce-meses |  |
| 024 | h3 | Siete señales para seguir | #que-observar-en-los-proximos-doce-meses |  |
| 025 | h3 | CENDIA | #que-observar-en-los-proximos-doce-meses |  |
| 026 | h3 | Ley marco de IA | #que-observar-en-los-proximos-doce-meses |  |
| 027 | h3 | Capital local | #que-observar-en-los-proximos-doce-meses |  |
| 028 | h3 | Inversión en I+D | #que-observar-en-los-proximos-doce-meses |  |
| 029 | h3 | Energía | #que-observar-en-los-proximos-doce-meses |  |
| 030 | h3 | Evaluación educativa | #que-observar-en-los-proximos-doce-meses |  |
| 031 | h3 | Retorno empresarial | #que-observar-en-los-proximos-doce-meses |  |
| 032 | h2 | Conclusión | #conclusion | DUPLICADO |
| 033 | h2 | Conclusión | #conclusion | DUPLICADO, 2.º H2 DE LA SECCIÓN |
| 034 | h2 | Para profundizar | #anexos |  |
| 035 | h2 | Anexo A Matriz de evidencia y validación Cada afirmación del informe con su fuente y su estado de validación. 54 afir… | #anexo-a | TEXTO CONCATENADO (título+desc+contador) |
| 036 | h2 | Matriz de evidencia y validación | #pl-anexo-a |  |
| 037 | h2 | Anexo B Análisis en cuatro niveles Siete afirmaciones centrales leídas en capas, de lo visible a lo implícito. 7 anál… | #anexo-b | TEXTO CONCATENADO (título+desc+contador) |
| 038 | h2 | Análisis en cuatro niveles | #pl-anexo-b |  |
| 039 | h3 | Preparación regional: un país que lidera los rankings y no investiga | #b1 |  |
| 040 | h3 | Gobernanza que sube, talento que cae: la evolución asimétrica | #b2 |  |
| 041 | h3 | La brecha entre adopción y retorno: preparación sin monetización | #b3 |  |
| 042 | h3 | El capital que llega de afuera: nueve rondas y ningún fondo local | #b4 |  |
| 043 | h3 | Infraestructura sin I+D: el aeropuerto sin pilotos | #b5 |  |
| 044 | h3 | La regulación que la gente pide y el Parlamento no agenda | #b6 |  |
| 045 | h3 | La evaluación que dejó de medir: adopción estudiantil sin regla | #b7 |  |
| 046 | h2 | Anexo C El CENDIA (Instituto Vidart) El centro nacional de IA: cómo se presentó ante la industria y qué cumplió hasta… | #anexo-c | TEXTO CONCATENADO (título+desc+contador) |
| 047 | h2 | El CENDIA (Instituto Vidart) | #pl-anexo-c |  |
| 048 | h3 | 01 Un país preparado que investiga poco | #pl-anexo-c |  |
| 049 | h3 | 02 De anuncio a instituto, en siete meses | #pl-anexo-c |  |
| 050 | h3 | 03 El modelo: un «Instituto Pasteur» de la IA | #pl-anexo-c |  |
| 051 | h3 | Dos perfiles complementarios | #pl-anexo-c |  |
| 052 | h3 | 04 Cómo piensa trabajar con la industria | #pl-anexo-c |  |
| 053 | h3 | La relación con el Estado | #pl-anexo-c |  |
| 054 | h3 | 05 Lo que le preguntó el ecosistema | #pl-anexo-c |  |
| 055 | h4 | Tiempos de la industria y tiempos académicos | #pl-anexo-c |  |
| 056 | h4 | Publicar o resolver | #pl-anexo-c |  |
| 057 | h4 | Qué puede hacer un centro chico frente a los modelos de frontera | #pl-anexo-c |  |
| 058 | h4 | Propiedad intelectual, costos y alcance | #pl-anexo-c |  |
| 059 | h3 | 06 Qué pasó después: seguimiento a noviembre | #pl-anexo-c |  |
| 060 | h2 | Glosario de siglas Las siglas de instituciones, índices y programas que aparecen en el texto. 16 siglas | #glosario-de-siglas | TEXTO CONCATENADO (título+desc+contador) |
| 061 | h2 | Glosario de siglas | #pl-glosario-de-siglas |  |
| 062 | h2 | Referencias Las fuentes citadas, en formato APA 7, con enlace cuando está disponible. 71 fuentes | #referencias | TEXTO CONCATENADO (título+desc+contador) |
| 063 | h2 | Referencias | #pl-referencias |  |

**Notas de la tabla**

- **DUPLICADO**: sólo "Conclusión" (índices 032 y 033) aparece repetido literalmente. En los apéndices el título se repite con otra forma (h2.pl-h con descripción + h2 interno oculto), por eso no cae en el conteo de duplicados exactos pero sí duplica el encabezado (A4-06).
- **TEXTO CONCATENADO**: los cinco apéndices meten descripción y contador dentro del h2 del botón (A4-05).
- **H3 EN SECCIÓN SIN H2**: `#equipo` (A4-04).
- **2.º H2 DE LA SECCIÓN**: aparece en los cinco apéndices (título repetido dentro del cuerpo, A4-06), en `#conclusion` (A4-07) y en `#indice` con "Sobre este informe" (A4-13).
- No hay encabezados "de estilo": ningún título de sección está hecho con `div`/`span`. El único `<p class="cg-titulo">` es el rótulo decorativo del cargador (canvas), no contenido.
- El outline del capítulo 2 queda plano: `Resultados` (h2) y `Posicionamiento regional`, `Marco institucional…`, `Ecosistema…`, `Casos de uso…`, `Formación…`, `Los estudiantes…`, `Inversión…`, `Percepción…` (ocho h2 más) al mismo nivel.

## 3. Navegación interna

- **80 ids, 0 duplicados; 132 enlaces `href="#…"`, 132/132 con destino existente.** No hay anclas huérfanas ni enlaces a ids inexistentes.
- **Header fijo vs. destino (lo que pedía la prueba visual):**

| Viewport | `--cab` | Alto real del header | `scroll-padding-top` | `top` del destino | Aire bajo el header |
|---|---|---|---|---|---|
| 1440×900 | 64 px | 64 px (`position:fixed`, `z-index:50`) | 72 px | 72 px (`#anexo-a`) | **+8 px: no tapa** |
| 390×844 | 52 px | 52 px | 60 px | 60 px | **+8 px: no tapa** |

  CSS: `html{scroll-padding-top:calc(var(--cab) + 8px)}` (línea 43) y `--cab:64px` (línea 38; 52 px en `@media (max-width:680px)`). Ninguna sección necesita `scroll-margin-top`; `.capa` sí lo tiene (`calc(var(--cab) + 16px)`, línea 699). **Conclusión: el header fijo no tapa ningún destino.** Lo que sí aparece es el desfase de otro tipo: en los capítulos con video de apertura (`.apertura` de 200 svh) el h2 queda a 244–644 px del borde superior, es decir, después de una pantalla de video (A4-01/A4-02 explican el porqué del recorrido).
- **Un id truncado:** `#los-estudiantes-uso-real-y-efecto-sobre-la-evalu` corta "evaluación" (48 caracteres, termina en "evalu") y lo usan 6 enlaces → A4-20.
- El rail (`nav#riel`, "Avance por capítulos") lista 9 destinos y omite las subsecciones 2.x, el glosario y referencias; es coherente con un rail de capítulos.

## 4. Enlaces externos (curl uno por uno)

| URL | Código final | Redirecciones | Destino efectivo | Veredicto |
|---|---|---|---|---|
| https://www.solcre.tech (×2) | 200 | 1 | https://www.solcre.tech/**en**/ | redirige a la versión en inglés → A4-16 |
| https://doi.org/10.5294/edu.2024.27.3.2 | 200 | 1 | educacionyeducadores.unisabana.edu.co/…/24835 | resuelve al artículo; OK |
| https://www.gub.uy/uruguay-innova/noticias/se-lanzo-el-instituto-vidart… | 200 | 0 | misma URL | OK |
| https://www.elobservador.com.uy/cafe-y-negocios/el-nuevo-centro-nacional-inteligencia-artificial-abrio-tres-llamados… | 200 | 0 | misma URL | OK |

- **0 enlaces 404.** El único problema es la redirección de idioma de solcre.tech.
- El resto de las URL del informe (29 en `#referencias`) **no son enlaces**, son texto plano: 0 `<a>` en 71 entradas (A4-10).

## 5. Metadatos y compartición

| Elemento | Estado |
|---|---|
| `<title>` | "Inteligencia Artificial en Uruguay 2026 \| Solcre" ✔ (58 car.) |
| `meta description` | presente, 137 car. ✔ |
| `link rel=canonical` | **AUSENTE** → A4-14 |
| `og:title` / `og:description` | presentes, con texto distinto al `<title>`/description (versión corta) |
| `og:image` | `…/og-mapa.jpg`, **HTTP 200, image/jpeg, 1200×630 exactos** (JPEG SOF) ✔ |
| `og:image:width/height/type/alt` | 1200 / 630 / image/jpeg / alt descriptivo ✔ |
| `og:url`, `og:type=article`, `og:site_name`, `og:locale=es_UY` | ✔ |
| `twitter:card`, `twitter:image` | ✔ (`summary_large_image`) |
| `twitter:title`, `twitter:description` | **AUSENTES** → A4-15 |
| `lang="es"` | ✔ (un solo `<html>`) |
| favicon | `img/logo-solcre.svg` → **200 image/svg+xml** ✔ |
| `<title>` múltiples | 5 en el archivo: 1 del documento + 4 `<title>` de SVG inline (válido) |

## 6. Índice de contenidos vs. secciones reales

- Índice de portada: **20 entradas**, todas con destino existente, en el mismo orden que el DOM. Los números 1, 2, 2.1–2.8, 3, 4, 5 y "Anexo A/B/C" **coinciden** con las etiquetas de capítulo del PDF (`CAPÍTULO 1`… `CAPÍTULO 5`, `2.1`…`2.8`, `ANEXO A/B/C`).
- La sección existe pero **no está en el índice**: "Para profundizar" / `#anexos` (A4-12).
- La sección está en el índice pero **no tiene h2**: "Equipo a cargo del informe" (A4-04).
- Hay un h2 **sin entrada en ninguna navegación**: "Sobre este informe" (A4-13).
- **Números de página del PDF:** el índice del PDF (p. 2) **no tiene números de página** — ninguna línea termina en folio, y el archivo no tiene enlaces ni marcadores (A4-11). Con 56 páginas y 14 de ellas sin folio (A4-17), hoy no es posible pasar del índice a una sección.

## 7. Paridad web ↔ PDF

| Bloque | Web | PDF | Observación |
|---|---|---|---|
| Portada / colofón | portada + pie | p. 1 y p. 56 | el PDF cierra con colofón citable (p. 56); la web no tiene bloque de citación (0 apariciones de "cómo citar") |
| Índice + Sobre este informe | `#indice` (2 h2) | p. 2 | el PDF no lista "Equipo"; la web no lista "Sobre este informe" (A4-18) |
| Equipo | `#equipo` (h3) | p. 2 (columna) | mismo contenido, distinto rango |
| En pocas palabras / 7 cifras | `#panorama` | p. 3 | paridad |
| Capítulos 1–5 + 2.1–2.8 | 8 secciones 2.x + 5 capítulos | p. 4–31 | paridad de títulos y numeración |
| Anexos A, B, C | 3 secciones plegables | p. 32–51 | paridad (A: 54 afirmaciones = 54 `.evid`; B: 7 análisis = 7 `<article>`) |
| Glosario / Referencias | 16 siglas / 71 fuentes | p. 52–56 | paridad de conteos |
| "Para profundizar" (`#anexos`) | sí | **no** | bloque sólo web (A4-12) |

El contenido sustantivo está completo en ambos soportes; las diferencias son de **navegación** (índice, folios, enlaces) más que de texto.

## 8. Accesibilidad estructural

- **Landmarks:** 1 `<main>` (sin id), 33 `<header>` (sólo `#cabecera` es banner), 21 `<nav>` **todos con `aria-label`** (cabecera, rail, "Entre capítulos" ×18), 9 `<aside>`, 2 `<footer>`. Correcto en cantidad y etiquetado.
- **Skip link:** ausente (A4-08).
- **Tablas:** 6 tablas, 0 `<caption>`, 0 `scope` (A4-09).
- **Acordeones:** el contenido cerrado sigue en el orden de tabulación (78 elementos) (A4-03).
- **Diálogo del menú:** `div[role=dialog][aria-modal=true]` con h2 "Capítulos"; se oculta con `visibility:hidden`, por lo que no se anuncia cerrado. Está al inicio del `<body>`, antes del h1 (A4-19).
- **Imágenes decorativas vs. informativas:** los SVG del logo llevan `role="img"` + `aria-label`; los gráficos llevan `aria-label` con la serie completa. Sin hallazgos aquí.

## 9. Lo que ya está bien (verificado, no asumido)

- 132 enlaces internos (href="#…"): 132/132 resuelven a un id existente; 0 anclas huérfanas, 0 ids duplicados (80 ids).
- Header fijo 64 px (escritorio 1440x900) y scroll-padding-top 72 px: el destino aterriza en top=72, con 8 px de aire bajo el header. En 390x844: header 52 px, scroll-padding 60 px, destino en top=60. No hay destino tapado.
- og:image absoluta, responde 200 image/jpeg y mide 1200x630 (JPEG SOF). favicon img/logo-solcre.svg responde 200 image/svg+xml.
- lang="es", charset, viewport, color-scheme, og:url, og:type, og:site_name, og:locale=es_UY, og:image:alt, twitter:card=summary_large_image presentes.
- Un solo h1. Índice de la portada: 20 entradas, 20/20 apuntan a secciones existentes y el orden coincide con el DOM.
- Los 4 enlaces externos responden 200 (salvo redirección de solcre.tech, ver A4-16).

---

## 10. Fichas de hallazgo

### A4-01 · ALTA

**Qué está mal.** Las ocho subsecciones del capítulo 2 (2.1 a 2.8) están marcadas como <h2>, al mismo nivel que "Resultados" y que los capítulos 1, 3, 4 y 5, en lugar de ser <h3> dependientes del capítulo 2. El outline del documento no refleja la numeración que el propio sitio muestra en el menú (2.1 es "m-sub") ni en el índice.

**Dónde.** `index.html, secciones #posicionamiento-regional … #percepcion-publica-y-etica (h2)`

**Prueba.**
```
Extracción de encabezados (bs4): 001 h1 "Inteligencia Artificial en Uruguay"; 008 h2 "Resultados"; 010 h2 "Posicionamiento regional"; 011 h2 "Marco institucional y regulatorio" … 017 h2 "Percepción pública y ética". El índice los rotula 2.1–2.8 con class="sub" y el menú con class="m-sub", pero el HTML los pone al mismo nivel que "2 Resultados".
```

**Corrección propuesta.** Bajar a <h3> los títulos de las ocho subsecciones (o anidar cada una dentro de <section id="resultados">), dejando "Resultados" como único h2 del capítulo 2.

### A4-02 · ALTA

**Qué está mal.** El capítulo 2 no contiene su contenido: #resultados es una apertura de 1.602 caracteres (título + lead + "Cómo leer las cifras") y las ocho subsecciones son secciones hermanas directamente bajo <main>. Quien llega a "2 Resultados" desde el índice o el menú aterriza en una portadilla sin los datos del capítulo; el capítulo real empieza en la sección siguiente.

**Dónde.** `index.html, section#resultados y las ocho secciones 2.x`

**Prueba.**
```
bs4: section#resultados → padre main, 1.602 caracteres, hijos directos [div.cap-grid], h2/h3 = [h2 Resultados, h3 Cómo leer las cifras]. En el navegador: #resultados mide 843 px de alto frente a 3.409 px de #posicionamiento-regional y 2.868 px de #los-estudiantes…; las ocho 2.x son hermanas con padre main.
```

**Corrección propuesta.** Envolver las ocho subsecciones dentro de la sección del capítulo 2 (o convertir #resultados en un ancla al primer apartado) para que el destino "Resultados" contenga el capítulo.

### A4-03 · ALTA

**Qué está mal.** El contenido de los cinco bloques plegables (Anexo A, B, C, Glosario, Referencias) sigue siendo enfocable con el acordeón cerrado: aria-expanded="false" y altura 0 px, pero 78 elementos reciben foco y el tabulador entra en contenido invisible.

**Dónde.** `index.html, .pl-cuerpo de las 5 secciones .cap--plegable (CSS líneas 606-608)`

**Prueba.**
```
Navegador (1440x900): 5 plegables cerrados → #anexo-a 8 enfocables, #anexo-b 44, #anexo-c 4, #glosario-de-siglas 2, #referencias 20 = 78, todos con getClientRects().length>0; .pl-cuerpo con grid-template-rows:0px y overflow:visible. Al hacer focus() en el primer enlace, document.activeElement queda dentro de #anexo-a .pl-cuerpo y su texto es "← Anterior Conclusión".
```

**Corrección propuesta.** Añadir inert/visibility:hidden (o hidden) al .pl-cuerpo cerrado y retirarlo al abrir, de modo que el contenido colapsado no entre en el orden de tabulación.

### A4-04 · MEDIA

**Qué está mal.** La sección "Equipo a cargo del informe" no tiene h2: su único encabezado es un h3, aunque en el índice y en el menú figura como entrada de primer nivel, al mismo rango que "En pocas palabras" o los capítulos. Es la única sección del recorrido sin h2.

**Dónde.** `index.html, section#equipo (div.hs--equipo)`

**Prueba.**
```
bs4: section#equipo → primer encabezado h3 :: "Equipo a cargo del informe"; h2 dentro de la sección = 0. El índice la lista como primera entrada (<li><a href="#equipo">Equipo a cargo del informe</a></li>) sin número.
```

**Corrección propuesta.** Promover el título de la sección a h2 y dejar el h3 para el subtítulo interno, o sacar "Equipo" del índice de contenidos y tratarlo como bloque de la portadilla.

### A4-05 · MEDIA

**Qué está mal.** En los cinco apéndices el encabezado visible es un <h2 class="pl-h"> que envuelve un <button> y cuyo texto incluye título + descripción + contador. El encabezado de "Anexo A" se lee entero como "Anexo A Matriz de evidencia y validación Cada afirmación del informe con su fuente y su estado de validación. 54 afirmaciones", y lo mismo en B, C, Glosario y Referencias.

**Dónde.** `index.html, h2.pl-h de #anexo-a, #anexo-b, #anexo-c, #glosario-de-siglas, #referencias`

**Prueba.**
```
bs4: h2 :: "Anexo A Matriz de evidencia y validación Cada afirmación del informe con su fuente y su estado de validación. 54 afirmaciones"; "Glosario de siglas Las siglas de instituciones, índices y programas que aparecen en el texto. 16 siglas"; "Referencias Las fuentes citadas, en formato APA 7, con enlace cuando está disponible. 71 fuentes".
```

**Corrección propuesta.** Dejar en el h2 solo el título (con la descripción y el contador fuera del encabezado, como texto del botón), para que el outline y los lectores de pantalla anuncien títulos cortos.

### A4-06 · BAJA

**Qué está mal.** Cada apéndice tiene dos h2 con el mismo texto: el del botón plegable y otro dentro del cuerpo, oculto por .cap--plegable .cap-tit{display:none}. Duplica el encabezado en el DOM y en el HTML servido (SEO, extracción de texto, impressión).

**Dónde.** `index.html, header.cap-tit dentro de .pl-int de los 5 apéndices`

**Prueba.**
```
bs4: dentro de #anexo-a hay h2 "Anexo A Matriz…" (pl-h) y h2 "Matriz de evidencia y validación" (header.cap-tit); en el navegador el segundo tiene display:none. Recuento global de encabezados: 64 (h1 1, h2 29, h3 30, h4 4).
```

**Corrección propuesta.** Eliminar el h2 interno de .cap-tit en los bloques plegables (o dejarlo como <p class="cap-tit">), ya que su título ya está en el botón.

### A4-07 · BAJA

**Qué está mal.** La sección "Conclusión" contiene dos h2 con el mismo texto: uno en la apertura fija (div.apertura-fija) y otro en la columna lateral (aside.cap-lado .cap-tit). En escritorio el segundo se oculta por CSS, pero ambos viajan en el HTML y el texto de la sección arranca con "5 Conclusión 5 Conclusión".

**Dónde.** `index.html, section#conclusion`

**Prueba.**
```
bs4: dos h2 "Conclusión", padres [div.apertura-tit > div.apertura-texto > div.apertura-fija] y [header.cap-tit > div.lado-pin > aside.cap-lado]; get_text de section#conclusion empieza "5 Conclusión 5 Conclusión La vía rápida…". Navegador: el segundo h2 tiene display:none (regla .cap:has(.apertura) .cap-lado .cap-tit).
```

**Corrección propuesta.** Quitar el h2 de .cap-tit en los capítulos con apertura en video (la regla CSS ya lo oculta; conviene no emitirlo).

### A4-08 · MEDIA

**Qué está mal.** No hay enlace de salto al contenido y <main> no tiene id, con un header fijo de 64 px y 21 <nav>. Un usuario de teclado o lector de pantalla debe atravesar la cabecera y el menú en cada carga.

**Dónde.** `index.html, <body> / <header id="cabecera"> / <main>`

**Prueba.**
```
bs4: <main> sin atributos (mainId=null); 0 enlaces cuyo texto contenga "saltar"/"skip" (navegador: skipLinks: 0). Header: 21 <nav> (todos con aria-label) y 3 accesos + botón de menú antes del contenido.
```

**Corrección propuesta.** Añadir <a class="sr" href="#contenido">Saltar al contenido</a> como primer elemento del body y <main id="contenido" tabindex="-1">.

### A4-09 · MEDIA

**Qué está mal.** Las seis tablas de datos no tienen <caption> ni <th scope>, de modo que no se anuncian como tabla titulada y la relación encabezado-celda depende solo del orden visual (agravado porque en móvil las tablas se desplazan en horizontal).

**Dónde.** `index.html, las 6 tablas de #panorama, #ecosistema-emprendedor, #que-observar…, #anexo-a`

**Prueba.**
```
bs4: 6 <table>, caption=False en las 6, scope=None en todos los th (th por tabla: 4, 5, 3, 2, 2, 3). La única etiqueta es un div externo: role="region" aria-label="Tabla 4. Indicadores de seguimiento…".
```

**Corrección propuesta.** Añadir <caption> (visible u .sr) con el número y título que ya usan los divs, y scope="col"/"row" en los th.

### A4-10 · MEDIA

**Qué está mal.** La sección Referencias se presenta como "las fuentes citadas, en formato APA 7, con enlace cuando está disponible", pero las 71 entradas no tienen ni un solo enlace: las 29 URL están escritas como texto plano y no son clicables.

**Dónde.** `index.html, section#referencias (div.refs)`

**Prueba.**
```
bs4 sobre #referencias: 71 <p> de entrada, 0 <a href> dentro de la lista (los únicos 20 enlaces son los saltos por letra #ref-a…), 29 apariciones de "http" en texto. Ejemplo: ref-a termina en "https://www.global-index.ai/" sin etiqueta <a>.
```

**Corrección propuesta.** Envolver cada URL (y los DOI) en <a href> con rel="noopener" y target="_blank", o cambiar la promesa del encabezado si se decide no enlazar.

### A4-11 · MEDIA

**Qué está mal.** El PDF de 56 páginas no tiene índice navegable: la página 2 lista los capítulos sin números de página, sin enlaces internos y sin marcadores/outline en el archivo. El índice del PDF no permite llegar a ninguna sección.

**Dónde.** `informe-ia-uruguay-2026.pdf, página 2 (Índice de contenidos)`

**Prueba.**
```
pdftotext de la p.2: "Índice de contenidos … 1 Introducción / 2 Resultados / 2.1 Posicionamiento regional …" sin folios; ninguna línea termina en número. pypdf: outline items = 0; page 2 /Annots = none; solo 2 de 56 páginas tienen anotaciones (los enlaces del cuerpo).
```

**Corrección propuesta.** Generar el índice con números de página reales y enlaces internos (o marcadores PDF) al exportar; hoy el PDF se produce con Chrome headless, que no añade outline.

### A4-12 · MEDIA

**Qué está mal.** Entre "Conclusión" y "Anexo A" hay un bloque con h2 propio, "Para profundizar" (id="anexos"), que no figura en el índice de contenidos ni tiene entrada en el rail: el índice salta de 5 Conclusión a Anexo A. El lector no puede volver a él desde el índice.

**Dónde.** `index.html, div#anexos ("Para profundizar") antes de #anexo-a`

**Prueba.**
```
bs4: div#anexos class="pl-intro" contiene <span class="pl-intro-eti">Anexos y consulta</span><h2>Para profundizar</h2>; el <ol class="indice"> no tiene ningún href="#anexos" (0 coincidencias entre los 132 enlaces internos); #riel tampoco lo incluye.
```

**Corrección propuesta.** Añadir la entrada "Anexos y consulta" al índice y al rail, con id en el h2 y href="#anexos".

### A4-13 · MEDIA

**Qué está mal.** "Sobre este informe" es un segundo h2 dentro de la misma sección del índice (#indice), sin entrada propia en el índice ni en el rail. Una sección con dos temas (índice + ficha del informe) y un encabezado que no está listado en ninguna navegación.

**Dónde.** `index.html, section#indice`

**Prueba.**
```
bs4: section#indice contiene h2 "Índice de contenidos" y h2 "Sobre este informe" (div.equipo.sobre); el <ol class="indice"> tiene 20 entradas y ninguna dice "Sobre este informe"; 0 enlaces href="#" hacia ese bloque.
```

**Corrección propuesta.** Separar "Sobre este informe" en su propia sección con id y entrada de índice, o bajarlo a h3 dentro del bloque del índice.

### A4-14 · MEDIA

**Qué está mal.** Falta <link rel="canonical">. La página se sirve igual en /informe-ia-2026 y /informe-ia-2026/ y no declara cuál es la URL canónica, aunque og:url sí está definida.

**Dónde.** `index.html, <head>`

**Prueba.**
```
grep -o '<link rel="canonical"[^>]*>' index.html → 0 resultados. En <head> solo hay 5 <link>: 2 preconnect, 1 stylesheet de Google Fonts, 1 icon, 1 preload. curl a /informe-ia-2026/ responde 200.
```

**Corrección propuesta.** Añadir <link rel="canonical" href="https://tarsterminal.duckdns.org/informe-ia-2026/">.

### A4-15 · BAJA

**Qué está mal.** Las etiquetas de Twitter/X están incompletas: hay twitter:card y twitter:image, pero no twitter:title ni twitter:description, así que la tarjeta depende de que el rastreador deduzca el texto.

**Dónde.** `index.html, <head>`

**Prueba.**
```
grep -o '<meta name="twitter:[^>]*>' index.html → solo 2: twitter:card=summary_large_image y twitter:image=…/og-mapa.jpg. No existen twitter:title ni twitter:description.
```

**Corrección propuesta.** Añadir <meta name="twitter:title"> y <meta name="twitter:description"> con los mismos textos de og:title/og:description.

### A4-16 · BAJA

**Qué está mal.** Los dos enlaces a solcre.tech (portada y pie) redirigen a la versión en inglés del sitio: el informe en español manda al lector a /en/. Es una redirección a contenido distinto, no solo a otra URL.

**Dónde.** `index.html, div.autor (portada) y pie "www.solcre.tech"`

**Prueba.**
```
curl -sSL -o /dev/null -w '%{http_code} %{num_redirects} %{url_effective}' https://www.solcre.tech → 200, 1 redirección, final https://www.solcre.tech/en/. Los otros 3 externos responden 200 sin redirección de idioma.
```

**Corrección propuesta.** Enlazar https://www.solcre.tech/es/ (o la URL en español que corresponda) y verificar que exista.

### A4-17 · BAJA

**Qué está mal.** 14 de las 56 páginas del PDF no llevan folio, y son justamente las aperturas de capítulo y de anexo (más la portada). Como el índice tampoco tiene números de página, no hay forma de citar dónde empieza cada capítulo.

**Dónde.** `informe-ia-uruguay-2026.pdf, pies de página`

**Prueba.**
```
Recuento del pie "Inteligencia Artificial en Uruguay · Segunda edición · 2026 N": aparece en 42 de 56 páginas. Sin folio: 1, 4, 7, 10, 12, 15, 17, 19, 21, 23, 25, 30, 32, 47 (portada y páginas divisoras de capítulo/anexo).
```

**Corrección propuesta.** Añadir el folio también en las páginas de apertura (aunque sea discreto) para que la numeración sea continua de 1 a 56.

### A4-18 · BAJA

**Qué está mal.** El índice del PDF y el de la web no coinciden: el PDF no lista "Equipo a cargo del informe" (que en la web es la primera entrada) y la web no lista "Sobre este informe" (que en el PDF comparte la página 2). Las dos tablas de contenidos describen documentos distintos.

**Dónde.** `informe-ia-uruguay-2026.pdf p.2 vs index.html section#indice`

**Prueba.**
```
pdftotext p.2: entradas = En pocas palabras, 1, 2, 2.1-2.8, 3, 4, 5, Anexo A/B/C, Glosario, Referencias (19); no aparece "Equipo". Índice web: 20 entradas, la primera es "Equipo a cargo del informe", y no hay ninguna "Sobre este informe".
```

**Corrección propuesta.** Unificar la lista de entradas entre web y PDF (misma taxonomía, mismos títulos), añadiendo Equipo al PDF y Sobre este informe a la web.

### A4-19 · BAJA

**Qué está mal.** El primer encabezado del documento es un h2 ("Capítulos", del menú modal) y aparece antes del h1 en el orden del DOM, porque el menú se emite al principio del body y fuera de <main>. Los rastreadores y la navegación por encabezados leen el h2 antes del título del informe.

**Dónde.** `index.html, div#menu antes de <main>`

**Prueba.**
```
bs4 (orden de aparición): 000 h2 "Capítulos" → 001 h1 "Inteligencia Artificial en Uruguay". El h2 vive en div#menu[role=dialog], cuyo padre es body (fuera de <main>); el menú está oculto en reposo con visibility:hidden.
```

**Corrección propuesta.** Mover el menú al final del body (antes de </body>) para que el h1 sea el primer encabezado del documento.

### A4-20 · BAJA

**Qué está mal.** El id del apartado 2.6 está cortado a mitad de palabra: `los-estudiantes-uso-real-y-efecto-sobre-la-evalu` (48 caracteres, termina en "evalu", sin "ación"). Lo usan 6 enlaces (menú, índice, tarjeta "Leer el capítulo", anterior y siguiente), así que un cambio de título rompe esos enlaces y el hash compartido no es legible.

**Dónde.** `index.html, section#los-estudiantes-uso-real-y-efecto-sobre-la-evalu`

**Prueba.**
```
bs4 y conteo directo sobre el HTML: <section id="los-estudiantes-uso-real-y-efecto-sobre-la-evalu"> (id de 48 caracteres). El href aparece 6 veces: menú (a.m-sub), índice (<li class="sub">), tarjeta "Leer el capítulo" del resumen, nav anterior/siguiente del capítulo y un segundo cap-nav. Los 6 resuelven hoy (132/132 anclas válidas), pero el slug está truncado.
```

**Corrección propuesta.** Acortar el slug de forma deliberada y legible (p. ej. #estudiantes-evaluacion) y actualizar los 6 href, o subir el límite de truncado si el slug se genera.

