# Revisión de corrección — páginas 37–54
**Informe:** «Inteligencia Artificial en Uruguay 2026», 2.ª ed. (Solcre Technology Solutions)
**Tramo revisado:** p. 37–54 (Anexo B, Anexo C, Glosario, Referencias y colofón)
**Fuente:** `/root/revision-informe-ia/crudo/37.txt … 54.txt` (extracción en orden de lectura limpio) y `/root/revision-informe-ia/texto-crudo-plano.txt` para el barrido del documento completo.
**Método:** lectura completa de las 18 páginas + cruce programático de las 70 entradas de la lista de referencias contra el cuerpo del informe (pp. 1–51).

> Criterio: solo se reporta lo que se puede citar textualmente desde los archivos limpios. Se descartaron los hallazgos que dependían de cortes de línea de la maqueta (detalle al final), y las posiciones de columna se verificaron contra la maqueta de la página.

---

## Resumen por categoría

| Categoría | Hallazgos |
|---|---|
| 1. Referencias (estilo, orden, duplicados, citas ↔ lista) | **22** |
| 2. Glosario de siglas | **2** |
| 3. Anexos (numeración, títulos, tablas) | **3** |
| 4. Ortografía, erratas y cifras | **11** |
| **Total** | **38** |

---

# 1. REFERENCIAS (pp. 52–53)

## 1.1 Estilo de las entradas

### R-01 · Dos sistemas de fecha incompatibles en la misma lista
**Página:** 53.
**Frases:**
- «Búsqueda. (2026, 2 de noviembre). Gurméndez reclama aprobar la ley contra los «deepfakes» sexuales y advierte que pueden ocurrir «hechos graves».»
- «DPL News. (2026, noviembre). España y Uruguay acuerdan reforzar la cooperación digital.»
- «Infobae. (2026, 14 de octubre). Uruguay anunció una inversión de 5.700 millones de dólares en centros de datos.»
- «la diaria. (2026, 20 de octubre). Uruguay integra el grupo de países pioneros en IA y lidera la adopción empresarial en la región, según estudio.»
- «MercoPress. (2026, 16 de octubre). Uruguay signs a US$ 5.7 billion data centre investment with Spain's Solaria.»
- «Prensa Latina. (2026, 21 de octubre). Uruguay destaca por incorporación de IA a nivel empresarial.»
- «Bloomberg Línea. (2026, 22 de octubre). Los países de América Latina más preparados para la inteligencia artificial, según ranking de Cepal.»
- «Uruguay Innova. (2026, 7 de septiembre). Se lanzó el Instituto Vidart, el Centro Nacional de Inteligencia Artificial.»

**Problema:** nueve entradas usan el patrón `(año, día de mes)` (las ocho de arriba más la del Ministerio para la Transformación Digital, R-02) y ponen la fecha **dentro** del paréntesis del año; las otras ~61 usan el patrón español `(año). Título. 15 de julio de 2026.`, con la fecha **al final**. Conviven en la misma página y en la misma columna: «El Observador. (2026e). … Agosto de 2026.» junto a «Infobae. (2026, 14 de octubre)». Parece una lista compilada en dos tandas y pegada sin normalizar.
**Corrección:** un solo patrón (recomiendo el español, mayoritario: `Autor. (año). Título. Día de mes de año.`) y reescribir las nueve entradas.

### R-02 · Punto de más antes del paréntesis del año
**Página:** 53.
**Frase:** «Ministerio para la Transformación Digital y de la Función Pública. (2026, 4 de noviembre). España y Uruguay acuerdan intensificar la cooperación en digital.»
**Problema:** única entrada con punto entre el autor institucional y el paréntesis del año; las demás van sin punto («Búsqueda. (2026, …)», «Infobae. (2026, …)»).
**Corrección:** «Ministerio para la Transformación Digital y de la Función Pública (2026, 4 de noviembre).»

### R-03 · Fecha sin día dentro del grupo que sí lo lleva
**Página:** 53.
**Frase:** «DPL News. (2026, noviembre). España y Uruguay acuerdan reforzar la cooperación digital.»
**Problema:** el resto del bloque consigna día y mes; esta sola, mes.
**Corrección:** completar el día, o unificar el bloque a mes/año.

### R-04 · URL: con `https://`, con dominio suelto o sin ninguna
**Páginas:** 52–53.
**Frases:**
- Con URL completa: «CENIA/CEPAL. (2025). Índice Latinoamericano de Inteligencia Artificial (ILIA) 2025. https://indicelatam.cl/»
- Con dominio suelto: «AGESIC. (2026). … 22 de mayo de 2026. gub.uy» / «República Argentina. (2025). … Diciembre 2025. argentina.gob.ar»
- Sin URL ni dominio: «Microsoft. (2025). AI Economy Index, segundo semestre 2025.» / «Prosus. (2026). From apps to agents: why Prosus is betting on Zapia. 9 de junio de 2026.» / «Nómade. (2025). Encuesta sobre regulación de IA. Agosto 2025.» / «Subrayado. (2026). … 11 de agosto de 2026.» / «Cifra. (2026). Encuesta de aprobación de la gestión presidencial, agosto 2026.» / «Dealroom, Forbes Uruguay y El País. (2026). … Mayo 2026.» / «Deloitte Uruguay. (2026). … Enero 2026 (Davos).» / «Forbes Uruguay. (2026a). El Microsoft AI for Good Lab en el LATU. Marzo 2026.»

