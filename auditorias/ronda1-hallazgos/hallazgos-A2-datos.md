# A2 · Auditoría de DATOS de la landing «IA en Uruguay 2026»

Objeto: `https://tarsterminal.duckdns.org/informe-ia-2026/` (`/root/pub-ia-sync/index.html`)
Texto auditado: `/root/auditoria-informe-ia/texto-landing.txt` (1.967 líneas) y PDF `informe.txt`
Fecha: 18-nov-2026 · Sólo lectura.

## Alcance y método

- Barrido numérico completo de la página: **375 ocurrencias numéricas** (213 `%`, 114 `US$`, 18 puntajes,
  32 conteos con unidad), que corresponden a **≈155 datos distintos** (muchas cifras se repiten 4-8 veces:
  67,0 aparece 12 veces, 6% aparece 16 veces, US$ 850M aparece 8 veces).
- Verificación contra fuente primaria ya descargada: ILIA 2024/2025/2026 (PDF CEPAL), GIRAI 2026 (arXiv),
  Factum «Monitor Social IA 2025», dLocal 4Q25 (PDF oficial). Donde la cifra vive en una fuente que no
  está en disco (Microsoft AI Economy Index, PwC Uruguay, Nómade, GARI/Oxford, ANII 2023, Revelum,
  Advice/CUTI, Ceibal), se intentó `web_extract` directo y, si no abrió, se declara **no verificado** —
  nunca «correcto».
- **No se repiten** los hallazgos de `AUDITORIA-INFORME-IA-2026.md` (E-1 talento Chile/Brasil, E-2
  gobernanza Chile/Brasil, E-3 Antel 70/78, E-4 6.550 vs 6.620, E-5 Brasil 67,0 en la conclusión,
  E-6 Urucap, E-7 56 vs 54,8, E-8 Zapia, E-9 Descoins, E-10 Microsoft 800K, M-1 a M-5). Este documento
  aporta **16 defectos nuevos** y **6 bloques de datos no verificables**.

## Resumen por severidad

| Severidad | Nº | IDs |
|---|---|---|
| Alta | 2 | H-01, H-02 |
| Media | 6 | H-03 … H-08 |
| Baja | 8 | H-09 … H-16 |
| No verificado | 6 | N-01 … N-06 |
| **Total** | **22** | |

---

# Hallazgos

## H-01 · «Perdiendo el primer puesto regional» en infraestructura: Uruguay nunca fue 1° — ALTA

- **Dato en página** (2.1, `texto-landing.txt:287`): «la infraestructura tecnológica subió **de 65,27 a
  70,46 (aunque perdiendo el primer puesto regional)**». Repetido en la matriz del Anexo A (`:911`):
  «Infraestructura: 65,27 → 70,46; **pierde el 1° regional** (Brasil 71,43)», con estado **«Confirmado»**.
- **Qué está mal**: en ILIA 2024 Uruguay **no era primero** en esa subdimensión. Chile puntuaba 67,19 y
  Uruguay 65,27; Uruguay pasó de 2° a 2°. No hubo pérdida de primer puesto: lo que hubo es que Brasil
  subió al 1° en 2025 y Uruguay se mantuvo segundo.
- **Fuente y cita** (`fuentes/ilia2024.txt:1538`): «Países con alta capacidad de Infraestructura (sobre 50
  puntos): **Chile (67,19), Uruguay (65,27)**, Brasil (59,65), Costa Rica (53,09), México (50,96) y
  Argentina (50,57)». La ficha de Uruguay de ese mismo informe lo dice con la posición explícita
  (`ilia2024.txt:16793`): «Puntaje Infraestructura **65,27 / 43,12 / 2**» (tercera columna = puesto).
  Y (`fuentes/ilia2025.txt:1748`): «Son los casos de **Brasil (71,43), Uruguay (70,46)** y Chile (63,81)».
  El ILIA 2025 no dice en ningún pasaje que Uruguay haya perdido el primer puesto.
- **Corrección propuesta**: «…subió de 65,27 a 70,46 y **se mantuvo 2ª de la región** (Brasil pasó al 1°
  con 71,43)». Corregir también la ficha del Anexo A, que hoy certifica como «Confirmado» un hecho falso.

