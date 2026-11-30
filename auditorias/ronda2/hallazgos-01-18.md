# Revisión de corrección — «Inteligencia Artificial en Uruguay 2026», páginas 1–18

**Alcance:** lectura completa de `/root/revision-informe-ia/paginas/01.txt` … `18.txt` (texto extraído con `pdftotext -layout`).
**Método:** lectura íntegra + `hunspell -d es_AR` sobre las 18 páginas + búsquedas sistemáticas de «sólo/solo», «mas/más», «aun/aún», «sino/si no», palabras duplicadas, palabras pegadas, comillas, porcentajes, formatos de moneda y fecha, y siglas.
**Criterio:** las citas se transcriben tal como están en el archivo, con los espacios de maqueta normalizados (el `-layout` inserta sangrías y corta líneas; eso **no** se reporta como error). No se reportan nombres propios, siglas correctas ni anglicismos de uso corriente (*deepfakes*, *sandbox*, *data center*, *startup*, *seed*, *VC*).

**Total: 25 hallazgos** — 5 de consistencia interna (datos), 8 de gramática/concordancia/sintaxis, 7 de estilo y tipografía, 5 de siglas, **0 de ortografía**.

---

## A. Inconsistencias internas (cifras, datos, tablas)

### A1 · Página 7 (y 8) — Dos juegos de cifras para las mismas dimensiones, sin decir a qué edición pertenece cada uno · **severidad alta**

> «Las dimensiones del ILIA se mueven en direcciones opuestas. Mientras la gobernanza de IA mejoró de 69,43 a 77,67 puntos y la infraestructura tecnológica subió de 65,27 a 70,46 (en 2025 Brasil, con 71,43, pasó a liderar la subdimensión y Uruguay quedó 2°), mientras que el talento humano cayó de 62,11 a 58,86 puntos.»

> «Uruguay recupera puntaje (de 62,32 a 67,0) y queda a 1,4 puntos de Brasil, con 79,4 puntos en gobernanza y 67,5 en infraestructura, y avanza tres posiciones en la dimensión de investigación, desarrollo y adopción.»

> «El ILIA 2026 también publica el desglose (gobernanza 79,4; infraestructura 67,5; I+D y adopción 65,1), pero pasó a tres dimensiones en lugar de cuatro, así que no se grafica en la misma serie.» (p. 8)

**Qué está mal:** el párrafo 2 de la página 7 va dentro de la sección del **ILIA 2026** y no dice a qué edición corresponden 77,67 / 70,46 / 58,86. La Figura 1 (p. 8) los asigna a **ILIA 2025** (2024: 69,43 y 65,27 → 2025: 77,67 y 70,46). Pero el párrafo 3 y la página 8 dan para **2026** gobernanza 79,4 e infraestructura 67,5. Resultado: el lector tiene dos valores distintos de «gobernanza» y dos de «infraestructura» para lo que parece la misma edición, y el texto afirma que la infraestructura **subió** cuando el dato 2026 (67,5) es **menor** que el de 2025 (70,46).
**Corrección:** rotular explícitamente el párrafo 2 como «Entre el ILIA 2024 y el ILIA 2025, las dimensiones se movieron en direcciones opuestas: …» y, en el párrafo 3, aclarar que 79,4 / 67,5 / 65,1 son las tres dimensiones nuevas de 2026 y **no** comparables con las cuatro anteriores (como ya se advierte en p. 8). Conviene además revisar si la afirmación «la infraestructura tecnológica subió» debe quedar referida solo al tramo 2024-2025.

### A2 · Página 12 — La inversión en IA (US$ 56 M) supera la del «ecosistema entero» (US$ 43 M) · **severidad alta**

> «El período 2025-2026 registró nueve rondas de inversión en startups uruguayas de IA, verificadas por un total superior a US$ 56 millones (Tabla 2). En todo el ecosistema, no solo en IA, los socios de Urucap (la asociación de capital de riesgo) invirtieron más de US$ 43 millones en startups uruguayas entre enero de 2025 y junio de 2026.»

**Qué está mal:** «En todo el ecosistema, no solo en IA» presenta 43 M como el total del ecosistema, y ese total es **menor** que los 56 M que el mismo párrafo atribuye solo a IA. Aunque la cifra de Urucap mida únicamente a sus socios (fondos locales) y las rondas de IA las hayan liderado fondos extranjeros, la redacción produce una contradicción aritmética evidente.
**Corrección:** «Fuera de la IA, y solo entre los socios de Urucap —la asociación de capital de riesgo—, la inversión en startups uruguayas entre enero de 2025 y junio de 2026 superó los US$ 43 millones» (o «En el resto del ecosistema…»), explicitando que 43 M **no** es el total del ecosistema sino lo invertido por ese grupo de fondos.