**Problema:** tres criterios de localización conviviendo; ~24 entradas no permiten llegar al documento.
**Corrección:** criterio único: URL completa al final; si no hay enlace público, declararlo («documento impreso», «sin versión en línea») en vez de omitirlo.

### R-05 · Capitalización de títulos en inglés inconsistente
**Página:** 52.
**Frases:**
- «Brynjolfsson, E., Rock, D. y Syverson, C. (2021). [The Productivity J-Curve:] How Intangibles Complement General Purpose Technologies. American Economic Journal: Macroeconomics, 13(1), 333-372.»
- «Jobin, A., Ienca, M. y Vayena, E. (2019). The global landscape of AI ethics guidelines. Nature Machine Intelligence, 1, 389-399.»

*(En la primera, «The Productivity J-Curve:» queda cortado por un salto de línea en la maqueta; el resto del título se cita tal cual.)*

**Problema:** un título en *Title Case* y el otro en *sentence case*. La lista declara APA 7 (p. 34: «Citas en formato autor-año (APA 7; ver sección Referencias)»), que exige *sentence case*.
**Corrección:** «The productivity J-curve: How intangibles complement general purpose technologies».

### R-06 · Autorías incompletas con «et al.» frente a autorías completas
**Página:** 52.
**Frases:** «Adams, R., Adeleke, F., et al. (2026).» y «Maslej, N., et al. (2026).» frente a «Brynjolfsson, E., Rock, D. y Syverson, C. (2021).» y «Jobin, A., Ienca, M. y Vayena, E. (2019).»
**Problema:** dos entradas abreviadas dentro del campo de autoría, dos completas. En APA 7 «et al.» se usa en la cita del cuerpo, no en la entrada (allí van hasta 20 autores).
**Corrección:** completar los autores, o los 19 primeros + «…» + el último si son más de 20.

### R-07 · Entradas con dos fuentes pegadas en el campo de autor
**Páginas:** 52–53.
**Frases:**
- «El Observador. (2026c). La pionera en IA Tryolabs fue adquirida por la empresa uruguaya Qubika. 12 de agosto de 2026; Tryolabs Newsroom.»
- «El Observador, Búsqueda e Infobae. (2025). Docentes de la Facultad de Psicología (Udelar) piden anular parciales por uso masivo de inteligencia artificial. 3 de junio de 2025.»
- «Gili, B. (2026). Declaraciones sobre capacidad energética y data centers, en Búsqueda y Prensa Mercosur. Agosto de 2026.»

**Problema:** tres medios distintos (y un comunicado, «Tryolabs Newsroom») dentro del campo de autor; ninguna se puede citar de forma unívoca. En el cuerpo reaparece como «El Observador, Búsqueda e Infobae, 3-jun-2025» (p. 44), forma que no existe en ninguna norma.
**Corrección:** una entrada por fuente, y en el cuerpo citar cada medio por separado.

### R-08 · Referencia con el resultado del indicador incrustado
**Página:** 53.
**Frase:** «Oxford Insights. (2025). Government AI Readiness Index 2025 (versión validada, enero 2026). Uruguay: puesto 55 global, 58,47 pts, 3° LATAM. https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/»
**Problema:** es la única entrada que incorpora el dato resultante; duplica lo que ya dice la matriz del Anexo A.
**Corrección:** «Oxford Insights. (2025). Government AI Readiness Index 2025 (versión validada, enero de 2026). https://oxfordinsights.com/…»

### R-09 · Ordinales con tres convenciones
**Páginas:** 37, 44, 53.
**Frases:** «3° LATAM» y «6.º de primaria» (p. 53 y p. 52) / «6º de primaria a bachillerato» (p. 44) / «GIRAI: 19° (1ª ed. 2024, 44,09 pts) → 22° (2ª ed. 2026, 56,99 pts)» (p. 37).
**Problema:** conviven «°», «º» y «.º» para el mismo tipo de ordinal, incluso dentro de la misma entrada (el cuerpo dice «6º» y la referencia del mismo dato dice «6.º»).
**Corrección:** unificar a «.º» («3.º», «19.º», «6.º»).

## 1.2 Orden alfabético