## H-02 · Dos porcentajes incompatibles para «la población usa IA generativa»: 22,5% y 41,8% — ALTA

- **Dato en página**: tarjeta «Adopción ciudadana» `22,5% · De la población usó IA generativa`
  (`:193-196`), atribuida a Microsoft AI Economy Index. En el Anexo A (`:1015`), marcado **«Confirmado»**:
  «69,6% apoya regulación por ley (Nómade); **41,8% usa IA generativa (CEPE/UTDT)**».
- **Qué está mal**: son dos mediciones del **mismo universo** («la población») presentadas en el mismo
  informe con **19,3 puntos de diferencia**, sin nota que las reconcilie. El 41,8% no aparece en el cuerpo:
  el lector de la página sólo ve 22,5% y no puede saber que el propio informe maneja otra cifra casi el
  doble. El Anexo B.3 además usa la encuesta CEPE/UTDT como evidencia textual sin mencionar su 41,8%.
- **Fuente y cita** (`informe.txt:1282-1283`, matriz del PDF): «69,6% apoya regulación por ley (Nómade);
  41,8% usa IA generativa (CEPE/UTDT) — **CONFIRMADO** — Montevideo Portal; Búsqueda».
- **Corrección propuesta**: declarar en las dos fichas el universo y la pregunta exacta de cada encuesta
  (p. ej. «usó alguna herramienta de IA generativa en los últimos 6 meses» vs «usa IA generativa»), o
  retirar el 41,8% de la matriz. Mientras convivan sin explicación, las dos cifras se anulan.

## H-03 · El 6% de los CEOs: la cifra que sostiene la tesis central no tiene n ni fuente publicada — MEDIA

- **Dato en página**: «6% De los CEOs facturó algo gracias a la IA — PwC Uruguay, enero de 2026»
  (`:182-190`); se repite **16 veces** en la página (portada, «En pocas palabras», tarjeta, Figura 2, Tensión 1,
  y la señal 07 de la sección 4).
- **Qué está mal**: no se declara **cuántos** CEOs se encuestaron, **de qué empresas** ni **cómo** se
  seleccionaron; la encuesta local no está publicada. Y se compara con el 30% global, que sí tiene ficha
  (4.454 CEOs, 95 países). Un 6% sobre n desconocido no admite comparación con un 30% sobre n=4.454.
- **Fuente y cita** (Anexo B.3, `:1352`): «(PwC Uruguay, 2026) CONFIRMADO (30% global corroborado en la
  29th PwC Global CEO Survey; **el 6% uruguayo proviene de la encuesta local no publicada en abierto**)».
  Y `:1923-1925`: «29th Annual Global CEO Survey. Enero 2026. Encuesta a 4.454 CEOs de 95 países».
- **Corrección propuesta**: poner n y marco muestral en la tarjeta («PwC Uruguay, encuesta anual de CEOs,
  n=__») o degradar la tarjeta a «dato no publicado, en revisión». Tal como está, el titular «seis de cada
  cien» no es auditable.

## H-04 · El BID «ampliado a ~US$ 5.000M» no cierra con las partes que el propio informe enumera — MEDIA

- **Dato en página** (Anexo B.5, `:1428`): «El BID amplió la Estrategia de País 2026-2030 a **~US$ 5.000M**
  … superando la proyección original de US$ 4.200M (**agregación: soberano US$ 1.850–2.678M + BID Invest
  ~US$ 1.500M + BID Lab hasta US$ 60M**)».
- **Qué está mal**: la suma de sus propios componentes da **US$ 3.410M a US$ 4.238M**. Faltan entre
  **762 y 1.590 millones** para llegar a 5.000. Peor: el **máximo** de la agregación (4.238) es casi
  exactamente la cifra «original» (4.200), de modo que la «ampliación» no aparece en ninguna parte del
  desglose.
- **Fuente y cita**: aritmética sobre la propia frase (`texto-landing.txt:1428`); 1.850+1.500+60 = 3.410;
  2.678+1.500+60 = 4.238.
