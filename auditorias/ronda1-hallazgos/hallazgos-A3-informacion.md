# Auditoría A3 — Información y contenido
## «Inteligencia Artificial en Uruguay 2026» (Solcre, 2ª edición) — landing y PDF

Fecha: 18-nov-2026 · Objeto: https://tarsterminal.duckdns.org/informe-ia-2026/ (una página, secciones por capítulo)
y su PDF (`informe-ia-uruguay-2026.pdf`, 56 pág.) · Sólo lectura: no se editó la página ni el PDF.

**Material usado**
- `/root/auditoria-informe-ia/texto-landing.txt` (1.967 líneas) — texto de la web. Las rutas «web Lnnn» remiten a este archivo.
- `/root/auditoria-informe-ia/informe.txt` (2.471 líneas) — texto del PDF.
- `/root/pub-ia-sync/index.html` — HTML publicado. Contiene 50 atributos `data-source` con fuentes y estados en tooltips que el texto plano no recoge: se revisaron antes de marcar cualquier «dato sin fuente».
- `/root/auditoria-informe-ia/fuentes/ilia2026.txt` (CEPAL, LC/TS.2026/97) para los contrastes externos que sí se pudieron hacer.

**Qué se auditó**: (1) afirmaciones que la fuente no sostiene; (2) mezcla de poblaciones y períodos; (3) contradicciones
internas y web↔PDF; (4) fechas y cronologías; (5) glosas que no explican; (6) títulos que prometen de más;
(7) repeticiones; (8) inferencias presentadas como hechos.
No se re-auditaron las cifras ya reportadas por el coordinador (C-1…C-8) ni las de la auditoría de datos (E-1…E-10).

---

## Resultado

| Severidad | Casos |
|---|---|
| Alta | 3 |
| Media | 13 |
| Baja | 9 |
| **Total** | **25** |

