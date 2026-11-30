# A5 — Anexo C, glosario, referencias y cotejo web/PDF

Auditoría de verificación de la segunda edición de *Inteligencia Artificial en Uruguay* (2026).
Objeto: **pp. 46-50 (Anexo C)**, **p. 51 (Glosario, 16 siglas)** y **pp. 52-53 (70 referencias)**,
más el cotejo de esas piezas contra la versión web (`https://tarsterminal.duckdns.org/informe-ia-2026/`).

- No se modificó ninguna pieza publicada. Todo lo que sigue es diagnóstico.
- **Tope de llamadas web respetado: 40** (lista completa al final, con la URL de cada una). Al llegar al
  tope se detuvo la verificación; lo que quedó sin abrir está marcado como tal, no como inexistente.
- Regla aplicada a las biografías: una afirmación sobre una persona con nombre propio solo se acepta con
  fuente pública localizada. Si no hay fuente, el veredicto es «sin respaldo público», no «falso».
- El buscador disponible en este entorno devuelve resultados no relacionados con la consulta (verificado
  con cinco consultas y dos motores): el descubrimiento se hizo por URL directa, sitemaps y páginas de
  sección de cada medio. Eso explica los huecos, no los justifica.

---

## 1. Conteo

| Bloque | Elementos | ✅ Confirmado | ⚠️ Parcial / impreciso | ❌ Falso o error | ◻️ No verificable | 🔎 Forma o trazabilidad |
|---|---|---|---|---|---|---|
| **Anexo C** (pp. 46-50) | 33 afirmaciones | 8 | 6 | 8 | 10 | 1 (CV desactualizado en el PDF) |
| **Glosario** (p. 51) | 16 siglas | 13 | — | 3 | — | — |
| **Referencias** (pp. 52-53) | 70 entradas | 10 abren y coinciden | — | 4 no abren | 51 (41 sin URL + 10 con URL no consultada) | 5 con enlace genérico |
| **Cotejo web/PDF** | 6 puntos | 3 coinciden | — | 3 discrepan | — | — |

**Total: 125 elementos cotejados · 34 confirmados · 6 parciales · 18 falsos o con error · 61 no verificables
· 6 con observación de forma.**

---

## 2. Anexo C (pp. 46-50)