- **Corrección propuesta**: o se corrige la agregación (falta una línea de ~US$ 800–1.600M) o se baja el
  total a «~US$ 4.200M». Publicar sólo la cifra redonda sin el desglose que la contradice.

## H-05 · «La suma de montos declarados es US$ 57,6M»: la tabla publicada suma US$ 56,3M — MEDIA

- **Dato en página** (Figura 3, `:544`; repetido en B.4, `:1366`): «**La suma de montos declarados es US$
  57,6M**; con la cifra pública de metaBIX (~US$ 1M en lugar de 2,3M) el total verificable es ~US$ 56,3M».
- **Qué está mal**: la Tabla 2 y la Figura 3 **ya muestran metaBIX con ~1M**, así que la columna suma
  **56,3M** (19,3+13,5+13,5+3,5+2,0+1,5+1,0+1,0+1,0). El 57,6M sólo existe si metaBIX vale 2,3M, valor que
  la tabla no publica. El error se propaga: «las seis restantes, **~US$ 11,3M**» (`:1376`) está calculado
  sobre 57,6; sobre la tabla son **10,0M**.
- **Fuente y cita**: `texto-landing.txt:498` («metaBIX Biotech · Seed + ext. · **~1M**») frente a
  `texto-landing.txt:544` («suma de montos declarados es US$ **57,6M**»). Aritmética: 56,3 − 46,3 = 10,0,
  no 11,3.
- **Corrección propuesta**: «La tabla suma US$ 56,3M; las seis rondas menores, US$ 10,0M». Y aclarar el
  conteo: la fila Zapia dice «Múltiple» y la nota admite que incluye además la ronda de BrainLogic AI
  (~US$ 5M), de modo que «nueve rondas» cuenta **filas**, no operaciones (son ≥10).

## H-06 · «Meta oficial del 1%» presentada como oficial cuando el propio informe la declara NO VERIFICABLE — MEDIA

- **Dato en página**: tarjeta «Investigación» con el rótulo «**Meta oficial 1%**» (`:211`); y cinco usos
  más como «meta oficial del 1%» (`:144`, `:216`, `:655`, `:756`, `:815`).
- **Qué está mal**: el Anexo B.2 cierra su validación diciendo lo contrario: «**Meta del 1% del PIB:
  contexto del paper, no re-verificada en web (NO VERIFICABLE en esta pasada)**» (`:1296`). No se cita
  ningún instrumento uruguayo que fije ese 1%. Una cifra marcada internamente como no verificable no puede
  salir en una tarjeta rotulada «oficial».
- **Fuente y cita**: `texto-landing.txt:211` vs `texto-landing.txt:1296`.
- **Corrección propuesta**: citar el documento que fija la meta (PENT, Estrategia Nacional de IA, ley de
  presupuesto) o cambiar el rótulo a «meta declarada por el sector científico» y bajarla a «parcial».

## H-07 · «2.000 MW … el 40% de la generación nacional»: la unidad está mal — MEDIA

- **Dato en página** (2.7, `:659-660`): «Los generadores privados incorporaron cerca de **2.000 MW de
  capacidad instalada, alrededor del 40% de la generación nacional**».
- **Qué está mal**: MW es **potencia**, no generación (que se mide en GWh). El 40% sólo tiene sentido
  contra la **potencia instalada** del país, y así lo dice la propia matriz del informe: «Generación
  privada: ~2.000 MW instalados (**~40% del total nacional**)» (`:1071`). Comparar potencia con generación
  anual infla o desinfla la participación según el factor de planta.
- **Fuente y cita**: `texto-landing.txt:660` («40% de la generación nacional») frente a
  `texto-landing.txt:1071` («~40% del total nacional»).
- **Corrección propuesta**: «~2.000 MW instalados, cerca del 40% de la potencia instalada del país».

## H-08 · El promedio regional de I+D: 0,56% en la página, 0,31% en el ILIA 2026 — MEDIA

- **Dato en página** (Anexo B.5, `:1438`): «**ALC invierte 0,56% de su PIB (promedio regional)**; Brasil
  1,19%, Uruguay 0,71%; Israel 6,35%, Corea 4,96%, EE.UU. 3,45%».