### A3 · Páginas 15-16 — La fila «Educación» de la Tabla 3 no coincide con el caso que describe el texto · **severidad media**

Texto (p. 15): «En educación, Ceibal reporta que tres de cada cuatro docentes de educación primaria y media ya utilizan IA en sus prácticas educativas, principalmente para preparar contenidos, diseñar actividades y generar materiales.»

Tabla 3 (p. 16): «Ceibal: pensamiento computacional e IA (96% de escuelas urbanas; 70% de rurales)» — estado «Operativo».

**Qué está mal:** el texto afirma que la Tabla 3 resume los casos del capítulo («La adopción de IA en Uruguay se distribuye de manera heterogénea entre sectores (Tabla 3)»), pero la fila de Educación cambia el caso (pensamiento computacional en vez de uso docente de IA) y cambia el indicador (cobertura de escuelas en vez de proporción de docentes). Las cifras 96% / 70% no aparecen ni se explican en el cuerpo y miden otra cosa (cobertura de Ceibal, no adopción de IA).
**Corrección:** unificar: o la fila dice «Ceibal: uso docente de IA (tres de cada cuatro docentes)», o el texto incorpora el dato de cobertura (96% urbanas / 70% rurales) explicando que es cobertura de pensamiento computacional, no adopción de IA.

### A4 · Página 9 — La fila «Posición ILIA» de la Tabla 1 mete dos ediciones en una sola celda · **severidad media**

> «3° (ILIA 2026: 67,0 pts; ILIA 2025: 62,32)»

**Qué está mal:** la columna se llama «NOVIEMBRE 2026» y debería contener el dato vigente; la celda mezcla el valor de 2026 con el de 2025 sin decir por qué. La columna «ABRIL 2025», en cambio, cita «ILIA 2024: 64,98 pts», que era el dato vigente en esa fecha. El criterio no es homogéneo entre columnas y la comparación «= SIN CAMBIO» queda apoyada en dos ediciones distintas.
**Corrección:** dejar en la celda de noviembre solo «3° (ILIA 2026: 67,0 pts)» y, si se quiere mostrar la evolución, agregar la referencia a 2025 en la columna «Variación» o en una nota al pie de tabla.

### A5 · Página 7 — «las dos ediciones» cuando el informe maneja tres · **severidad baja**

> «En las dos ediciones, estos tres países son los únicos que superan los 60 puntos en la región, umbral que los clasifica como «pioneros».»

**Qué está mal:** el informe habla de ILIA 2024, 2025 y 2026 (p. 5: «en el ILIA 2024, 2025 y 2026»), y la página 9 usa las tres. «Las dos ediciones» es ambiguo: no se sabe si excluye 2024 o 2026.
**Corrección:** «En las ediciones 2025 y 2026» (o «En las tres ediciones»), según corresponda.

---

## B. Gramática, concordancia y sintaxis

### B1 · Página 18 — «se le dan» por «se les dan» · **severidad media**

> «entre los jóvenes de 18 a 34 años, el 64% declara espontáneamente que usa IA y el 88% lo reconoce cuando se le dan ejemplos concretos»

**Qué está mal:** el complemento indirecto es plural («a los jóvenes»): corresponde «se **les** dan». Es el error de concordancia más visible del tramo.
**Corrección:** «…cuando se les dan ejemplos concretos».

### B2 · Página 11 — «como socio implementador» con dos sujetos · **severidad media**

> «con la Secretaría Nacional de Ciencia (SENCI) y la ANII como socio implementador.»

**Qué está mal:** son dos instituciones (SENCI y ANII) y el atributo va en singular. Además, la ANII ya figura en la enumeración anterior de la misma frase («LATU, Ceibal, ANII, AGESIC, Antel…»), con lo que aparece dos veces en una oración.
**Corrección:** «…con la Secretaría Nacional de Ciencia (SENCI) y la ANII como **socios implementadores**», y quitar la ANII de la enumeración previa.

### B3 · Página 7 — «Mientras … mientras que» en la misma oración · **severidad media**

