# Informe de corrección — landing del informe «Inteligencia Artificial en Uruguay 2026»

Fecha: 18-nov-2026 · Objeto: https://tarsterminal.duckdns.org/informe-ia-2026/ (HTTP 200, 361.611 b) y su PDF
Fuentes de esta auditoría: 5 agentes en paralelo (diseño, datos, información, estructura, fuentes) + verificación propia
Total de hallazgos: **152** · Todos con prueba reproducible en `/root/auditoria-informe-ia/diseno/hallazgos-A*.{md,json}`

---

## 1. Qué se auditó y con qué se midió

| Agente | Alcance | Instrumento | Hallazgos |
|---|---|---|---|
| A1 | Diseño, contraste, responsive, accesibilidad | Chromium headless por CDP: `getComputedStyle` + captura con muestreo de píxel + `curl` de assets | 18 (4 altos) |
| A2 | Datos contra fuente primaria | `grep` sobre PDFs oficiales descargados (ILIA 2024/2025/2026, GIRAI, Factum, dLocal 4Q25) | 22 (2 altos) |
| A3 | Información: afirmaciones, poblaciones, contradicciones | cruce de citas dentro del propio documento | 25 (3 altos) |
| A4 | Estructura, encabezados, anclas, enlaces, metadatos | BeautifulSoup sobre el HTML + `curl` de cada enlace | 20 (3 altos) |
| A5 | Referencias y fuentes | 30 URLs probadas, matriz del Anexo A fila por fila | 67 (7 altos) |

**Tres límites que condicionan lo que sigue:** (a) el buscador web del entorno está degradado —devuelve resultados basura para consultas con marcas—, así que la verificación se hizo con `web_extract` sobre URLs oficiales concretas y sobre PDFs descargados; (b) seis fuentes citadas no son públicas (PwC Uruguay, Nómade, Revelum, FCS-UdelaR, Ceibal 2025, Microsoft AI Economy Index) y por eso aparecen como **no verificadas**, no como falsas; (c) el PDF se genera en tu PC con `build.py`, que hoy está apagada: todo cambio que toque el PDF queda pendiente hasta que la prendas.

---

## 2. Cómo decidí cada fila

- **APLICAR** — error demostrado contra fuente primaria, o defecto técnico medido, con corrección acotada y sin tocar el argumento.
- **CONSULTAR** — cambia el argumento, la identidad visual o exige rehacer una pieza: lo decidís vos.
- **NO APLICAR** — el hallazgo no se sostiene, o el costo/riesgo supera el beneficio.

Ninguna corrección se aplicó todavía.

| Decisión | Cantidad |
|---|---|
| APLICAR ya | 33 |
| CONSULTAR (tu OK) | 49 |
| NO APLICAR / descartar | 6 |
| Menores (severidad baja e informativa, no listados uno por uno; están completos en los `.md` de cada agente) | 58 |
| Sin verificar (fuente no pública) | 6 |

---

## 3. APLICAR YA — 33 correcciones seguras

### 3.1 Cifras que la fuente contradice

**1 · H-01 · La infraestructura nunca fue 1ª de la región** *(alto)*
La página dice «subió de 65,27 a 70,46 (aunque perdiendo el primer puesto regional)» y el Anexo A lo certifica «Confirmado». Es falso: en ILIA 2024 Chile puntuaba **67,19** y Uruguay **65,27**; Uruguay era 2° y siguió 2° en 2025, detrás de Brasil 71,43.
Prueba: `fuentes/ilia2024.txt:1402` «…de Uruguay (65,27), Chile (67,19)»; `ilia2025.txt:1748` «Brasil (71,43), Uruguay (70,46) y Chile (63,81)».
**Corrección:** «…subió de 65,27 a 70,46 y se mantuvo 2ª de la región (Brasil pasó al 1° con 71,43)».

**2 · A-27 / E-3 · Antel: 78M en tres lugares, 70M en cuatro** *(alto)*
La fuente oficial dice 70: gub.uy/Presidencia, 11-ago-2026, «Antel invertirá **70 millones de dólares**». El 78M no tiene fuente en todo el inventario.
**Corrección:** 70M en todas las menciones y en la suma de data centers.

**3 · A-32 · ASSE: 156 nodos son de telemedicina, no de teleultrasonografía** *(alto)*
`asse.com.uy`: «156 nodos de **telemedicina** … objetivo 200»; y en la misma página «la red de **teleultrasonografía** cuenta con tres nodos».
**Corrección:** «Red de telemedicina de ASSE: 156 nodos (meta 200 en 2026); la red de teleultrasonografía tiene 3 nodos».