### R-10 · «Solcre (2026)» insertada entre ANII y BID
**Página:** 52, columna izquierda.
**Frase:** «ANII. (2023). Indicadores de inversión en I+D: Uruguay 2023.» seguida inmediatamente de «Solcre. (2026). El Centro Nacional de Inteligencia Artificial (CENDIA): diseño institucional, gobernanza y expectativas del ecosistema. Análisis del relevamiento CUTI (3 ago 2026). Actualizado a noviembre de 2026 como Anexo C de este informe.»
**Problema:** entrada fuera de orden (entre la A y la B) y, además, la única del tramo que se autodescribe como anexo del propio informe: parece un resto de edición que ocupó el lugar de la entrada de ANII.
**Corrección:** moverla al bloque «S», junto a «Solcre. (2025). Inteligencia Artificial en Uruguay: Informe abril 2025. Primera edición.», o retirarla si no se cita.

### R-11 · Orden cronológico invertido en Ceibal
**Página:** 52.
**Frase:** «Ceibal. (2026). Tres de cada cuatro docentes en Uruguay ya utilizan inteligencia artificial en sus prácticas educativas.» aparece **antes** de «Ceibal. (2025). Relevamiento sobre uso de inteligencia artificial en estudiantes (datos preliminares; más de 6.500 alumnos de 6.º de primaria a bachillerato).»
**Problema:** mismo autor en orden descendente, cuando el resto de la lista va ascendente (AGESIC 2024 → 2026; BID 2026a → 2026b; Factum 2025a → 2025b; Forbes 2026a → 2026c).
**Corrección:** 2025 antes que 2026.

### R-12 · «El Observador, Búsqueda e Infobae (2025)» después de FMI
**Página:** 52, columna derecha.
**Frases:** «El Observador. (2026d). … 3 de junio de 2026.» … «Factum. (2025a)…» … «FMI. (2025). Staff Country Report N° 25/288: Uruguay.» … «El Observador, Búsqueda e Infobae. (2025). Docentes de la Facultad de Psicología (Udelar)…»
**Problema:** la entrada del grupo E reaparece después de la F.
**Corrección:** colocarla con las demás de El Observador, al inicio de la columna.

### R-13 · «BNamericas» fuera de la B
**Página:** 52, columna derecha.
**Frase:** «Jung, J. y Katz, R. L. (2026). … LC/TS.2025/37/Rev.2. https://www.cepal.org/…» seguida de «BNamericas. (2026). Uruguay sets out 1.6GW generation, 500kV transmission plan. 29 de julio de 2026.»
**Problema:** entrada de la B entre Jung y La Mañana.
**Corrección:** moverla al bloque B, antes de Brynjolfsson.

### R-14 · «Prensa Mercosur» antes de «Poder Ejecutivo»
**Página:** 53, columna izquierda.
**Frases:** «Prensa Mercosur. (2026). Uruguay: la carrera por los data centers entra en una nueva etapa. 9 de agosto de 2026.» inmediatamente antes de «Poder Ejecutivo, Uruguay. (2025). Decreto 276/2025, sandboxes regulatorios para inteligencia artificial. 2 de diciembre de 2025.»
**Problema:** «Po» va antes que «Pr».
**Corrección:** invertir el orden.

### R-15 · La lista reinicia el alfabeto al final (p. 53)
**Página:** 53.
**Frases:** la columna izquierda termina en «Universidad de la República, Facultad de Ciencias Sociales. (2026). Encuesta sobre uso de IA generativa en el trabajo. Financiada por ANII.» y, en el pie de esa misma columna, sigue «Bloomberg Línea. (2026, 22 de octubre). Los países de América Latina más preparados…»; la columna derecha arranca en «Búsqueda. (2026, 2 de noviembre)…» y continúa con CENIA/CEPAL (2026), DPL News, El Observador (2026e, 2026f), Forbes Uruguay (2026d), Infobae, la diaria, MercoPress, Ministerio para la Transformación Digital, Prensa Latina y Uruguay Innova.
**Problema:** el bloque de entradas añadidas al final (de la B a la U) no se fusionó con la secuencia existente: después de la «U» de Universidad de la República vuelven la B (Bloomberg, Búsqueda), la C, la D, la E, la F, la I, la L, la M, la P y otra vez la U. Quien busca «CENIA/CEPAL (2026)» no lo encuentra donde corresponde (junto a CENIA/CEPAL 2025, en la p. 52).
**Corrección:** reordenar las 70 entradas como una única secuencia alfabética y volver a paginar.

## 1.3 Citas del cuerpo ↔ lista