> «Mientras la gobernanza de IA mejoró de 69,43 a 77,67 puntos y la infraestructura tecnológica subió de 65,27 a 70,46 (…), mientras que el talento humano cayó de 62,11 a 58,86 puntos.»

**Qué está mal:** el «mientras» inicial ya establece el contraste; el «mientras que» final lo duplica y deja la oración colgando de dos conectores. A eso se suma un paréntesis de 90 caracteres entre el sujeto y su verbo.
**Corrección:** «Mientras la gobernanza de IA mejoró de 69,43 a 77,67 puntos y la infraestructura subió de 65,27 a 70,46 —en 2025 Brasil, con 71,43, pasó a liderar la subdimensión y Uruguay quedó 2°—, el talento humano cayó de 62,11 a 58,86 puntos.»

### B4 · Página 3 — Comparación incompleta («la gente» vs. «en un país») · **severidad media**

> «Uruguay es uno de los tres países mejor preparados de América Latina para la inteligencia artificial, y la gente la usa más que en cualquier otro país de Sudamérica.»

**Qué está mal:** se compara «la gente» con «en cualquier otro país»; faltan los términos homogéneos (personas con personas).
**Corrección:** «…y su población la usa más que la de cualquier otro país de Sudamérica».

### B5 · Páginas 3 y 4 — «anularlos» sin antecedente masculino · **severidad media**

> «la proporción de notas «excelente» pasó del 11,9% al 48,3%, y los propios docentes pidieron anularlos.» (p. 3)

> «las notas «excelente» de los parciales virtuales saltaron del 11,9% al 48,3% y los docentes pidieron anularlos.» (p. 4)

**Qué está mal:** el único plural expreso es «notas» (femenino); «anularlos» solo se entiende si el antecedente es «los parciales», que en esas dos frases no aparece (sí aparece en el cuerpo del capítulo 2.6: «Los docentes pidieron anular los parciales virtuales»).
**Corrección:** «…pidieron anular los parciales» (o «anularlas», si se prefiere referir a las notas). Aplicar el mismo arreglo en ambas páginas.

### B6 · Página 15 — «corría» por un hecho terminado · **severidad baja**

> «La primera fase, que sólo distingue si hay soja o no, corría entre abril y junio de 2026»

**Qué está mal:** el informe se publica en noviembre de 2026 y la fase ya terminó; el imperfecto («corría») deja la acción como telón de fondo, no como hecho cerrado. Choca además con «distingue» en presente dentro de la misma frase.
**Corrección:** «La primera fase, que solo distingue si hay soja o no, se extendió entre abril y junio de 2026» (o «corrió»).

### B7 · Página 18 — «advirtiendo por» · **severidad baja**

> «enviaron una carta al decanato, a la dirección de la licenciatura y a la asociación de docentes advirtiendo por un rendimiento «extremadamente alto e inusual»»

**Qué está mal:** *advertir* rige «de» o «sobre»; «advertir por» no es la preposición del verbo (se usa «alertar por»).
**Corrección:** «…advirtiendo **sobre** un rendimiento «extremadamente alto e inusual»» (o «alertando por»).

### B8 · Página 8 — Condicional impropio en un dato de adopción · **severidad baja**

> «cerca de la mitad de sus grandes empresas la usaría, según la estimación del ILIA (no hay estadísticas oficiales), frente al 27,6% del promedio regional»

**Qué está mal:** «usaría» sugiere hipótesis contrafactual, pero se está informando una estimación de adopción efectiva. El condicional además debilita la comparación con el 27,6% regional, que se enuncia en presente.
**Corrección:** «…cerca de la mitad de sus grandes empresas la usa, según la estimación del ILIA…».

---

## C. Estilo y tipografía

### C1 · «sólo» / «solo» conviven en el mismo texto y en la misma página · **severidad media**

Misma página 6, tres líneas de distancia:

> «Es el único de los tres que compara **sólo** dentro de la región.»
> «Cuando en este informe aparecen dos cifras juntas, **sólo** se comparan si salen del mismo estudio…»
> «Dos cifras juntas **solo** se comparan si salen del mismo estudio y miden a la misma población.»

Y en el resto del tramo predomina la forma sin tilde: «solo el 6%» (p. 9), «solo el 25%» (p. 9), «no solo en IA» (p. 12), «un solo trimestre» (p. 17); contra «sólo distingue» (p. 15).

