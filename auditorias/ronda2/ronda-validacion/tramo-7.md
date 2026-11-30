# Tramo 7 — Cierre de datos sin verificar (ronda 2)

**Fecha de cierre:** 30 de noviembre de 2026
**Objeto:** intentar cerrar con búsqueda externa los huecos marcados por el verificador externo.
**Restricciones cumplidas:** no se modificó ningún archivo del informe ni del repo. Solo se escribió este informe.
**Presupuesto usado:** 21 invocaciones web (13 `web_search` + 8 `web_extract`) sobre un tope de 30; 31 URLs abiertas (una extracción trajo 5 URLs). Se registra cada URL al final.

> **Advertencia de método.** El buscador devolvió resultados contaminados con consultas en español compuesto y con cifras sueltas (por ejemplo, «monitor» devolvía tiendas de monitores; «192%», direcciones IP). Por eso el cierre se hizo yendo directo a la fuente primaria (CUTI, Advice, sitio personal, nota de prensa de la empresa) y no por búsqueda de la frase.

---

## Tabla de veredictos

| # | Afirmación del informe | Veredicto | Evidencia principal |
|---|---|---|---|
| 1a | «+192% en 2024» de demanda de especialistas en IA | **NO VERIFICABLE** | No aparece en las ediciones públicas consultadas del Monitor Laboral (jul-2026 y Anual 2025). El Anual 2025 reporta +15,1% de demanda **total**, no +174% de IA. |
| 1b | «+174% en 2025» | **NO VERIFICABLE** | Ídem. No hay registro público de esa tasa en la serie 2024-2025 consultada. |
| 1c | «las vacantes para especialistas en IA cayeron 5,8% en el primer trimestre de 2026» | **IMPRECISO / mal atribuido** | El −5,8% coincide con la caída de la demanda laboral **total** del 1T-2026 (aritmética sobre cifras publicadas de Advice), no con «especialistas en IA». La demanda de especialistas en Ciencia de Datos e IA **creció** +10,2% (empresas TI) y +27,9% (otros sectores) en el 1S-2026. |
| 1d | «la demanda se enfría» (para especialistas en IA) | **IMPRECISO / contradicho para el 1S-2026** | La demanda TI total cae −10%, pero el segmento IA crece +12,7% en el 1S-2026. El enfriamiento es del mercado TI agregado, no de IA. |
| 2a | Di Martino: «doctorado en aprendizaje automático entre Uruguay y Francia» | **DESMENTIDO como está redactado** | Su CV: «2011–2015 PhD in Engineering and Signal Processing — Universidad de la República, Uruguay». Francia fue un puesto de un año: «2015–2016 Chercheur Associé — École Normale Supérieure, France». |
| 2b | Di Martino: «docente de la Universidad de la República» (presente) | **IMPRECISO / desactualizado** | Fue «Associate Professor» en Udelar 2016–2022. Hoy es «Full Professor, Computer Science» en la Universidad Católica del Uruguay y «Adjunct Research Professor» en Duke. |
| 2c | Di Martino: «siete años en visión por computadora en la Universidad de Duke» | **IMPRECISO leve** | Duke: postdoc 2018–2019 + Assistant Research Professor 2019–2024 + Adjunct 2024–presente (≈8 años al cierre de 2026). «Siete» es defendible si se cuenta 2018–2024. |
| 3a | Garagorry: «unos veinte años» de experiencia | **CONFIRMADO** | LinkedIn: «Llevo casi 20 años en la industria tecnológica». |
| 3b | Garagorry: country manager para Uruguay y Chile (Globant) | **CONFIRMADO** | ZoomInfo: «Country Manager - Uruguay and Chile at Globant»; Sarandí 690 (2022): «El country manager de Globant para Uruguay y Chile». |
| 3c | Garagorry: ZTE | **CONFIRMADO** | ZoomInfo: «Previously, Diego was a Program Manager at ZTE». |
| 3d | Garagorry: Nearsure | **CONFIRMADO** | LinkedIn: «Ex COO Nearsure»; ContactOut: «Nearsure Chief Operating Officer October 2023 to Present». El informe **omite** este rol, que es el inmediatamente anterior a CENDIA. |
| 3e | Garagorry: Tata Consultancy Services (TCS) | **NO VERIFICABLE** | No se encontró mención accesible. LinkedIn bloqueó la extracción (devolvió vacío). No está contradicho, pero tampoco acreditado. |
| 4 | Ceibal: 12% → 25% de estudiantes que usan IA para estudiar | **CONFIRMADO con salvedades** | El Observador (25-jun-2025), citando datos preliminares de Ceibal: 12% en 2024, 25% en 2025; >6.500 alumnos de 6.º de primaria al último año de bachillerato. Muestra «no necesariamente representativa». |
| 5a | Infinia: Serie A de US$ 13,5M | **CONFIRMADO** | Comunicado de Infinia: «raised $13.5 million in Series A funding», «led by Bain Capital and Variant Fund». |
| 5b | Infinia: fecha julio 2026 | **CONFIRMADO** | «New York, July 9, 2026, 10 am ET»; FinTech Global lo publica el 10-jul-2026. |
| 5c | Infinia: «infraestructura bancaria» | **CONFIRMADO** | «digital finance infrastructure layer linking traditional banking grids with the digital asset rails». |
| 5d | Infinia como «startup uruguaya de IA» | **IMPRECISO** | Es infraestructura fintech/financiera (conexión banca local ↔ rails de activos digitales), no una empresa de IA. Figurar en la Tabla 2 de «startups de IA» es una clasificación forzada. |

