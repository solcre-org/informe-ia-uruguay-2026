# Informe «IA en Uruguay 2026» — cotejo de datos entre el PDF y la web

Comparación de **datos, cifras, nombres, cargos, fechas y estructura** entre las dos piezas
publicadas del mismo informe. Quedan fuera las diferencias de maquetación y de redacción.

- **A) PDF** (54 páginas): texto extraído en `/root/revision-informe-ia/paginas/01.txt … 54.txt`.
- **B) Web** (una sola página): HTML en `/tmp/clon-verif/index.html`, texto visible extraído con
  Python (sin `<script>`/`<style>`, 115.592 caracteres de texto, más las notas al pasar el cursor
  que viven en atributos `data-source`).

Método: inventario de todos los tokens numéricos de cada lado (porcentajes, montos, puntajes,
conteos), cruce de conjuntos y luego cotejo frase por frase de las 1.317 líneas del PDF contra las
655 de la web (similitud + diferencia de números), más lectura completa de las dos piezas. También se
compararon celda a celda las tablas 1–5 y las figuras 1, 2, 3 y B.1, los 54 renglones del Anexo A, las
70 referencias, el glosario y los 4 cargos del equipo.

---

## 1. Cifras discrepantes (tabla)

| # | Dato | PDF (página) | Web (frase del HTML) | ¿Cuál parece correcto? |
|---|------|--------------|----------------------|------------------------|
| 1 | Inversión anunciada en centros de datos | **«US$ 6.500M»** — p. 21 (EN SÍNTESIS: «US$ 6.500M en centros de datos anunciados, mientras el país destina el 0,71% del PIB a investigación y desarrollo»), p. 24 («suman más de US$ 6.500M en centros de datos»), p. 20 («pasó los US$ 6.500 millones»), p. 3 y p. 4 («más de US$ 6.500 millones») | **«US$ 6.550M»**, dos veces: panel lateral del capítulo 3 («Cómputo e investigación — Data centers anunciados — **US$ 6.550M**») y panel de la Tensión 3 («**US$ 6.550M** en data centers anunciados») | **El PDF.** La web usa 6.500 en su propio texto («suman más de US$ 6.500M», «pasó los US$ 6.500 millones», «más de US$ 6.500 millones»): el 6.550 solo aparece en los dos paneles de cifras. La suma 850 + 5.700 = 6.550 da la precisión, pero el informe adopta «más de 6.500M» de forma consistente; el panel web es el outlier |
| 2 | Puntaje ILIA 2026 de **Colombia** | **No existe el dato.** El PDF (pp. 7–9) solo da Chile 71,4, Brasil 68,4 y Uruguay 67,0; Colombia aparece únicamente con el 22,0% de adopción (Microsoft), pp. 4 y 9 | **«Colombia 56,8»** en la barra del gráfico de la tarjeta 1 de «En cifras» (Chile 71,4 / Brasil 68,4 / Uruguay 67,0 / **Colombia 56,8**) | **Indecidible con estas dos piezas.** Es un dato que solo existe en la web y que **no tiene nota de fuente**: el tooltip de esa misma tarjeta dice «Confirmado con CENIA, Bloomberg Línea y la diaria: Chile 71,4; Brasil 68,4; Uruguay 67,0; 20 países» — sin Colombia. O se documenta o se saca del gráfico |
| 3 | Cantidad de fuentes citadas | **No declara cantidad.** La lista de Referencias (pp. 52–53) tiene **70 entradas** (70 años entre paréntesis, una por entrada) | **«71 fuentes»** en el encabezado plegable de Referencias y **«71 fuentes citadas, en formato APA 7»** en el cuerpo… pero la lista tiene **70 entradas** (`<p>` del bloque `.refs`, sin duplicados) | **70.** El contador de la web está mal por uno: sus 70 entradas coinciden una a una con las 70 del PDF |

---

## 2. Conteo por categoría