**Qué está mal:** no hay criterio único; peor aún, el mismo enunciado aparece con tilde en el cuerpo y sin tilde en el recuadro de la misma página.
**Corrección:** optar por «solo» sin tilde en todo el informe (recomendación de la RAE) y corregir las tres apariciones con tilde (p. 6 ×2, p. 15).

### C2 · «Udelar» / «UdelaR» · **severidad media**

> «En una facultad de la **Udelar**» (p. 4) · «(Instituto Pasteur–**Udelar**, 2025)» (p. 15)
> «(**UdelaR**-FCS, 2026)» (p. 9) · «la Universidad de la República (**UdelaR**-FCS, 2026)» (p. 17)

**Qué está mal:** la misma institución aparece con dos grafías. Además, en p. 11 se escribe el nombre completo «Universidad de la República» sin sigla, lo que impide fijar la forma canónica.
**Corrección:** elegir una («Udelar», la más extendida) y aplicarla en las cuatro apariciones, incluida la cita de fuente «Udelar-FCS».

### C3 · Cifras de dinero: «millones» vs. «M» · **severidad media**

> «US$ 6.500 millones» (p. 3 y p. 4) · «US$ 30 millones» y «US$ 10 millones» (p. 11) · «US$ 43 millones» (p. 12)
> frente a «US$ 5.700M» y «US$ 1.094M» (p. 9) · «US$ 10M» (p. 12) · «US$ 56,3M», «US$ 19,3M», «US$ 5M», «US$ 10,0M» (p. 13) · «US$ 56M» (p. 14)

**Qué está mal:** dos convenciones para la misma magnitud. La abreviatura «M» es anglicada y en un texto en español compite con «millones»; dentro de una misma tabla (p. 9) el encabezado dice «MONTO (US$)» y las celdas usan «M», lo que duplica la unidad.
**Corrección:** una sola convención: «US$ 5.700 millones» en cuerpo y, si se abrevia en tablas y gráficos, hacerlo siempre igual y aclararlo en el encabezado («en millones de US$»), sin la «M» adosada al número.

### C4 · Fechas: dos sistemas · **severidad baja**

> «−5,8% vacantes **Q1 2026**» (p. 9) frente a «cayeron 5,8% en el **primer trimestre** de 2026» (p. 17)

y en el mismo tramo: «sep 2026», «jul 2026», «oct 2026» (p. 9), «2° sem 2025» (p. 8), «20 de octubre de 2026» (p. 7), «a comienzos de noviembre de 2026» (p. 11).

**Qué está mal:** «Q1» es notación inglesa y además es el único lugar donde se usa; el resto del informe escribe el trimestre en español. Las abreviaturas de mes conviven con fechas desarrolladas sin regla visible (tabla vs. cuerpo).
**Corrección:** «−5,8% de vacantes en el primer trimestre de 2026» en la Tabla 1; reservar las abreviaturas de mes para tablas y gráficos y mantenerlas idénticas entre sí.

### C5 · Referencias normativas con tres formatos · **severidad baja**

> «datos (Ley 18.331, 2008)» (p. 5) · «creado por la Ley 20.212/2023» (p. 10) · «entró en vigor el Decreto 276/2025 (Poder Ejecutivo, 2025)» (p. 10)

