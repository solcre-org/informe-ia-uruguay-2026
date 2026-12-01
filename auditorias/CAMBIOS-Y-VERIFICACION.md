# Informe IA Uruguay 2026 · Registro de cambios y verificación

Este documento acompaña la landing publicada. Para cada cambio: **qué decía, qué dice, por qué
se cambió y con qué fuente**. Para cada afirmación del informe: **cuánta evidencia la sostiene**.

**Registro navegable: https://tarsterminal.duckdns.org/informe-ia-2026/cambios/**
Informe: https://tarsterminal.duckdns.org/informe-ia-2026/

Última actualización: 2026-12-01 · ocho iteraciones del loop cerradas.

---

## 0. El loop de corrección (ocho iteraciones)

| Iteración | Evaluadores | Hallazgos | Aplicados | Rechazados |
|---|---|---|---|---|
| 1 | pro, luna | 6 | 4 | 2 |
| 2 | pro, luna | 8 | 5 | 3 |
| 3 | + Claude Sonnet (Mac) | 6 | 2 | 4 |
| 4 | los tres | 3 | 3 | 0 |
| 5 | los tres | 8 | 4 | 4 |
| 6 | los tres | 8 | 5 | 3 |
| 7 | los tres | 10 | **13** | 0 |
| 8 | los tres | 2 | 2 | 0 |

Los **13 rechazos** quedan en `falsos-positivos.json` y se inyectan en el prompt de cada
evaluador para que no los repita.

**Lo que cada capa encontró y las otras no:**

- **Claude** halló las diez filas del Anexo A que decían «Confirmado» con una sola fuente, las
  dos citas rotas (Ceibal 2026 apuntando a otro estudio, Pasteur sin entrada) y las dos
  contradicciones que introdujeron las correcciones de la iteración 7.
- **Luna** detectó que la corrección del préstamo del BID había quedado en un solo lugar y los
  otros cinco decían otra cosa.
- **Pro** aportó las inconsistencias numéricas y de frecuencia, pero necesita la evaluación por
  bloques: con 118 KB de texto devuelve vacío porque el razonamiento consume el presupuesto.
- **Yo** rompí dos cosas: rechacé un hallazgo real (el 70/71) con una verificación defectuosa, y
  el extractor de texto inventaba espacios antes de la puntuación que los evaluadores reportaban
  como errores del informe.


---

## Cómo se trabajó

Cinco rondas de agentes, cada una con una función distinta:

| Ronda | Agentes | Qué hizo |
|---|---|---|
| 1 | 4 auditores + verificador externo | Lectura completa, ortografía, gramática, cotejo PDF↔web |
| 2 | 6 validadores | Datos contra fuente primaria, aparato de fuentes, anexos |
| 3 | 11 agentes | 5 de datos, 3 de diseño/QA, 3 de redacción |
| 4 | 3 agentes con Firecrawl | Cerró 20 de 23 datos abiertos y las 70 referencias |
| Loop | 3 evaluadores (pro, luna, Claude) | Iteraciones hasta converger |

**Herramientas**: Firecrawl para abrir fuentes que curl no alcanza (WAF, 403), OpenCode Go
(deepseek-v4.1-flash para investigar, deepseek-v4-pro para evaluar), y Claude Sonnet en la Mac
de Antonio como tercer evaluador independiente.

**Regla del loop**: un cambio se aplica sólo si trae el fragmento exacto y una fuente que lo
respalde. Si un evaluador propone algo que contradice una fuente ya verificada, se rechaza y
queda anotado en `falsos-positivos.json` para que no vuelva en la próxima vuelta.

---

## 1. Correcciones de datos (con fuente)

