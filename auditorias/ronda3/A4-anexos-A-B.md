# A4 · Auditoría de los Anexos A y B (páginas 29–45)

**Informe auditado:** «Inteligencia Artificial en Uruguay 2026» (2.ª edición, Solcre).
**Alcance:** Anexo A, matriz de evidencia (pp. 30–34); Anexo B, análisis en cuatro niveles (pp. 35–45).
**Modo:** solo lectura. No se modificó el informe ni los archivos de origen.
**Corpus local usado:** `ilia2024.txt`, `ilia2025.txt`, `ilia2026.txt`, `girai.txt`, `factum-ia.txt`, `dlocal-4q25.txt` (en `/root/auditoria-informe-ia/fuentes/`) y las páginas 1–28 del cuerpo (`/root/revision-informe-ia/crudo/`).
**Llamadas web:** 14 (6 URLs distintas, detalle al final). No se pudo obtener el GARI 2025: no está en el corpus y el PDF está detrás de un formulario de descarga.

---

## 1. Conteo del Anexo A: la leyenda no se cumple en 14 de las 33 filas «CONFIRMADO»

### 1.1 Verificación del contador

La leyenda (p. 30) define dos estados y deja dos sin definir:

> «Confirmado» = al menos dos fuentes independientes; «Verificado» = contrastado contra fuentes primarias entre agosto y noviembre de 2026.

«Parcialmente confirmado» y «No verificable» **no están definidos** en la leyenda, aunque se usan en cinco y una fila respectivamente. Es un hueco de la propia regla, no un error de aplicación.

El bloque «LA MATRIZ EN NÚMEROS» (p. 34) declara 33 · 15 · 5 · 1. **El contador es correcto**: suman 54 y coinciden con el recuento fila por fila que hice (33 CONFIRMADO, 15 VERIFICADO, 5 PARCIAL, 1 NO VERIFICABLE). El problema no es la aritmética del contador: es qué cuenta como «CONFIRMADO».

### 1.2 Resultado: el «9 de 33» previo se queda corto

El conteo automático anterior dio 9. **Corregido a mano, fila por fila, son 10 las filas que citan una sola fuente**, y 14 si se exige lo que la leyenda exige de verdad (dos fuentes *independientes*). La diferencia con el conteo automático está en que este contó como «múltiple» cualquier celda con un «+», incluidas las que suman dos documentos del mismo emisor o dos versiones del mismo trabajo.

**Nivel 1 — una sola fuente citada (10 filas):**

| # (pág.) | Afirmación | Fuente citada | Por qué falla |
|---|---|---|---|
| 1 (p. 30) | ILIA 2025: Uruguay 3° regional, 62,32 pts | «PDF oficial ILIA 2025» | Una fuente, un documento |
| 2 (p. 30) | Gobernanza: 69,43 → 77,67 | «PDF ILIA 2025, Gráfico 78» | Mismo documento que la fila 1 |
| 4 (p. 30) | Talento humano: 62,11 → 58,86 | «PDF ILIA 2025 (p. 81)» | Una fuente |
| 10 (p. 31) | Renuncia de Mordecki; Zubillaga asume | «Resolución Presidencia S/N/025» | Acto administrativo único |
| 11 (p. 31) | Sin ley marco en la agenda (nov-2026) | «Presidencia/Uruguay Innova (2026)» | Dos dependencias del mismo emisor; además es una afirmación negativa |
| 23 (p. 32) | dLocal US$ 1.094M (+47 %) | «Earnings 4Q25» | Una fuente (primaria, pero una) |
| 30 (p. 32) | Deepfakes: ~4.000 anuncios; 38× | «(Revelum, 2026)» | Informe único de una consultora |
| 31 (p. 32) | UdelaR-FCS: 20 % uso frecuente; 41 % vs 4 % | «FCS-UdelaR (2026)» | Encuesta única |
| 32 (p. 32) | ASSE: 156 nodos, meta 200 | «Presidencia (gub.uy)» | Fuente oficial única |
| 36 (p. 32) | Tryolabs se asocia con Google Cloud | «Tryolabs Newsroom» | Nota de la parte interesada; la propia fila admite que la versión anterior era «no verificable» |

**Nivel 2 — dos citas que no son dos fuentes independientes (4 filas):**