**Qué está mal:** la primera usa coma entre número y año; las otras, barra. Y en el decreto el año se repite dos veces en cuatro palabras (276/**2025** y «Poder Ejecutivo, **2025**»).
**Corrección:** unificar en «Ley 18.331/2008», «Ley 20.212/2023», «Decreto 276/2025» y eliminar la cita redundante: «el Decreto 276/2025 del Poder Ejecutivo».

### C6 · «data centers» vs. «centros de datos» · **severidad baja**

> «Data centers | Google, anunciado | Obras casi terminadas (jul 2026)…» (Tabla 1, p. 9) frente a «la planificación de centros de datos con criterios de sostenibilidad» (p. 11) y «anuncios de centros de datos» (p. 3).

**Qué está mal:** el informe usa «centros de datos» en el cuerpo y «data centers» en la tabla; no hay regla de excepción.
**Corrección:** «Centros de datos» en la primera columna de la Tabla 1 (o definir una vez que se usarán como sinónimos).

### C7 · Página 7 — «en 2025» repetido y sujeto que no ejecuta la acción · **severidad baja**

> «El Government AI Readiness Index 2025 de Oxford Insights confirma la tercera posición latinoamericana, con 58,47 puntos y el puesto 55 global en 2025, cifra que corrige la edición anterior, donde figuraba con 62,21 puntos y el puesto 47 global.»

**Qué está mal:** «2025» aparece dos veces en la misma oración (en el nombre del índice y como año del dato); y «cifra que corrige la edición anterior» atribuye la corrección a la cifra, cuando lo que corrige es la nueva edición del índice.
**Corrección:** «…con 58,47 puntos y el puesto 55 global, datos que corrigen los de la edición anterior, donde figuraba con 62,21 puntos y el puesto 47.»

---

## D. Siglas

### D1 · Página 4 — CENIA y CEPAL se usan sin desarrollar en ningún punto del tramo · **severidad media**

> «CENIA/CEPAL, octubre de 2026» · «CENIA/CEPAL, 2026; Prensa Latina»

**Qué está mal:** primera aparición de ambas siglas, en el pie de la primera cifra del informe, sin desarrollo. No se desarrollan ni en el capítulo 2 ni en 2.1 (p. 7: «presentado por CENIA y CEPAL el 20 de octubre de 2026», tampoco). CEPAL es de uso general, CENIA no.
**Corrección:** en la primera aparición: «CENIA (Centro Nacional de Inteligencia Artificial de Chile) y CEPAL (Comisión Económica para América Latina y el Caribe)».

### D2 · Páginas 4 y 11 — ANII, LATU y BID sin desarrollar · **severidad media**

> «ANII, dato 2023» (p. 4) · «Su integración es amplia: LATU, Ceibal, ANII, AGESIC, Antel, ministerios y universidades…» (p. 11) · «financiado con un préstamo del BID de US$ 30 millones» (p. 11)

**Qué está mal:** tres siglas institucionales uruguayas/regionales que el lector no especializado no puede resolver, en su primera aparición y sin glosa. La ANII vuelve a aparecer sin desarrollo en p. 13 («SaaSholic (Brasil), ANII»).
**Corrección:** desarrollar en la primera aparición: «ANII (Agencia Nacional de Investigación e Innovación)», «LATU (Laboratorio Tecnológico del Uruguay)», «BID (Banco Interamericano de Desarrollo)». El glosario de la p. 51 no reemplaza la primera mención.

### D3 · Página 10 — AGESIC definida solo por descripción, nunca por nombre · **severidad baja**

> «En agosto de 2025 AGESIC (la agencia estatal de gobierno digital) presentó ante el Parlamento una hoja de ruta»

**Qué está mal:** se da una perífrasis en lugar del nombre oficial, y la sigla sigue sin correspondencia verificable para el lector (el desarrollo «Agencia de Gobierno Electrónico y Sociedad de la Información y del Conocimiento» solo aparece en el glosario).
**Corrección:** «AGESIC (Agencia de Gobierno Electrónico y Sociedad de la Información y del Conocimiento)».

### D4 · Páginas 6-7 — ILIA y GIRAI definidas dos veces, y la primera mención de ILIA (p. 4) sin definir · **severidad media**

> p. 6: «ILIA (CENIA/CEPAL) mide, sobre 100 puntos…» · p. 7: «el Índice Latinoamericano de Inteligencia Artificial (ILIA) 2026»
> p. 6: «GIRAI (Global Index on Responsible AI) no mide preparación sino responsabilidad» · p. 7: «En el Índice Global de IA Responsable (GIRAI), Uruguay descendió tres posiciones»

**Qué está mal:** el informe define dos veces cada sigla, una en inglés y otra en español, y ninguna de las dos definiciones está en la primera aparición (ILIA se usa desde la p. 4; GIRAI, desde la p. 6, donde se desarrolla en inglés y se vuelve a desarrollar en español una página después).
**Corrección:** desarrollar una sola vez, en la primera mención y en español —«Índice Latinoamericano de Inteligencia Artificial (ILIA)» en p. 4 y «Índice Global de IA Responsable (GIRAI)» en p. 6— y usar solo la sigla después. Si se conserva el nombre inglés, darlo entre paréntesis una única vez.

### D5 · Páginas 9 y 17 — «FCS» sin desarrollar · **severidad baja**

> «apenas el 20% usa IA generativa con frecuencia en su empleo (UdelaR-FCS, 2026)» (p. 9) · «según la encuesta de la Universidad de la República (UdelaR-FCS, 2026)» (p. 17)

**Qué está mal:** el sufijo «FCS» (Facultad de Ciencias Sociales) no se desarrolla en ninguna de las dos apariciones ni se explica la relación con la encuesta citada.
**Corrección:** en la primera aparición: «(encuesta de la Facultad de Ciencias Sociales, Udelar-FCS, 2026)».

---

## E. Ortografía

**Sin hallazgos.** Se pasó `hunspell -d es_AR` sobre las 18 páginas: los únicos términos marcados son nombres propios, siglas, marcas y anglicismos admitidos (Zapia, Tryolabs, ARKIMEDES, *sandbox*, *deepfakes*, etc.). Revisión manual de tildes, b/v, c/s/z, h y dobles letras: no se encontró ninguna falta. «sino» (p. 6) y «si no» no aparecen mal usados; no hay «porqué/porque» ni «aun/aún» mal empleados; «más/mas» correcto en todas las apariciones.

---

## Zonas limpias (verificadas y sin defectos)

- **Página 1 (portada):** limpia.
- **Página 2 (índice y presentación):** el índice coincide con las páginas reales de todo el tramo revisado (Introducción 5, Resultados 6, 2.1 → 7, 2.2 → 10, 2.3 → 12, 2.4 → 15, 2.5 → 17, 2.6 → 18), y los títulos del índice coinciden palabra por palabra con los de las secciones. Sin hallazgos.
- **Página 5:** solo la referencia «Ley 18.331, 2008» (C5). Nada más.
- **Página 10:** solo AGESIC (D3) y el formato de las normas (C5). El resto del capítulo 2.2 está correcto.
- **Página 13:** solo el formato monetario (C3). La aritmética de la tabla cierra: 19,3 + 13,5 + 13,5 + 3,5 + 2,0 + 1,5 + 1,0 + 1,0 + 1,0 = 56,3; sin Centinel, 54,8; las seis rondas menores, 10,0. Sin errores.
- **Página 14:** solo el formato monetario en el recuadro (C3).
- **Página 17:** solo «UdelaR» (C2) y el formato de fecha (C4, por contraste con p. 9).
- **Porcentajes:** criterio único en las 18 páginas — coma decimal y **sin** espacio antes del signo («0,71%», «22,5%», «5,8%», «100%», «≈50%»). No hay excepciones.
- **Comillas:** todas angulares («»), siempre en pares y balanceadas en las 18 páginas. No hay comillas inglesas ni rectas.
- **Separador de miles:** punto, sin excepciones («6.500», «5.700», «1.094», «8.700»).
- **Palabras duplicadas o pegadas:** no se detectó ninguna («la la», «de de», palabras sin espacio).
- **Cifras que cierran internamente:** 6.500 ≈ 850 (Google) + 5.700 (Solaria); 19% ≫ 6% («tres veces más»); 22,5% > 22,0% > 20,8% > 16,3%; 11,9% → 48,3% y 20,2% → 26,5% idénticos en p. 3, p. 4 y p. 18; GIRAI 19° → 22° = «tres posiciones»; 62,32 → 67,0 y 68,4 − 67,0 = 1,4.

---

## Resumen para el editor

| Categoría | Hallazgos | Gravedad |
|---|---|---|
| A. Consistencia interna (datos, tablas) | 5 | 2 altas, 2 medias, 1 baja |
| B. Gramática, concordancia, sintaxis | 8 | 4 medias, 4 bajas |
| C. Estilo y tipografía | 7 | 3 medias, 4 bajas |
| D. Siglas | 5 | 3 medias, 2 bajas |
| E. Ortografía | 0 | — |
| **Total** | **25** | 3 altas · 12 medias · 10 bajas |

**Los cinco más graves**

1. **p. 7** — «la infraestructura tecnológica subió de 65,27 a 70,46», cuando el dato 2026 que el propio informe publica (67,5) es menor: dos juegos de cifras para las mismas dimensiones, sin decir a qué edición pertenece cada uno.
2. **p. 12** — «En todo el ecosistema, no solo en IA, los socios de Urucap… invirtieron más de US$ 43 millones», menos que los US$ 56 millones que el párrafo anterior atribuye solo a IA.
3. **pp. 15-16** — la fila «Educación» de la Tabla 3 (96% / 70%, pensamiento computacional) no es el caso que describe el texto (tres de cada cuatro docentes usan IA).
4. **p. 18** — «cuando se le dan ejemplos concretos»: debe ser «se les dan».
5. **p. 11** — «la Secretaría Nacional de Ciencia (SENCI) y la ANII como socio implementador»: dos sujetos, atributo en singular («socios implementadores»), y la ANII repetida en la misma frase.