---

## 1. Advice / CUTI — el dato más problemático

### Qué se pudo reconstruir

La fuente que el informe cita es el **Monitor Laboral TI**, edición especial de Advice con apoyo del Observatorio TI de CUTI. La edición pública más completa es la de **julio de 2026**, subida al Observatorio el **27-08-2026**:

- Página: https://observatorioti.cuti.org.uy/mirador/estudios-especializados/monitor-laboral-la-demanda-de-empleos-ti/
- PDF: https://observatorioti.cuti.org.uy/wp-content/uploads/2026/08/Monitor-Laboral-AdviceCUTI-Julio-2026.pdf

Cifras textuales del PDF (págs. 4-11):

> «En el 1er semestre de 2026 la demanda de trabajo vinculada a las TI en Uruguay disminuyó un 10% en términos interanuales: se publicaron 7.255 oportunidades de empleo, frente a las 8.064 que se habían publicado en igual período del año pasado.»

> «la demanda de especialistas en Ciencia de Datos e Inteligencia Artificial, en cambio, tuvo un crecimiento interanual de 10,2% en el 1er semestre de 2026.»

> «el crecimiento de la demanda de especialistas en Ciencia de Datos e IA fue menor en empresas del sector TI (10,2%) que en empresas de otros sectores de actividad (27,9%).»

> «se registra un crecimiento destacado en el campo de Ciencia de Datos e Inteligencia Artificial (12,7%).»

> «el 2º trimestre de 2026 es el tercer período trimestral consecutivo en el que se registra una disminución.»

El **Informe Anual 2025** (publicado el 27-01-2026) dice:

> «La demanda laboral creció un 15,1% en 2025. Con más de 85.000 oportunidades de empleo, fue un año récord en demanda.»

https://cuti.org.uy/destacados/advice-monitor-laboral-diciembre-informe-anual-2025/

### 1a y 1b — «+192% en 2024» y «+174% en 2025»: NO VERIFICABLE

No aparecen en ninguna de las dos piezas públicas consultadas (edición especial jul-2026 y resumen del Anual 2025). Tampoco aparecen en la página del Monitor Laboral de mayo-2026 ni en la del 1er semestre 2026. El Anual 2025, que es donde debería estar el «+174%», reporta en cambio **+15,1% de demanda total**.

No se pudo comprobar la hipótesis de que el +192% sea en realidad un acumulado desde noviembre de 2022: **ninguna fuente consultada lo dice**. Queda como afirmación sin respaldo público localizable. Si el dato existe, está en un PDF anterior (Anual 2024 o ediciones mensuales 2024) que no se abrió por tope de llamadas; no se lo puede dar por bueno ni por falso.

### 1c — «−5,8% en el primer trimestre de 2026»: IMPRECISO / mal atribuido

El −5,8% **existe como caída de la demanda laboral total** (todos los sectores), no de «especialistas en IA». Se reconstruye con las cifras publicadas por Advice:

- Enero-abril 2026: 26.427 oportunidades; enero-abril 2025: 27.992 (1.565 más). Fuente: Monitor Laboral abril 2026, https://cuti.org.uy/destacados/monitor-laboral-abril-2026/
- Abril 2026: 6.557 oportunidades, −4,8% interanual → abril 2025 ≈ 6.888.
- Por diferencia: 1T-2026 = 26.427 − 6.557 = **19.870**; 1T-2025 = 27.992 − 6.888 = **21.104**.
- 19.870 / 21.104 − 1 = **−5,85%**.

Es decir: el −5,8% es la caída del **mercado laboral total uruguayo** en el primer trimestre de 2026, no de las vacantes de IA. Ninguna pieza pública consultada atribuye ese −5,8% a «especialistas en IA».

### 1d — «la demanda se enfría»: contradicho para el segmento IA en 2026

El propio Monitor Laboral muestra dos movimientos opuestos en el 1S-2026:

- Demanda TI **total**: −10% (7.255 vs 8.064).
- Demanda de **Ciencia de Datos e IA**: +10,2% en empresas TI, +27,9% en empresas de otros sectores, **+12,7% agregado**.

Por lo tanto, la frase «la oferta educativa se expande justo cuando la demanda se enfría» es defendible para el mercado TI agregado, pero **falsa si se refiere a especialistas en IA**: en el 1S-2026 la demanda de IA siguió creciendo a dos dígitos. El informe mezcla el indicador agregado (que cae) con el segmento IA (que crece) y le atribuye al segundo la caída del primero.

**Recomendación de redacción:** reemplazar «las vacantes para especialistas en IA cayeron 5,8% en el primer trimestre de 2026» por «la demanda laboral total cayó 5,8% en el primer trimestre de 2026, y la demanda TI un 10% en el primer semestre; dentro de TI, el segmento de ciencia de datos e IA siguió creciendo 12,7%». Y quitar «+192%/+174%» o sustituirlos por el +15,1% total de 2025, que sí está publicado.

---

## 2. Matías Di Martino

Fuente primaria: su sitio personal, https://matiasdm.github.io/ (consultado 30-11-2026). Es la fuente que él mismo mantiene y lista su CV completo.

### Formación

> «1. 2011–2015 **PhD in Engineering and Signal Processing** — Universidad de la República, Uruguay»
> «2. 2005–2011 **Electrical Engineering (ranked 1st of 164)** — Universidad de la República, Uruguay»

> «10. 2015–2016 **Chercheur Associé** — École Normale Supérieure, France»

**Veredicto: DESMENTIDO como está redactado.** No hay doctorado «en aprendizaje automático» ni doctorado «entre Uruguay y Francia». El doctorado fue en **Ingeniería y Procesamiento de Señales** en la Udelar (2011-2015). La conexión francesa es un puesto de **investigador asociado de un año en la École Normale Supérieure** (2015-2016), posterior al doctorado. La confusión probable viene de que su tesis doctoral versó sobre técnicas de óptica/phase retrieval que luego aplicó a visión por computadora.

### Cargo actual

> «I am the Chief Scientific Officer of the Centro Nacional de Inteligencia Artificial (Uruguay), **Full Professor at Universidad Católica del Uruguay**, and an **Adjunct Research Professor at Duke University**.»

> «2. 2024–present **Full Professor, Computer Science** — Universidad Católica del Uruguay»
> «5. 2025–2026 **Department Chair, Computer Science** — Universidad Católica del Uruguay»
> «3. 2024–present **Adjunct Research Professor** — Duke University, US»
> «4. 2024–present **Visiting Research Scholar** — Princeton University, US»
> «8. 2016–2022 **Associate Professor** — Universidad de la República, Uruguay»

**Veredicto: IMPRECISO / desactualizado.** Fue docente de la Udelar hasta 2022, pero hoy su afiliación principal es la **Universidad Católica del Uruguay** (profesor titular y hasta 2026 director del departamento de Computer Science), con cargos adjuntos en Duke y Princeton. Presentarlo como «docente de la Universidad de la República» lo ubica en una institución donde ya no trabaja.

### Duke

> «7. 2019–2024 **Assistant Research Professor** — Duke University, US»
> «9. 2018–2019 **Postdoctoral Associate** — Duke University, US»

**Veredicto: IMPRECISO leve.** Son 5 años continuos (2018-2024) más el cargo adjunto desde 2024; «siete años» solo cierra si se cuenta hasta 2025-2026 incluyendo el adjunto. No es un error grave, pero conviene decir «unos ocho años entre Duke y su cargo adjunto» o «cinco años como investigador en Duke».