**4 · H-04 · El desglose del BID no suma 5.000M** *(medio)*
«~US$ 5.000M (soberano 1.850–2.678M + BID Invest ~1.500M + BID Lab hasta 60M)»: la suma da **3.410–4.238M**. Faltan entre 762 y 1.590M, y el máximo de la agregación coincide con la cifra «original» de 4.200M.
**Corrección:** corregir la agregación o bajar el total a «~US$ 4.200M».

**5 · H-05 · La tabla de rondas suma 56,3M, no 57,6M** *(medio)*
La tabla ya publica metaBIX en ~1M; el 57,6M sólo existe con el valor viejo de 2,3M. El residual «11,3M» pasa a **10,0M**.
**Corrección:** «La tabla suma US$ 56,3M; las rondas menores, US$ 10,0M».

**6 · H-07 · MW no son GWh** *(medio)*
«2.000 MW … 40% de la **generación** nacional» mezcla potencia con energía.
**Corrección:** «~2.000 MW instalados, cerca del 40% de la **potencia instalada** del país».

**7 · H-08 · El promedio regional de I+D es 0,31%, no 0,56%** *(medio)*
ILIA 2026 lo dice dos veces: «el gasto regional promedio se sitúa en el **0,31% del PIB**… Brasil 1,19%».
**Corrección:** 0,31% (o declarar la fuente del 0,56%).

**8 · H-15 · «Multiplica por seis» cuando es 6,7** *(bajo)* — 5.700/850 = 6,7. **Corrección:** «casi siete veces».

### 3.2 Texto que dice más de lo que la fuente sostiene

**9 · A3-01 · «Compromiso vinculante» por una firma** *(alto)*
Una firma no obliga: la obligación nace con la ratificación, y en las 1.967 líneas de la página la palabra «ratificación» no aparece nunca (`grep 'ratific'` = 0). El argumento de la Tensión 2 descansa en ese salto.
**Corrección:** «fue el primero de América Latina en **firmar**…; la obligación nace con la ratificación, que a noviembre de 2026 no se registró», y en Tensión 2 «suscribió» en lugar de «asumió obligaciones».

**10 · A3-02 · Deloitte global presentado como dato uruguayo** *(alto)*
«Solo el 25% de las empresas llevó más del 40% de sus pilotos a producción» está dentro del párrafo que mide a Uruguay; el Anexo B.3 aclara «(Deloitte, **prom. global**) … no desagrega Uruguay».
**Corrección:** «A nivel global, solo el 25% … (Deloitte); no existe dato equivalente para Uruguay».

**11 · A3-04 · «0 proyectos de ley marco»** *(medio)*
El cuerpo dice que el proyecto «quedó en pausa» y que el relevamiento «**no encontró** el ingreso». El tablero lo fija como hecho.
**Corrección:** «0 ingresos registrados en el relevamiento» y «Sin proyecto de ley marco ingresado (nov-2026)».

**12 · A3-05 · «Pide reglas para la IA: 77%»** *(medio)*
El 77% (Factum) dijo que la IA «es peligrosa sin regulación», no que pida una ley; el apoyo a una ley es 69,6% y de otra encuesta (Nómade).
**Corrección:** separar los dos indicadores con su pregunta.

**13 · A3-06 · «En ausencia de un fondo local»** *(medio)*
El propio Anexo B.4 lo matiza: existe IC Ventures con tesis IA (semilla).
**Corrección:** «Ningún fondo local puede liderar rondas de US$ 10M+; el único vehículo con tesis IA es IC Ventures, de semilla».

**14 · A3-07 · «(PIII)»** *(medio)* — El Anexo B.4 dice que «PIII Uruguay Innova NO es localizable». **Corrección:** quitar la sigla o marcarla «a confirmar».

**15 · A3-08 · La conclusión contradice el dato de talento** *(medio)*
Explica la distancia de 2025 por la «mayor madurez en talento» de los rivales, cuando el informe sostiene que Uruguay era 2° en talento.
**Corrección:** «…por su mayor madurez en infraestructura e innovación y por una gobernanza más robusta; en talento Uruguay ya era 2°».

**16 · A3-09 · «Verificó todo dato contra al menos dos fuentes»** *(medio)*
El Anexo A documenta filas con una sola fuente (Ceibal, gobernanza 79,4, el 6% de PwC).
**Corrección:** «…contra dos fuentes cuando existían; los casos de fuente única se declaran en el Anexo A».