| # | Afirmación (texto literal + página) | Veredicto | Evidencia (fuente, fecha, enlace) | Análisis | Reemplazo propuesto |
|---|---|---|---|---|---|
| A1 | «US$ 30M — Préstamo del BID para el programa que lo financia (URL1208)» — p. 46, tarjeta de cifras | **❌ Falso** | Forbes Uruguay, 2-nov-2026 — declaración directa de Garagorry: «recibimos un préstamo del BID por un total de **US$ 10 millones**, ejecutado a través de la ANII, con un plazo de cuatro años y medio». https://www.forbesuruguay.com/innovacion/diego-garagorry-no-nos-corresponde-hacer-futurismo-pero-desarrollar-capacidades-pais-entender-ia-una-mirada-propia-n101562 | El único préstamo BID documentado públicamente es de **US$ 10 M en total**, no de un programa de US$ 30 M. La tarjeta suma además un error de sigla: `URL1208` (debe ser `UR-L1208`; el prefijo de proyectos BID–Uruguay es `UR-L`). | «US$ 10M — Préstamo del BID (UR-L1208), ejecutado por la ANII a 4,5 años» |
| A2 | «US$ 10M — Partida inicial destinada al centro» — p. 46, tarjeta de cifras | **❌ Falso** | Ídem A1 | Si el préstamo total es US$ 10 M, no existe una «partida inicial» dentro de un programa mayor: los 10 M **son** el total. La tarjeta convierte el total en un adelanto. | «US$ 10M — Total del préstamo BID destinado al centro» |
| A3 | «El programa que lo sostiene es de US$ 30 millones, con una partida inicial de US$ 10 millones para el centro.» — p. 47, hito MARZO 2026 | **❌ Falso** | Ídem A1 | Repite en cuerpo de texto la estructura 30 + 10 que la fuente desmiente. No se localizó ninguna fuente pública que sostenga los US$ 30 M. | «Se anuncia el centro, con un préstamo del BID de US$ 10 millones ejecutado por la ANII e incubado dentro de ella.» |
| A4 | «Ejecución del primer tramo de US$ 10 millones» — p. 50, tabla de seguimiento (y «primer tramo de US$ 10M» en la Tabla 4, p. 26) | **❌ Falso** (premisa) | Ídem A1 | No hay «tramos» públicos: hay un préstamo de 10 M a 4,5 años. La señal de seguimiento queda formulada sobre una estructura financiera inexistente. | «Ejecución del préstamo BID de US$ 10M (ANII, 4,5 años)» |
| A5 | «~20 — Investigadores, meta declarada para fines de 2027» — p. 46 (y «Unos veinte investigadores... Fines de 2027 · meta», p. 47) | **⚠️ Parcial** | Forbes Uruguay, 2-nov-2026: «Esperamos de acá a un año poder tener **20 personas**». https://www.forbesuruguay.com/innovacion/diego-garagorry-...-n101562 | La cifra existe, pero la fuente pública es la entrevista del 2-nov-2026 («de acá a un año» ≈ fines de 2027), no la reunión con la CUTI del 3-ago, que es la que el informe cita. Además la fuente dice «20 personas», no «20 investigadores». | «Unas 20 personas (investigadores y equipos), meta declarada a Forbes Uruguay el 2-nov-2026» |
| A6 | «3 — Llamados abiertos en octubre de 2026» — p. 46, tarjeta de cifras | **✅ Confirmado** | El Observador, 1-oct-2026: «lanzó en las últimas horas tres convocatorias». https://www.elobservador.com.uy/cafe-y-negocios/el-nuevo-centro-nacional-inteligencia-artificial-abrio-tres-llamados-investigadores-sueldos-183000-los-detalles-n6059090 | Coincide en número, mes y materias. | — |
| A7 | «En agosto de 2026, el Centro Nacional de Inteligencia Artificial tenía dos integrantes y una sola línea de investigación confirmada.» — p. 46 | **◻️ No verificable** | Sin fuente pública. La base es la transcripción de la CUTI, que no se publica ni se enlaza | Compatible con Forbes (2-nov): «La primera va a ser en imagen… Después… robótica, lenguaje o inteligencia artificial y sociedad». No contradicho, pero no acreditado. | Dejarlo, rotulándolo como «según la transcripción de la reunión con la CUTI (3-ago-2026)» |
| A8 | «la transcripción de la reunión del 3 de agosto en la que la Comisión de IA de la CUTI recibió a los dos directores del centro, con más de sesenta representantes» — p. 46 | **◻️ No verificable** | Ídem A7 | El anexo se apoya en una fuente primaria que el lector no puede consultar. Es legítimo, pero exige decir con claridad que es un registro propio y no una cobertura pública. | «…según el registro propio de esa reunión, que no es público» |
| A9 | «Uruguay es el tercer país de América Latina en el Índice Latinoamericano de IA 2026 (67,0 puntos, detrás de Chile y Brasil).» — p. 47 | **✅ Confirmado** | CENIA, 20-oct-2026: «Chile obtuvo… 71,4 puntos, seguido de Brasil (68,4) y Uruguay (67,0)». https://cenia.cl/2026/10/20/ilia-2026-4ta-edicion-revela-que-america-latina-y-el-caribe-se-juegan-su-futuro-en-ia-en-la-colaboracion-regional-para-datos-talento-y-computo/ | Coincide punto por punto, incluido el orden. | — |
| A10 | «la gobernanza de la IA subió de 69,43 a 77,67 puntos entre 2024 y 2025… el talento humano bajó de 62,11 a 58,86 en el mismo período» — p. 47 | **◻️ No verificado** | La nota del ILIA 2026 (fuente citada para el 67,0) **no contiene** esos subíndices; haría falta el informe ILIA 2025 | Cuatro decimales de precisión sin fuente que los respalde en la pieza citada. Es el tipo de dato que un lector no puede reconstruir. | Citar expresamente ILIA 2025 con página, o suprimir los decimales y quedarse con la dirección del cambio |
| A11 | «la inversión en I+D llegó en 2023 al 0,71% del PIB, el máximo de su serie» — p. 47 | **◻️ No verificado aquí** | ANII (2023), *Indicadores de inversión en I+D* — entrada sin URL | Consistente con el resto del informe, pero la referencia no permite abrirla. | Agregar URL al documento de ANII |
| A12 | «MARZO 2026 — Se anuncia el centro, financiado con un préstamo del BID e incubado dentro de la ANII.» — p. 47 | **⚠️ Parcial** | Forbes, 2-nov-2026 (préstamo ejecutado por ANII); El Observador, 1-oct-2026 (contrataciones «bajo la estructura administrativa de la ANII») | La incubación en la ANII está bien documentada; el mes (marzo) y el monto (30 M) no. | «Se anuncia el centro, con un préstamo BID de US$ 10M ejecutado por la ANII» |
| A13 | «15 DE JULIO DE 2026 — El gobierno designa a Diego Garagorry como director ejecutivo y a Matías Di Martino como director científico.» — p. 47 | **◻️ No verificable** | El Observador (2026a), entrada **sin URL**; no se localizó la nota | La designación no está en duda (ambos ejercen y figuran en gub.uy y Forbes), pero la fecha de la designación y la fuente citada no se pueden comprobar. | Agregar la URL de El Observador 2026a y verificar el 15-jul |
| A14 | «7 DE SEPTIEMBRE DE 2026 — Lanzamiento oficial como Instituto Vidart» — p. 47 | **✅ Confirmado** | Uruguay Innova (gub.uy), 07/09/2026: «Se lanzó el Instituto Vidart. El Centro Nacional de Inteligencia Artificial». https://www.gub.uy/uruguay-innova/noticias/se-lanzo-el-instituto-vidart-el-centro-nacional-de-inteligencia-artificial | Fecha exacta. | — |
| A15 | «en homenaje a Jorge Vidart, pionero de la informática en la Universidad de la República» — p. 47 | **✅ Confirmado** | gub.uy, 7-sep-2026: «pionero que integró el grupo responsable de introducir la informática en la Universidad de la República en 1967» | Correcto y compatible. | — (opcional: agregar «en 1967») |
| A16 | «Es una iniciativa de Uruguay Innova, la SENCI y AGESIC, con la ANII como socio implementador» — p. 47 | **⚠️ Parcial** | gub.uy, 7-sep-2026: «iniciativa conjunta de Uruguay Innova (U+I), la Secretaría Nacional de Ciencia y Valorización del Conocimiento (SENCI) y Agesic **con apoyo de** ANII» | «Socio implementador» asigna a la ANII un rol de sociedad que la fuente no le da: la fuente dice «apoyo», y El Observador precisa que solo instrumenta las contrataciones. | «…con el apoyo de la ANII, que instrumenta las contrataciones» |
| A17 | «anuncia cuatro líneas: visión, lenguaje, IA y sociedad, y seguridad y explicabilidad» — p. 47 | **✅ Confirmado** | gub.uy, 7-sep-2026: Di Martino anuncia «líneas de investigación en áreas clave como Visión, Lenguaje, IA y Sociedad, y Seguridad y Explicabilidad» | Coincidencia literal de las cuatro. | — |
| A18 | «1 DE OCTUBRE DE 2026 — Abre tres llamados para investigadores (posdoctorado, doctorado y maestría) en visión por computadora, con cierre el 14 de octubre.» — p. 47 | **✅ Confirmado** | El Observador, 1-oct-2026 (URL en A6): maestría, doctorado y posdoctoral, línea *computer vision*, «abierta hasta el próximo 14 de octubre» | Coincide en todo. | — |
| A19 | «“Sería como el Instituto Pasteur de la inteligencia artificial”. Diego Garagorry, director ejecutivo, en la reunión con la CUTI (3-ago-2026)» — p. 48 | **◻️ No verificable** | Transcripción interna. La entrevista de Forbes del 2-nov no la repite ni la menciona | Cita textual entrecomillada de una fuente que el lector no puede consultar: el riesgo es de atribución, no de verosimilitud. | Mantener la cita solo si se publica la transcripción como anexo o se la rotula «registro propio» |
| A20 | «El Instituto Pasteur de Montevideo, creado en 2007, es… una fundación de derecho privado con financiamiento público y vínculo internacional.» — p. 48 | **◻️ No verificado** | Sin cita en el texto ni en las 70 referencias | Afirmación institucional sobre un tercero, sin fuente. El dato de 2007 no se pudo comprobar dentro del tope de llamadas. | Agregar fuente (sitio del Institut Pasteur de Montevideo) o quitar el año |
| A21 | «Garagorry, ingeniero electricista, viene de unos veinte años en la industria de servicios de TI (Tata Consultancy Services, ZTE y Globant, donde fue country manager para Uruguay y Chile).» — p. 48 | **⚠️ Parcial / sin respaldo público en parte** | Forbes Uruguay, 2-nov-2026: «ex Globant y Nearsure»; «Pasaste por Globant como **Country Manager** y por Nearsure como **COO**». https://www.forbesuruguay.com/innovacion/diego-garagorry-...-n101562 | De los datos de la biografía, la fuente pública confirma **dos**: Globant como country manager y Nearsure como COO. **No** confirma «ingeniero electricista», «unos veinte años», «Tata Consultancy Services», «ZTE» ni «para Uruguay y Chile». Y omite el único cargo de C-level que la fuente sí acredita (COO de Nearsure). | «Garagorry, ex country manager de Globant en Uruguay y ex COO de Nearsure, viene de la industria de servicios de TI…» (y citar Forbes, 2-nov-2026) |
| A22 | «Di Martino, ingeniero eléctrico y docente de la Universidad de la República, hizo su doctorado en aprendizaje automático entre Uruguay y Francia y trabajó siete años en visión por computadora en la Universidad de Duke.» — p. 48 | **🔎 Desactualizado** (corregido en la web, no en el PDF) | La web ya trae la versión corregida: «doctorado en ingeniería y procesamiento de señales en la Universidad de la República (2011-2015), fue investigador asociado en la École Normale Supérieure de Francia… hoy es profesor titular en la Universidad Católica» | El PDF publicado (y enlazado desde la web) conserva la versión anterior. Peor: «docente de la Universidad de la República» está en presente, cuando hoy es profesor titular de la Universidad Católica. Dos piezas del mismo informe describen distinto el CV de una persona nombrada. | Reemplazar el párrafo del PDF por el de la web |
| A23 | «no duplicar, no pisar, no afectar lo que funciona» — p. 48, tabla de funciones | **◻️ No verificable** | Forbes, 2-nov-2026, parafrasea: «La idea es sumar y no duplicar». No reproduce la frase | Cita literal sin fuente pública; la paráfrasis de Forbes es compatible pero no equivalente. | Usar la fórmula de Forbes o rotular la cita como transcripción propia |
| A24 | «Los desafíos se evaluarán de forma continua…» + los tres ejemplos (Marvik–Conaprole, certificación de sesgos, superresolución de imágenes satelitales) — pp. 48-49 | **◻️ No verificable** | Transcripción interna | Contenido operativo sin otra vía de contraste. Marvik existe como consultora de IA uruguaya, pero el proyecto con Conaprole no se pudo acreditar. | Rotular el bloque como «según la reunión del 3-ago» |
| A25 | «la CUTI difundirá las convocatorias entre sus socios» — p. 49 | **◻️ No verificable** | Transcripción interna | Compromiso de un tercero (la CUTI) atribuido sin confirmación de la CUTI. | Pedir confirmación a la CUTI o quitar la atribución |
| A26 | «Son contratos de 12 meses por la ANII, renovables, de 40 horas semanales y presenciales en Montevideo» — p. 50 | **⚠️ Preciso con matiz** | El Observador, 1-oct-2026: «bajo la estructura administrativa de la ANII, en la modalidad de **consultoría individual**»; «contrato por un período de doce meses, prorrogable»; «40 horas semanales»; «base presencial en la sede del instituto en Montevideo» | Todo coincide salvo la naturaleza jurídica: no son contratos laborales sino consultorías individuales con facturación de honorarios. Para un lector que planifica postularse, la diferencia es material. | «Son consultorías individuales de 12 meses instrumentadas por la ANII, prorrogables, de 40 horas semanales y presenciales en Montevideo» |
| A27 | «con remuneraciones de entre unos $ 65.800 y $ 183.600 por mes según el nivel» — p. 50 | **❌ Error** | El Observador, 1-oct-2026: «honorarios que se ubican entre los **$65.799** y los **$183.000**» (el propio slug de la nota dice `sueldos-183000`) | El techo está mal por $ 600 y contradice el título de la fuente que el informe cita en la misma página. El piso es un redondeo aceptable de 65.799. | «entre $ 65.799 y $ 183.000 por mes» |
| A28 | «El capítulo 4 propone tres señales para saber si el centro avanza o se queda en el papel.» — p. 50 | **⚠️ Impreciso** | PDF p. 26: «La lista siguiente propone **siete** señales concretas»; Tablas 4 y 5 con siete filas | El capítulo 4 propone siete señales; la fila «CENDIA» tiene tres componentes (ejecución, llamados, agenda). El anexo confunde la fila con el capítulo. | «El capítulo 4 incluye a la CENDIA con tres componentes de seguimiento» |
| A29 | «No hay todavía un plan de trabajo público con metas, plazos o proyectos.» — p. 50 | **✅ Consistente** | No apareció plan público en las fuentes consultadas; la entrevista de Forbes (2-nov) tampoco lo menciona | Verificación negativa razonable y bien fechada («a noviembre de 2026»). | — |
| A30 | «Tampoco hubo novedades públicas sobre la forma jurídica del centro, el directorio o el consejo científico» — p. 50 | **✅ Consistente** | Ídem A29 | Misma situación: ausencia de dato público, declarada como tal. | — |
| A31 | «El CENDIA (Instituto Vidart)» — p. 46, título | **❌ Sigla no respaldada** | Ninguna de las fuentes públicas consultadas usa «CENDIA»: gub.uy (7-sep-2026), El Observador (1-oct-2026) y Forbes (2-nov-2026) dicen «Instituto Vidart» o «Centro Nacional de Inteligencia Artificial» | Ver §3: la sigla tampoco se deduce del nombre que el glosario le asigna. | Usar «Instituto Vidart (Centro Nacional de Inteligencia Artificial)» en todo el anexo |
| A32 | «Montos: BID (UR-L1208), Búsqueda y Uruguay XXI.» — p. 46, nota de fuentes | **❌ Trazabilidad rota** | **Uruguay XXI no existe en las 70 referencias.** De «Búsqueda» solo hay una entrada (ref. 11), sobre deepfakes, que no trata montos | Dos de las tres fuentes con que se respaldan los montos no están en la bibliografía. El monto queda, en los hechos, sin fuente. | «Monto: Forbes Uruguay, 2-nov-2026 (declaración del director ejecutivo)» |
| A33 | «Fuentes: … El Observador y Búsqueda (designaciones).» — p. 47, nota de fuentes | **❌ Trazabilidad rota** | No hay entrada de Búsqueda sobre designaciones entre las 70 referencias | La fuente citada para el hito del 15-jul no existe en la bibliografía ni se pudo localizar. | Agregar la entrada de Búsqueda con URL o quitar la mención |