- **Qué está mal**: el ILIA 2026 —que el propio párrafo usa para el 1,19% de Brasil— fija el promedio
  regional en **0,31%**, y lo dice dos veces. El 0,56% no lleva fuente. La diferencia (0,25 pp) es del 80%:
  cambia por completo la lectura de «cuán lejos está Uruguay del promedio».
- **Fuente y cita** (`fuentes/ilia2026.txt:906-907`): «El esfuerzo en investigación y desarrollo sigue
  siendo reducido: **el gasto regional promedio se sitúa en el 0,31% del PIB** y Brasil registra el valor
  más elevado, con un 1,19%». Y (`:5548`): «el promedio regional de gasto en I+D **se mantuvo constante en
  0,31%** en esta versión».
- **Corrección propuesta**: usar 0,31% (ILIA 2026) o declarar explícitamente la fuente del 0,56%
  (probablemente UNESCO/RICYT, con otra cobertura de países).

## H-09 · 0,71% convive con un 0,45% del ILIA 2024, sin nota — BAJA

- **Dato en página** (2.7, `:654`): «la inversión nacional en I+D permanece en **0,71% del PIB (2023)**».
- **Qué está mal**: el ILIA 2024, fuente que el informe usa para toda la serie 2024 (64,98; 65,27; 62,11;
  69,43), consigna en la ficha de Uruguay «**% del PIB destinado a I+D: 0,45%**». El informe no reconcilia
  0,45% / 0,63% / 0,7% / 0,71% (ILIA 2024, ILIA 2025, ILIA 2026 y ANII), que son el mismo indicador medido
  por las mismas instituciones.
- **Fuente y cita** (`fuentes/ilia2024.txt:16459`): «% del PIB destinado a I+D: **0,45%**». Y
  (`fuentes/ilia2026.txt:5551`): «destaca el incremento de Uruguay, **desde 0,63% a 0,7%**».
- **Corrección propuesta**: nota al pie con año y cobertura de cada medición. No es un error de la página,
  pero sí un flanco: cualquiera puede citar el 0,45% del propio ILIA para desmentir el 0,71%.

## H-10 · «La última [edición] con desglose oficial por dimensión»: el ILIA 2026 también lo trae — BAJA

- **Dato en página** (2.1, `:296`): «La Figura 1 muestra la evolución 2024-2025, **la última con desglose
  oficial por dimensión**».
- **Qué está mal**: el ILIA 2026 publica el desglose por dimensión y subdimensión de los 20 países
  (Gráfico 1). Lo que cambió es el **número** de dimensiones (4 → 3: Factores Habilitantes / I+D+A /
  Gobernanza), no la existencia del desglose. La frase justifica la omisión del 2026 en la figura con un
  argumento falso.
- **Fuente y cita** (`fuentes/ilia2026.txt:767-771`): «Gráfico 1 — ILIA 2026: **puntaje total por dimensión
  y subdimensiones** — ILIA | Factores habilitantes | Investigación, desarrollo y adopción | Gobernanza».
- **Corrección propuesta**: «la Figura 1 usa las cuatro dimensiones de 2024-2025; en 2026 el índice pasó a
  tres dimensiones, por eso no se grafica en la misma serie».

## H-11 · Tres valores distintos para «infraestructura» y dos niveles mezclados en la misma frase — BAJA

- **Dato en página** (2.1, `:293`): «con **79,4 puntos en gobernanza y 67,5 en infraestructura**».
- **Qué está mal**: (a) mezcla una **dimensión** (gobernanza) con una **subdimensión** de otra dimensión
  (infraestructura cuelga de Factores Habilitantes en 2026), presentándolas como pares; (b) deja al lector
  con tres cifras para el mismo nombre: 65,27 (2024), 70,46 (2025) y 67,5 (2026), sin explicar que la de
  2026 mide otra cosa. El ILIA dice que en esa subdimensión Uruguay **mantiene** su posición relativa.