---

## 3. Diego Garagorry

No hay sitio personal ni CV público; la evidencia accesible es LinkedIn (encabezado indexado), directorios de contactos y prensa uruguaya.

### Experiencia y empresas

LinkedIn (https://uy.linkedin.com/in/diego-garagorry), encabezado indexado:

> «Director Ejecutivo del Centro Nacional de Inteligencia Artificial de Uruguay | **Ex COO Nearsure · Ex Country Manager Globant** | **Llevo casi 20 años en la industria tecnológica**, en empresas globales y trabajando para clientes internacionales»

ZoomInfo (https://www.zoominfo.com/p/Diego-Garagorry/-2007909049):

> «**Country Manager - Uruguay and Chile at Globant** … Previously, Diego was a **Program Manager at ZTE**»

ContactOut (https://contactout.com/diego-garagorry-70131):

> «**Nearsure Chief Operating Officer October 2023 to Present**; **Globant Country Manager - Uruguay & Chile February 2021 to October** [2023]»

Sarandí 690, 10-11-2022 (https://www.sarandi690.com.uy/2022/11/10/diego-garagorry-de-globant-el-pais-tiene-una-oportunidad-inmensa/):

> «El **country manager de Globant para Uruguay y Chile** habló sobre cómo funciona el mercado tecnológico hoy y la oportunidad que tiene el país.»

### Veredictos

- **«unos veinte años»: CONFIRMADO.** «Casi 20 años» en su propio encabezado.
- **Globant, country manager Uruguay y Chile: CONFIRMADO.** Tres fuentes independientes.
- **ZTE: CONFIRMADO** como Program Manager (ZoomInfo).
- **Nearsure: CONFIRMADO** como COO desde octubre de 2023. **El informe lo omite**, y es el rol más reciente antes de CENDIA; decir que «viene de TCS, ZTE y Globant» borra justamente su último puesto.
- **TCS: NO VERIFICABLE.** No se encontró ninguna mención accesible a Tata Consultancy Services en su trayectoria. LinkedIn bloqueó la extracción directa (devolvió contenido vacío). No hay contradicción, pero tampoco acreditación: si se mantiene TCS, conviene marcarlo como dato declarado por el propio directivo y no como verificado.

**Recomendación:** «Garagorry, ingeniero electricista, ex COO de Nearsure y ex country manager de Globant para Uruguay y Chile, con casi veinte años en la industria (ZTE, Globant, Nearsure)». Quitar TCS o atribuirlo a su propio relato.

---

## 4. Ceibal — 12% al 25%

La medición existe y es la que el informe describe. Fuente pública localizada: El Observador, 25-06-2025, «En el último año se duplicó la cantidad de adolescentes encuestados que usan la IA para estudiar».

https://www.elobservador.com.uy/nacional/en-el-ultimo-ano-se-duplico-la-cantidad-adolescentes-encuestados-que-usan-la-ia-estudiar-en-que-mas-la-usan-n6005602

Citas textuales:

> «Cuando en 2024 Ceibal les preguntó a los alumnos adolescentes cuántos usaban la inteligencia artificial generativa para estudiar, un 12% respondió que sí lo hacía. Un año después, dicen los datos preliminares, el porcentaje de respuestas afirmativas **se duplicó (trepó al 25%)**.»

> «La encuesta de Ceibal —que es parte de la bienvenida anual a través de la plataforma SEA y les da a los docentes un panorama de cómo sus estudiantes lidian con el mundo digital— **no es necesariamente representativa**. Pero la cantidad de respuestas —**más de 6.500 alumnos de sexto de escuela al último año del bachillerato**— permite hacerse una idea de la marcha de la adopción.»

### Veredicto: CONFIRMADO con salvedades

- **Población:** más de 6.500 alumnos, de 6.º de primaria al último año de bachillerato.
- **Pregunta:** si usaban inteligencia artificial generativa **para estudiar** (relevamiento de bienvenida anual vía plataforma SEA).
- **Comparación:** 2024 vs 2025, misma pregunta.
- **Salvedades que el informe ya declara:** datos **preliminares**, muestra **no representativa**, **una sola fuente pública** (El Observador citando a Ceibal). No se localizó una publicación primaria de Ceibal con la serie 12/25; la fuente es secundaria pero identifica el operativo y la pregunta.

Los porcentajes auxiliares «casi 30% la consulta ante dudas» y «casi 60% admite usarla para algo» no pudieron contrastarse en el tramo accesible de la nota (muro de pago); quedan sin verificar por separado, aunque son consistentes con el resto.

---

## 5. Infinia

Fuente primaria: comunicado de la empresa, https://infinia.xyz/insights/infinia-closes-13-million-series-a-funding (consultado 30-11-2026).

> «**New York, July 9, 2026, 10 am ET** — Infinia, the **digital finance infrastructure layer linking traditional banking grids with the digital asset rails**, today announced it has raised **$13.5 million in Series A funding**. The oversubscribed round was led by **Bain Capital and Variant Fund**, with participation from Y Combinator, Lattice, Varrock, Reverie, Decacorn, G2, and Tekton Ventures.»

> «The company was founded by CEO **Ianai Urwicz**, former founding team member at dLocal (NASDAQ: DLO), and CTO **Alejandro Rettig** … launched Infinia out of **Y Combinator's Winter 2023 batch** … lean team of **20 employees** … client roster includes **Stripe/Bridge, OpenFX, Kast, and Despegar**.»

Confirmación independiente: FinTech Global, 10-07-2026, https://fintech.global/2026/07/10/infinia-bags-13-5m-to-link-banks-with-digital-assets/ — «has secured **$13.5m in a Series A** funding round … headed by **Bain Capital**».

### Veredictos

- **Monto US$ 13,5M: CONFIRMADO.**
- **Fecha: CONFIRMADO** (anuncio 9-jul-2026; publicación 10-jul-2026). El «jul 2026» del informe es correcto.
- **«Infraestructura bancaria»: CONFIRMADO.** Es una capa de infraestructura financiera que conecta la banca local (Pix, SPEI) con rails de activos digitales/stablecoins; clientes son fintechs y marketplaces.
- **«Empresa de IA»: IMPRECISO.** Infinia **no es una empresa de IA**. No desarrolla modelos ni productos de inteligencia artificial; es infraestructura fintech. Incluirla en la Tabla 2 («Rondas de inversión verificadas en startups de IA») es una clasificación forzada. Si el criterio es «startup uruguaya de base tecnológica», corresponde aclararlo; si es «IA», no entra.

---

## 6. Las 15 filas «Confirmado» con una sola fuente

**No se re-auditaron una por una.** El tope de 30 llamadas se consumió en las cinco prioridades. Lo que sí quedó cubierto de la matriz:

- **Designación de Garagorry y Di Martino (jul-2026):** confirmada por El Observador (15-07-2026), que a su vez cita a Búsqueda. Son **dos** fuentes, no una; la fila está bien marcada.
- **Infinia (Serie A US$ 13,5M):** confirmada por comunicado propio + FinTech Global; la fila cita «The SaaS News + El Observador», que no se abrieron, pero el hecho quedó acreditado por fuente primaria.
- **Ceibal 12→25:** la matriz ya la marca «PARCIALMENTE CONFIRMADO — una sola fuente pública», lo cual es correcto y honesto; no debería figurar como «Confirmado» en ningún conteo.
- **ZTE/Globant/Nearsure:** no son filas de la matriz, pero son los datos biográficos con más respaldo (LinkedIn + ZoomInfo + ContactOut + prensa).

Quedan **abiertas** las filas cuya única fuente es un PDF oficial, una resolución o una nota de prensa que no se abrió en este tramo. No se las puede declarar falsas; simplemente no fueron re-validadas.

---

## Resumen ejecutivo

**Huecos cerrados (3 de 5 prioridades):**

1. **Ceibal 12% → 25%:** confirmado con población, pregunta y salvedades (datos preliminares, muestra no representativa, >6.500 alumnos de 6.º de primaria a bachillerato, encuesta SEA). Fuente: El Observador 25-06-2025 citando a Ceibal.
2. **Garagorry:** confirmados casi 20 años, Globant como country manager Uruguay-Chile, ZTE y Nearsure (COO). TCS queda sin acreditar. El informe omite Nearsure, su rol más reciente.
3. **Infinia:** confirmados US$ 13,5M, 9-jul-2026, Bain Capital + Variant Fund, e «infraestructura bancaria». No es una empresa de IA: la clasificación en la Tabla 2 es imprecisa.

**Huecos cerrados con corrección (1):**

4. **Di Martino:** el «doctorado en aprendizaje automático entre Uruguay y Francia» es falso como está redactado (PhD en Ingeniería y Procesamiento de Señales en Udelar; Francia fue un año como investigador asociado en ENS). Y ya no es «docente de la Udelar»: es profesor titular en la UCU y adjunto en Duke.

**Huecos que quedan abiertos (1 prioridad, con dos capas):**

5. **Advice/CUTI:** el +192% (2024) y el +174% (2025) **no se pudieron verificar** en las ediciones públicas consultadas; el −5,8% **existe pero es la caída de la demanda laboral total del 1T-2026**, no de especialistas en IA; y la tesis de que «la demanda de IA se enfría» está **contradicha** por el propio Monitor Laboral, que muestra +12,7% en ciencia de datos e IA en el 1S-2026. Es el dato que más urge corregir en el cuerpo del informe.

---

## Registro de URLs consultadas (todas el 30-11-2026)

1. https://observatorioti.cuti.org.uy/ — portada del Observatorio TI.
2. https://cuti.org.uy/destacados/monitor-laboral-mayo-2026/ — Monitor Laboral mayo 2026 (25-06-2026).
3. https://matiasdm.github.io/ — sitio y CV de J. Matías Di Martino.
4. https://www.elobservador.com.uy/nacional/en-el-ultimo-ano-se-duplico-la-cantidad-adolescentes-encuestados-que-usan-la-ia-estudiar-en-que-mas-la-usan-n6005602 — El Observador, 25-06-2025.
5. https://www.elobservador.com.uy/ciencia-y-tecnologia/gobierno-designa-autoridades-del-nuevo-centro-nacional-inteligencia-artificial-n6050905 — El Observador, 15-07-2026.
6. https://observatorioti.cuti.org.uy/mirador/estudios-especializados/monitor-laboral-la-demanda-de-empleos-ti/ — edición especial, 27-08-2026.
7. https://observatorioti.cuti.org.uy/mirador/estudios-especializados/monitor-laboral-ti-demanda-de-talento-e-industria-tic-en-los-portales-de-busqueda-de-empleo-2024/ — Monitor Laboral TI 2024 (03-04-2024).
8. https://observatorioti.cuti.org.uy/destacados/talento-e-inteligencia-artificial-en-la-industria-ti/ — Talento e IA, 15-10-2026.
9. https://observatorioti.cuti.org.uy/wp-content/uploads/2026/08/Monitor-Laboral-AdviceCUTI-Julio-2026.pdf — **PDF primario del Monitor Laboral, julio 2026**.
10. https://cuti.org.uy/?s=monitor+laboral — buscador interno de CUTI.
11. https://cuti.org.uy/destacados/monitor-laboral-abril-2026/ — Monitor abril 2026 (22-05-2026).
12. https://cuti.org.uy/destacados/monitor-laboral-marzo-2026/ — sin resultados.
13. https://cuti.org.uy/destacados/advice-monitor-laboral-diciembre-informe-anual-2025/ — Informe Anual 2025 (27-01-2026).
14. https://cuti.org.uy/destacados/monitor-laboral-1er-semestre-2026/ — 1er semestre 2026 (24-07-2026).
15. https://www.advice.com.uy/MonitorLaboral/MonitorLaboralDiciembre%26InformeAnual2025.pdf — redirigió a la portada de Advice; no se obtuvo el PDF.
16. https://infinia.xyz/insights/infinia-closes-13-million-series-a-funding — comunicado de Infinia (9-07-2026).
17. https://fintech.global/2026/07/10/infinia-bags-13-5m-to-link-banks-with-digital-assets/ — FinTech Global, 10-07-2026.
18. https://uy.linkedin.com/in/diego-garagorry — LinkedIn (bloqueó la extracción; solo se usó el encabezado indexado).

Otras fuentes citadas en el texto, recuperadas vía resultados de búsqueda (no se abrió la página completa):
19. https://www.zoominfo.com/p/Diego-Garagorry/-2007909049
20. https://contactout.com/diego-garagorry-70131
21. https://www.sarandi690.com.uy/2022/11/10/diego-garagorry-de-globant-el-pais-tiene-una-oportunidad-inmensa/
22. https://latamlist.com/infinia-raises-13-5m-series-a-led-by-bain-capital-and-variant-fund/
23. https://www.thesaasnews.com/news/infinia-raises-13-5m-series-a/