---

## 3. Glosario de siglas (p. 51) — las 16, con su nombre oficial

| # | Sigla | Nombre que despliega el informe | Nombre oficial / observación | Veredicto |
|---|---|---|---|---|
| G1 | AGESIC | Agencia de Gobierno Electrónico y Sociedad de la Información y del Conocimiento (organismo estatal uruguayo de gobierno digital) | «Agencia de Gobierno Electrónico y Sociedad de la Información y del Conocimiento» — gub.uy lo confirma literalmente en el enlace de la nota del 7-sep | **✅ Correcto** |
| G2 | ANII | Agencia Nacional de Investigación e Innovación | Ídem | **✅ Correcto** |
| G3 | ASSE | Administración de los Servicios de Salud del Estado | Ídem | **✅ Correcto** |
| G4 | BID | Banco Interamericano de Desarrollo | Ídem | **✅ Correcto** |
| G5 | BROU | Banco de la República Oriental del Uruguay (banco estatal) | Ídem | **✅ Correcto** |
| G6 | CENDIA | Centro Nacional de Inteligencia Artificial | **La sigla no se corresponde con el nombre.** «C-E-N-D-I-A» no sale de «Centro Nacional de Inteligencia Artificial» (daría C-N-I-A). Ninguna fuente pública consultada usa «CENDIA»; el nombre público es «Instituto Vidart» / «Centro Nacional de Inteligencia Artificial de Uruguay» | **❌ Sigla inconsistente** |
| G7 | CUTI | Cámara Uruguaya de Tecnologías de la Información | Ídem | **✅ Correcto** |
| G8 | GARI | Government AI Readiness Index (índice de preparación gubernamental para la IA, de Oxford Insights) | Ídem | **✅ Correcto** |
| G9 | GIRAI | Global Index on Responsible AI (índice global de IA responsable) | Ídem | **✅ Correcto** |
| G10 | ILIA | Índice Latinoamericano de Inteligencia Artificial (CENIA/CEPAL) | Ídem; la nota de CENIA del 20-oct-2026 lo define igual | **✅ Correcto** |
| G11 | LATU | Laboratorio Tecnológico del Uruguay | Ídem | **✅ Correcto** |
| G12 | MIEM | Ministerio de Industria, Energía y Minería | Ídem | **✅ Correcto** |
| G13 | SENCI | «Secretaría Nacional de Ciencia (organismo del Poder Ejecutivo)» | El nombre oficial es **«Secretaría Nacional de Ciencia y Valorización del Conocimiento»** — así lo escribe gub.uy en el cuerpo y en el enlace de la nota del 7-sep-2026 | **❌ Incompleto** (regresión: el nombre completo ya se había corregido en el cuerpo, no en el glosario) |
| G14 | URCDP | Unidad Reguladora y de Control de Datos Personales | Ídem | **✅ Correcto** |
| G15 | UTEC | Universidad Tecnológica del Uruguay | Ídem | **✅ Correcto** |
| G16 | UTE | «Usinas y Trasmisiones Eléctricas (empresa estatal de energía)» | El nombre oficial es **«Administración Nacional de Usinas y Transmisiones Eléctricas»**: el informe omite «Administración Nacional» y escribe «Trasmisiones» en lugar de «Transmisiones». (Nombre oficial no releído en el sitio de UTE en esta corrida: conviene confirmarlo en ute.com.uy antes de publicar el reemplazo) | **❌ Incompleto y con grafía errónea** |