| # | Afirmación | Citas | Problema |
|---|---|---|---|
| 5 (p. 31) | GIRAI: 22° (56,99); 2024: 19° (44,09) | «PDF oficial GIRAI 2026 (p. 81) (Adams et al., 2026); arXiv 2607.14782» | La propia referencia del informe presenta las dos entradas como la misma obra («Global Index on Responsible AI: 2026 report», Adams et al., 2026, con el identificador arXiv en la misma línea bibliográfica). Y el 44,09/19° de 2024 no aparece en el PDF citado: `girai.txt` solo contiene el ranking 2026 (línea 3637: `22 Uruguay Central 56.99`). |
| 6 (p. 31) | GARI 2025: 55° global, 58,47, 3° LATAM | «PDF oficial GARI 2025 (p. 22-23, 67)»; la edición 2024 registraba 62,21/47 | La segunda cita es de **otra edición** y respalda otro dato; para la cifra de 2025 hay una sola fuente |
| 7 (p. 31) | Estrategia Nacional aprobada 21-nov-2024 | «(AGESIC, 2024); gub.uy» | AGESIC y el portal gub.uy son el mismo emisor; no son dos fuentes independientes |
| 28 (p. 32) | 77 % cree que la IA es peligrosa sin regulación | «El Observador + PDF Factum» | El Observador **informa la encuesta de Factum**: no es una verificación independiente, es el mismo dato contado dos veces |

**Nivel 3 — cita múltiple opaca (2 filas):** #9 «Decreto 276/2025: sandboxes» → «3/5 fuentes (Poder Ejecutivo, 2025)»: no dice cuáles son las 3 ni las otras 2, así que no es auditable. #25 «Google: data center ~US$ 850M» → «ambiente.gub.uy + prensa»: «prensa» no identifica ninguna fuente.

**Veredicto:** de 33 filas CONFIRMADO, **10 incumplen por fuente única**, 4 más incumplen por fuentes no independientes y 2 por cita inauditable. Solo 17 de 33 (52 %) cumplen la leyenda tal como está escrita.

---

## 2. Tabla de hallazgos