**17 · A3-10 · La tabla compara 2024 contra 2025 bajo fechas que no les corresponden** *(medio)*
«+192%» es 2024 y «+174%» es 2025, pero están en las columnas «Abril 2025» y «Noviembre 2026».
**Corrección:** rotular cada tasa con su año.

**18 · A3-11 · «Se duplicó» sobre datos preliminares** *(medio)*
Ceibal 2025 está en el Anexo A como «datos preliminares, una sola fuente pública». La misma página trata con cautela el cambio metodológico del ILIA pero no este dato.
**Corrección:** «pasó del 12% al 25% entre los alumnos relevados (datos preliminares, una sola fuente)».

**19 · A3-12 · «Entran dos o tres centros de datos más»** *(medio)*
En 2.7 es lo que **estima** Bruno Gili («podría alojar»); el resumen lo convierte en hecho.
**Corrección:** «Según una estimación de Bruno Gili, la red actual admitiría…».

**20 · A3-13 · «Cifra que corrige la edición anterior»** *(medio)*
Mezcla el cambio interanual (2024: 62,21/47°) con la corrección de versión del GARI 2025 (dic-2025 52°/56,77 → ene-2026 55°/58,47).
**Corrección:** separar las dos cosas en una frase.

**21 · A3-15 · Fila «reafirmada en BRICS» con fuente de 2024** *(medio)* — El hecho es de julio de 2025 y la fuente citada es AGESIC 2024. **Corrección:** citar la pieza de julio de 2025 o quitar el tramo.

**22 · A3-17 · «Primer sector» vs «único sector»** *(bajo)* — Unificar.

**23 · A3-19 / H-13 · «Siete bloques» y «seis análisis»** *(bajo)* — Unificar en siete (el anexo tiene B.1–B.7).

**24 · A3-20 / H-12 · «54 afirmaciones verificadas» y «Confirmado 33»** *(bajo)*
El desglose incluye 5 parciales y 1 no verificable; y el 33 agrupa 23 «Confirmado» + 10 «Validado 2ª ronda».
**Corrección:** «54 afirmaciones con estado de validación: Confirmado 23 · Validado 2ª ronda 10 · Verificado 15 · Parcial 5 · No verificable 1».

**25 · A3-23 · «Las notas se dispararon»** *(bajo)* — El dato mide la proporción de «excelente» (11,9% → 48,3%), no el nivel de notas. **Corrección:** decirlo así.

**26 · A3-24 · Rol de la ANII en el CENDIA** *(bajo)* — «socio implementador» en 2.2 y «apoyo» en el Anexo C. Fijar una fórmula.

**27 · A3-25 · «Enfriarse sin agua (chillers)»** *(bajo)* — Los chillers usan agua/refrigerante; si el rediseño es sin agua, es «enfriamiento por aire». **Corrección:** cambiar el paréntesis.

### 3.3 Técnico y accesibilidad (medido, cambio chico)

**28 · A1-05 · Scroll horizontal en escritorio** *(alto)*
Causa: los tooltips `[data-source]::after` (76 elementos, hasta 340 px, `opacity:0`) ocupan layout centrados. Desborde medido: **40 px @1280, 47 px @1440, 73 px @1024, 103 px @768**. Prueba causal: inyectando `display:none` en esos `::after` el desborde va a 0.
**Corrección:** `html,body{overflow-x:clip}` + `max-width:min(340px,calc(100vw - 32px))` en el tooltip.

**29 · A4-03 · El contenido de los anexos cerrados se puede tabular** *(alto)*
78 elementos enfocables dentro de acordeones con `aria-expanded="false"` y altura 0.
**Corrección:** `inert` (o `visibility:hidden`) en `.pl-cuerpo` cerrado, retirado al abrir.

**30 · A1-12 / A4-08 · Falta «Saltar al contenido»** *(medio)*
215 elementos enfocables; el primer enlace útil aparece en el tab 21.
**Corrección:** `<a class="sr" href="#contenido">Saltar al contenido</a>` primero del `body` y `<main id="contenido" tabindex="-1">`.

**31 · A1-14 / A4-09 · Tablas sin `caption` ni `scope`** *(medio)* — 6 de 6 tablas. **Corrección:** `<caption>` (visible u oculto) y `scope="col"/"row"`.