- **Fuente y cita** (`fuentes/ilia2026.txt:1650`): «Son los casos de Brasil (72,2), **Uruguay (67,5)** y
  Chile (64,5), los que **mantienen sus posiciones relativas** respecto a la edición anterior del ILIA en
  esta subdimensión». Y (`:776`, Gráfico 1): «Uruguay 67,0 | 61,0 | 65,1 | **79,4**».
- **Corrección propuesta**: «…con 79,4 en gobernanza (dimensión) y 67,5 en la subdimensión de
  infraestructura, que mide distinto que la dimensión de 2025».

## H-12 · El Anexo A cuenta 33 «Confirmado» pero sólo 23 fichas lo dicen así — BAJA

- **Dato en página** (`:881-889`): «**54 afirmaciones verificadas** — Confirmado **33** · Verificado **15**
  · Parcial **5** · No verificable **1**». Leyenda (`:890`): ««Confirmado» = al menos dos fuentes
  independientes; «Validado 2ª ronda» = contrastado en agosto de 2026 contra fuentes primarias».
- **Qué está mal**: en el HTML sólo **23** fichas llevan la etiqueta «Confirmado»; **10** dicen «Validado
  2ª ronda», que la propia leyenda define como **estado distinto**. El contador 33 agrupa dos etiquetas
  bajo el nombre de una sola, y no hay ningún filtro que permita ver «Validado 2ª ronda» por separado.
  Además, rotular las 54 como «verificadas» incluye 1 no verificable y 5 parciales.
- **Fuente y cita**: recuento sobre `index.html` — `article.evid[data-estado]`: b-ok 33 (23 «Confirmado» +
  10 «Validado 2ª ronda»), b-new 15 (7 «Verificado 27-ago» + 7 «Verificado nov-2026» + 1 «Verificado
  26-ago»), b-mix 5, b-bad 1. Total 54 ✔.
- **Corrección propuesta**: contador «Confirmado 23 · Validado 2ª ronda 10 · Verificado 15 · Parcial 5 · No
  verificable 1»; y titular «54 afirmaciones con estado de validación», no «verificadas».

## H-13 · «Siete bloques» y «seis análisis» en el mismo párrafo — BAJA

- **Dato en página** (`:1172`): «Los **siete** bloques se produjeron … por separado … Que **seis** análisis
  separados converjan en el mismo diagnóstico no prueba que sea correcto, porque **los seis** parten del
  mismo cuerpo de datos».
- **Qué está mal**: el anexo tiene siete bloques (B.1 a B.7) y el párrafo los cuenta como seis dos veces.
  Si el séptimo se agregó después, hay que decirlo; si no, es un error de conteo en el párrafo que
  argumenta sobre la independencia de los análisis.
- **Fuente y cita**: `texto-landing.txt:1172`; el índice del propio anexo lista «7 análisis» y B.1…B.7
  (`:1131-1149`).
- **Corrección propuesta**: «Los siete bloques … Que siete análisis separados converjan…».

## H-14 · La «cascada» 22,5% → 20% → 6% contradice el aviso del cuerpo — BAJA

- **Dato en página** (B.3, `:1320`): «**Cascada de conversión decreciente: 22,5% (uso semestral de la
  población) → 20% (uso frecuente en el trabajo) → 6% (CEOs con ingresos por IA)**: cada transición pierde
  masa».
- **Qué está mal**: el cuerpo del mismo informe advierte lo contrario (`:369`): «Las tres cifras miden
  poblaciones distintas (toda la población, los trabajadores ocupados, las empresas) y **por eso no forman
  una serie**». Una «cascada» implica una misma población que se filtra; acá son tres universos y tres
  definiciones (uso semestral vs uso frecuente vs ingreso).
- **Fuente y cita**: `texto-landing.txt:1320` vs `texto-landing.txt:369`.
- **Corrección propuesta**: eliminar «cascada» o rotularla «tres mediciones de poblaciones distintas, en
  orden decreciente».

## H-15 · «Multiplica por seis la inversión de Google»: son 6,7 veces — BAJA

- **Dato en página** (2.7, `:668`): «**Multiplica por seis** la inversión de Google».
- **Qué está mal**: 5.700 / 850 = **6,7**. Redondear a 6 subestima el propio argumento del párrafo (que es
  la escala de Solaria). Es un redondeo que cambia el sentido hacia abajo, no un error de cálculo.