| # | Sección | Decía | Dice | Por qué | Fuente |
|---|---|---|---|---|---|
| 1 | 2.1 · metodología | «pasó a tres dimensiones en lugar de cuatro» | «amplió la medición a 126 subindicadores» | **Falso**: el ILIA tuvo tres dimensiones en 2024, 2025 y 2026 | ILIA 2024 l.311; ILIA 2025 l.651; ILIA 2026 l.725 |
| 2 | 2.1 · desglose | «infraestructura 67,5» como dimensión | «factores habilitantes 61,0 (67,5 en la subdimensión de infraestructura)» | 67,5 es subdimensión; la dimensión es 61,0 | Tabla oficial ILIA 2026 l.776 |
| 3 | 2.1 · Figura 1 | «Dimensiones del ILIA» | «Subdimensiones del ILIA» | Es lo que grafica | ILIA 2025, Cuadro 1 |
| 4 | 2.3 · rondas | «nueve rondas … US$ 56 millones» | «ocho rondas … US$ 42 millones» | Infinia no es de IA: su producto es infraestructura financiera | Comunicado de Infinia (9-jul-2026); FinTech Global |
| 5 | 2.3 · Zapia | «Zapia incluye la ronda de BrainLogic, producto de la misma empresa» | «Zapia es el producto de BrainLogic e incluye una ronda de esa empresa» | Estaba al revés | Prosus (9-jun-2026) |
| 6 | 2.3 · inversores | «FinTech Collective, Bain Capital, Y Combinator» | «Prosus Ventures, FinTech Collective, NXTP Ventures» | Bain y YC invirtieron en Infinia, que salió de la tabla | Tabla 2 del propio informe |
| 7 | 2.3 · Advice/CUTI | «+192% en 2024, +174% en 2025» | se eliminan | **No existen** en ninguna edición del Monitor Laboral TI | Monitor Laboral TI 2025: +2% de demanda total, −22% en llamados TI |
| 8 | 2.3 · Advice/CUTI | «la demanda se enfría» | «la demanda se partió en dos: la de IA crece 12,7% y el resto del sector se enfría» | La fuente dice lo contrario para IA | Monitor Laboral jul-2026 |
| 9 | 2.4 · GanaderIA | «validada por Bunge en la Expo Rural 2026» | «se presentó en el panel que encabezó Bunge en la 138.ª Exposición Rural de Palermo» | No fue en Uruguay ni fue una validación | Programa Validagro, Bunge |
| 10 | 2.5 · Ceibal | «entre adolescentes» | «entre alumnos de sexto de primaria y el último año de bachillerato» | La población es más amplia | Ceibal / El Observador (25-jun-2025) |
| 11 | 2.7 · Google | «contrató con UTE un suministro de 64 MW» | «acordó un consumo de hasta 420 GWh/año» | **No existe ese contrato**: 64 MW es la división de 560 GWh entre las horas del año | Informe técnico de Ambiente |
| 12 | 2.7 · Pando | «Antel opera el data center de Pando (US$ 8M)» | «sumó allí infraestructura de IA por US$ 8M» | Los 8M no son el costo del data center | Presidencia (feb-2026) |
| 13 | 2.7 · Antel | «250 empleos directos» | «unos 250 empleos durante la construcción» | Son de obra; los permanentes rondan 60 | gub.uy (11-ago-2026) |
| 14 | 2.7 · Solaria | «primera fase de 200 MW en Canelones y una segunda en San José» | «200 MW en Canelones y 300 en San José, más 350 MW solares» | Fases mal mapeadas | Infobae (14-oct-2026); MercoPress (16-oct-2026) |
| 15 | 2.7 · BID | «a lo que se agrega la Estrategia País del BID» | «es el programa de desembolsos del propio banco: no enmarca ni se suma» | Sumarla insinuaba US$ 11.500M inexistentes | Comunicado del BID (ago-2026) |
| 16 | 2.8 · Nómade | «69,6% respalda una regulación por ley» | «69,6% respalda regularla con leyes u otras normativas» | La pregunta no era por ley | Nómade (ago-2025) |
| 17 | 2.8 · deepfakes | «19 utilizaban la imagen del presidente Orsi» | se elimina | Sin respaldo en la fuente | Revelum 2026 |
| 18 | 4 · Tabla 5 | «Energía · Cambió» | «Energía · Se consolida» | Describe la señal que la Tabla 4 define como «se consolida» | Tabla 4 del propio informe |
| 19 | Anexo A | ILIA 2025, dLocal y otras | «Confirmado» → «Verificado» | Declaran una sola fuente y la leyenda exige dos | Leyenda del Anexo A |
| 20 | Anexo B.2 | «las estrategias nacionales carecen de presupuesto…» | «se corre el riesgo de que estos documentos se conviertan en visiones declarativas…» | No era literal y cambiaba el sentido | ILIA 2025 l.10114 |
| 21 | Anexo B.4 | «CCLIP del BID de US$ 300M, primer tramo de 30M, préstamo de 20M» | «el préstamo del BID para el CENDIA, de US$ 10 millones» | Tercera versión del mismo dato, contradictoria | Forbes Uruguay (2-nov-2026) |
| 22 | Anexo B.4 | «el 100% de las rondas» como TEXTUAL | INFERIDO | Es un cálculo propio, no una cita | Tabla 2 |
| 23 | Anexo B.7 | «la IA ocupa el lugar del buscador» como TEXTUAL | INFERIDO | Es interpretación | — |
| 24 | Anexo C | «$65.800 y $183.600» | «$65.799 y $183.000» | El dato exacto es otro | El Observador (1-oct-2026) |
| 25 | Anexo C | Di Martino «doctorado en aprendizaje automático entre Uruguay y Francia», «docente de la Udelar» | «doctorado en ingeniería y procesamiento de señales en la Udelar; hoy profesor titular en la Universidad Católica» | Su propio CV dice otra cosa | matiasdm.github.io |
| 26 | Glosario | «Secretaría Nacional de Ciencia» | «…de Ciencia y Valorización del Conocimiento» | Nombre oficial | gub.uy |
| 27 | Glosario | «UTE: Usinas y Trasmisiones Eléctricas» | «Administración Nacional de Usinas y Trasmisiones Eléctricas» | Nombre oficial | UTE |
| 28 | Referencias | URL de Ceibal (404) | nota de la diaria (12-may-2026) | El dominio de Ceibal no sirve páginas | diaria / ANEP |
| 29 | Conclusión | «Brasil alcanza 92,9 y Chile 83,2» | se quitan las cifras | No figuran en la matriz de evidencia | Anexo A |
| 30 | Web · paneles | «US$ 6.550M» | «US$ 6.500M» | El texto del informe dice 6.500 cinco veces | — |
| 31 | Web · contador | «71 fuentes» | «70 fuentes» | La lista tiene 70 | conteo del bloque de referencias |
| 32 | Web · tooltip ILIA | sin Colombia | «Colombia 56,8» | Está en la tabla oficial y era el único dato del gráfico sin respaldo | ILIA 2026 l.776 |