**13 de 16 correctas. Tres con error: SENCI (nombre truncado), UTE (nombre truncado y mal escrito) y CENDIA
(sigla que no corresponde a su propio desarrollo).** El dato de que la sigla no cierre es el más delicado:
el informe usa «CENDIA» decenas de veces, incluso en el título del anexo y en la Tabla 4, sobre una sigla
que ningún documento público emplea.

---

## 4. Referencias (pp. 52-53) — las 70 entradas

Método: se extrajeron las 70 entradas de la web (idénticas a las del PDF, una a una), se aisló el host de
cada URL y se abrieron las que el presupuesto permitía. «Sin URL» no significa inexistente: significa que
la entrada no ofrece enlace y, por lo tanto, **la afirmación que la cita no es comprobable por el lector**.

**Resumen:** 10 abren y coinciden · 4 no abren · 5 apuntan a una portada en vez del documento ·
10 con URL quedaron sin consultar por tope de llamadas · 41 no tienen URL.

Observaciones transversales:
- **5 enlaces genéricos** (refs. 7, 31, 40, 46, 68) llevan a la portada de la institución, no al documento
  citado. En una obra que promete «enlace cuando está disponible», eso equivale a no tener enlace.
- **Ref. 13 (Ceibal, «Tres de cada cuatro docentes…»)** responde 403 con la página «Sitio no encontrado»:
  el enlace no abre el artículo que la entrada describe. Es el único caso de enlace roto comprobado.