| # | Afirmación (texto literal + página) | Veredicto | Evidencia (fuente, fecha, enlace) | Análisis | Reemplazo propuesto |
|---|---|---|---|---|---|
| 1 | «El propio ILIA 2025 autocritica su objeto: “las estrategias nacionales carecen de presupuesto, implementación y evaluación, declaraciones sin acción”» — Anexo B, p. 37 (N3, marcado TEXTUAL) | **FALSO — cita inexistente (la más grave)** | ILIA 2025, sección «ii) Estrategias nacionales: entre la declaración y la implementación» (texto en `ilia2025.txt`, l. 10110-10115): «*Si bien nueve países cuentan con estrategias nacionales de IA, solo una minoría ha avanzado en su actualización, considera un presupuesto para su ejecución o establece algún plan de acción… Sin una mayor madurez para la implementación de estas estrategias, se corre el riesgo de que estos documentos se conviertan en visiones declarativas con escasa vinculación presupuestaria, sin indicadores de impacto ni mecanismos de evaluación*». La frase «declaraciones sin acción» no existe en todo el PDF (`grep "sin acción"` = 0 resultados). | Además de no ser literal, cambia la modalidad: el ILIA dice «se corre el riesgo» (hipótesis) y se refiere a que **solo una minoría** de nueve países presupuesta; el anexo lo convierte en hecho categórico sobre «las estrategias nacionales» en general. Es la cita que la ronda anterior detectó y dio por corregida: en esta versión sigue en pie (aquí en la p. 37), con el agravante de que se le atribuye al índice una autocrítica de su propio objeto. | «El ILIA 2025 advierte: “Sin una mayor madurez para la implementación de estas estrategias, se corre el riesgo de que estos documentos se conviertan en visiones declarativas con escasa vinculación presupuestaria, sin indicadores de impacto ni mecanismos de evaluación” (ILIA 2025, sección ii).» Mantener TEXTUAL solo con esa frase y entrecomillado exacto. |
| 2 | «…solo el 25% de las empresas trasladó más del 40% de sus pilotos a producción» — Anexo B, p. 38, «Afirmación central» de B.3 | **IMPRECISO — benchmark global presentado como dato uruguayo** | El propio cuerpo lo desmiente en 2.1: «A nivel global, solo el 25% de las empresas llevó más del 40% de sus pilotos a producción (Deloitte); **no existe un dato equivalente para Uruguay**» (p. 9). N1 del propio bloque lo aclara («Deloitte, prom. global»). | La afirmación central del bloque atribuye a las empresas uruguayas una cifra que es promedio global de Deloitte. Un lector que solo lea el epígrafe concluye que 3 de 4 empresas uruguayas no escalan pilotos, cuando no hay medición local. El error está en el título del bloque, no en N1. | «…y, a nivel global, solo el 25% de las empresas trasladó más del 40% de sus pilotos a producción (Deloitte); para Uruguay no hay dato equivalente.» |
| 3 | Matriz: 33 filas declaradas «CONFIRMADO» bajo la regla «al menos dos fuentes independientes» — p. 30 | **INCUMPLIMIENTO DE LA PROPIA REGLA (14 de 33)** | Detalle en §1.2, verificado contra las fuentes y contra el texto de las páginas 30-32 | La regla no se aplica: 10 filas tienen una sola fuente, 4 suman documentos del mismo emisor o la misma obra, 2 citan de forma inauditable. El «33» del p. 34 queda sin respaldo. | Cambiar la leyenda a tres estados: «CONFIRMADO (2+ fuentes independientes)», «VERIFICADO (fuente primaria única)», «PARCIAL». Reclasificar las 10 filas de una sola fuente como «VERIFICADO · fuente única» y las 4 no independientes igual. Si se mantiene la leyenda, el número honesto es **17 CONFIRMADO**. |
| 4 | «El desplazamiento no es de herramienta sino de puerta de entrada: la IA generativa está ocupando el lugar del buscador» — p. 44 (N2, marcado TEXTUAL) | **MAL MARCADO — es inferencia del propio informe** | Cuerpo, §2.6, p. 18: «El cambio de fondo es de hábito: la IA generativa está ocupando el lugar del buscador como primera puerta de entrada a la información». Es una frase del informe, no de Ceibal ni de Umpiérrez et al. (2025), las fuentes que cita el bloque. | Se etiqueta TEXTUAL una conclusión propia. En un anexo cuyo contrato es «lo textual puede verificarse», esto traslada al dato lo que es interpretación. | Marcar **INFERIDO** y quitar la atribución a (Ceibal, 2026; Umpiérrez et al., 2025). |
| 5 | «I+D 2023: US$ 548M = 0,71% del PIB, el máximo histórico de la serie (0,42% en 2018; 0,62% en 2022), con parte del salto de origen contable (“mejoras en los registros de UTE”)» — p. 41 (N1, TEXTUAL, fuente ANII 2023) | **NO VERIFICABLE con el corpus; N1 sin trazabilidad** | No aparece en el cuerpo (búsqueda de «548», «0,42», «0,62» y «UTE» en pp. 1-28: 0 coincidencias fuera del propio anexo). ANII 2023 no está en `fuentes/`. Lo único verificable: 0,71 % (2023) coincide con el cuerpo y con ILIA 2026 (l. 5549, «Uruguay (0,7%)»). | N1 es la capa que el anexo presenta como «lo verificable». Una cifra nueva, marcada TEXTUAL y con un entrecomillado interno, sin fuente disponible para contrastar. La aritmética sí cierra (850/548 = 1,55; 850/77.000 ≈ 1,1 % del PIB). | Mantener solo lo verificable: «0,71 % del PIB en 2023 (ANII), máximo de la serie», y añadir la referencia completa de ANII 2023 con tabla y página, o retirar el detalle 548M/0,42/0,62. |
| 6 | «LATAM es la peor región del mundo en ese pilar» (p. 36, N2, TEXTUAL) y «donde la región entera está peor que África subsahariana» (p. 37, N3, TEXTUAL) | **NO VERIFICABLE — comparación no atribuible literalmente** | GARI 2025 no está en `fuentes/`; el PDF de Oxford Insights está detrás de formulario y el explorador público no devuelve la ficha por país (14 llamadas web, ver §6). El informe no incluye el GARI en el corpus entregado. | Dos superlativos regionales marcados TEXTUAL sobre una fuente que el auditor no puede abrir. Además los pilares citados en la misma frase (Gobernanza 84,50; Adopción del sector público 83,22; Desarrollo y Difusión 31,19) no se pueden casar con la taxonomía publicada en la web del índice 2025. Puede ser correcto, pero hoy no es auditable. | Añadir la tabla del GARI (región × pilar) como figura, o rebajar ambos enunciados a INFERIDO con la nota «cálculo propio sobre la tabla de promedios regionales del GARI 2025». |
| 7 | «La dimensión gobernanza puntúa documentos e instituciones; talento puntúa stocks humanos y oferta educativa (doctorados, investigadores, currículos)» — p. 37 (N3, TEXTUAL) | **MAL MARCADO — paráfrasis** | ILIA 2025 describe las dimensiones en términos equivalentes pero no con esa frase; no hay oración literal que diga eso (descripción de dimensiones al inicio del informe, `ilia2025.txt` l. 643-655). | Es una paráfrasis correcta pero no literal; en el sistema del anexo eso la convierte en INFERIDO. | Marcar INFERIDO, o citar la definición textual de la dimensión («La tercera contempla elementos institucionales y normativos para la gobernanza responsable y sustentable de la IA en los países», ILIA 2025). |
| 8 | «El propio ILIA…» bloque N1 de B.2: «Matiz indispensable: en el GIRAI la caída es relativa, el puntaje absoluto de Uruguay MEJORÓ +12,9 pts… La caída absoluta de talento (ILIA) no tiene ese matiz» — p. 37 (TEXTUAL) | **MAL MARCADO — contiene interpretación** | 56,99 − 44,09 = 12,90 (aritmética correcta sobre cifras de `girai.txt` l. 3637 y del cuerpo p. 7). La segunda mitad es valoración del redactor. | El dato es literal, el juicio no. La etiqueta TEXTUAL cubre las dos cosas. | Partir el ítem: TEXTUAL para «19° (44,09) → 22° (56,99)»; INFERIDO para el matiz y el +12,9. |
| 9 | «El 100% de las rondas fue liderado por fondos extranjeros o regionales (NL, EE.UU., AR, BE, ES, BR); ninguna por un fondo uruguayo» — p. 40 (N1, TEXTUAL) | **MÁS FUERTE QUE EL CUERPO** | Cuerpo, §2.3, p. 12: «Las rondas de **mayor envergadura** provinieron de fondos internacionales (FinTech Collective, Bain Capital, Y Combinator)». Tabla 2 (pp. 12-13) solo identifica inversor principal en 5 de 9 casos. | El cuerpo no afirma el 100 %; la tabla no permite verificarlo (hiSofi, Foliume, metaBIX y Centinel aparecen sin inversor principal en la Tabla 2) y el cuerpo no asigna nacionalidad a los fondos, de modo que la lista «NL, EE.UU., AR, BE, ES, BR» no es trazable ronda por ronda. | «Las rondas de mayor envergadura fueron lideradas por fondos extranjeros; ninguna ronda identificada fue liderada por un fondo uruguayo» y completar la columna de inversor principal de la Tabla 2. |
| 10 | «Uruguay tiene un sector TI relevante pero acotado y exportador: ~US$ 3.600–3.700M de facturación 2024 (~4,3–4,5% del PIB), ~63% al mercado internacional (CUTI/CPA Ferrere)» — p. 39 (N3, TEXTUAL) | **NO VERIFICABLE — cifra nueva, sin fuente en el corpus** | No aparece en el cuerpo (0 coincidencias en pp. 1-28). CUTI/CPA Ferrere no están en `fuentes/`. | Mismo patrón que el hallazgo 5: una cifra nueva introducida en el anexo y marcada TEXTUAL. | Añadir la referencia (CUTI/CPA Ferrere, año, página) a la bibliografía y al Anexo A, o marcarla INFERIDO/«estimación». |
| 11 | «A jul-2026 el gobierno confirma que no hay proyecto de ley marco en la agenda legislativa» — p. 42 (N1) frente a la afirmación central del mismo bloque: «a noviembre de 2026 no existe un proyecto de ley marco» | **INCONSISTENCIA DE FECHA** | Cuerpo p. 11: «A julio de 2026, el gobierno confirmó…» y, para noviembre, «Hasta esa fecha, este estudio no encontró el ingreso de un proyecto de ley marco». Anexo A, fila 11: «(nov-2026)». | El bloque B.6 se abre con noviembre y su N1 cierra con julio. Las dos cosas pueden ser ciertas, pero el lector no sabe si el dato es de julio o de noviembre. | «A noviembre de 2026 el gobierno no registra un proyecto de ley marco en la agenda legislativa (confirmado en julio de 2026 y sin cambios hasta el cierre).» |
| 12 | «En 2024→2025 los tres líderes caen sincronizados (~2–2,7 pts)» — p. 36 (N2, INFERIDO) | **IMPRECISO** | ILIA 2024: Chile 73,07 · Brasil 69,30 · Uruguay 64,98 (`ilia2024.txt` l. 397-400). ILIA 2025: 70,56 · 67,39 · 62,32. Caídas: −2,51 · **−1,91** · −2,66. | Brasil cae 1,91, fuera del rango declarado. | «(~1,9–2,7 pts)». |
| 13 | «El podio Chile–Brasil–Uruguay es estable en las cuatro ediciones del ILIA (Uruguay: 54,99 → 64,98 → 62,32 → 67,0)» — p. 36 (N2, TEXTUAL) | **IMPRECISO EN LA ETIQUETA** | 54,99 es el puntaje **2023** publicado en la edición 2024; 64,98 es 2024; 62,32 es 2025; 67,0 es 2026. Son cuatro *años*, tres ediciones con serie comparable (`ilia2024.txt` l. 16466). | Los cuatro valores son correctos; la etiqueta «cuatro ediciones» confunde años con ediciones, y el propio cuerpo advierte que 2026 no es comparable (126 subindicadores). | «…estable en las cuatro mediciones anuales (2023-2026)» y aclarar que 2026 no es comparable por cambio metodológico. |
| 14 | «Zapia: seed US$ 7,5M en mar-2025 + extensión US$ 7M de Prosus en mar-2026» — p. 40 (N2) | **CUADRE ARITMÉTICO MENOR** | Cuerpo, Tabla 2 y nota: Zapia 19,3M «incluye la ronda de BrainLogic AI (~US$ 5M)» (p. 13). 7,5 + 7 + 5 = 19,5. | La suma de los componentes excede el total en 0,2M. Probablemente redondeos, pero el anexo presenta los sumandos como exhaustivos. | Añadir «(cifras redondeadas; el total de la tabla es 19,3M)» o usar «~». |
| 15 | «La Ley 18.331/2008 … funciona como precedente y coartada: la protección de datos se usa como sustituto de un marco de IA» — p. 42 (N2, TEXTUAL) | **MAL MARCADO — interpretación** | No hay fuente que diga «coartada»; es la tesis del informe. | El hecho (la ley existe y es el hito) es verificable; «coartada» es analítico. | Marcar INFERIDO. |
| 16 | «AGESIC es una agencia de coordinación dependiente del Ejecutivo: sin iniciativa legislativa y sin competencias sancionatorias sobre IA…» — p. 43 (N3, TEXTUAL) | **MAL MARCADO — descripción normativa sin cita** | El Anexo A (fila 7) respalda que la Estrategia se aprobó por Comité y no por ley; no hay fuente citada para la falta de competencias sancionatorias. | Una afirmación jurídica marcada TEXTUAL sin norma ni artículo. | Citar la norma de creación de AGESIC (Ley 18.719/2010 y modificativas) o marcar INFERIDO. |
| 17 | «No existe norma nacional sobre uso de IA en evaluación: la decisión quedó en manos del consejo de una facultad» — p. 44 (N3, TEXTUAL) | **MAL MARCADO — afirmación negativa sin fuente** | Ninguna fuente citada acredita la ausencia; el bloque cita (Ceibal, 2026; Poder Ejecutivo, 2025). | La ausencia de norma es una inferencia por búsqueda infructuosa, no un texto. En el sistema del anexo corresponde «verificado por búsqueda negativa» o INFERIDO. | «No se identificó norma nacional sobre uso de IA en evaluación (búsqueda a nov-2026)», marcado INFERIDO. |
| 18 | «Dos décadas de cobertura digital educativa (Ceibal desde 2007) hicieron posible la evaluación virtual a escala» — p. 44 (N3, TEXTUAL) | **MAL MARCADO — relación causal inferida** | Hecho verificable: Ceibal 2007 y evaluación virtual. La relación causal es analítica. | Igual que el anterior: se marca TEXTUAL un juicio causal. | Marcar INFERIDO. |
| 19 | «El diagnóstico coloca el conocimiento en el centro; el presupuesto, el hormigón» — p. 41 (N3, INFERIDO, pero entrecomillado como cita) | **USO INDEBIDO DE COMILLAS** | No es cita de nadie: es una frase propia del informe que cierra un ítem sobre el BID. | Entrecomillar una frase propia dentro de un ítem que ya está atribuyendo a una fuente invita a leerla como cita del BID. | Dejar sin comillas o convertirla en fórmula explícitamente propia («en una fórmula: …»). |
| 20 | Fila 5 del Anexo A: «GIRAI: Uruguay 22° (56,99); 1ª ed. 2024: 19° (44,09)» — CONFIRMADO | **FUENTE ÚNICA + DATO 2024 NO TRAZABLE** | `girai.txt` l. 3637 contiene el ranking 2026 (22 / 56.99). El 44,09 y el 19° de 2024 no están en ese archivo ni en el arXiv citado (misma obra). | Se declara CONFIRMADO con dos citas que son un solo documento, y una de las dos cifras no está en ese documento. | Añadir una segunda fuente independiente para el 19°/44,09 (informe GIRAI 2024) y quitar el arXiv como si fuera fuente distinta. |