### R-16 · Siete entradas que nunca se citan
**Páginas:** 52–53 (verificado contra las pp. 1–51).
**Frases:** «FMI. (2025). Staff Country Report N° 25/288: Uruguay.» / «International Science Council. (2025). AI paper, case study Uruguay. https://council.science/» / «Maslej, N., et al. (2026). Stanford AI Index Report 2026. Stanford HAI.» / «MCTI Brasil. (2025). Plano Brasileiro de Inteligência Artificial (PBIA).» / «Ministerio de Ciencia, Chile. (2025). Política Nacional de Inteligencia Artificial.» / «República Argentina. (2025). Política Nacional de Inteligencia Artificial (PENIA). Diciembre 2025.» / «Búsqueda. (2026, 2 de noviembre). Gurméndez reclama aprobar la ley contra los «deepfakes» sexuales…»
**Problema:** cero apariciones del autor o del título en el cuerpo («FMI» 0, «Maslej» 0, «International Science Council» 0, «MCTI» 0, «Ministerio de Ciencia» 0, «República Argentina» 0; «Gurméndez» aparece **solo** dentro de esta entrada). El caso más llamativo es el de los tres marcos nacionales (Chile, Argentina, Brasil): se listan y el informe nunca los usa.
**Corrección:** citarlas donde corresponda (el capítulo 2.2 compara marcos regulatorios) o retirarlas. Para Búsqueda (2-nov) hay un lugar natural: p. 43, «fue aprobada en la Cámara y postergada en el Senado».

### R-17 · Fuentes citadas en el cuerpo sin entrada en la lista
**Páginas:** 39, 41, 46, 47.
**Frases:**
- p. 39: «~63% al mercado internacional (CUTI/CPA Ferrere).» → no hay entrada de CUTI ni de CPA Ferrere.
- p. 41: «el ClusterUY de investigación reporta 2.240 CPU / >100K GPU». → no hay entrada de ClusterUY.
- p. 46: «Montos: BID (UR-L1208), Búsqueda y Uruguay XXI.» → no hay entrada de Uruguay XXI, y la única de Búsqueda trata otro tema.
- p. 47: «Fuentes: Uruguay Innova, lanzamiento del Instituto Vidart (7-sep-2026); El Observador, llamados a investigadores (1-oct-2026); transcripción de la reunión con la CUTI (3-ago-2026); El Observador y Búsqueda (designaciones).» → la transcripción de la CUTI, fuente primaria de todo el Anexo C, no figura como entrada; «Búsqueda (designaciones)» no tiene entrada.

**Problema:** cinco fuentes identificables en el texto no son recuperables desde la lista; el Anexo C se apoya en una fuente primaria que el lector no puede localizar.
**Corrección:** agregar entradas para CUTI/CPA Ferrere, ClusterUY, Uruguay XXI y la transcripción CUTI (con fecha y responsable), y reemplazar «Búsqueda (designaciones)» por la entrada correcta o eliminarla.

### R-18 · La misma institución con tres formas
**Páginas:** 38, 41, 44, 52.
**Frases:** «(UdelaR-FCS, 2026)» (p. 38) / «Udelar 50%, INIA 11%» (p. 41) / «Facultad de Psicología, Udelar» (p. 44) / «Universidad de la República, Facultad de Ciencias Sociales. (2026). Encuesta sobre uso de IA generativa en el trabajo. Financiada por ANII.» (p. 52).
**Problema:** dos grafías de la sigla («UdelaR» / «Udelar») y una tercera forma, desarrollada, como autor de la entrada; la llamada «UdelaR-FCS, 2026» no coincide literalmente con el autor de la referencia.
**Corrección:** «Udelar» en todo el cuerpo y «Universidad de la República (Udelar). Facultad de Ciencias Sociales» en la entrada; citar como «Udelar-FCS, 2026».

### R-19 · Cita con el orden de autores cambiado
**Páginas:** 39 y 52.
**Frases:** cuerpo: «(CEPE-Fundar/UTDT, ago-sep 2025).» / lista: «CEPE/UTDT/Fundar. (2025). Encuesta sobre uso de IA en Uruguay (panel online, ago-sep 2025).»
**Problema:** cambian el orden y el separador, y el cuerpo mete una fecha dentro de la llamada.
**Corrección:** «(CEPE/UTDT/Fundar, 2025)».

### R-20 · Año ambiguo de Factum y de Ceibal dentro de la misma página
**Páginas:** 44 y 52.
**Frases:** «Fuente: (Ceibal, 2025; Factum, 2025; El Observador, Búsqueda e Infobae, 3-jun-2025)» y, dos bloques después, «Fuente: (Ceibal, 2026; Umpiérrez et al., 2025)». En la lista: «Factum. (2025a)…», «Factum. (2025b)…», «Ceibal. (2026)…», «Ceibal. (2025)…».
**Problema:** (a) se cita «Factum, 2025» sin letra cuando hay dos entradas de 2025; (b) el mismo relevamiento de Ceibal se cita como 2025 (nivel 1) y como 2026 (niveles 2 y 3) sin que el texto aclare que son dos publicaciones.
**Corrección:** «(Factum, 2025b)» o «2025a» según corresponda, y un año único para el relevamiento Ceibal (o nombrar las dos publicaciones: preliminar 2025 / publicación 2026).