**32 · A1-18 · `prefers-reduced-motion` sólo apaga duraciones** *(baja)*
El contenido oculto (`.entra`) depende del IntersectionObserver; si no dispara, queda invisible.
**Corrección:** en el bloque de reduced-motion agregar `opacity:1!important;transform:none!important`, igual que ya hace `@media print`.

**33 · A4-14 / A4-15 / A4-16 / A4-20 · Metadatos y enlaces** *(medio/bajo)*
- Falta `<link rel="canonical">` (la página responde en dos URLs).
- Faltan `twitter:title` y `twitter:description`.
- Los dos enlaces a `solcre.tech` redirigen a la versión **en inglés** (`/en/`).
- El slug `#los-estudiantes-uso-real-y-efecto-sobre-la-evalu` está truncado a mitad de palabra y lo usan 6 enlaces.

---

## 4. CONSULTAR — 47 decisiones que son tuyas

### 4.1 Contradicciones de fondo que exigen criterio editorial

| # | Qué | Por qué no lo aplico solo |
|---|---|---|
| C-1 | **H-02 · 22,5% (Microsoft) y 41,8% (CEPE/UTDT) miden «la población» con 19,3 puntos de diferencia** | Hay que definir qué pregunta responde cada uno; puede obligar a retirar una cifra del Anexo A |
| C-2 | **A3-03 · El 6% de PwC Uruguay no está publicado y no figura en la matriz** | Es la cifra que sostiene el titular; publicarla exige ficha técnica o roturarla «dato no público» |
| C-3 | **H-03 · El 6% se compara con un 30% de n=4.454** | Sin n local, la comparación no es auditable. ¿Se declara n o se baja la tarjeta a «parcial»? |
| C-4 | **H-06 · «Meta oficial 1%» marcada internamente NO VERIFICABLE** | O se cita el instrumento que la fija, o se rotula «meta declarada por el sector científico» |
| C-5 | **A-31 · FCS-UdelaR (20%, brecha 41/4) sin URL, título ni autores** | Mismo tratamiento que Cuesta Duarte: ¿marcar no verificable y sacarla del cuerpo? |
| C-6 | **REF-01 · 76 atribuciones de fuente y 0 URLs** | La promesa «cada dato con su fuente» hoy no es clicable. Enlazar 76 citas es una tanda de trabajo, no un parche |
| C-7 | **REF-05 · 6 filas «CONFIRMADO» con fuentes no independientes** | Exige cambiar la definición del Anexo A («fuente primaria» vs «dos fuentes de origen distinto») |
| C-8 | **E-2 (de la auditoría previa) · «Brasil 92,9 / Chile 83,2» en gobernanza** | Vos marcaste «no cambies». El Gráfico 78 del ILIA 2025 lista 92,88 y 83,24 en ese orden y en 2024 Chile superaba a Brasil (83,62 / 82,38). Lo dejo intacto hasta que decidas |
| C-9 | **A3-14 · El GARI «confirma» el puesto del ILIA** | La misma página dice que miden cosas distintas; es una inferencia presentada como validación |
| C-10 | **A3-16 · «Cada inferencia está marcada como tal»** | En los capítulos no se cumple; marcarlas es reescribir párrafos |
| C-11 | **A3-18 · «Cobertura educativa universal»** cuando la página misma dice 96% urbano / 70% rural | Cambia una fórmula de marca del informe |
| C-12 | **A3-21 · Glosario** sin «deepfake», «CCLIP» ni «matching funds»; la leyenda define 2 de 4 estados | Ampliar glosario y leyenda |
| C-13 | **A3-22 · La metáfora «aeropuerto sin pilotos» aparece 4 veces** | Es estilo; decido yo sólo si querés |

### 4.2 Fuentes y referencias (A5: 67 hallazgos, 29 en el informe de corrección resumido)