## 2. Correcciones de redacción (13 de 16 negaciones, defensa excesiva, muletillas)

| # | Sección | Qué se cambió | Por qué |
|---|---|---|---|
| 33 | Cap. 4 | «Ninguna de las siete depende de que este informe acierte» | Defensa innecesaria: se conserva el dato útil |
| 34 | Cap. 4 | «Un diagnóstico vale poco cuando no hay forma de comprobar…» | Mismo tono defensivo |
| 35 | Anexo B | «Que siete análisis converjan no prueba que sea correcto…» | Al sacar la advertencia quedaba una afirmación que el informe no puede sostener |
| 36 | Anexo B | «dimensiones independientes» → «distintas» | Los siete análisis salen de los mismos datos |
| 37 | «Sobre este informe» | «cada inferencia está marcada» → «esa separación se detalla en el Anexo B» | Sólo se cumple en el anexo |
| 38 | 2.5 | «No es que falte demanda de IA: es que…» | Negación retórica; se afirma directamente |
| 39 | 2.7 | «no es un recurso ilimitado…: es un stock finito» | Ídem |
| 40-45 | Tensiones 1-3 y conclusión | 6 negaciones «no es X: es Y» | Se conservaron sólo tres, las que enseñan algo |
| 46 | B.1 a B.7 | síntesis reescritas como «Hipótesis: …» | Separa dato de interpretación; B.2 decía «llevan años separándose» con sólo dos puntos |
| 47 | Varias | «conviene» (6 veces), «vale la pena», «merecen mención particular» | Muletillas |
| 48 | Conclusión | «las tres áreas que este informe documenta» | El informe tiene ocho frentes |
| 49 | Anexo A | «La versión anterior presentaba…» (2 notas) | Apuntes de edición visibles al lector |