### R-21 · «Dealroom et al.» para una obra de tres autores
**Páginas:** 40 y 52.
**Frases:** cuerpo: «Fuente: Tabla 2 (Prosus, 2026; Forbes Uruguay, 2026c; Dealroom et al., 2026; Startups Latam, 2026; El Observador, 2026d)» / lista: «Dealroom, Forbes Uruguay y El País. (2026). Arkimedes: US$ 2 millones para automatizar el due diligence de private equity con IA. Mayo 2026.»
**Problema:** «et al.» con tres autores (APA pide los tres) y, en la misma llamada, Forbes Uruguay aparece como autor colectivo y como autor individual (2026c).
**Corrección:** «(Dealroom, Forbes Uruguay y El País, 2026)».

### R-22 · Posible duplicado del mismo artículo bajo dos autorías
**Páginas:** 52–53.
**Frases:** «Gili, B. (2026). Declaraciones sobre capacidad energética y data centers, en Búsqueda y Prensa Mercosur. Agosto de 2026.» y «Prensa Mercosur. (2026). Uruguay: la carrera por los data centers entra en una nueva etapa. 9 de agosto de 2026.»
**Problema:** ambas remiten a material de Prensa Mercosur de agosto de 2026 y la matriz del Anexo A las usa como una sola fuente («Bruno Gili en Búsqueda + Prensa Mercosur (9-…)»). Quedan dos entradas para lo que parece un mismo documento, una con autor personal y otra con el medio.
**Corrección:** verificar si son el mismo artículo; si lo son, dejar una sola entrada (Prensa Mercosur, 9-ago-2026, con Gili como entrevistado).

---

# 2. GLOSARIO (p. 51)

### G-01 · La sigla «CENDIA» no corresponde al nombre que despliega
**Página:** 51.
**Frase:** entrada «CENDIA» del glosario, definida como «Centro Nacional de Inteligencia Artificial.»
**Problema:** de «Centro Nacional de Inteligencia Artificial» sale CNIA, no CENDIA. La sigla se usa 15 veces en el informe (p. 46 «El CENDIA (Instituto Vidart)», p. 47 «El CENDIA es la respuesta más directa del Estado», p. 49 «El CENDIA no va a implementar soluciones de IA para el Estado») y en ninguna parte se explica de dónde salen la E y la D.
**Corrección:** o se cambia la sigla a CNIA en todo el informe, o se corrige el nombre desarrollado (si el nombre oficial es «Centro Nacional de Datos e Inteligencia Artificial», ponerlo así) y se conserva CENDIA.

### G-02 · Siglas usadas en el cuerpo que faltan en el glosario
**Páginas:** 37–51.
**Frases (cuerpo):** «CENIA/CEPAL, 2025» (27 apariciones, ninguna con el nombre desarrollado) / «ALC invierte 0,31% de su PIB» (p. 41) / «CCLIP del BID de US$ 300M» (p. 41) / «autorización ambiental (AAP)» (p. 41) / «la IED accede a una «plataforma fiscal potente» (Ley 16.906/COMAP, zonas francas)» (p. 41) / «Udelar 50%, INIA 11%, IM 8%» (p. 41).
**Problema:** el glosario declara recoger «las principales» siglas, pero faltan al menos nueve que el lector no técnico no puede resolver: **CENIA**, **CEPAL**, **ALC**, **CCLIP**, **AAP**, **IED**, **COMAP**, **INIA** e **IM**. Tampoco están **Udelar/UdelaR** ni **ClusterUY** (p. 41). CENIA es el caso extremo: es el productor del índice que estructura medio informe y solo aparece como «CENIA/CEPAL» dentro de la entrada de ILIA.
**Corrección:** agregar CENIA, CEPAL, ALC, CCLIP, AAP, IED, COMAP, INIA, IM y Udelar.

### G-03 · Zona limpia (constancia)
**Página:** 51.
No hay siglas del glosario sin uso en el cuerpo: ASSE (5 apariciones), BROU (4), UTEC (3), GARI (12), LATU, MIEM, URCDP, SENCI y UTE están todas citadas. El orden alfabético es correcto (AGESIC→GARI en la columna izquierda; GIRAI→UTE en la derecha), no hay definiciones circulares ni siglas repetidas con error dentro de una entrada. Observación menor de forma: el glosario y las referencias llevan el rótulo «APÉNDICE» en la página, pero el índice (p. 2) los lista sin esa palabra.

---

# 3. ANEXOS (pp. 45–50)

### A-01 · Los títulos de los anexos coinciden con el índice (constancia)
**Páginas:** 2, 35, 46.
Índice: «Matriz de evidencia y validación 30», «Análisis en cuatro niveles 35» y «El CENDIA (Instituto Vidart) 46», bajo las letras A, B y C. En las páginas: «ANEXO B» + «Análisis en cuatro niveles» (p. 35) y «ANEXO C» + «El CENDIA (Instituto Vidart)» (p. 46). **Sin defecto**; el índice numera «A/B/C» sin la palabra «Anexo», diferencia de estilo menor.