- **A-05** GIRAI 2024 (19°/44,09) no está en el PDF de 2026: o se cita la 1ª edición con su URL o se quita la comparación.
- **A-08** coe.int devuelve 403 a todo (Cloudflare): la firma del Convenio no es verificable hoy; rebajar a «uno de los primeros» o citar el Tratado 225.
- **A-10** La resolución «S/N/025» de la renuncia de Mordecki no tiene número buscable ni URL.
- **A-11** «Sin ley marco» es una afirmación negativa sostenida en prensa institucional: citar el buscador del Parlamento con fecha de corte.
- **A-12** CENDIA/BID: el préstamo es US$ 30M sobre un costo total de 36,6M (contrapartida 6,6M); los US$ 10M hay que atribuirlos al primer tramo con su documento.
- **A-13** Designación de Garagorry y Di Martino: las «dos fuentes» son **dos notas del mismo medio** (El Observador 2026a y 2026b). Cambiar la segunda por gub.uy.
- **A-15** Zapia 19,3M: la referencia citada documenta una ronda de 7M, no el acumulado. Falta el desglose.
- **A-17** Zapia vs Meta: sin URL y el data-source agrega datos de AGCM/CADE que la referencia no respalda.
- **A-18** Strike 13,5M: sin URL ni fecha exacta.
- **A-25** Google 850M: los 850M están corroborados, pero la AAP de jun-2024 y los 64 MW de UTE no tienen fuente citada.
- **A-28 / A-30** Factum 77% y Revelum: CONFIRMADO con una sola fuente primaria + su cobertura. Decidir si eso alcanza.
- **A-29** El 41,8% es uso **personal** (CEPE/UTDT), no «usa IA generativa» a secas.
- **A-41** Psicología 11,9→48,3: ninguna de las 4 referencias tiene URL.
- **A-42 / A-43** «Tres fuentes» que son tres coberturas de la misma entrevista a Bruno Gili; y para la generación privada falta la fuente regulatoria (URSEA/MIEM).
- **REF-02** 71 referencias: 29 con URL, 42 sin ninguna; 7 apuntan sólo a la portada del dominio.
- **REF-03** Entradas sin autor, fecha o título («Advice/CUTI», «La Mañana y Economía Sustentable»).
- **REF-04** Autocitas de Solcre como fuente de afirmaciones centrales.
- **REF-06** La URL de Ceibal para «tres de cada cuatro docentes» da **404**.
- **REF-07** `cluster.uy` tiene el certificado TLS roto (falta cadena intermedia): la fuente no abre.
- **REF-08** La «doble versión» del GARI no es verificable hoy: sólo se puede citar la vigente.
- **REF-11** El 6% y el 22,5% en la misma serie sin rotular el universo.

### 4.3 Diseño (no es «un cambio de color»: es una tanda)