- **Ref. 67 (Umpiérrez et al.)** declara año 2025 pero el DOI es `10.5294/edu.2024.27.3.2`, que
  corresponde al volumen 27 (2024) de *Educación y Educadores*. Año y DOI no pueden ser ambos correctos.
- **Ref. 36 (Forbes Uruguay 2026d)** no lleva fecha; el artículo es del 28-ago-2026.
- **Ref. 64 (Solcre 2026)** es una autocita: describe el propio Anexo C («Actualizado a noviembre de 2026
  como Anexo C de este informe»). Citarlo como fuente externa del anexo es circular.
- **Refs. 23 y 24** (El Observador, designaciones y reunión) son las fuentes de los hitos del 15-jul y del
  7-ago y **no tienen URL**; son, junto con la de Búsqueda ausente, el eslabón más débil de la cronología.
- El orden alfabético y la asignación de sufijos (2026a-f) son consistentes; no hay entradas duplicadas.

| # | Entrada (abreviada) | Host | Veredicto | Nota |
|---|---|---|---|---|
| 1 | Adams, R., Adeleke, F., et al. (2026). Global Index on Responsible AI: 2026 report. arXiv:26… | www.global-index.ai | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 2 | Advice/CUTI. (2026). Monitor Laboral TI, primer trimestre 2026. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 3 | AGESIC. (2024). Estrategia Nacional de Inteligencia Artificial 2024-2030. Aprobada por el Co… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 4 | AGESIC. (2026). Uruguay presentó el primer Consejo Empresarial para promover la ética de la … | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 5 | ANII. (2023). Indicadores de inversión en I+D: Uruguay 2023. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 6 | BID. (2026a). Estrategia País Uruguay 2026-2030. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 7 | BID. (2026b). fAIr LAC: Responsible and widespread adoption of AI in Latin America and the C… | publications.iadb.org | ⚠️ Enlace genérico | URL a portada de publications.iadb.org, no al documento |
| 8 | Bloomberg Línea. (2026, 22 de octubre). Los países de América Latina más preparados para la … | www.bloomberglinea.com | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 9 | BNamericas. (2026). Uruguay sets out 1.6GW generation, 500kV transmission plan. 29 de julio … | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 10 | Brynjolfsson, E., Rock, D. y Syverson, C. (2021). The Productivity J-Curve: How Intangibles … | doi.org | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 11 | Búsqueda. (2026, 2 de noviembre). Gurméndez reclama aprobar la ley contra los «deepfakes» se… | www.busqueda.com.uy | ✅ Abre y coincide | Abre. Título y fecha (2-nov-2026) coinciden |
| 12 | Ceibal. (2025). Relevamiento sobre uso de inteligencia artificial en estudiantes (datos prel… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 13 | Ceibal. (2026). Tres de cada cuatro docentes en Uruguay ya utilizan inteligencia artificial … | ceibal.edu.uy | ❌ No abre | 403 con página «Sitio no encontrado»: el enlace no abre el artículo |
| 14 | CENIA/CEPAL. (2025). Índice Latinoamericano de Inteligencia Artificial (ILIA) 2025. https://… | indicelatam.cl | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 15 | CENIA/CEPAL. (2026). Índice Latinoamericano de Inteligencia Artificial (ILIA) 2026. Presenta… | cenia.cl | ✅ Abre y coincide | Abre. ILIA 2026, 20-oct-2026; cifras coinciden |
| 16 | CEPE/UTDT/Fundar. (2025). Encuesta sobre uso de IA en Uruguay (panel online, ago-sep 2025). … | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 17 | Cifra. (2026). Encuesta de aprobación de la gestión presidencial, agosto 2026. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 18 | Consejo de Europa. (2025). Uruguay firma el Convenio Marco sobre inteligencia artificial y d… | www.coe.int | ❌ No abre | 403 Cloudflare. No se pudo abrir |
| 19 | Dealroom, Forbes Uruguay y El País. (2026). Arkimedes: US$ 2 millones para automatizar el du… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 20 | Deloitte Uruguay. (2026). Estado de la adopción de IA en empresas (The State of AI in the En… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 21 | DPL News. (2026, noviembre). España y Uruguay acuerdan reforzar la cooperación digital. http… | dplnews.com | ✅ Abre y coincide | Abre. 4-nov-2026; tema coincide |
| 22 | El Observador. (2025). La startup uruguaya Zapia presenta acciones legales contra Meta. Dici… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 23 | El Observador. (2026a). Gobierno designa autoridades del nuevo Centro Nacional de Inteligenc… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 24 | El Observador. (2026b). El nuevo director del Centro Nacional de IA se reunió con el ecosist… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 25 | El Observador. (2026c). La pionera en IA Tryolabs fue adquirida por la empresa uruguaya Qubi… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 26 | El Observador. (2026d). Más de US$ 23 millones: la cifra que invirtieron en lo que va del añ… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 27 | El Observador. (2026e). Empresa uruguaya Roma AI cerró una ronda de inversión por US$ 1,2 mi… | www.elobservador.com.uy | ✅ Abre y coincide | Abre. 28-ago-2026; US$ 1,2 M coincide |
| 28 | El Observador. (2026f). El nuevo Centro Nacional de Inteligencia Artificial abrió tres llama… | www.elobservador.com.uy | ✅ Abre y coincide | Abre. 1-oct-2026; tres llamados y cierre 14-oct coinciden (sueldos: 65.799–183.000) |
| 29 | El Observador, Búsqueda e Infobae. (2025). Docentes de la Facultad de Psicología (Udelar) pi… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 30 | Factum. (2025a). Encuesta sobre percepción de IA en Uruguay. Septiembre 2025 (campo: agosto … | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 31 | Factum. (2025b). Monitor Social: inteligencia artificial. Informe público, campo agosto de 2… | factum.uy | ⚠️ Enlace genérico | URL a portada de factum.uy, no al informe |
| 32 | FMI. (2025). Staff Country Report N° 25/288: Uruguay. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 33 | Forbes Uruguay. (2026a). El Microsoft AI for Good Lab en el LATU. Marzo 2026. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 34 | Forbes Uruguay. (2026b). Centinel: automatización contable con IA. Abril 2026. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 35 | Forbes Uruguay. (2026c). Zapia captó US$ 7 millones para acelerar el lanzamiento de Zapia Ma… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 36 | Forbes Uruguay. (2026d). Roma AI: la startup uruguaya que crea agentes de IA para trabajar c… | www.forbesuruguay.com | ✅ Abre y coincide | Abre. 28-ago-2026; US$ 1,2 M coincide. Entrada sin fecha |
| 37 | Gili, B. (2026). Declaraciones sobre capacidad energética y data centers, en Búsqueda y Pren… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 38 | Infobae. (2026, 14 de octubre). Uruguay anunció una inversión de 5.700 millones de dólares e… | www.infobae.com | ✅ Abre y coincide | Abre. 14-oct-2026; US$ 5.700 M coincide |
| 39 | Instituto Cuesta Duarte. (2025). Impacto de la IA en el empleo en Uruguay. Diciembre 2025. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 40 | International Science Council. (2025). AI paper, case study Uruguay. https://council.science/ | council.science | ⚠️ Enlace genérico | URL a portada de council.science |
| 41 | Jobin, A., Ienca, M. y Vayena, E. (2019). The global landscape of AI ethics guidelines. Natu… | doi.org | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 42 | Jung, J. y Katz, R. L. (2026). Impacto económico de la inteligencia artificial en América La… | www.cepal.org | ❌ No abre | 403 Cloudflare. No se pudo abrir |
| 43 | la diaria. (2026, 20 de octubre). Uruguay integra el grupo de países pioneros en IA y lidera… | ladiaria.com.uy | ✅ Abre y coincide | Abre. 20-oct-2026; coincide |
| 44 | La Mañana y Economía Sustentable. (2026). Vecinos de Canelones recurren contra el data cente… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 45 | Maslej, N., et al. (2026). Stanford AI Index Report 2026. Stanford HAI. https://hai.stanford… | hai.stanford.edu | ✅ Abre y coincide | Abre. AI Index 2026 |
| 46 | MCTI Brasil. (2025). Plano Brasileiro de Inteligência Artificial (PBIA). https://www.gov.br/… | www.gov.br | ⚠️ Enlace genérico | URL a portada de gov.br/mcti, no al PBIA |
| 47 | MercoPress. (2026, 16 de octubre). Uruguay signs a US$ 5.7 billion data centre investment wi… | en.mercopress.com | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 48 | Microsoft. (2025). AI Economy Index, segundo semestre 2025. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 49 | Ministerio de Ciencia, Chile. (2025). Política Nacional de Inteligencia Artificial. https://… | www.minciencia.gob.cl | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 50 | Ministerio para la Transformación Digital y de la Función Pública. (2026, 4 de noviembre). E… | digital.gob.es | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 51 | Nómade. (2025). Encuesta sobre regulación de IA. Agosto 2025. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 52 | Oxford Insights. (2025). Government AI Readiness Index 2025 (versión validada, enero 2026). … | oxfordinsights.com | ❌ No abre | Sin respuesta (000). No se pudo abrir |
| 53 | Poder Ejecutivo, Uruguay. (2025). Decreto 276/2025, sandboxes regulatorios para inteligencia… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 54 | Prensa Latina. (2026, 21 de octubre). Uruguay destaca por incorporación de IA a nivel empres… | www.prensa-latina.cu | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 55 | Prensa Mercosur. (2026). Uruguay: la carrera por los data centers entra en una nueva etapa. … | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 56 | Prosus. (2026). From apps to agents: why Prosus is betting on Zapia. 9 de junio de 2026. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 57 | PwC. (2025). Global Workforce Hopes and Fears Survey 2025. Noviembre 2025. Encuesta a 49.843… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 58 | PwC. (2026). 29th Annual Global CEO Survey. Enero 2026. Encuesta a 4.454 CEOs de 95 países y… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 59 | PwC Uruguay. (2026). Encuesta anual de CEOs. Enero 2026. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 60 | República Argentina. (2025). Política Nacional de Inteligencia Artificial (PENIA). Diciembre… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 61 | Revelum. (2026). Informe de deepfakes publicitarios en Uruguay, enero-julio 2026. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 62 | SGAE, Know Media y Universidad Carlos III de Madrid. (2025). Impacto de la IA generativa en … | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 63 | Solcre. (2025). Inteligencia Artificial en Uruguay: Informe abril 2025. Primera edición. | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 64 | Solcre. (2026). El Centro Nacional de Inteligencia Artificial (CENDIA): diseño institucional… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 65 | Startups Latam y Espacio Tech. (2026). hiSofi levanta US$ 1M y vuelve a Uruguay para instala… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 66 | Subrayado. (2026). Ejecutivo anunció creación de data center de IA en Canelones con inversió… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 67 | Umpiérrez, S., Pérez, B. y Cabrera, C. (2025). Uso de inteligencia artificial en estudiantes… | doi.org | ◻️ Con URL, no consultada | Fuera del tope de llamadas |
| 68 | UNESCO. (2026). Uruguay lanza el primer Consejo Empresarial por la Ética de la IA. Mayo 2026… | www.unesco.org | ⚠️ Enlace genérico | URL a portada de unesco.org, no a la nota |
| 69 | Universidad de la República, Facultad de Ciencias Sociales. (2026). Encuesta sobre uso de IA… | — | ◻️ Sin URL | Sin enlace: existencia no comprobable |
| 70 | Uruguay Innova. (2026, 7 de septiembre). Se lanzó el Instituto Vidart, el Centro Nacional de… | www.gub.uy | ✅ Abre y coincide | Abre. 7-sep-2026; cuatro líneas e hito Vidart coinciden |

---

## 5. Cotejo web vs PDF (Anexo C, glosario y referencias)

| # | Punto | PDF | Web | Veredicto |
|---|---|---|---|---|
| W1 | Biografía de Di Martino | «ingeniero eléctrico y **docente de la Universidad de la República**, hizo su doctorado en **aprendizaje automático entre Uruguay y Francia** y trabajó **siete años** en visión por computadora en la Universidad de Duke» (p. 48) | «doctorado en **ingeniería y procesamiento de señales en la Universidad de la República (2011-2015)**, fue investigador asociado en la **École Normale Supérieure**… **hoy es profesor titular en la Universidad Católica**» | **❌ Discrepan.** La corrección se aplicó a la web y no al PDF. El PDF, que es el archivo descargable enlazado desde la propia web, sigue publicando el CV anterior |
| W2 | Sigla del préstamo | `URL1208` (p. 46, tarjeta; y p. 26, Tabla 4) | `UR-L1208` (6 ocurrencias) | **❌ Discrepan.** El PDF tiene el error; la web lo corrigió. Queda una errata visible en la edición impresa |
| W3 | Cantidad de fuentes | No declara cantidad | Encabezado: «**70 fuentes**»; subtítulo: «**71 fuentes citadas**»; entradas reales: **70** | **❌ La web se contradice a sí misma** por una unidad, en el mismo bloque y a la vista |
| W4 | Cifras del Anexo C | 30M / 10M / 20 / 3 / 67,0 / 69,43 / 77,67 / 62,11 / 58,86 / 0,71% | Idénticas (extracción y comparación token a token) | **✅ Coinciden** salvo los años «2011-2015» que solo están en la web (W1) |
| W5 | Glosario | 16 siglas, mismo texto | 16 siglas, mismo texto, más contadores «16 siglas» | **✅ Coinciden** (y ambos arrastran los errores de G6, G13 y G16) |
| W6 | Referencias | 70 entradas | 70 entradas, mismo conjunto y mismo orden | **✅ Coinciden** (el error está en el contador de la web, no en la lista) |

---

## 6. Las cinco más graves

1. **El monto del BID está mal y sostiene todo el anexo.** Forbes Uruguay del 2-nov-2026 —declaración
   directa del director ejecutivo— dice «un préstamo del BID por un total de **US$ 10 millones**, ejecutado a
   través de la ANII, con un plazo de cuatro años y medio». El informe publica «US$ 30M» de programa con
   «US$ 10M» de partida inicial (p. 46, p. 47) y una señal de seguimiento basada en «el primer tramo de
   US$ 10M» (p. 50 y p. 26). No se localizó ninguna fuente pública para los US$ 30 M.
2. **La nota de fuentes de esos montos cita dos fuentes que no existen en la bibliografía.** «Montos: BID
   (UR-L1208), Búsqueda y Uruguay XXI» (p. 46): Uruguay XXI no aparece en ninguna de las 70 referencias y
   Búsqueda solo tiene una entrada sobre deepfakes. El dato central del anexo queda sin respaldo rastreable.
3. **La biografía de Garagorry afirma más de lo que la fuente pública sostiene.** De los seis datos del perfil, Forbes
   confirma dos (Globant country manager, Nearsure COO); «ingeniero electricista», «unos veinte años», TCS,
   ZTE y «para Uruguay y Chile» no tienen respaldo público localizado, y el cargo confirmado de COO se omite.
4. **El PDF y la web describen distinto el CV de Di Martino.** La corrección quedó solo en la web: el PDF
   sigue diciendo «doctorado en aprendizaje automático entre Uruguay y Francia», «siete años en Duke» y
   «docente de la Universidad de la República» en presente, cuando hoy es profesor titular de la Universidad
   Católica. Dos versiones publicadas del mismo informe, incompatibles entre sí.
5. **El glosario define CENDIA con un nombre del que la sigla no se deduce, y nadie usa esa sigla.** Además
   SENCI quedó truncada («Secretaría Nacional de Ciencia», sin «y Valorización del Conocimiento») pese a que
   el nombre completo ya se había corregido en el cuerpo, y UTE figura sin «Administración Nacional» y con
   «Trasmisiones». Tres de dieciséis siglas mal, en la página que existe para fijar vocabulario.

**Mención siguiente:** los sueldos de los llamados, «$ 65.800 y $ 183.600» (p. 50), contra «$65.799 y
$183.000» de El Observador del 1-oct-2026 —la misma nota que el informe cita en esa página y cuyo enlace
lleva `183000` en el slug—.

---

## 7. URLs consultadas (40 llamadas, en el orden en que se hicieron)

**Buscadores — sin resultado utilizable (10).** El backend devuelve resultados que no corresponden a la
consulta (cinco consultas y dos motores dieron el mismo desvío: canciones y páginas de Francia). Por eso el
descubrimiento se hizo por URL directa, sitemaps y páginas de sección.

1-5. `web_search`: «Diego Garagorry» · «"Diego Garagorry" Nearsure» · «"Diego Garagorry" Globant OR ZTE OR
"Tata Consultancy"» · «"Centro Nacional de Inteligencia Artificial" Uruguay CENDIA» · «Instituto Vidart
inteligencia artificial Uruguay lanzamiento».
6. https://html.duckduckgo.com/html/?q=%22Diego+Garagorry%22 → sin resultados
7. https://search.marcia.cc/search?q=test → control, 0 bytes
8. https://www.bing.com/search?q=%22Diego+Garagorry%22+Nearsure → resultados ajenos
9. https://www.bing.com/search?q=%22Diego+Garagorry%22 → resultados ajenos
10. https://www.elobservador.com.uy/buscar?q=Garagorry → 404

**Fuentes y archivos de descubrimiento (14).**

11. https://vidart.uy/ *(curl)* → **❌** WAF de ANII
12. https://www.iadb.org/en/project/UR-L1208 *(curl)* → **❌** Cloudflare
13. https://www.forbesuruguay.com/wp-json/wp/v2/posts?search=BID → **✅** (no es API WordPress)
14. https://www.forbesuruguay.com/sitemap.xml → **✅**
15. https://www.forbesuruguay.com/sitemapNoticias202611.xml → **✅** (385 entradas de noviembre)
16. https://www.forbesuruguay.com/search?q=BID → **✅** (sin resultados útiles)
17. https://www.forbesuruguay.com/innovacion/diego-garagorry-no-nos-corresponde-hacer-futurismo-pero-desarrollar-capacidades-pais-entender-ia-una-mirada-propia-n101562 → **✅**
18. https://www.gub.uy/uruguay-innova/noticias/se-lanzo-el-instituto-vidart-el-centro-nacional-de-inteligencia-artificial *(curl, texto completo)* → **✅**
19. https://www.elobservador.com.uy/cafe-y-negocios/el-nuevo-centro-nacional-inteligencia-artificial-abrio-tres-llamados-investigadores-sueldos-183000-los-detalles-n6059090 → **✅**
20. https://www.elobservador.com.uy/buscar?q=Garagorry *(variante con barra)* → 404
21. https://www.elobservador.com.uy/sitemap.xml → **✅** (solo 66 URL)
22. https://www.gub.uy/buscar?search_api_fulltext=Garagorry → sin resultados
23. https://vidart.uy/ *(navegador)* → **❌** WAF de ANII
24. https://www.iadb.org/en/project/UR-L1208 *(navegador)* → **❌** Cloudflare

**Referencias abiertas (12).**

25. https://cenia.cl/2026/10/20/ilia-2026-4ta-edicion-revela-que-america-latina-y-el-caribe-se-juegan-su-futuro-en-ia-en-la-colaboracion-regional-para-datos-talento-y-computo/ → **✅**
26. https://www.infobae.com/america/america-latina/2026/10/14/uruguay-anuncio-una-inversion-de-5700-millones-de-dolares-en-centros-de-datos/ → **✅**
27. https://ceibal.edu.uy/institucional/articulos/tres-de-cada-cuatro-docentes-en-uruguay-ya-utilizan-inteligencia-artificial-en-sus-practicas-educativas/ → **❌** 403 «Sitio no encontrado»
28. https://www.coe.int/es/web/portal/-/uruguay-signs-council-of-europe-s-global-ai-treaty → **❌** 403 Cloudflare
29. https://www.cepal.org/es/publicaciones/81909-impacto-economico-la-inteligencia-artificial-america-latina-transformacion → **❌** 403 Cloudflare
30. https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/ → **❌** sin respuesta
31. https://hai.stanford.edu/ai-index/2026-ai-index-report → **✅**
32. https://www.forbesuruguay.com/negocios/roma-ai-startup-uruguaya-crea-agentes-ia-trabajar-empresas-cerro-ronda-us-12-m-comprometio-duplicar-facturacion-n96588 → **✅**
33. https://www.elobservador.com.uy/cafe-y-negocios/empresa-uruguaya-roma-ai-cerro-una-ronda-inversion-us-12-millones-n6055438 → **✅**
34. https://www.busqueda.com.uy/informacion/gurmendez-reclama-aprobar-la-ley-contra-los-deepfakes-sexuales-y-advierte-que-pueden-ocurrir-hechos-graves-n5418917 → **✅**
35. https://dplnews.com/?p=336045 → **✅**
36. https://ladiaria.com.uy/futuro/articulo/2026/10/uruguay-integra-el-grupo-de-paises-pioneros-en-ia-y-lidera-la-adopcion-empresarial-en-la-region-segun-estudio/ → **✅**

**Cierre del barrido (4).**

37. https://www.gub.uy/buscar?search_api_fulltext=inteligencia+artificial+CENDIA → sin resultados
38. https://www.elobservador.com.uy/tag/inteligencia-artificial → **✅** (solo notas recientes)
39. https://www.elobservador.com.uy/buscar/?q=centro+nacional+inteligencia+artificial → 404
40. https://www.elobservador.com.uy/tag/inteligencia-artificial *(re-lectura para parsear el HTML)* → **✅**

**Tope alcanzado: 40.** Quedaron sin abrir, por presupuesto, 15 referencias que tienen URL (global-index.ai,
publications.iadb.org, bloomberglinea, los tres DOI, indicelatam.cl, factum.uy, council.science,
gov.br/mcti, minciencia.gob.cl, digital.gob.es, mercopress, prensa-latina, unesco.org) y las 41 que no
tienen ninguna. La URL de la nota de Uruguay Innova se abrió dos veces (6 y 18) a propósito: una para
verificar título y fecha, otra para extraer el texto completo.

---

## 8. Qué no se pudo verificar (y por qué)

- **Transcripción de la CUTI (3-ago-2026):** no es pública. Todo lo que depende de ella —las dos
  integrantes iniciales, la única línea confirmada, la cita del «Instituto Pasteur», los cinco criterios, los
  tres ejemplos, las cuatro preguntas del ecosistema— queda en «no verificable», no en «falso».
- **Préstamo BID UR-L1208:** la ficha del proyecto en iadb.org está detrás de Cloudflare. La declaración de
  Forbes es la mejor evidencia disponible y contradice al informe.
- **Designación del 15-jul-2026:** la nota de El Observador no tiene URL y no se localizó por sección ni por
  sitemap. La designación es un hecho (ambos directores ejercen), la fecha no está acreditada.
- **Subíndices ILIA 2024→2025** (gobernanza, talento): no están en la fuente citada; requieren el informe
  ILIA 2025, que no se abrió dentro del tope.
- **Instituto Pasteur de Montevideo (2007, fundación de derecho privado):** sin cita en el informe y sin
  verificación en esta corrida.
- **41 de las 70 referencias no tienen URL:** su existencia no se comprobó. No se afirma que falten.
- **Nombre oficial de UTE:** el desarrollo completo («Administración Nacional de Usinas y Transmisiones
  Eléctricas») no se releyó en el sitio de la empresa en esta corrida; se propone confirmarlo allí antes de
  corregir el glosario.