### A-02 · Tablas del Anexo C sin número ni título
**Páginas:** 48, 49, 50.
**Frases (encabezados de tabla, sin número ni título encima):** «FUNCIÓN», «QUÉ SIGNIFICA» (p. 48); «EJEMPLO», «PROBLEMA» (p. 49); «SEÑAL», «ESTADO», «QUÉ HAY» (p. 50).
**Problema:** el informe numera correlativamente Tabla 1 a Tabla 5 y Figura 1 a 3 (más «Figura B.1»), pero las tres tablas del Anexo C —y el recuadro de cuatro cifras de la p. 46 («US$ 30M», «US$ 10M», «~20», «3»)— van sin número ni título. No se pueden referenciar desde el texto y rompen la serie (el lector esperaría Tabla 6, 7 y 8).
**Corrección:** numerarlas y titularlas («Tabla 6. Funciones asignadas al centro», «Tabla 7. Ejemplos de desafíos», «Tabla 8. Estado de las señales a noviembre de 2026»), o declarar en el Anexo C que sus tablas no se numeran.

### A-03 · Referencia cruzada inexacta al capítulo 4
**Página:** 50.
**Frase:** «El capítulo 4 propone tres señales para saber si el centro avanza o se queda en el papel. A noviembre de 2026, una se cumplió, otra se cumplió a medias y la tercera no tiene todavía un dato público.»
**Problema:** la Tabla 4 del capítulo 4 (p. 26) no propone tres señales sobre el centro: tiene una sola fila «CENDIA» dentro de siete señales generales, con dos columnas de criterios; la Tabla 5 (p. 27) hace seguimiento de cinco señales, no de tres. Las tres que enumera el Anexo C (llamados, agenda publicada, ejecución del primer tramo) no están formuladas así en el capítulo 4.
**Corrección:** «Este anexo retoma la fila «CENDIA» de la Tabla 4 y la desagrega en tres señales verificables», o ajustar el capítulo 4 para que contenga esas tres señales.

### A-04 · Captions de figura con dos convenciones
**Páginas:** 36 frente a 8 y 13.
**Frases:** «Figura B.1 · El iceberg del ecosistema uruguayo de IA» frente a «Figura 1. Dimensiones del ILIA de Uruguay: gobernanza e infraestructura suben, talento humano baja» y «Figura 2. Uso ciudadano y retorno empresarial de la IA en Uruguay».
**Problema:** cambia el separador entre número y título («·» en el anexo, «.» en el cuerpo).
**Corrección:** «Figura B.1. El iceberg del ecosistema uruguayo de IA».

---

# 4. ORTOGRAFÍA, ERRATAS Y CIFRAS

### O-01 · Concordancia de género
**Página:** 42.
**Frase:** «El único expediente de IA que llegó a trámite real (la ley contra deepfakes sexuales, Carpeta 1007/2025) fue aprobada en la Cámara y postergada en el Senado.»
**Problema:** «el expediente… fue aprobada»: el participio concuerda con «ley» y no con el sujeto.
**Corrección:** «…fue aprobado en la Cámara y postergado en el Senado».

### O-02 · Frase rota en la tabla de ejemplos
**Página:** 49.
**Frase:** «Optimizar la recolección y el reparto con procesamiento de datos e imágenes satelitales, en un proyecto entre una consultora de IA (Marvik) y Conaprole que luego las empresas lleven a producción.»
**Problema:** «que luego las empresas lleven a producción» quedó sin nexo que lo rija; el traslado a producción es de las empresas, no del proyecto.
**Corrección:** «…en un proyecto entre una consultora de IA (Marvik) y Conaprole, para que luego las empresas lo lleven a producción.»

### O-03 · Enumeración sin punto final
**Página:** 41.
**Frase:** «El «liderazgo» uruguayo es liderazgo dentro de la subinversión regional: ALC invierte 0,31% de su PIB (promedio regional, ILIA 2026); Brasil 1,19%, Uruguay 0,71%; Israel 6,35%, Corea 4,96%, EE.UU. 3,45%»
**Problema:** el bloque cierra sin punto; es el único TEXTUAL del tramo que termina sin puntuación.
**Corrección:** agregar «.» al final.

### O-04 · Cifra truncada: 62,3 donde el resto del informe dice 62,32
**Página:** 37.
**Frase:** «el talento cae (−3,25) y arrastra el total (64,98 → 62,3)».
**Problema:** el total del ILIA 2025 es 62,32 en las otras seis apariciones del informe («En 2025 tenía 62,32», «había obtenido 62,32», «62,32 a 67,0», «62,32 (−2,66)», «ILIA 2025: 62,32 pts», «(ILIA 2026: 67,0 pts; ILIA 2025: 62,32)»). «62,3» es la única y rompe la simetría decimal con 64,98.
**Corrección:** «(64,98 → 62,32)».