| # | Qué se midió | Propuesta | Por qué lo consulto |
|---|---|---|---|
| D-1 | **A1-01**: `--naranja-vivo` (#FF6614) usado como **color de texto en 34 reglas**; ratio 3,42:1, bajo el mínimo 4,5:1. 127 elementos afectados | Reservar el naranja para superficies; texto en `#A2480A` (5,9:1) o `--bordo` | Cambia la identidad visual de la página entera |
| D-2 | **A1-02**: `--naranja-claro` (#FFA44F) como texto da 2,15:1 en 29 elementos (incluida la numeración gigante del Anexo B) | Subir a #C2410C sólo donde hay texto | Igual: afecta la paleta |
| D-3 | **A1-03**: texto blanco sobre naranja: 1,97:1 en el badge N3 y 3,42:1 en el botón «Leer el informe» | Tinta sobre naranja, o relleno más oscuro | Cambia el botón principal |
| D-4 | **A1-04**: `--tinta-3` da 4,28:1 sobre crema (31 elementos a 11-12,5 px) | Bajar a #7A7272 | Afecta toda la jerarquía secundaria |
| D-5 | **A1-07 / A1-08**: 30 tamaños de fuente distintos; **H3 de 46 px dentro de H2 de 40 px**; 7 tamaños fraccionarios | Escala de 7 tokens (12/14/16/20/28/44/80) y que ningún H3 supere su H2 | Es un rediseño tipográfico, no un parche |
| D-6 | **A1-09**: la misma tarjeta con 4 paddings y 2 radios distintos; un marrón #2B2320 fuera de paleta | Un token de padding/radio por densidad | Cambia el ritmo de todas las grillas |
| D-7 | **A1-06**: en móvil las tablas muestran 328 de 560 px sin indicador de scroll | `tabindex/role/aria-label` + sombra lateral, o convertir a listas en ≤480 px | La segunda opción es trabajo de maquetado |
| D-8 | **A1-16**: 8 videos, 36 MB (portada 6,9 MB) | Comprimir el hero a ≤1,5 MB y servir 720p en móvil | Requiere reencodear y republicar videos |
| D-9 | **A1-17**: 263 elementos de texto a 10 px | Piso de 12 px | Obliga a acortar textos o reflow de tablas |
| D-10 | **A4-01 / A4-02**: las 8 subsecciones de 2.x son `<h2>` hermanas de «Resultados», y `#resultados` mide 843 px frente a 3.409 px de 2.1 | Anidar las subsecciones dentro del capítulo 2 y bajarlas a `<h3>` | Cambia el outline y los anclajes |
| D-11 | **A4-04 / A4-05 / A4-06 / A4-07 / A4-12 / A4-13**: encabezados duplicados, «Equipo» sin H2, «Para profundizar» fuera del índice, títulos de anexo que incluyen la descripción y el contador | Reordenar la jerarquía y limpiar los `h2` de los plegables | Cambia navegación y CSS |
| D-12 | **A4-10 / A4-11 / A4-17 / A4-18**: las 71 referencias no son clicables; el PDF no tiene índice navegable ni folios en 14 páginas; índice web ≠ índice PDF | Enlazar referencias, generar outline y unificar índices | Toca `build.py` |
| D-13 | **A1-13 / A4-19**: el primer encabezado del DOM es el H2 «Capítulos» del menú | Mover el menú al final del `body` | Riesgo de romper el modal por beneficio bajo |

---

## 5. NO APLICAR — 6 descartes, con motivo

1. **A1-15 · width/height en las 27 imágenes.** El agente midió **CLS = 0**: los contenedores ya fijan alto. Añadirlo es correcto pero no cambia nada hoy; si en el futuro se quita el alto fijo, se revisa.
2. **A1-10 · Unificar los 7 badges.** Es parte de D-5/D-6 (rediseño); hacerlo suelto rompe el ritmo actual.
3. **A1-11 · Tokenizar los 17 colores fuera de paleta.** Los pares en uso pasan contraste (6,40:1 y 6,50:1); es deuda técnica, no un defecto visible.
4. **A1-13 / A4-19 · Mover el menú al final del `body`.** Mejora el orden de encabezados para lectores de pantalla, pero el menú es un `role="dialog"` al inicio y moverlo puede romper el foco y el `aria-modal`. Beneficio bajo, riesgo alto.
5. **A4-05 (parcial) · Sacar la descripción y el contador del `h2` de los anexos.** Comparto el diagnóstico, pero el `h2` envuelve el `<button>` que abre el acordeón: separarlos exige rehacer el componente. Queda para D-11.
6. **A4-06 / A4-07 · Eliminar los `h2` internos ocultos.** No afecta al lector (están en `display:none`) y tocarlos sin rediseñar el plegable agrega riesgo.

---

## 6. Sin verificar — 6 fuentes no públicas

Microsoft AI Economy Index (22,5%), Nómade (69,6%), Revelum (4.000 deepfakes), ANII 2023 (548M y serie), Advice/CUTI (192%/174%), Ceibal 2025-2026 (12→25%, docentes). Ninguna se marca como falsa: **no se pudieron abrir**. Para cerrarlas hace falta que alguien con acceso al documento original aporte la ficha técnica, o que la página las rotule como «fuente no publicada».

---

## 7. Orden de ejecución propuesto

**Tanda 1 (30 min, sin riesgo):** los 33 de la sección 3. Son texto y dos arreglos de CSS/HTML. Requiere la PC viva para el PDF.

**Tanda 2 (1-2 h, con tu OK):** C-1 a C-7 y las referencias más citadas (Zapia, CENDIA, UdeA-FCS, ASSE ya va en tanda 1). Acá se decide qué se retira del Anexo A.

**Tanda 3 (media jornada):** D-1 a D-6 (color y tipografía) con la página abierta al lado para comparar antes/después.

**Tanda 4 (aparte):** D-10 a D-13 (estructura y PDF), porque toca `build.py`.

**Bloqueo actual:** la PC Windows está apagada desde ayer, así que ni el `index.html` fuente ni el PDF se pueden tocar. En cuanto la prendas, la tanda 1 se aplica con el script idempotente `/root/entregas-informe-ia/cambios-cliente-17nov.py` ampliado con estos 33 cambios, y se republica verificando md5 y HTTP.

---

## 8. Evidencia en disco

- `diseno/hallazgos-A1-diseno.{md,json}` — 18 hallazgos con valores computados y capturas
- `diseno/hallazgos-A2-datos.{md,json}` — 22, con cita y línea de la fuente
- `diseno/hallazgos-A3-informacion.{md,json}` — 25, con las citas enfrentadas
- `diseno/hallazgos-A4-estructura.{md,json}` — 20, con comandos y códigos HTTP
- `diseno/hallazgos-A5-fuentes.{md,json}` — 67, matriz del Anexo A fila por fila
- `AUDITORIA-INFORME-IA-2026.md` — auditoría de datos previa (E-1…E-10, M-1…M-5)