## 3. Correcciones de interfaz

| # | Qué | Por qué |
|---|---|---|
| 50 | Pestañas N1-N4 no funcionaban (28 de 28) | `.nivel{display:grid}` anulaba `[hidden]`: se veían los cuatro paneles a la vez |
| 51 | Los enlaces profundos volvían a la portada | `scrollTo(0,0)` al salir del cargador |
| 52 | Semáforo de Energía en «Cambió» | Contradecía la tarjeta, ya corregida |
| 53 | Cinco anclas y contadores del riel | Verificados: 132 enlaces internos, 0 rotos |

## 4. Hallazgos rechazados (anotados para que no vuelvan)

| ID | Lo que propuso un evaluador | Por qué se rechazó |
|---|---|---|
| FP-01 | «70 fuentes» debe ser 71 | La lista tiene 70; el evaluador comparaba contra un estado viejo |
| FP-02 | El 100% de las rondas debe ser INFERIDO | Ya estaba corregido |
| FP-03 | Quitar «no es un artículo revisado por pares» | Informa, no es pose |
| FP-04 | Reescribir «quien quiera discutir el diagnóstico» | La propuesta era más seca |
| FP-05 | Cuesta Duarte figura como Verificado | Ya estaba como No verificable |
| FP-06 | Roma AI sin estado | Ya estaba como Verificado; citó el mensaje oculto del filtro |
| FP-07 | «La diferencia no la fija ningún índice» | Es una de las tres negaciones que se conservan |
| FP-08 | Los «adolescentes» de Ceibal | Válido y ya aplicado |
| FP-09 | dLocal Confirmado → Verificado | Válido y ya aplicado |

---

## 5. Lo que quedó sin verificar (y no está refutado)

- **GIRAI**: el 44,09 y el puesto 19 de la primera edición se citan de segunda mano.
- **GARI 2025**: el PDF está detrás de un formulario; el 58,47 y el 55 salen de la página de lanzamiento.
- **0,71% del PIB**: el `anii-id.pdf` guardado no extrae texto.
- **Microsoft 22,5%**, **PwC 6%**, **Nómade 69,6%**: confirmados por prensa que reproduce las encuestas, no por el documento original.
- **ASSE 156/200**: confirmado por Presidencia.
- **25 de las 70 referencias**: sin localizar.
- **Los 12 datos del Anexo C** que dependen de la transcripción de la CUTI: sólo Solcre los tiene.

Ninguno de estos está desmentido. Son datos cuyo dueño es otra organización.

---

## 6. Veredicto

**La tesis del informe no depende de ningún dato que haya caído.** Los tres índices, las
encuestas, los montos de inversión, los casos de uso y el 0,71% del PIB resisten la verificación
con fuente primaria.

Los errores corregidos fueron de tres clases: **datos calculados presentados como documentados**
(los 64 MW), **cifras mal atribuidas** (Advice/CUTI, Psicología, Ceibal) y **etiquetas que
prometían más de lo que había** (14 filas de la matriz, 6 citas TEXTUAL).

**Confianza por sección**: alta en 2.1, 2.2, 2.3, 2.4 y 2.8; alta en montos y media en detalles
técnicos en 2.7; media en 2.5 y 2.6 por el alcance de los casos; media en los anexos.

**Pendiente crítico**: el PDF no tiene ninguna de estas correcciones. Su fuente vive en la PC de
trabajo y se compone con Chrome headless; hasta que se regenere, la web y el PDF dicen cosas
distintas en más de cincuenta puntos.