### O-05 · «2026–2030» y «2026-2030» en la misma página
**Página:** 41.
**Frases:** «BID 2026–2030 ~US$ 5.000M» (guion largo) y «El BID amplió la Estrategia de País 2026-2030 a ~US$ 5.000M» (guion corto).
**Problema:** dos grafías del mismo período en párrafos consecutivos; en el resto del tramo conviven «8–10 años», «3.600–3.700M», «300–400» (guion largo) con «2024-2030», «ago-sep 2025», «ene-jul 2026» (guion corto).
**Corrección:** guion largo solo para rangos numéricos y guion corto para compuestos, de forma uniforme.

### O-06 · Códigos ISO mezclados con abreviatura
**Página:** 40.
**Frase:** «El 100% de las rondas fue liderado por fondos extranjeros o regionales (NL, EE.UU., AR, BE, ES, BR); ninguna por un fondo uruguayo.»
**Problema:** cinco códigos ISO de dos letras y, en el medio, «EE.UU.» desarrollado.
**Corrección:** «(Países Bajos, EE.UU., Argentina, Bélgica, España, Brasil)» o «(NL, US, AR, BE, ES, BR)».

### O-07 · «de entre unos» + moneda sin identificar
**Página:** 50.
**Frase:** «Son contratos de 12 meses por la ANII, renovables, de 40 horas semanales y presenciales en Montevideo, con remuneraciones de entre unos $ 65.800 y $ 183.600 por mes según el nivel.»
**Problema:** «de entre unos» es redundante; y el «$» sin sigla queda ambiguo en un informe que usa «US$» en todas las demás cifras.
**Corrección:** «con remuneraciones de entre $ 65.800 y $ 183.600 (UYU) por mes».

### O-08 · «Fuente:» con dos paréntesis pegados (4 casos)
**Páginas:** 38, 41, 42, 43.
**Frases:**
- p. 38: «Fuente: (Microsoft, 2025; PwC Uruguay, 2026; Deloitte Uruguay, 2026)(UdelaR-FCS, 2026)»
- p. 41: «Fuente: (BID, 2026a; ANII, 2023; Subrayado, 2026)(La Mañana, 2026)»
- p. 42: «Fuente: (Factum, 2025; Nómade, 2025; Poder Ejecutivo, 2025)(Adams et al., 2026)»
- p. 43: «Fuente: (AGESIC, 2024; Poder Ejecutivo, 2025; UNESCO, 2026)(AGESIC, 2026; Adams et al., 2026)»

**Problema:** dos grupos parentéticos sin separador, como si una segunda tanda de fuentes se hubiera agregado después de cerrar el paréntesis. El defecto aparece exactamente en esos cuatro bloques; el resto de los «Fuente:» del anexo tiene un único paréntesis bien formado.
**Corrección:** un solo paréntesis con punto y coma: «Fuente: (Microsoft, 2025; PwC Uruguay, 2026; Deloitte Uruguay, 2026; UdelaR-FCS, 2026)».

### O-09 · Micro-citas sin año en la misma línea de fuente
**Página:** 38.
**Frases:** «25% de empresas trasladó >40% de pilotos a producción (Deloitte, prom. global).» y «20% de trabajadores uruguayos usa IA con frecuencia (UdelaR-FCS); brecha educativa 41% (terciaria) vs. 4% (primaria).»
**Problema:** en la misma página conviven llamadas con año («PwC Uruguay, ene-2026»), sin año («Deloitte», «UdelaR-FCS») y con abreviatura no definida («prom. global»).
**Corrección:** «(Deloitte Uruguay, 2026; promedio global)» y «(UdelaR-FCS, 2026)».

### O-10 · Dato global atribuido a la oficina local
**Página:** 38.
**Frase:** «25% de empresas trasladó >40% de pilotos a producción (Deloitte, prom. global).»
**Problema:** el dato es del promedio global, pero la única entrada disponible es «Deloitte Uruguay. (2026). Estado de la adopción de IA en empresas (The State of AI in the Enterprise). Enero 2026 (Davos).», que remite a la oficina uruguaya.
**Corrección:** agregar la entrada global de Deloitte o precisar en la llamada que se trata del informe global.

### O-11 · «Fuentes:» descriptivas en lugar de autor-año
**Páginas:** 47 frente a 37–44.
**Frases:** «Fuentes: Uruguay Innova, lanzamiento del Instituto Vidart (7-sep-2026); El Observador, llamados a investigadores (1-oct-2026); transcripción de la reunión con la CUTI (3-ago-2026); El Observador y Búsqueda (designaciones).» frente a «Fuente: (CENIA/CEPAL, 2025; Oxford Insights, 2025)».
**Problema:** el Anexo C abandona la llamada autor-año que el informe declara como norma (p. 34: «Citas en formato autor-año (APA 7; ver sección Referencias)») y pasa a una lista descriptiva con fecha entre paréntesis, sin año de publicación ni remisión a la lista; además cambia el rótulo a plural.
**Corrección:** «Fuentes: Uruguay Innova (2026); El Observador (2026f); Solcre (2026) [transcripción CUTI, 3-ago-2026]; El Observador (2026a).»