---

## 3. Cifras N1–N4 por bloque: conformidad con el cuerpo y con la fuente

| Bloque | Cifra del anexo | Cuerpo | Fuente | Veredicto |
|---|---|---|---|---|
| B.1 | 62,32 · 70,56 (Chile) · 67,39 (Brasil) | p. 7 idéntico | ILIA 2025 l. 671-673 | OK |
| B.1 | «tres únicos pioneros (>60)» | p. 7 idéntico | ILIA 2025, p. 21 («Pioneros: … supera los 60 puntos») | OK |
| B.1 | 2,32 y 8,24 pts | — | aritmética 62,32−60 y 70,56−62,32 | OK |
| B.1 | 67,0 · 71,4 · 68,4 · 4,4 | p. 7 idéntico | ILIA 2026 l. 773-776 | OK |
| B.1 | GARI 55° / 58,47 / Brasil 22° / Chile 50° | 55 y 58,47 sí | GARI no disponible | **No verificable** (Brasil 22° y Chile 50° no se pueden contrastar) |
| B.1 | Serie 54,99 → 64,98 → 62,32 → 67,0 | 64,98 y 62,32 en el cuerpo | ILIA 2024 l. 16466 (54,99 = 2023) | OK con salvedad de etiqueta (§2 #13) |
| B.1 | «caen ~2–2,7 pts» | — | ILIA 2024/2025 | **Impreciso** (§2 #12) |
| B.1 | Gobernanza 84,50 · Adopción sector público 83,22 · Desarrollo y Difusión 31,19 | no aparece | GARI no disponible; Anexo A nota p. 34 menciona 31,19 para la versión validada | **No verificable** |
| B.2 | 69,43→77,67 · 62,11→58,86 · +8,24 · −3,25 · +5,19 | p. 7 idéntico (cuadro de dimensiones) | ILIA 2024/2025 | OK |
| B.2 | 19° (44,09) → 22° (56,99) · +12,9 | p. 7 idéntico | `girai.txt` l. 3637 (2026 solo) | OK el 2026; el 44,09/19° no trazable en el corpus |
| B.2 | Chile 66,75 · Uruguay 58,86 · Costa Rica 53,62 | p. 7 | ILIA 2025 l. 3396 | OK |
| B.2 | 13/19 sin habilidades tempranas · 11/19 sin doctorados | no | ILIA 2025 l. 1046-1047 | OK |
| B.2 | 78 % de marcos del Sur Global no vinculantes | no | `girai.txt` l. 569 y 1602 («78% … non-binding») | OK |
| B.2 | 100 pts en educación temprana en IA | no | ILIA 2025, Gráfico 27 (l. 3707: Uruguay 100,0) | OK (aunque siete países tienen 100) |
| B.2 | 0,71 % del PIB (2023) | p. 20 | ANII, vía cuerpo | OK |
| B.3 | 22,5 % · Colombia 22,0 · Chile 20,8 | pp. 4 y 8-9 | Microsoft AI Economy Index (no en corpus) | Consistente con el cuerpo; fuente externa no auditada |
| B.3 | Argentina 19,6 % | **no aparece** | — | **No verificable** |
| B.3 | 6 % vs 30 % (PwC) | pp. 4 y 8-9 | PwC (no en corpus) | Consistente con el cuerpo |
| B.3 | 25 % Deloitte «>40 % de pilotos» | p. 9, con «a nivel global» y «no hay dato para Uruguay» | Deloitte (no en corpus) | **El anexo pierde el «global»** (§2 #2) |
| B.3 | 20 % uso frecuente · 41 % terciaria vs 4 % primaria | p. 17 | UdelaR-FCS | OK |
| B.3 | TI: 3.600–3.700M · 4,3–4,5 % PIB · 63 % exportado | **no aparece** | CUTI/CPA Ferrere (no en corpus) | **No verificable** (§2 #10) |
| B.3 | 56 % de CEOs sin ingresos · 14 % de trabajadores a diario | no | PwC (no en corpus) | **No verificable** |
| B.4 | US$ 56,3M · nueve rondas · seis menores 10,0M | p. 13 idéntico | Tabla 2 | OK |
| B.4 | Zapia+Strike+Infinia 46,3M (~80 %) | — | 19,3+13,5+13,5 = 46,3; 46,3/56,3 = 82 % | OK (82 %, no 80 %) |
| B.4 | Urucap >43M, >23M en 2026 | p. 12 (>43M, ene-2025 a jun-2026) | El Observador, jun-2026 | OK |
| B.4 | Centinel entre los 9, sede Madrid | p. 13 idéntico | Tabla 2 | OK |
| B.4 | ANII matching US$ 250K en hiSofi · matching 1:1 | no aparece | Uruguay Innovation Hub/ANII (no en corpus) | **No verificable** |
| B.4 | OurCrowd Latam Labs: mar-2024, sep-2024, cierre 2026, 2 inversiones | no aparece | — | **No verificable** |
| B.5 | Google >850M · AAP jun-2024 · obras casi terminadas mediados 2026 | p. 20 idéntico | ambiente.gub.uy | OK |
| B.5 | 4 familias, recurso 29-jul-2026 | p. 20: «en julio de 2026, cuatro familias» | La Mañana | OK el hecho; el día exacto no está en el cuerpo |
| B.5 | «~50 empleos permanentes (300–400 en construcción)» | **no aparece** | — | **No verificable** |
| B.5 | Antel 70M · 1T 2027 · 250 empleos | p. 20 idéntico | Subrayado | OK |
| B.5 | BID 5.000M (4.200M; 2.700 + 1.500) | p. 20: 4.200 → 5.000 | BID 2026a | OK en lo esencial; el desglose 2.700+1.500 no está en el cuerpo |
| B.5 | I+D 548M · 0,42 % 2018 · 0,62 % 2022 · «UTE» | **no aparece** | ANII 2023 (no en corpus) | **No verificable** (§2 #5) |
| B.5 | Google 1,1 % del PIB = 1,55× I+D | — | aritmética coherente con 850/548 | OK si se acepta 548M |
| B.5 | ALC 0,31 % · Brasil 1,19 % | no | ILIA 2026 l. 907 y 5548-5549 | OK |
| B.5 | Israel 6,35 · Corea 4,96 · EE.UU. 3,45 | no | no identificada | **No verificable** |
| B.5 | 2.240 CPU / >100K GPU · Microsoft 400.000 | p. 20: «2.240 núcleos de CPU y más de 100.000 núcleos de GPU»; «US$ 400.000» | cuerpo | OK (se pierde «núcleos») |
| B.5 | 5 instituciones >80 % · Udelar 50 % · INIA 11 % · IM 8 % · Ceibal 6 % · ANII 5 % · 10 empresas 52 % | **no aparece** | ANII 2023 (no en corpus) | **No verificable** |
| B.6 | 77 % Factum · 69,6 % Nómade | pp. 4 y 22 | `factum-ia.txt` l. 329-351 (77 % exacto) | OK (Nómade no auditada) |
| B.6 | Decreto 276/2025 del 2-dic-2025 | p. 10: «En diciembre de 2025 entró en vigor» | Referencias del informe: «2 de diciembre de 2025» | OK |
| B.6 | «A jul-2026 …» | p. 11 idéntico | Presidencia | **Inconsistente con nov-2026** (§2 #11) |
| B.6 | Carpeta 1007/2025, aprobada en Diputados, postergada en Senado | p. 11 (13-may-2026) | Búsqueda, Montevideo Portal | OK |
| B.6 | «18+ meses» entre estrategia y ausencia de ley | — | nov-2024 → nov-2026 = 24 meses | Correcto pero infravalorado |
| B.7 | Ceibal 25 % / 12 % · ~30 % dudas · ~60 % algo · >6.500 alumnos | p. 18 idéntico | Ceibal 2025 (una sola fuente, declarado) | OK |
| B.7 | Factum 64 / 88 / 63 / 30 | p. 18 idéntico | `factum-ia.txt` l. 96-140 | OK |
| B.7 | Psicología 11,9 → 48,3 · «muy bueno» 20,2 → 26,5 | p. 18 idéntico | El Observador/Búsqueda/Infobae | OK |
| B.7 | 20 preguntas, <3 min, docentes 4-5 min | p. 19 idéntico | idem | OK |
| B.7 | «tres de cada cuatro docentes … para preparar clases» | p. 15: «tres de cada cuatro docentes … ya utilizan IA» (sin «para preparar clases») | Ceibal 2026 | **Extensión no respaldada** por el cuerpo |

**Resumen numérico:** de las cifras de N1 contrastables, las de B.1, B.2, B.4 y B.7 cuadran con el cuerpo y con la fuente. Los problemas se concentran en tres lugares: **(a)** B.3 pierde el alcance global de la cifra de Deloitte; **(b)** B.5 y B.3 introducen cifras nuevas (548M, 0,42/0,62 %, 3.600-3.700M, 50 empleos, Israel/Corea/EE.UU., 5 instituciones >80 %) que no están en el cuerpo ni en el corpus; **(c)** B.6 mezcla julio y noviembre como fecha de corte.

---

## 4. N4 (modelos mentales): ningún N4 se presenta como hecho

Revisados los 32 ítems de N4 de los siete bloques (4 + 5 + 4 + 4 + 5 + 6 + 4), **todos llevan la etiqueta INFERIDO** y el pie «Fuente: Elaboración propia», y la figura de apertura (p. 36) declara el nivel 4 como «INFERIDO · interpretación analítica, no dato de fuente». **No hay ningún N4 redactado como hecho.**

Tres observaciones menores, no incumplimientos:

- **B.1 N4** y **B.5 N4** usan el presente asertivo dentro de frases que son tesis («Un data center es territorio alquilado a un cómputo que pertenece a otro»). La etiqueta las cubre, pero el registro las hace leer como definición.
- **B.7 N4** («Los indicadores de exposición ocupacional ubican a educación entre los sectores de menor riesgo de automatización») contiene una **afirmación empírica sin fuente** dentro de un ítem inferido. No se presenta como hecho del informe, pero tampoco está respaldada: conviene citarla o reformularla.
- **B.2 N4** («Se comunica lo que mejora y se silencia lo que retrocede») atribuye una intención comunicativa a actores no identificados. Está marcada INFERIDO, pero es el ítem más expuesto a leerse como acusación.

---

## 5. Las cinco más graves

1. **La cita del ILIA 2025 en la p. 37 no existe** («las estrategias nacionales carecen de presupuesto, implementación y evaluación, declaraciones sin acción»). El original dice «se corre el riesgo de que estos documentos se conviertan en visiones declarativas con escasa vinculación presupuestaria, sin indicadores de impacto ni mecanismos de evaluación» y se refiere a que solo una minoría de nueve países presupuesta. Es la misma cita que la ronda anterior dio por corregida: **el arreglo no llegó a este pasaje**.
2. **La afirmación central de B.3 atribuye a Uruguay el 25 % de Deloitte, que es promedio global.** El propio cuerpo dice que «no existe un dato equivalente para Uruguay». Es el error que más cambia la lectura de un bloque entero.
3. **El «CONFIRMADO» del Anexo A no cumple su propia definición en 14 de 33 filas** (10 de fuente única, 4 de fuentes no independientes, 2 con cita inauditable). El titular «33 confirmadas» sobre una matriz cuya regla es «dos fuentes independientes» no se sostiene: el número defendible es 17.
4. **Marcar TEXTUAL lo que es inferencia propia** (p. 44: «la IA está ocupando el lugar del buscador»; p. 37: la paráfrasis de qué mide cada dimensión; p. 42: la ley de datos como «coartada»). El anexo se vende por la distinción TEXTUAL/INFERIDO; cada etiqueta mal puesta erosiona el contrato completo.
5. **Cifras nuevas en N1 sin trazabilidad** (p. 41: I+D US$ 548M, 0,42 %/0,62 %, «mejoras en los registros de UTE»; p. 39: 3.600-3.700M del sector TI). N1 es la capa «verificable» y estas cifras no están ni en el cuerpo ni en ninguna fuente del corpus.

---

## 6. Llamadas web (14) y URLs

| # | URL / consulta | Resultado |
|---|---|---|
| 1 | `web_search`: «Government AI Readiness Index 2025 Uruguay 58.47 55» | Resultados irrelevantes (buscador devolvió páginas genéricas sobre «government») |
| 2 | `web_search`: «"58.47" Uruguay GARI 2025» | Irrelevante |
| 3 | `https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/` | Página oficial; confirma 195 gobiernos y el cambio de metodología 2025, pero **no expone la ficha por país** sin el formulario |
| 4 | `https://oxfordinsights.com/wp-content/uploads/2025/12/GAIRI-2025.pdf` | 404 |
| 5 | `https://oxfordinsights.com/wp-content/uploads/2025/12/Government-AI-Readiness-Index-2025.pdf` | 404 |
| 6-10 | Sesión de navegador sobre la misma página del GARI (5 llamadas) | El explorador por país no devuelve datos (todas las celdas «–»); la sesión compartida fue secuestrada por otro proceso y derivó a URLs ajenas (ver abajo) |
| 11-14 | Sesión aislada `anexosab` sobre la misma página (4 llamadas) | Sin ficha por país; sin enlace directo al PDF (solo un PDF de política de privacidad en el HTML) |

**URLs no buscadas que aparecieron por interferencia de la pestaña compartida** (se registran por transparencia, no aportaron evidencia): `https://tarsterminal.duckdns.org/informe-ia-2026/` (versión web del propio informe), `https://www.mojeek.com/search?q=...`, `https://www.iadb.org/en/project/UR-L1208` (bloqueado por Cloudflare).

**Conclusión sobre el GARI:** no se pudo verificar ninguna cifra del GARI 2025. No es un hallazgo contra el informe —el Anexo A incluye una nota de versión (p. 34) que distingue la versión de dic-2025 de la validada de ene-2026, lo que indica que el dato se trabajó—, pero sí es un límite de esta auditoría: las filas 6 del Anexo A y los ítems GARI de B.1 quedan como **no verificables**, no como correctos.

---

## 7. Límites de esta auditoría

- **No se modificó nada**, según la regla de la ronda.
- Se verificaron contra fuente primaria local: ILIA 2024, ILIA 2025, ILIA 2026, GIRAI 2026, Factum y el earnings de dLocal.
- **No se pudieron verificar** (fuente no incluida en `fuentes/` y sin acceso web fiable): GARI 2025, PwC Uruguay/global, Deloitte, Microsoft AI Economy Index, CEPE/UTDT, Nómade, Revelum, ANII 2023, CUTI/CPA Ferrere, BID 2026a, La Mañana, El Observador, Búsqueda, Subrayado, UNESCO. Las afirmaciones que dependen de ellas se marcan «no verificable», no «falso».
- Las citas de prensa del Anexo B (p. 41 «la obra estaba prácticamente terminada»; p. 42 «yendo y viniendo»; p. 40 «rondas más grandes»; p. 43 «probar sin frenar»; p. 38 «mayoritariamente ocasional») **no se pudieron contrastar**: no están en el corpus y no hay copia de esos artículos. Quedan pendientes, no aprobadas.