- **Fuente y cita**: `texto-landing.txt:665` (US$ 5.700M) y `:639` (~US$ 850M).
- **Corrección propuesta**: «casi siete veces» o «multiplica por 6,7».

## H-16 · ~4.000 deepfakes en 7 meses no cierra con 33 → 1.244 por mes — BAJA

- **Dato en página** (2.8, `:681-682`): «**aproximadamente 4.000 deepfakes** publicitarios **entre enero y
  julio de 2026**. El crecimiento fue de 38 veces … de **33** anuncios mensuales detectados en enero a
  **1.244 en junio**».
- **Qué está mal**: con 33 en enero y 1.244 en junio, una progresión monótona da una suma enero-junio de
  ~2.400-2.600; para llegar a 4.000 en siete meses, julio tendría que ser bastante mayor que junio, y el
  texto no lo dice. O el total es ~2.500, o la serie mensual no es monótona, o el «entre enero y julio» no
  cubre lo que se contó. No se puede cerrar con los números que la propia página publica.
- **Fuente y cita**: los dos datos de la misma frase (`texto-landing.txt:681-682`). El informe de Revelum
  no es público: **no verificado** contra fuente.
- **Corrección propuesta**: publicar la serie mensual completa o decir «más de 2.500 entre enero y junio y
  ~4.000 hasta julio».

---

# Datos no verificados (no son errores: no se pudieron comprobar)

Estos bloques sostienen titulares de la página y **no tienen fuente abierta accesible** al 18-nov-2026. No
deben presentarse como «correctos» en ningún informe de cierre.

| ID | Qué | Dónde | Estado |
|---|---|---|---|
| N-01 | Microsoft AI Economy Index: **22,5%** Uruguay, Colombia 22,0%, Chile 20,8%, mundo 16,3%, Argentina 19,6% | tarjeta «Adopción ciudadana», `:193-197`; B.3 `:1310` | El índice no publica el corte por país en abierto; `web_extract` sobre la página oficial no devuelve datos de Uruguay. **Sostiene el titular «la usa más que en cualquier país de Sudamérica»**. |
| N-02 | Nómade: **69,6%** respalda regulación por ley | tarjeta «Regulación», `:203`; 2.8 `:679` | Sin PDF ni ficha metodológica localizable. No se declara n. |
| N-03 | GARI/Oxford 2025: **55° global, 58,47**; pilares 84,50 / 83,22 / 31,19; Brasil 22°, Chile 50°, Argentina 56°; 2024: 62,21 / 47° | 2.1 `:282-284`; Anexo A `:923-925`; nota `:1121-1124` | El PDF está detrás de formulario; la página del índice no expone la tabla por país. La nota de la página admite **dos versiones** del mismo índice (52°/56,77 y 55°/58,47). |
| N-04 | Revelum: **~4.000** deepfakes, **38×**, 33→1.244/mes, **19** con imagen de Orsi | 2.8 `:680-682`; Tabla 1 `:405` | Informe de la firma no publicado. Ver además H-16 (la aritmética interna no cierra). |
| N-05 | ANII: **US$ 548M** y **0,71%** del PIB 2023; serie 0,42% (2018) / 0,62% (2022); Israel 6,35 / Corea 4,96 / EE.UU. 3,45 | tarjeta `:207-216`; 2.7 `:654`; B.5 `:1430` | Informe ANII 2023 no accesible; el ILIA 2026 sí confirma **0,7%** para Uruguay (`ilia2026.txt:5549`), lo que respalda el orden de magnitud. |
| N-06 | Advice/CUTI: **+192%** (2024), **+174%** (2025), **−5,8%** vacantes Q1 2026; Ceibal 6.500 alumnos / 12→25% / ~30% / ~60% / 3 de 4 docentes / 96%-70% / 8.700 en «IA desde Cero»; brecha de género 33/24/22/30% | 2.5 `:611-616`; 2.6 `:624-628`; Tabla 3 `:599` | Todas descansan en una sola fuente pública cada una (el propio Anexo A lo admite para Ceibal: «una sola fuente pública»). Sin n publicado. |