| ID | Sev. | Qué es | Dónde |
|---|---|---|---|
| A3-01 | ALTA | El informe convierte una firma en obligación jurídica | 2.2 · web L422-424 |
| A3-02 | ALTA | Una cifra de una encuesta global se presenta como si describiera a las empresas uruguayas, dentro del párrafo que m | 2.1 · web L366-367 |
| A3-03 | ALTA | La comparación que la página declara «válida» se apoya en un dato no publicado y ausente de la matriz | Figura 2 · web L361-362 |
| A3-04 | MEDIA | El tablero de la Discusión fija «Proyectos de ley marco: 0» como hecho, mientras el cuerpo dice que había un proyec | Discusión · web L702-703 |
| A3-05 | MEDIA | Se rotula «Pide reglas para la IA: 77%», pero el 77% respondió que la IA «es peligrosa sin regulación» (Factum), no | Discusión · web L701-702 |
| A3-06 | MEDIA | El cuerpo afirma la ausencia de fondo local como hecho cerrado y el propio anexo la desmiente en la misma página (« | 2.3 · web L459 |
| A3-07 | MEDIA | El cuerpo presenta «Uruguay Innova (PIII)» como denominación establecida y el anexo, tres capítulos después, dice q | 2.2 · web L440 |
| A3-08 | MEDIA | La conclusión explica la distancia de 2025 por la «mayor madurez en talento» de los rivales, pero el mismo informe  | Conclusión · web L862 |
| A3-09 | MEDIA | El Anexo B afirma que cada bloque «verificó en web todo dato nuevo contra al menos dos fuentes», y el Anexo A docum | Anexo B · web L1172 |
| A3-10 | MEDIA | Mezcla de períodos en la tabla comparativa: la columna «Abril 2025» contiene la tasa de crecimiento de 2024 y la co | Tabla 1 · web L379-382 |
| A3-11 | MEDIA | «Se duplicó» se afirma como hecho sobre datos que el propio Anexo A califica de preliminares y de fuente única; en  | «En pocas palabras» · web L145 |
| A3-12 | MEDIA | Una estimación de un economista («podría alojar») se convierte en el resumen ejecutivo en un hecho («entran»), sin  | «En pocas palabras» · web L144 |
| A3-13 | MEDIA | «Corrige la edición anterior» mezcla dos cosas distintas: el cambio interanual (2024: 62,21 pts y puesto 47) con la | 2.1 · web L282-284 |
| A3-14 | MEDIA | Se usa el GARI para «confirmar» el puesto del ILIA cuando la misma página advierte que los tres índices «miden cosa | 2.1 · web L282-284 |
| A3-15 | MEDIA | La fila del Anexo A que declara «verificado» un hecho de julio de 2025 se apoya en una fuente de 2024, que por defi | Anexo A · web L927-929 |
| A3-16 | MEDIA | «Sobre este informe» promete que «cada inferencia está marcada como tal»; el cuerpo usa inferencias causales en ind | «Sobre este informe» · web L116 |
| A3-17 | BAJA | El mismo hecho se describe como «primer sector» y como «único sector» en dos secciones de la página | 2.6 · web L632 |
| A3-18 | BAJA | La introducción llama «cobertura educativa universal» al Plan Ceibal y la Discusión cuantifica esa cobertura en 96% | Introducción · web L234 |
| A3-19 | BAJA | El Anexo B dice que se produjeron «siete bloques» por separado y, dos frases después, que «seis análisis separados» | Anexo B · web L1172 |
| A3-20 | BAJA | El encabezado del Anexo A dice «54 afirmaciones verificadas», pero el propio desglose incluye 5 «Parcial» y 1 «No v | Anexo A · web L881 |
| A3-21 | BAJA | La leyenda del Anexo A define 2 de las 4 categorías que muestra el contador (no define «Verificado», «Parcial» ni « | Anexo A · web L890 |
| A3-22 | BAJA | La metáfora central se repite cuatro veces y el mismo diagnóstico se enuncia tres veces con las mismas palabras | Discusión / Conclusión / Anexo B.5 · L756, L782, L1454, L1466 |
| A3-23 | BAJA | El resumen dice que «las notas… se dispararon», pero el dato mide la proporción de una calificación («excelente»),  | «En pocas palabras» · web L145 |
| A3-24 | BAJA | El rol de la ANII en el CENDIA cambia según la sección: «socio implementador» en 2.2, «apoyo» en el Anexo C, que ad | 2.2 · web L440 |
| A3-25 | BAJA | «Enfriarse sin agua (chillers)» explica con un paréntesis que contradice el texto: los chillers son equipos de refr | 2.7 · web L641 |

---

## Hallazgos

### A3-01 · ALTA

**Qué está mal.** ERROR — El informe convierte una firma en obligación jurídica. Llama «compromiso vinculante» y «tratado internacional vinculante» al Convenio Marco del Consejo de Europa, pero la única evidencia que aporta (y su propia fila del Anexo A) dice «firmar». Una firma no obliga: la obligación nace con la ratificación y la entrada en vigor, y en las 1.967 líneas de la web la palabra «ratificación» no aparece ni una vez (grep 'ratific' = 0). El argumento central de la Tensión 2 —«asumió obligaciones internacionales antes de tener ley doméstica»— descansa en ese salto.

- **Texto A** — 2.2, web L422-424: «Uruguay asumió en septiembre de 2025 el compromiso vinculante más exigente de la región: fue el primer país de América Latina en firmar el Convenio Marco del Consejo de Europa…». Tensión 2, web L747: «firmó un tratado internacional vinculante sin haber construido la norma doméstica que permita aplicarlo».
- **Texto B / fuente** — Anexo A, web L931-933: «Uruguay, primer país de América Latina en firmar el Convenio Marco del Consejo de Europa sobre IA (sep-2025)» — Fuente: «coe.int + AGESIC (gub.uy) + El Observador + MercoPress». Ninguna mención de ratificación ni de depósito en toda la página.

**Corrección propuesta.** «Uruguay fue el primer país de América Latina en firmar el Convenio Marco…; la obligación internacional nace con la ratificación, que a noviembre de 2026 no se registró». En Tensión 2: «suscribió» en lugar de «asumió obligaciones».

### A3-02 · ALTA

**Qué está mal.** ERROR — Una cifra de una encuesta global se presenta como si describiera a las empresas uruguayas, dentro del párrafo que mide a Uruguay. El anexo admite que es promedio global y que la lectura local es inferida; el cuerpo no lo dice y la usa como eslabón de la «cascada de conversión» que sostiene la Tensión 1.

- **Texto A** — 2.1, web L366-367: «Solo el 25% de las empresas llevó más del 40% de sus pilotos a producción, y entre los trabajadores el uso es más estrecho de lo que sugiere la cifra poblacional…».
- **Texto B / fuente** — Anexo B.3, web L1314: «TEXTUAL 25% de empresas trasladó >40% de pilotos a producción (Deloitte, prom. global)»; L1352: «(Deloitte Uruguay, 2026) CONFIRMADO (State of AI in the Enterprise, 3.235 líderes; prom. global, no desagrega Uruguay, la lectura local es INFERIDA)».

**Corrección propuesta.** «A nivel global, solo el 25% de las empresas lleva más del 40% de sus pilotos a producción (Deloitte); no existe dato equivalente para Uruguay».

### A3-03 · ALTA

**Qué está mal.** ERROR — La comparación que la página declara «válida» se apoya en un dato no publicado y ausente de la matriz. La Figura 2 afirma que las dos barras «salen de la misma encuesta», pero el anexo atribuye el 30% a la 29th PwC Global CEO Survey y el 6% a «la encuesta local no publicada en abierto»: o son dos instrumentos (y la frase es falsa) o es uno solo (y el anexo está mal redactado). Además, ni el 6% ni el 22,5% —las dos cifras del gancho editorial— figuran entre las 54 filas del Anexo A, que la página presenta como «cada afirmación del informe con su fuente y su estado de validación».

- **Texto A** — Figura 2, web L361-362: «La comparación válida es la de las dos barras inferiores, que salen de la misma encuesta: 6% de los CEOs uruguayos con ingresos nuevos por IA frente al 30% del promedio global».
- **Texto B / fuente** — Anexo B.3, web L1352: «(PwC Uruguay, 2026) CONFIRMADO (30% global corroborado en la 29th PwC Global CEO Survey; el 6% uruguayo proviene de la encuesta local no publicada en abierto)». Anexo A (L890-1119, 54 filas): ninguna entrada con el 6% de CEOs ni con el 22,5% poblacional.

**Corrección propuesta.** Declarar el instrumento y la ficha técnica de cada barra; si el 6% no es publicable, rotularlo «dato no público» en la figura, y agregar ambas cifras a la matriz con su estado.

### A3-04 · MEDIA

**Qué está mal.** ERROR — El tablero de la Discusión fija «Proyectos de ley marco: 0» como hecho, mientras el cuerpo dice que había un proyecto y que quedó en pausa, y que el relevamiento «no encontró» un ingreso (no que no exista). Tres niveles de certeza distintos para el mismo hecho, y el más fuerte es el que se ve primero.

- **Texto A** — Discusión, web L702-703: rótulo «Proyectos de ley marco» y valor «0»; Tensión 2, web L746: «0 proyectos de ley marco».
- **Texto B / fuente** — 2.2, web L427: «Su sucesora, Cristina Zubillaga, asumió en abril de 2026, y el proyecto de ley de IA quedó en pausa»; web L431: «este relevamiento no encontró el ingreso de un proyecto de ley marco de IA».

**Corrección propuesta.** «Sin proyecto de ley marco ingresado al Parlamento (nov-2026)». En el tablero: «0 ingresos registrados» con la fuente del relevamiento, no «0 proyectos».

### A3-05 · MEDIA

**Qué está mal.** ERROR — Se rotula «Pide reglas para la IA: 77%», pero el 77% respondió que la IA «es peligrosa sin regulación» (Factum), no que pida una ley; el dato de apoyo a una ley es otro, 69,6% y de otra encuesta (Nómade). Se cambia el enunciado de la pregunta y se fusionan dos estudios en una sola «demanda ciudadana».

- **Texto A** — Discusión, web L701-702: rótulo «Pide reglas para la IA» y valor «77%»; Tensión 2, web L742-746: «77%», «pide reglas para la IA», «vs.», «0», «proyectos de ley marco».
- **Texto B / fuente** — 2.8, web L676-679: «El 77% de la población considera que la IA es peligrosa sin regulación (Factum, 2025a) y el 69,6% respalda una regulación por ley (Nómade, 2025)». Anexo A, web L1011: «77% cree que la IA es peligrosa sin regulación (Factum)».

**Corrección propuesta.** Separar los dos indicadores: «Cree que la IA es peligrosa sin regulación: 77% (Factum) · Apoya una ley de IA: 69,6% (Nómade)».

### A3-06 · MEDIA

**Qué está mal.** ERROR — El cuerpo afirma la ausencia de fondo local como hecho cerrado y el propio anexo la desmiente en la misma página («es matizable: existe IC Ventures…»). El lector que sólo lee el capítulo recibe un dato falso; el que lee el anexo, dos.

- **Texto A** — 2.3, web L459: «…Las rondas de mayor envergadura provinieron de fondos internacionales (FinTech Collective, Bain Capital, Y Combinator), en ausencia de un fondo de capital de riesgo local dedicado a IA».
- **Texto B / fuente** — Anexo B.4, web L1388: «Ausencia de un fondo local dedicado a IA» es matizable: existe IC Ventures (Montevideo, semilla/pre-Serie A, énfasis en IA/fintech, convenio de co-inversión ANII desde 2017), pero ningún fondo local tiene capacidad de liderar rondas de US$ 10M+.

**Corrección propuesta.** «Ningún fondo local tiene capacidad de liderar rondas de US$ 10M+; el único vehículo con tesis IA es IC Ventures, de semilla».

### A3-07 · MEDIA

**Qué está mal.** ERROR — El cuerpo presenta «Uruguay Innova (PIII)» como denominación establecida y el anexo, tres capítulos después, dice que no es localizable y recomienda verificar el nombre. La sigla se usa para dar anclaje institucional a una afirmación que el propio informe no pudo cerrar.

- **Texto A** — 2.2, web L440: «…en el marco del programa de innovación productiva Uruguay Innova (PIII), con la Secretaría Nacional de Ciencia (SENCI) y la ANII como socio implementador».
- **Texto B / fuente** — Anexo B.4, web L1410: «PIII Uruguay Innova NO localizable en fuentes abiertas, se recomienda verificar la denominación exacta».

**Corrección propuesta.** Quitar «(PIII)» o escribir «programa Uruguay Innova (denominación a confirmar)».

### A3-08 · MEDIA

**Qué está mal.** ERROR — La conclusión explica la distancia de 2025 por la «mayor madurez en talento» de los rivales, pero el mismo informe sostiene que Uruguay era 2° regional en talento, por delante de Brasil. La inferencia contradice el dato que la propia página publica (con independencia de que los puntajes de esa fila estén mal atribuidos, error ya reportado como E-1: lo que importa acá es el ordenamiento que el texto afirma).

- **Texto A** — Conclusión, web L862: «En la edición 2025, la distancia se explicaba principalmente por su mayor madurez en infraestructura, talento e innovación, y por una gobernanza más robusta».
- **Texto B / fuente** — Anexo B.2, web L1264: «Uruguay mantiene el 2° lugar regional en talento (Brasil 66,75; Costa Rica 53,62; Chile 46,29): deterioro absoluto con sostenimiento relativo».

**Corrección propuesta.** «…se explicaba por su mayor madurez en infraestructura e innovación y por una gobernanza más robusta; en talento Uruguay ya era 2° de la región».

### A3-09 · MEDIA

**Qué está mal.** ERROR — El Anexo B afirma que cada bloque «verificó en web todo dato nuevo contra al menos dos fuentes», y el Anexo A documenta filas con una sola fuente, incluida la que sostiene la Tensión 1. La regla que se enuncia como control de calidad no se cumple en los casos que más pesan.

- **Texto A** — Anexo B, web L1172: «…y cada uno verificó en web todo dato nuevo contra al menos dos fuentes; la validación se documenta al pie de cada bloque».
- **Texto B / fuente** — Anexo A, web L1092-1094: «ILIA 2026: gobernanza 79,4; infraestructura 67,5…» — «la diaria (20-oct-2026); una sola fuente para los puntajes por dimensión»; web L1057: «Ceibal (2025), datos preliminares difundidos por El Observador. Una sola fuente pública»; web L1352: «el 6% uruguayo proviene de la encuesta local no publicada en abierto».

**Corrección propuesta.** «Cada bloque verificó contra dos fuentes cuando existían; los casos de fuente única se declaran en el Anexo A».

### A3-10 · MEDIA

**Qué está mal.** ERROR — Mezcla de períodos en la tabla comparativa: la columna «Abril 2025» contiene la tasa de crecimiento de 2024 y la columna «Noviembre 2026» la de 2025, de modo que la tabla pone frente a frente dos años distintos bajo fechas que no les corresponden.

- **Texto A** — Tabla 1, web L379-382: fila «Demanda especialistas IA», columnas «+192%», «+174% (2025) · −5,8% vacantes Q1 2026», «Mixto».
- **Texto B / fuente** — 2.5, web L612: «Tras dos años de crecimiento explosivo (+192% en 2024, +174% en 2025), las vacantes para especialistas en IA cayeron 5,8% en el primer trimestre de 2026».

**Corrección propuesta.** Rotular por año de medición («+192% (2024)», «+174% (2025)») o reemplazar por el nivel de vacantes de cada fecha.

### A3-11 · MEDIA

**Qué está mal.** ERROR — «Se duplicó» se afirma como hecho sobre datos que el propio Anexo A califica de preliminares y de fuente única; en la misma página, un cambio metodológico del ILIA se trata con cautela explícita («no son directamente comparables»). Doble estándar: la cautela se aplica al índice que sube y no al dato que impacta.

- **Texto A** — «En pocas palabras», web L145: «El uso de IA para estudiar entre adolescentes se duplicó en un año»; tarjeta «En cifras», web L226: «Se duplicó el uso de IA para estudiar».
- **Texto B / fuente** — Anexo A, web L1055-1057: «Ceibal: 25% de adolescentes usa IA para estudiar (12% en 2024)… Fuente: Ceibal (2025), datos preliminares difundidos por El Observador. Una sola fuente pública». Contraste en 2.1, web L296: «la edición 2026 amplió la medición a 126 subindicadores, de modo que las dos cifras no son directamente comparables».

**Corrección propuesta.** «El uso declarado de IA para estudiar pasó del 12% al 25% entre los alumnos relevados por Ceibal (datos preliminares, una sola fuente)».

### A3-12 · MEDIA

**Qué está mal.** ERROR — Una estimación de un economista («podría alojar») se convierte en el resumen ejecutivo en un hecho («entran»), sin atribución ni condicional. Es la única cifra de capacidad eléctrica del resumen y se lee como límite físico medido.

- **Texto A** — «En pocas palabras», web L144: «Con la red eléctrica actual entran dos o tres centros de datos más».
- **Texto B / fuente** — 2.7, web L656-658: «El economista Bruno Gili estima que el país podría alojar dos o tres data centers más, y advierte que instalaciones orientadas a IA con demandas de 200, 300 o 400 MW representarían una presión considerable…». Anexo A, web L1067: «Uruguay podría alojar 2 o 3 data centers más».

**Corrección propuesta.** «Según una estimación de Bruno Gili, la red actual admitiría dos o tres centros de datos más».

### A3-13 · MEDIA

**Qué está mal.** ERROR — «Corrige la edición anterior» mezcla dos cosas distintas: el cambio interanual (2024: 62,21 pts y puesto 47) con la corrección de versión del propio GARI 2025 (52°/56,77 en dic-2025 frente a 55°/58,47 en ene-2026). El lector entiende que 62,21 era un error, cuando el Anexo A lo presenta como el resultado de la edición 2024.

- **Texto A** — 2.1, web L282-284: «…con 58,47 puntos y el puesto 55 global en 2025, cifra que corrige la edición anterior, donde figuraba con 62,21 puntos y el puesto 47 global».
- **Texto B / fuente** — «Nota sobre la edición del GARI utilizada», web L1122-1124: «La versión de diciembre de 2025 asigna a Uruguay el puesto 52 con 56,77 puntos…; la versión validada de enero de 2026 le asigna el puesto 55 con 58,47 puntos». Anexo A, web L925: «la edición 2024 registraba 62,21/puesto 47 (top 50)».

**Corrección propuesta.** «…58,47 puntos y el puesto 55 global, frente a 62,21 y el puesto 47 de la edición 2024; dentro de 2025, la versión validada de enero corrige a la de diciembre (52°/56,77)».

### A3-14 · MEDIA

**Qué está mal.** DISCUTIBLE — Se usa el GARI para «confirmar» el puesto del ILIA cuando la misma página advierte que los tres índices «miden cosas distintas» y que el GARI mide la capacidad del Estado, no la preparación del ecosistema. La coincidencia de ordenamiento no confirma la medición: son dos constructos diferentes. No es un error de dato; es una inferencia presentada como validación cruzada.

- **Texto A** — 2.1, web L282-284: «El Government AI Readiness Index 2025 de Oxford Insights confirma la tercera posición latinoamericana, con 58,47 puntos y el puesto 55 global en 2025…».
- **Texto B / fuente** — 2. Resultados, «Cómo leer las cifras de este informe», web L258-266: «Este informe usa tres índices internacionales que se parecen entre sí pero miden cosas distintas… GARI (Oxford Insights) mide algo parecido pero para 195 gobiernos del mundo, con foco en la capacidad del Estado de usar IA».

**Corrección propuesta.** «El GARI 2025 ubica a Uruguay 3° de la región (55° global), un ordenamiento compatible con el del ILIA aunque mide otra cosa».

### A3-15 · MEDIA

**Qué está mal.** ERROR — La fila del Anexo A que declara «verificado» un hecho de julio de 2025 se apoya en una fuente de 2024, que por definición no puede documentarlo. La cronología se sostiene sólo si se acepta una cita que no cubre el hecho.

- **Texto A** — Anexo A, web L927-929: afirmación «Estrategia Nacional de IA 2024-2030 aprobada 21-nov-2024 por el Comité Estratégico (no por ley), reafirmada en BRICS»; fuente declarada: «(AGESIC, 2024); gub.uy»; estado: «Verificado 26-ago».
- **Texto B / fuente** — 2.2, web L419: «…y fue promovida por el presidente Yamandú Orsi en la 17ª Cumbre de BRICS (julio 2025)».

**Corrección propuesta.** Citar la pieza de gub.uy o prensa de julio de 2025 que documenta la presentación en la Cumbre, o quitar «reafirmada en BRICS» de la fila.

### A3-16 · MEDIA

**Qué está mal.** ERROR — «Sobre este informe» promete que «cada inferencia está marcada como tal»; el cuerpo usa inferencias causales en indicativo, que el Anexo B sí rotula como INFERIDO/N4. La promesa de método se cumple en el anexo y no en los capítulos, que es donde se lee.

- **Texto A** — «Sobre este informe», web L116: «Es un informe de investigación, no un artículo revisado por pares: los datos verificables y la interpretación van separados, y cada inferencia está marcada como tal».
- **Texto B / fuente** — 2.6, web L632: «La IA generativa desarmó ese instrumento en un solo año lectivo, sin que mediara ninguna decisión de política». B.7, web L1555, marca la misma idea como INFERIDO: «Es el patrón típico de un cambio de instrumento, no de una mejora de aprendizaje»; 2.7, web L669: «El activo que le permite a Uruguay entrar en la carrera… puede convertirse en su principal limitación».

**Corrección propuesta.** Marcar en el cuerpo («interpretación», «hipótesis de lectura») o remitir a la capa N4 del Anexo B en cada caso.

### A3-17 · BAJA

**Qué está mal.** ERROR — El mismo hecho se describe como «primer sector» y como «único sector» en dos secciones de la página. No es sinónimo: «primer» admite otros después, «único» afirma que no hay ninguno más.

- **Texto A** — 2.6, web L632: «Es el primer sector donde el país puede observar, con números propios, qué ocurre cuando la adopción ciudadana corre por delante de las reglas».
- **Texto B / fuente** — Anexo B.7 (Síntesis), web L1581: «Es el único sector donde Uruguay puede observar, con datos propios y en un plazo de doce meses, qué pasa cuando la adopción ciudadana corre por delante de las reglas».

**Corrección propuesta.** Usar «único» en ambos lugares, o justificar por qué es el primero y no el único.

### A3-18 · BAJA

**Qué está mal.** DISCUTIBLE — La introducción llama «cobertura educativa universal» al Plan Ceibal y la Discusión cuantifica esa cobertura en 96% urbano y 70% rural. «Universal» describe la política, no el resultado; el adjetivo conviene a la marca y contradice el número que la propia página publica.

- **Texto A** — Introducción, web L234: «…dos décadas de institucionalidad digital: gobierno electrónico, protección de datos (Ley 18.331, 2008) y cobertura educativa universal (Plan Ceibal, 2007)».
- **Texto B / fuente** — Discusión, web L713: «…la cobertura de Ceibal, que llega al 96% de las escuelas urbanas pero al 70% de las rurales, representan esfuerzos de descentralización todavía insuficientes».

**Corrección propuesta.** «cobertura educativa de alcance nacional (Plan Ceibal, 2007)» o «casi universal en el medio urbano».

### A3-19 · BAJA

**Qué está mal.** ERROR — El Anexo B dice que se produjeron «siete bloques» por separado y, dos frases después, que «seis análisis separados» convergen. La inconsistencia es menor pero está en el párrafo que argumenta la independencia de los análisis, que es justamente su garantía de calidad.

- **Texto A** — Anexo B, web L1172: «Los siete bloques se produjeron entre agosto de 2026 y esta edición, por separado, sin que ninguno tuviera acceso al resultado de los demás…».
- **Texto B / fuente** — Anexo B, web L1172 (continuación): «Que seis análisis separados converjan en el mismo diagnóstico no prueba que sea correcto, porque los seis parten del mismo cuerpo de datos» — frente a «Siete afirmaciones centrales» (L1131) y «Los siete análisis» (L1585).

**Corrección propuesta.** «Que siete análisis separados converjan…» (y «los siete parten del mismo cuerpo de datos»).

### A3-20 · BAJA

**Qué está mal.** ERROR — El encabezado del Anexo A dice «54 afirmaciones verificadas», pero el propio desglose incluye 5 «Parcial» y 1 «No verificable»: seis de las 54 no están verificadas. El rótulo contradice el contador que tiene al lado.

- **Texto A** — Anexo A, web L881: «54 afirmaciones verificadas».
- **Texto B / fuente** — Anexo A, web L886-889: «Parcial / 5» y «No verificable / 1»; la fila «Instituto Cuesta Duarte…» está marcada «No verificable» y la propia fuente aclara «No utilizado en el cuerpo del informe» (L1082).

**Corrección propuesta.** «54 afirmaciones con estado de validación: 48 verificadas, 5 parciales, 1 no verificable».

### A3-21 · BAJA

**Qué está mal.** GLOSA INSUFICIENTE — La leyenda del Anexo A define 2 de las 4 categorías que muestra el contador (no define «Verificado», «Parcial» ni «No verificable»), y el glosario, que se presenta «para facilitar la lectura al público general», no incluye «deepfake» —el concepto central del capítulo 2.8 y de la ley que se sigue en el Senado— ni «CCLIP», «matching funds» o «spin-off».

- **Texto A** — Glosario, web L1716: «Este estudio utiliza numerosas siglas institucionales. Para facilitar la lectura al público general, se recogen aquí las principales, con su significado completo» (16 siglas, L1717-1748: ninguna entrada para «deepfake», «CCLIP», «matching funds» ni «spin-off»).
- **Texto B / fuente** — Anexo A, web L890 (leyenda): define sólo dos categorías — «Confirmado» = «al menos dos fuentes independientes» y «Validado 2ª ronda» = «contrastado en agosto de 2026 contra fuentes primarias». El contador de L882-889 muestra cuatro: Confirmado 33, Verificado 15, Parcial 5, No verificable 1.

**Corrección propuesta.** Definir las cuatro categorías en la leyenda y agregar al glosario «deepfake», «CCLIP» y «matching funds».

### A3-22 · BAJA

**Qué está mal.** REPETICIÓN — La metáfora central se repite cuatro veces y el mismo diagnóstico se enuncia tres veces con las mismas palabras (Discusión, Conclusión y Anexo B). En un informe de 56 páginas es tolerable, pero la repetición literal hace que la Conclusión no agregue información sobre la Discusión.

- **Texto A** — «país plataforma» 4 veces (web L756, L782, L1458, L1466); «aeropuerto sin pilotos» 4 veces (L756, L1145, L1412, L1454); «tercer puesto» / «tercer país» 6 veces (L278, L726, L863, L1191, L1240, L1613).
- **Texto B / fuente** — Discusión, web L756: «La metáfora del «aeropuerto sin pilotos» sintetiza este riesgo: la infraestructura está, pero la capacidad de generar tecnología propia no crece al mismo ritmo». Conclusión, web L864-866: «La evidencia reunida en este informe indica que ya lo es». Anexo B.5, web L1454: «El aeropuerto sin pilotos: las pistas se construyen, los pilotos llegan con los aviones y se van con ellos».

**Corrección propuesta.** Conservar la metáfora en un solo lugar (Anexo B.5) y en la Conclusión remitir a ella sin repetirla.

### A3-23 · BAJA

**Qué está mal.** ERROR — El resumen dice que «las notas… se dispararon», pero el dato mide la proporción de una calificación («excelente»), no el nivel de notas. La tarjeta lo hace bien; el párrafo de apertura, no.

- **Texto A** — «En pocas palabras», web L145: «…las notas de los parciales virtuales se dispararon tanto que los propios docentes pidieron anularlos».
- **Texto B / fuente** — 2.6, web L629-631: “En Neurobiología de la Mente, la calificación de «excelente» pasó del 11,9% de los estudiantes en 2024 al 48,3% en 2025, y «muy bueno» del 20,2% al 26,5%”.

**Corrección propuesta.** «…la proporción de calificaciones “excelente” en los parciales virtuales pasó del 11,9% al 48,3%…».

### A3-24 · BAJA

**Qué está mal.** ERROR — El rol de la ANII en el CENDIA cambia según la sección: «socio implementador» en 2.2, «apoyo» en el Anexo C, que además agrega a AGESIC como promotora y omite a la ANII de la iniciativa.

- **Texto A** — 2.2, web L440: «…con la Secretaría Nacional de Ciencia (SENCI) y la ANII como socio implementador».
- **Texto B / fuente** — Anexo C, web L1626: «Es una iniciativa de Uruguay Innova, la SENCI y AGESIC, con apoyo de la ANII, y anuncia cuatro líneas…».

**Corrección propuesta.** Fijar una fórmula única: «iniciativa de Uruguay Innova, la SENCI y AGESIC, con la ANII como socio implementador».

### A3-25 · BAJA

**Qué está mal.** GLOSA ERRADA — «Enfriarse sin agua (chillers)» explica con un paréntesis que contradice el texto: los chillers son equipos de refrigeración que precisamente usan agua o refrigerante. Si el proyecto se rediseñó para no consumir agua, el paréntesis debería decir «enfriamiento por aire».

- **Texto A** — 2.7, web L641: «El proyecto fue rediseñado para enfriarse sin agua (chillers) y contrató con UTE un suministro de 64 MW…».
- **Texto B / fuente** — Anexo B.5, web L1424: «Google: más de US$ 850M en el Parque de las Ciencias (Canelones)… autorización ambiental (AAP) jun-2024» — sin mención del sistema de enfriamiento.

**Corrección propuesta.** «…rediseñado para enfriarse sin agua (enfriamiento por aire)».

---

## Lo que NO se reporta acá (para no duplicar)

Ya cubierto por `hallazgos-coordinador.md` y `AUDITORIA-INFORME-IA-2026.md`, y verificado de nuevo en esta pasada:
Antel 70/78 (C-1), 6.550M de la web (C-2), rondas 56 vs 54,8M (C-3), 67,0 atribuido a Brasil (C-4),
Urucap 43M/23M (C-5), «CONFIRMADO» con una fuente y su cobertura (C-8), Chile/Brasil intercambiados en talento
y gobernanza (E-1, E-2).

**Corrección al informe previo (C-6).** El dato «Microsoft AI for Good Lab, US$ 800.000/año» **sí está en el PDF**:
cuerpo en `informe.txt` L816-817 y validación en B.5 en L1838-1839 («Forbes Uruguay, 20-mar-2026: US$ 400K del
gobierno + US$ 400K en cómputo de Microsoft»). C-6 decía que sólo existía en la web. Lo que sigue siendo cierto es
que no figura en la matriz del Anexo A; se reporta por esa vía en A3-03 y A3-09, no como dato inventado.

## Cosas que están bien y conviene no tocar

- La Figura 2 separa explícitamente 22,5% (población, Microsoft) de 6% (CEOs, PwC) y advierte que «se lee en paralelo y no se resta» (L361-362). Es el mejor pasaje metodológico del documento — el problema está en la frase «salen de la misma encuesta» (A3-03), no en la advertencia.
- 2.1 y Anexo B.2 advierten que puesto y puntaje no son lo mismo (GIRAI 19°→22° con puntaje 44,09→56,99) y que 2024 y 2025 «no son estrictamente comparables». Ese cuidado debería aplicarse también al «se duplicó» de Ceibal (A3-11).
- El Anexo C declara sus límites con precisión: «meta de investigadores… sin verificación independiente» (L1610) y «No encontramos información pública sobre cuánto se ejecutó» (L1703). Es el estándar que el resto de la página no siempre sostiene.
- Instituto Cuesta Duarte queda «No verificable» y fuera del cuerpo: bien manejado.

## Límites de esta auditoría

- El buscador del entorno sigue degradado (devuelve resultados sin relación con la consulta), así que **no se
  verificaron externamente** las afirmaciones que dependen de prensa no incluida en `fuentes/`: Convenio del
  Consejo de Europa (primero de América Latina), Cumbre de BRICS, memorando con España, «3.100 puestos» de
  Solaria. Todo lo que se afirma acá se prueba contra el propio documento o contra el ILIA 2026 en disco.
- No se auditó diseño, maquetación ni accesibilidad; tampoco la exactitud de las cifras ya cubiertas por E-1…E-10.