---

## Zonas revisadas sin defectos

- **Ortografía del cuerpo corrido (pp. 37–50):** no encontré tildes faltantes ni palabras mal escritas. Los nombres propios y las marcas están escritos de forma uniforme en todo el tramo: hiSofi, metaBIX, Urucap, Tryolabs, Zapia, Infinia, Arkimedes, Foliume, Centinel, AGESIC, ANII, Ceibal, Marvik, Conaprole. «solo» sin tilde se usa de forma consistente (forma admitida por la RAE). Comillas latinas, rayas y flechas (→) se usan de manera uniforme.
- **Encabezados y pies:** el folio impreso coincide con la página del PDF en las 18 páginas; el running head «Inteligencia Artificial en Uruguay · Segunda edición · 2026» es idéntico en todas.
- **Índice (p. 2) vs. páginas:** coinciden los títulos y las páginas de inicio de los tres anexos (30, 35, 46), del glosario (51) y de las referencias (52).
- **Glosario:** sin entradas redundantes ni definiciones circulares (ver G-03).
- **Colofón (p. 54):** limpio, sin erratas.

---

## Los cinco hallazgos más graves

1. **R-15 (+ R-10 a R-14) — la lista de referencias no es una secuencia alfabética (pp. 52–53).** Después de «Universidad de la República, Facultad de Ciencias Sociales» (p. 53, col. izq.) la lista vuelve a la «B» con «Bloomberg Línea» y «Búsqueda»; «Solcre. (2026)» está entre ANII y BID; «Ceibal. (2026)» precede a «Ceibal. (2025)»; «BNamericas» va después de Jung. No se puede localizar una entrada sin leer las cuatro columnas.
2. **R-16 y R-17 — el aparato de fuentes no cierra en ninguna dirección.** Siete entradas nunca se citan («FMI. (2025)…», «Maslej, N., et al. (2026)…», «MCTI Brasil. (2025)…», «Ministerio de Ciencia, Chile. (2025)…», «República Argentina. (2025)…», «International Science Council. (2025)…», «Búsqueda. (2026, 2 de noviembre)…») y cinco fuentes citadas no tienen entrada («(CUTI/CPA Ferrere)», p. 39; «el ClusterUY de investigación reporta 2.240 CPU / >100K GPU», p. 41; «Montos: BID (UR-L1208), Búsqueda y Uruguay XXI.», p. 46; «transcripción de la reunión con la CUTI (3-ago-2026)», p. 47).
3. **R-01 — dos sistemas de fecha conviven en la misma lista (p. 53).** Nueve entradas usan «(2026, 2 de noviembre)» y el resto «(2025). … 15 de julio de 2026.», incluso dentro de la misma columna: «El Observador. (2026e). … Agosto de 2026.» junto a «Infobae. (2026, 14 de octubre)».
4. **G-01 — «CENDIA» no sale de «Centro Nacional de Inteligencia Artificial» (p. 51).** El glosario define una sigla que no corresponde al nombre que despliega, y esa sigla se usa 15 veces sin otra explicación en el informe.
5. **O-04 — «62,3» donde el informe dice «62,32» seis veces (p. 37).** «…arrastra el total (64,98 → 62,3)» introduce una tercera cifra para el mismo dato y rompe la simetría decimal con 64,98, justo en el tramo que construye el argumento sobre décimas de punto.

*(Sexto, si hace falta: **O-08**, las cuatro líneas «Fuente: (…)(…)» de las pp. 38, 41, 42 y 43 — defecto mecánico de maqueta que afecta la trazabilidad de todo el Anexo B.)*

---

## Descartados al pasar a la extracción limpia

Se revisaron y **no se reportan** porque dependían de cómo la maqueta corta las líneas:

- Los cortes de URL dentro de «https» («http» + «s://») en Ceibal 2026, Jobin et al., CENIA/CEPAL 2026 y El Observador 2026e/2026f: aparecen igual en las dos extracciones y no se puede afirmar que sean visibles en el PDF renderizado.
- «INFERIDO«La educación es el sector menos expuesto»» (p. 45): en la extracción limpia la etiqueta va en su propia línea; el pegote era artefacto de la maqueta.
- «(URL1208)» en el recuadro de la p. 46: es la eliminación del guion de fin de línea de «(UR-L1208)», que el propio recuadro escribe bien en la nota al pie.
- No se reporta «13/19 países» (p. 37) frente a «tercero entre 20 países» (p. 4): la p. 4 aclara que «la edición 2026 amplió la medición», así que ambos números pueden ser correctos.