---

# Cifras que verifiqué y están bien (no tocar)

| Dato de la página | Fuente primaria | Cita |
|---|---|---|
| ILIA 2026: 67,0 / Chile 71,4 / Brasil 68,4 / Colombia 56,8; 20 países | ILIA 2026 | `ilia2026.txt:773-778` (Gráfico 1) |
| ILIA 2026: gobernanza 79,4; I+D+A 65,1; factores habilitantes 61,0 | ILIA 2026 | `ilia2026.txt:776` |
| «Avanza tres posiciones» en I+D+A | ILIA 2026 | `ilia2026.txt:4854`: «Uruguay avanza tres puestos» |
| 126 subindicadores, 27 nuevos | ILIA 2026 | `ilia2026.txt:726` |
| 49,8% grandes / 27,6% regional; lidera en los tres tamaños | ILIA 2026 | `ilia2026.txt:6104-6106`, `6159-6161` |
| Infraestructura 67,5 (Brasil 72,2; Chile 64,5) | ILIA 2026 | `ilia2026.txt:1650` |
| ILIA 2025: 62,32 / Chile 70,56 / Brasil 67,39 | ILIA 2025 | `ilia2025.txt:671-673` |
| Gobernanza 69,43→77,67; infra 65,27→70,46; talento 62,11→58,86; total 64,98→62,32 | ILIA 2024 ficha + ILIA 2025 | `ilia2024.txt:16466-16523`; `ilia2025.txt:10292` |
| Serie ILIA: 54,99 → 64,98 → 62,32 → 67,0 | ILIA 2024 | `ilia2024.txt:16466` |
| GIRAI: 22° (56,99); caída de 3 posiciones; +12,9 de puntaje | GIRAI 2026 | `girai.txt:3637` |
| 78% de marcos no vinculantes en el Sur Global | GIRAI 2026 | `girai.txt:1602-1604` |
| Factum: 77%, 900 casos, campo ago-2025 | Factum | `factum-ia.txt:327-332`, `:351` |
| Factum: 18-34 → 64% espontáneo / 88% con ejemplos; 63% diario vs 30% en 60+ | Factum | `factum-ia.txt:96`, `:125-126` |
| dLocal: US$ 1.093,6M (+47% YoY); productividad ≈7% de la plantilla | dLocal 4Q25 | `dlocal-4q25.txt:423`, `:542`, `:201-202` |
| Convenio del Consejo de Europa, 2-sep-2025, primer país latinoamericano | coe.int | comunicado oficial |
| 71 fuentes / 54 fichas / 16 siglas (conteos de la página) | HTML | 71 `<p>` en `.refs`; 54 `article.evid`; 16 entradas de glosario |

Aritmética que también cierra y conviene no tocar: 68,4−67,0 = 1,4 · 71,4−67,0 = 4,4 · 77,67−69,43 =
8,24 · 70,46−65,27 = 5,19 · 64,98−62,32 = 2,66 · 62,11−58,86 = 3,25 · 64×8.760 h = 560 GWh · 850/548 =
1,55× · 850/77.183 = 1,1% del PIB · 1244/33 = 37,7× · 5.500+200 = 5.700.

---

# Prioridad de arreglo

1. **H-01** (infraestructura «perdiendo el primer puesto»): es el único hallazgo de esta pasada que
   **contradice un «Confirmado» del Anexo A**, o sea, un error certificado como verificado.
2. **H-02** (22,5% vs 41,8%): dos cifras del mismo universo a 19 puntos, ambas publicadas por el propio
   informe. Un lector que abra el Anexo A encuentra la contradicción en un clic.
3. **H-03** (6% sin n): es la cifra más repetida de la página y la que sostiene la tesis central.
4. **H-04 y H-05**: sumas que no cierran con sus propios componentes (BID; rondas).
5. **H-06, H-07, H-08**: rótulos y unidades (meta «oficial», MW vs GWh, promedio regional de I+D).
6. **H-09 a H-16**: conteos y redacciones.