| Categoría | Elementos cotejados | Discrepancias |
|---|---|---|
| **Cifras, porcentajes y montos** | 194 tokens numéricos con unidad en el cuerpo del PDF (pp. 3–51): todos aparecen en la web. Inversa: de la web solo faltan en el PDF tres valores (6.550 / 56,8 / 71) | **2** (6.550M; Colombia 56,8) + **1** de conteo (71 fuentes) |
| **Anexo A (matriz de evidencia)** | 54 afirmaciones: 54/54 con las mismas cifras, 54/54 con el mismo estado de validación (33 confirmado / 15 verificado / 5 parcial / 1 no verificable) y en el mismo orden | **0** |
| **Tablas y figuras** | Tabla 1 (9 filas), Tabla 2 (9 rondas y montos), Tabla 3 (8 casos), Tabla 4 (7 señales), Tabla 5 (7 estados), Figuras 1, 2, 3 y B.1 | **0** (celda a celda) |
| **Nombres y cargos** | Equipo: Matías Fuster (Director), Gustavo Rodríguez (CTO), Nicolás Corso (Innovación y UX), Antonio Rama (Gen AI) — 4/4 iguales. Personas citadas: Bruno Gili, Diego Garagorry, Matías Di Martino, Jorge Vidart, Yamandú Orsi, Daniel Mordecki, Cristina Zubillaga, Alan Descoins (+ Pablo Barceló solo en la web) | **0** en el equipo; **1 nombre que solo está en la web** (Barceló, en tooltip) |
| **Títulos y orden de capítulos** | 18 entradas: 1, 2, 2.1–2.8, 3, 4, 5, Anexos A/B/C, Glosario, Referencias: mismos títulos, misma numeración, mismo orden | **0** |
| **Fechas** | 41 expresiones de fecha del PDF: 41/41 presentes en la web. La web agrega fechas completas en tooltips y referencias (p. ej. «22 de mayo de 2026», «2 de diciembre de 2025», «29 de julio de 2026»), todas compatibles con el texto del PDF | **0** |
| **Referencias y glosario** | 70 referencias iguales (conjunto idéntico); glosario 16 siglas = 16 | **1** (el conteo «71», ya listado) |

**Total: 3 discrepancias de dato** (una de ellas, Colombia 56,8, es un dato que solo existe en la web)
**y 0 conflictos de nombres, cargos, títulos o fechas.**

---

## 3. Las discrepancias, con la cita de cada lado

### 3.1 «US$ 6.550M» (web) vs «US$ 6.500M» (PDF) — la más visible

- **PDF, p. 21** (cierre de 2.7, recuadro EN SÍNTESIS): «US$ 6.500M / en centros de datos anunciados,
  mientras el país destina el 0,71% del PIB a investigación y desarrollo. Google · Solaria · ANII».
- **PDF, p. 24** (Tensión 3): «El data center de Google (~US$ 850M) y el parque de centros de datos de
  Solaria anunciado en octubre de 2026 (~US$ 5.700M) suman **más de US$ 6.500M** en centros de datos».
- **Web, panel del capítulo 3 (Discusión)**: «Data centers anunciados — **US$ 6.550M** — Google y
  Solaria; I+D de 2023 (ANII)».
- **Web, Tensión 3**: «**US$ 6.550M** en data centers anunciados — vs. — 0,71% del PIB va a I+D».
- **Web, mismo párrafo de la Tensión 3**: «…suman **más de US$ 6.500M** en centros de datos».

La web se contradice a sí misma dentro del mismo panel; el PDF nunca escribe 6.550. Con los
componentes que da el propio informe (Google ~850M + Solaria 5.700M) la suma es 6.550, de modo que
el número del panel no es absurdo, pero **no es la cifra que el informe sostiene**: la formulación
del PDF («más de 6.500M», repetida 5 veces) es la que debería haberse mantenido.

### 3.2 Colombia 56,8: dato que solo existe en la web

- **PDF, p. 7**: «Uruguay ocupa el tercer puesto en el Índice Latinoamericano de Inteligencia
  Artificial (ILIA) 2026 … con 67,0 puntos, detrás de Chile (71,4) y Brasil (68,4)».
- **PDF, p. 9 (Tabla 1)**: «Posición ILIA — 3° (ILIA 2026: 67,0 pts; ILIA 2025: 62,32)».
- **Web, tarjeta 1 de «En cifras»**: barras «Chile 71,4 / Brasil 68,4 / Uruguay 67,0 / **Colombia 56,8**»,
  bajo el rótulo «Puntos en el ILIA 2026».
- **Web, tooltip de la misma tarjeta**: «…Chile 71,4; Brasil 68,4; Uruguay 67,0; 20 países» (sin Colombia).

El PDF no publica el puntaje de Colombia en ninguna página y el tooltip que respalda la tarjeta
tampoco lo incluye. Es el único número del gráfico sin respaldo documental en la pieza hermana.

### 3.3 «71 fuentes» vs 70 referencias

- **PDF, pp. 52–53**: lista de Referencias sin contador; 70 entradas (Adams 2026 … Uruguay Innova 2026).
- **Web, encabezado de Referencias**: «**71 fuentes**»; y en el cuerpo: «**71** — fuentes citadas, en
  formato APA 7». La lista que sigue tiene **70** entradas, idénticas a las 70 del PDF.

Error de conteo de la web (off-by-one). No hay ninguna referencia en la web que falte en el PDF ni
viceversa.

---

## 4. Datos que están en una pieza y no en la otra

### 4.1 Solo en la web (además de Colombia 56,8)

Las **notas al pasar el cursor** (`data-source`, ~90 en el HTML) agregan cifras que el PDF no trae.
Ninguna contradice de frente un número del PDF, pero tres merecen revisión porque **cambian la
magnitud** o **introducen una moneda distinta**:

| Dato | Web (tooltip) | PDF |
|---|---|---|
| metaBIX Biotech | «"Más de US$ 1M" (sep-2025); **ronda seed posterior de US$ 3M**» | Tabla 2 (p. 12): «Seed + ext. **~1M**». Si la ronda de US$ 3M existe, el total de US$ 56,3M de la Tabla 2 queda desactualizado |
| Centinel | «ronda pre-seed de **1,2 millones de euros** con Boost Capital Partners, Lanai VC y Abac Capital» | Tabla 2 (p. 12): **~1,5M** (US$). 1,2 M€ ≈ 1,3–1,4 M US$: no cierra con 1,5M |
| Microsoft AI for Good Lab | «US$ 400K de inversión pública; **Forbes Uruguay (20-mar-2026) reporta una inversión de US$ 800 mil anuales**» | p. 20: «inversión pública de **US$ 400.000**» (sin la cifra de Forbes) |

Otras cifras exclusivas de tooltips (sin conflicto, son precisiones): «la diaria reporta 49,8%» frente
al ≈50% del PDF; «entre 61 autoridades» (URCDP) frente a «otras 60 autoridades» del PDF (61 con
Uruguay); dLocal «US$ 1.093,6M (+47% sobre US$ 746,0M de 2024)» frente a «US$ 1.094M» del PDF;
ClusterUY «100.352 GPU» frente a «más de 100.000»; Facultad de Psicología «Fundamentos de Psicología:
24,5% y 21,2%» (el PDF solo da Neurobiología de la Mente); nombres que solo están en la web: **Pablo
Barceló** (CENIA), **Óscar López y Fernanda Cardona** (firmantes del memorando con España), **Tomás
Clark, Alan Donaldson y Tomás Piaggio** (fundadores de Centinel).

También es exclusivamente web el rótulo de carga «Conectando los **19 departamentos**…» (dato correcto,
pero no está en el PDF) y los contadores de interfaz («1 / 7», «1 / 4», «1 / 3»), que sí coinciden con
los conteos del PDF.

### 4.2 Solo en el PDF

- **Ningún dato numérico del cuerpo queda sin equivalente en la web**: los 194 tokens con unidad del
  PDF aparecen todos en el texto web. Lo único exclusivo del PDF son los **números de página del
  índice** (3, 5, 6, 7, 10, 12, 15, 17, 18, 20, 22, 23, 26, 28, 30, 35, 46, 51, 52), que en la web no
  tienen sentido por ser una página única, y el colofón de la p. 54.
- El PDF **sí** incluye la nota «La versión web interactiva incluye la fuente de cada dato al pasar el
  cursor» (p. 54): la web cumple.

---

## 5. Inconsistencias internas que comparten las dos piezas (no son web-vs-PDF)

Se listan porque un corrector las va a encontrar, pero **están iguales en ambos formatos**:

1. **«Tres señales» vs siete.** Anexo C (PDF p. 50; web, sección 06): «El capítulo 4 propone **tres
   señales** para saber si el centro avanza», cuando la Tabla 4 del capítulo 4 contiene **siete** (las
   tres del CENDIA son un subconjunto).
2. **62,3 vs 62,32.** Anexo B.2 (PDF p. 37; web B.2): «arrastra el total (64,98 → **62,3**)», cuando el
   resto del informe usa 62,32.
3. **Zapia: 7,5 + 7 ≠ 19,3.** Anexo B.4 (PDF p. 40; web B.4): «seed US$ 7,5M en mar-2025 + extensión
   US$ 7M», pero la Tabla 2 y la Figura 3 le asignan **US$ 19,3M** acumulados. La diferencia (4,8M) no
   se explica en ninguna de las dos piezas.
4. **«En siete meses».** Anexo C (PDF p. 47; web): de «Marzo 2026» a «7 de septiembre de 2026» hay seis
   meses, no siete.
5. **19 vs 20 países.** El ILIA 2026 se describe con «20 países» (p. 4, p. 7) y el Anexo B.2 usa
   denominadores sobre 19 («13/19 países», «11/19»). Igual en ambos formatos.

---

## 6. Veredicto

- Las dos piezas son, en datos, **la misma obra**: mismos 18 capítulos en el mismo orden, mismas 5
  tablas y 4 figuras, mismas 54 afirmaciones con el mismo estado de validación, mismas 70 referencias,
  mismo glosario de 16 siglas, mismos 4 cargos y las mismas 41 fechas.
- **Tres datos no coinciden**, y los tres apuntan en la misma dirección: son **agregados de la capa
  visual de la web** (dos paneles de cifras y un gráfico de barras), no del texto. El cuerpo redactado
  de la web es copia fiel del PDF.
- El más importante es **US$ 6.550M vs US$ 6.500M**, porque es la cifra que el informe usa como titular
  de la Tensión 3 y aparece destacada en los dos paneles; el PDF y el texto de la propia web dicen
  6.500. Le sigue **Colombia 56,8**, un puntaje que la web publica sin fuente y que el PDF no respalda.
  El tercero, **«71 fuentes»**, es un simple error de conteo (son 70 en ambas piezas).
