# Revisión de corrección — «Inteligencia Artificial en Uruguay 2026» (2.ª ed.)

**Tramo revisado:** páginas 19 a 36 (capítulo 2.7 a Anexo B.1).
**Fuente de texto:** `/root/revision-informe-ia/crudo/19.txt` … `36.txt` (orden de lectura limpio) y `texto-crudo-plano.txt`.
**Método:** lectura completa página por página; `hunspell -d es_AR` sobre las 18 páginas; recuento y verificación aritmética de todas las cifras con desglose mediante script.

---

## Resumen

| Categoría | Hallazgos |
|---|---|
| Ortografía (tildes, b/v, c/s/z, h, dobles letras, sino/si no, más/mas, aún/aun) | **0** |
| Erratas, palabras duplicadas o comidas, palabras pegadas | **0** |
| Gramática, sintaxis, concordancia, puntuación y lógica de la frase | **10** |
| Consistencia interna de contenido (cifras, etiquetas, fuentes) | **9** |
| Estilo y tipografía (montos, fechas, nombres, citas) — incluye 2 siglas sin definir | **9** |
| **Total** | **28** |

Por gravedad: **6 graves** (ítems 1-6) · **9 medios** (7-15) · **13 menores** (16-28).

**Zonas limpias:** p. 19, p. 23, p. 27 y p. 35 no tienen ningún defecto verificable. La ortografía del tramo está impecable: no hay una sola falta de tilde, ni confusión b/v, c/s/z, h, ni «sino/si no», «porqué/por qué/porque», «más/mas», «aún/aun», ni palabras repetidas o pegadas. El uso de comillas latinas «» es uniforme y no hay comillas rectas en todo el tramo.

---

# A. Hallazgos graves

### 1. p. 24 (también p. 20, p. 21 y p. 33) — Los US$ 6.500M «en centros de datos» incluyen US$ 200M de una planta solar

> «El data center de Google (~US$ 850M) y el parque de centros de datos de Solaria anunciado en octubre de 2026 (~US$ 5.700M) suman más de US$ 6.500M en centros de datos, a lo que se agrega la Estrategia País del BID (ampliada a ~US$ 5.000M en agosto de 2026).» (p. 24)

**Qué está mal.** La propia p. 21 descompone el proyecto Solaria: «un proyecto de US$ 5.700 millones: US$ 5.500 millones para un parque de centros de datos en régimen de zona franca […] y US$ 200 millones para una planta solar en Florida que lo abastecerá». Con ese desglose, la inversión **en centros de datos** es 850 + 5.500 = **US$ 6.350M** (o 6.420M si se suma Antel), es decir **no** llega a 6.500. El total de 6.500/6.550 solo se alcanza contando los 200M de generación solar, que no son un centro de datos. El mismo error de etiquetado aparece tres veces más:
- p. 20: «pasó los US$ 6.500 millones con el proyecto de Solaria de octubre»;
- p. 21, caja EN SÍNTESIS: «US$ 6.500M en centros de datos anunciados»;
- p. 33, matriz: «Solaria: US$ 5.700M en centros de datos (Canelones y San José) y planta solar (Florida)», donde los 5.700 se atribuyen a centros de datos y la planta figura como adicional.

**Corrección.** O bien rotular: «el proyecto de Solaria (~US$ 5.700M, de los cuales US$ 5.500M son centros de datos y US$ 200M una planta solar)», y dejar el total en «más de US$ 6.400M en centros de datos»; o bien cambiar el rótulo del total: «más de US$ 6.500M de inversión anunciada en infraestructura, incluida la generación solar». En la matriz (p. 33): «Solaria: US$ 5.700M (US$ 5.500M en centros de datos y US$ 200M en planta solar)».

### 2. p. 25 — Frase rota: «sobre a cambio de qué»

> «es una ventana que se cierra sola, y que se está usando sin un criterio público sobre a cambio de qué.»

**Qué está mal.** «sobre a cambio de qué» es agramatical: quedaron pegados dos giros de una versión anterior («un criterio público sobre qué» + «a cambio de qué»). Es la última frase del capítulo 3 antes de la caja de síntesis, en un lugar muy visible.

**Corrección.** «…sin un criterio público sobre qué se gana y a cambio de qué» (o «…sin un criterio público sobre el para qué y el a cambio de qué»).

### 3. p. 28 — «Avances reales en infraestructura» contra el propio puntaje de infraestructura, que bajó

> «El período registró avances reales en las tres áreas que este informe documenta: infraestructura, ecosistema emprendedor y adopción ciudadana.» (p. 28)

**Qué está mal.** El informe mide infraestructura con el ILIA: la p. 30 registra «Infraestructura: 65,27 → 70,46» (2024→2025) y la p. 33 registra para 2026 «infraestructura 67,5». Es decir, el puntaje **cae 2,96 puntos** (70,46 → 67,5). La frase de la conclusión afirma un avance en la única de las tres áreas donde el índice propio muestra retroceso.

**Corrección.** «…avances reales en inversión en infraestructura, ecosistema emprendedor y adopción ciudadana (aunque el puntaje de infraestructura del ILIA bajó de 70,46 a 67,5)», o sustituir «infraestructura» por «inversión en centros de datos».

### 4. p. 24 — «de modo que firmó el convenio»: un no sequitur con verbo repetido

> «en septiembre de 2025 Uruguay firmó el Convenio Marco del Consejo de Europa sobre IA, el primero de América Latina en hacerlo, de modo que firmó el convenio antes de contar con la legislación nacional que lo desarrolle (la obligación nace con la ratificación, que no se registró).»

**Qué está mal.** (a) «de modo que» presenta como consecuencia algo que no se sigue de lo anterior: ser el primero en firmar no implica firmar antes de tener la ley; (b) repite «firmó … firmó el convenio» en la misma oración; (c) el inciso «el primero de América Latina en hacerlo» ya contiene la información que la segunda parte pretende agregar. Es el párrafo central de la Tensión 2.

**Corrección.** «…en septiembre de 2025 Uruguay firmó el Convenio Marco del Consejo de Europa sobre IA, el primero de América Latina en hacerlo. Lo firmó, además, antes de contar con la legislación nacional que lo desarrolle (la obligación nace con la ratificación, que no se registró).»

### 5. p. 26 — «cuatro meses después del cierre de la tabla»: referencia temporal imposible

> «A noviembre de 2026, cuatro meses después del cierre de la tabla, ya se ven los primeros movimientos.»

**Qué está mal.** La Tabla 4 que se acaba de presentar cubre «noviembre de 2026 a noviembre de 2027»; su cierre es noviembre de 2027. Por lo tanto noviembre de 2026 no puede ser «cuatro meses después del cierre». Si la intención era «cuatro meses después de cerrada la lista» (julio de 2026), falta decirlo: la frase, como está, se contradice con el encabezado de la tabla que introduce la Tabla 5.

**Corrección.** «A noviembre de 2026, cuatro meses después de cerrada la lista (julio de 2026), ya se ven los primeros movimientos.» Alternativa: «A un mes del inicio del período de seguimiento ya se ven los primeros movimientos.»

### 6. p. 20 — «se construyó» + «estaban prácticamente terminadas»

> «En el período se construyó el data center de Google en Canelones (~US$ 850 millones), cuya autorización ambiental se otorgó en junio de 2024 y cuyas obras, iniciadas en agosto de 2024, estaban prácticamente terminadas a mediados de 2026.»

**Qué está mal.** Contradicción de aspecto: «se construyó» afirma obra terminada y, dos líneas después, la misma oración dice que las obras «estaban prácticamente terminadas» (es decir, no terminadas). Además «el período» se usa sin delimitarlo en la página.

**Corrección.** «En el período avanzó la construcción del data center de Google en Canelones (~US$ 850 millones), cuya autorización ambiental se otorgó en junio de 2024 y cuyas obras, iniciadas en agosto de 2024, estaban prácticamente terminadas a mediados de 2026.»

---

# B. Hallazgos medios

### 7. p. 28 — «esa dimensión» remite a dos dimensiones y la ventaja de Brasil en infraestructura no cierra

> «En la edición 2025, la distancia se explicaba por Chile (ventaja en talento) y por Brasil (gobernanza e infraestructura): Brasil alcanza 92,9 puntos en esa dimensión y Chile 83,2, frente a los 77,67 de Uruguay (CENIA/CEPAL, 2025).»

**Qué está mal.** (a) «esa dimensión» es anafórico de dos términos («gobernanza e infraestructura»); (b) los 77,67 son, según la p. 30, la **gobernanza** de Uruguay, de modo que 92,9 y 83,2 también son gobernanza: la ventaja de Brasil en **infraestructura** queda sin cifra y, con el desglose de la p. 30 (Uruguay 70,46 vs. Brasil 71,43), es de 0,97 puntos, demasiado pequeña para explicar la brecha; (c) cambio de tiempo verbal dentro de la misma oración («se explicaba» → «alcanza»).

**Corrección.** «…y por Brasil (gobernanza): Brasil alcanza 92,9 puntos en esa dimensión y Chile 83,2, frente a los 77,67 de Uruguay (CENIA/CEPAL, 2025).» Si se quiere mantener infraestructura, hay que dar el par de cifras (71,43 vs. 70,46) y explicar por qué cuenta.

### 8. p. 20 y p. 24 — El BID «enmarca» en una página y «se agrega» en la otra

> p. 20: «El BID enmarcó estas inversiones en su Estrategia País 2026-2030, inicialmente por US$ 4.200 millones y ampliada a ~US$ 5.000 millones en agosto de 2026. Sin contar al BID, la inversión anunciada en centros de datos superaba los US$ 900 millones…»
> p. 24: «…suman más de US$ 6.500M en centros de datos, a lo que se agrega la Estrategia País del BID (ampliada a ~US$ 5.000M en agosto de 2026).»

**Qué está mal.** En la p. 20 el BID es el marco que **contiene** las inversiones (y por eso el total se da «sin contar al BID»); en la p. 24 el mismo monto **se suma**. Un lector que siga la p. 24 suma 6.500 + 5.000 = 11.500M, cifra que no aparece en ninguna parte del informe.

**Corrección.** Unificar el tratamiento: si la Estrategia País enmarca (p. 20), en la p. 24 escribir «…en centros de datos; la Estrategia País del BID (ampliada a ~US$ 5.000M) es el marco que las contiene, no un monto adicional».

### 9. p. 30 y p. 32 — La definición de «CONFIRMADO» exige dos fuentes y varias filas tienen una sola

> ««Confirmado» = al menos dos fuentes independientes; «Verificado» = contrastado contra fuentes primarias entre agosto y noviembre de 2026.» (p. 30)

**Qué está mal.** Hay filas marcadas CONFIRMADO con una única fuente, y en un caso la fuente es la empresa que produjo el dato:
- p. 32: «Deepfakes: ~4.000 anuncios ene-jul 2026; 38× intraperíodo (33→1.244/mes) — CONFIRMADO — (Revelum, 2026)»;
- p. 32: «UdelaR (FCS): 20% uso frecuente de IA generativa; brecha 41% vs 4% — CONFIRMADO — FCS-UdelaR (UdelaR-FCS, 2026)»;
- p. 32: «ASSE: red de telemedicina con 156 nodos, meta 200 en 2026 — CONFIRMADO — Presidencia (gub.uy)»;
- p. 32: «dLocal: US$ 1.094M de ingresos 2025 (+47% interanual) — CONFIRMADO — Earnings 4Q25 (PDF oficial)».

**Corrección.** O se agrega la segunda fuente en esas filas, o se cambia la etiqueta a «Verificado» (que la leyenda define con otro criterio), o se reformula la leyenda: «Confirmado = al menos dos fuentes, salvo indicación expresa en la fila».

### 10. p. 24 — Coma entre dos oraciones independientes

> «El país no retrocedió, avanzó más lento que sus pares.»

**Qué está mal.** Coma splice: dos oraciones con sujeto propio unidas solo por coma, y con valor de contraste, que es justamente donde la coma confunde (parece una enumeración de dos hechos).

**Corrección.** «El país no retrocedió: avanzó más lento que sus pares.»

### 11. p. 29 — «De ahí que … porque»: causa y consecuencia mezcladas

> «De ahí que la pregunta relevante no sea si Uruguay está preparado, porque los índices ya respondieron que sí.»

**Qué está mal.** «De ahí que» introduce una consecuencia de lo dicho antes; la subordinada con «porque» introduce la causa. La oración queda justificando con una causa lo que presenta como consecuencia, y el «de ahí» no remite a nada concreto del párrafo anterior (que habla de las tres elecciones, no de la preparación).

**Corrección.** «La pregunta relevante ya no es si Uruguay está preparado: los índices respondieron que sí.»

### 12. p. 32 — «UdelaR» rompe la grafía usada en el resto del tramo

> «UdelaR (FCS): 20% uso frecuente de IA generativa; brecha 41% vs 4%» … «FCS-UdelaR (UdelaR-FCS, 2026)»

**Qué está mal.** El informe escribe «Udelar» en la p. 19 («Facultad de Psicología, Udelar»), en la p. 26 («Udelar, ANEP o Ceibal») y en la p. 33 («Facultad de Psicología (Udelar)»), y «UdelaR» solo en esta fila. Es la única inconsistencia de nombre institucional del tramo. (La clave de referencia «UdelaR-FCS, 2026» puede quedar como está si es el identificador bibliográfico, pero el cuerpo debe decir «Udelar».)

**Corrección.** «Udelar (FCS): 20% uso frecuente de IA generativa; brecha 41% vs 4%».

### 13. p. 32 — Sigla «FCS» sin desarrollar (no está en el cuerpo ni en el glosario)

> «UdelaR (FCS): 20% uso frecuente de IA generativa; brecha 41% vs 4%»

**Qué está mal.** «FCS» (Facultad de Ciencias Sociales) no se desarrolla en ninguna parte del cuerpo del informe y no figura en el «Glosario de siglas» de la p. 51 (que sí incluye AGESIC, ANII, ASSE, BID, BROU, CENDIA, CUTI, GARI, GIRAI, ILIA, LATU, MIEM, SENCI, URCDP, UTEC y UTE). El lector de la matriz no puede resolverla.

**Corrección.** «Udelar, Facultad de Ciencias Sociales (FCS): 20%…», y agregar FCS al glosario.

### 14. p. 26 — Sigla «ANEP» sin definir: única aparición en todo el informe

> «Udelar, ANEP o Ceibal fijan criterios sobre uso de IA en evaluación; el consejo de Psicología publica su resolución»

**Qué está mal.** «ANEP» aparece una sola vez en las 54 páginas (verificado por búsqueda global), sin desarrollo y sin entrada en el glosario de la p. 51. Es, además, una de las tres instituciones que la tabla señala como responsables de la señal, así que el lector no puede identificar quién es.

**Corrección.** «Udelar, la Administración Nacional de Educación Pública (ANEP) o Ceibal…», y agregar ANEP al glosario.

### 15. p. 20, p. 21 y p. 24 — Dos notaciones para el mismo monto, en la misma página

> p. 20: «se construyó el data center de Google en Canelones (~US$ 850 millones)» y, veinte líneas después, «(Google ~US$ 850M; Antel US$ 70M)»
> p. 20/21: «pasó los US$ 6.500 millones» / caja: «US$ 6.500M»
> p. 24: «(~US$ 850M)», «(~US$ 5.700M)», «más de US$ 6.500M», «~US$ 5.000M»

**Qué está mal.** El mismo importe se escribe «US$ 850 millones» y «~US$ 850M» dentro de la p. 20, y «US$ 6.500 millones» en el cuerpo contra «US$ 6.500M» en la caja de la p. 21. Fuera del tramo, el problema se agrava: la p. 41 escribe «~US$ 400K» para el mismo dato que la p. 20 da como «US$ 400.000». No hay una regla estable (¿cifras redondas en «millones» y de tabla en «M»? La p. 24 usa «M» en cuerpo corrido).

**Corrección.** Fijar una norma y aplicarla en todo el informe: cuerpo en «US$ X millones» / «US$ X.XXX millones»; solo tablas y cajas en «US$ XM». Reemplazar «~US$ 400K» (p. 41) por «~US$ 400.000».

---

# C. Hallazgos menores

### 16. p. 36 — Dos dos puntos en la misma oración y «vs.» en prosa española

> «El perfil es estructuralmente asimétrico: Gobernanza 84,50 y Adopción del sector público 83,22 (GARI 2025) vs. Desarrollo y Difusión 31,19: LATAM es la peor región del mundo en ese pilar.»

**Qué está mal.** Dos dos puntos en una sola oración (el segundo pierde toda función) y abreviatura inglesa «vs.» en texto corrido.

**Corrección.** «El perfil es estructuralmente asimétrico: Gobernanza 84,50 y Adopción del sector público 83,22 (GARI 2025), frente a Desarrollo y Difusión 31,19. LATAM es la peor región del mundo en ese pilar.»

### 17. p. 28 — El 68,4 aparece dos veces en la misma oración

> «El podio regional lo lideran Chile (71,4 pts) y Brasil (68,4 pts en el ILIA 2026), con Uruguay (67,0 pts) a 1,4 puntos de Brasil (68,4 pts).»

**Qué está mal.** Repetición literal del mismo dato (68,4) a ocho palabras de distancia, y el «a 1,4 puntos» ya lo implica. Además «el podio … lo lideran Chile y Brasil» deja al tercero fuera de la frase que anuncia el podio.

**Corrección.** «El podio regional lo completan Chile (71,4 pts), Brasil (68,4) y Uruguay (67,0), a 1,4 puntos del segundo.»

### 18. p. 21 — «capacidad instalada» / «potencia instalada» y confusión entre flujo y stock

> «Los generadores privados incorporaron cerca de 2.000 MW de capacidad instalada, cerca del 40% de la potencia instalada del país, con más de US$ 4.000 millones invertidos.»

**Qué está mal.** Repite «instalada» dos veces en once palabras y mezcla lo incorporado (flujo) con la participación sobre el total (stock): tal como está, puede leerse que los privados agregaron el 40% de la capacidad del país en el período.

**Corrección.** «Los generadores privados incorporaron cerca de 2.000 MW —alrededor del 40% de la potencia instalada del país—, con más de US$ 4.000 millones invertidos.»

### 19. p. 31 — Rango de páginas citado como página suelta

> «PDF oficial GARI 2025 (p.22-23, 67) (Oxford Insights, 2025)»

**Qué está mal.** En APA, un rango de páginas se abrevia «pp.»; «p.22-23» mezcla singular y rango, y falta espacio tras el punto.

**Corrección.** «(pp. 22-23 y 67)».

### 20. p. 32 — Notas de corrección de la edición anterior dentro de la columna «FUENTE PRINCIPAL»

> «LATU (latu.org.uy) + Latitud (latitud.org.uy) + URUPOV. Convenio del 5-sep-2025. La versión anterior presentaba el 97% como precisión alcanzada»
> «Tryolabs Newsroom. La versión anterior decía «una de las nueve AI-native services partners a nivel global, la única de América Latina»: no verificable»

**Qué está mal.** La columna bibliográfica mezcla fuentes con erratas de la 1.ª edición. Ocurre en 2 de las 54 filas y no en el resto, de modo que el lector no sabe si la nota es parte de la fuente o una advertencia editorial. Si la intención es transparentar correcciones, corresponde una nota única al pie del anexo.

**Corrección.** Sacar esas dos frases de la columna y llevarlas a una «Nota de erratas de la segunda edición» al final del Anexo A.

### 21. p. 34 — Las etiquetas de la caja no coinciden con las de las tablas

> «33 Confirmado · 15 Verificado · 5 Parcial · 1 No verificable» (p. 34) frente a «PARCIALMENTE CONFIRMADO» y «NO VERIFICABLE» (pp. 32-33)

**Qué está mal.** «Parcial» no es la etiqueta usada en las tablas («PARCIALMENTE CONFIRMADO»), y «No verificable» aparece sin artículo en la caja. (El conteo en sí es correcto: ver § «Verificado».)

**Corrección.** Usar en la caja las mismas cuatro etiquetas de las tablas, aunque sea abreviadas: «33 confirmadas · 15 verificadas · 5 parcialmente confirmadas · 1 no verificable».

### 22. p. 26 vs. p. 41 — «primer tramo» designa dos cifras distintas

> p. 26: «CENDIA — Ejecución del primer tramo de US$ 10M, llamados abiertos a investigadores y una agenda de trabajo publicada»
> p. 41: «CCLIP del BID de US$ 300M (primer tramo US$ 30M), préstamo US$ 20M con Uruguay Innova.»

**Qué está mal.** «Primer tramo» se usa para US$ 10M (p. 26) y para US$ 30M (p. 41). La p. 31 y la p. 46 llaman al primero «partida inicial» y «préstamo», lo que sugiere que la denominación correcta ya existe en el informe.

**Corrección.** En la p. 26: «Ejecución de la partida inicial de US$ 10M…». Reservar «primer tramo» para los US$ 30M del CCLIP.

### 23. p. 22 — «Tensión 2» sin comillas ni rótulo, contra el uso del resto del informe

> «…sigue sin respuesta legislativa (ver Tensión 2).»

**Qué está mal.** Las tensiones están rotuladas 01 / 02 / 03 en las pp. 23-25 y el Anexo B las cita entre comillas («la «Tensión 1»», p. 39). Aquí queda sin comillas y con numeración arábiga suelta.

**Corrección.** «(ver Tensión 02)» o «(ver «Tensión 2», capítulo 3)», unificado con el resto.

### 24. p. 20 y p. 24 vs. p. 41 — «Estrategia País» / «Estrategia de País»

> p. 20 y p. 24: «Estrategia País 2026-2030» / «la Estrategia País del BID»
> p. 41: «el BID amplió la Estrategia de País 2026-2030 a ~US$ 5.000M»

**Qué está mal.** El nombre del instrumento cambia de una página a otra (con la preposición en la p. 41).

**Corrección.** Unificar en «Estrategia País 2026-2030 del BID» (o «Estrategia de País»), y usarlo igual en las tres páginas.

### 25. p. 22 — El total de deepfakes cubre un período que el desglose no cubre

> «documentó aproximadamente 4.000 deepfakes publicitarios entre enero y julio de 2026. El crecimiento fue de 38 veces dentro del propio período, de 33 anuncios mensuales detectados en enero a 1.244 en junio»

**Qué está mal.** El total es ene-jul, pero la serie mensual que lo respalda termina en junio: no hay dato de julio y el lector no puede reconstruir los 4.000. No es un error aritmético (la razón 1.244/33 = 37,7 sí redondea a 38), pero el desglose no cubre el período del total.

**Corrección.** Agregar el dato de julio («…a 1.244 en junio y X en julio») o acotar el total: «aproximadamente 4.000 entre enero y junio de 2026».

### 26. p. 33 — «(88% con ejemplos)» y «63% de uso diario» sin sujeto explícito

> «Factum: jóvenes de 18 a 34 años, 64% declara usar IA (88% con ejemplos); 63% de uso diario»

**Qué está mal.** No se sabe si el 88% y el 63% son sobre el total de jóvenes o sobre el 64% que declara usar IA; el paréntesis queda sin verbo.

**Corrección.** «64% declara usar IA (y 88% de ellos da ejemplos concretos); 63% la usa a diario».

### 27. p. 31 — Granularidad distinta en la columna ESTADO

> «VERIFICADO 26-AGO» … «VERIFICADO 27-AGO» … «VERIFICADO NOV-2026»

**Qué está mal.** En la misma columna conviven fecha con día (sin año) y mes con año. La leyenda de la p. 30 habla de un período («entre agosto y noviembre de 2026»), así que el día exacto no aporta y sí rompe la lectura de la columna.

**Corrección.** Uniformar en «VERIFICADO AGO-2026» / «VERIFICADO NOV-2026».

### 28. p. 36 — La línea de fuentes no incluye la fuente del dato de 2026 que usa el bloque

> «ILIA 2026 (20-oct-2026): 67,0 pts, 3° regional detrás de Chile (71,4) y Brasil (68,4); la distancia con Chile se reduce a 4,4 pts.» … «Fuente: (CENIA/CEPAL, 2025; Oxford Insights, 2025; Adams et al., 2026)»

**Qué está mal.** El bloque N1 usa tres datos del ILIA 2026 (67,0; 71,4; 68,4) pero la línea de fuentes solo cita CENIA/CEPAL **2025** (más GARI y GIRAI). El bloque N2 repite el problema: «las cuatro ediciones del ILIA (Uruguay: 54,99 → 64,98 → 62,32 → 67,0)» con «Fuente: (CENIA/CEPAL, 2025; Oxford Insights, 2025)».

**Corrección.** Agregar «CENIA/CEPAL, 2026» a las dos líneas de fuente de la p. 36.

---

# Verificado y correcto (no requiere cambios)

Se comprobó una por una la aritmética de todo el tramo. **Cierran bien:**

- **64 MW → 560 GWh/año** (p. 20): 64 MW × 8.760 h = 560.640 MWh ✓.
- **Solaria**: 5.500 + 200 = 5.700 ✓ (p. 21). El problema no es la suma sino el rótulo (hallazgo 1).
- **«superaba los US$ 900 millones»** (p. 20): 850 + 70 = 920 ✓.
- **«Multiplica por casi siete la inversión de Google»** (p. 21): 5.700 / 850 = 6,7 ✓.
- **«entre tres y seis veces»** (p. 21): 200/64 = 3,1 y 400/64 = 6,25 ✓.
- **«38 veces»** (p. 22 y p. 32): 1.244 / 33 = 37,7 ✓.
- **Matriz del Anexo A** (p. 34): 33 + 15 + 5 + 1 = **54** ✓, y conté las filas de las pp. 30-34: 4 + 18 + 16 + 14 + 2 = **54** ✓. El reparto por estado también coincide fila por fila (33 CONFIRMADO, 15 VERIFICADO, 5 PARCIALMENTE CONFIRMADO, 1 NO VERIFICABLE).
- **Aritmética del Anexo B** (p. 36): 62,32 − 60 = 2,32 ✓; 70,56 − 62,32 = 8,24 ✓; 71,4 − 67,0 = 4,4 ✓.
- **Conclusión** (p. 28): 68,4 − 67,0 = 1,4 ✓.
- **«cinco veces inferior»** (p. 23): 30 / 6 = 5 ✓.
- **GIRAI** (p. 24 y p. 31): 19° → 22° = tres posiciones ✓; 44,09 → 56,99 ✓.
- **«~2.000 MW … ~40% del total»** (p. 21 y p. 33): 2.000 / 5.000 = 40% ✓, coherente entre página y matriz.
- **96% urbano / 70% rural** (p. 25): idéntico al gráfico de la p. 16 ✓.
- **Cifras repetidas entre páginas, sin variantes:** 0,71% (pp. 20, 24, 27, 28, 29, 33); 6% / 30% (pp. 23, 25, 26, 28); 77% (pp. 22, 24, 32); 69,6% (pp. 22, 32); 11,9% / 48,3% (pp. 19, 33); 12% / 25% (pp. 19, 33); 62,11 → 58,86 (pp. 24, 30); 77,67 (pp. 28, 30); 84,50 / 83,22 / 31,19 (pp. 34, 36); 58,47 y 55° (pp. 31, 36); 67,0 / 71,4 / 68,4 (pp. 28, 33, 36); 1,6 GW y 500 kV (pp. 21, 26, 33); 200 MW (pp. 21, 27); 64 MW (pp. 20, 21); 850M (pp. 20, 24, 32, 41); 5.700M (pp. 21, 24, 33, 41); 10M y 30M del CENDIA (pp. 26, 31, 46).
- **Estructura de las tablas 4 y 5:** las siete señales son las mismas y en el mismo orden; «1 de 7» de la p. 27 coincide con la única fila «AVANZA» ✓.
- **Fechas y hechos repetidos:** AAP jun-2024, obras ago-2024, recurso de cuatro familias en julio de 2026, Antel 11-ago-2026 con 250 empleos, Solaria 14-16 oct-2026: coherentes entre pp. 20-21, 27 y 32-33 ✓.

**Convenciones que se cumplen en todo el tramo:** coma decimal y sin espacio antes del signo % (0,71%, 69,6%, 22,5%); punto para miles (2.240, 100.000, 6.500); comillas latinas «»; «US$» con espacio antes de la cifra; nombres ANII, AGESIC, Ceibal, CEPAL, LATU, MIEM, UTE, Antel y UTEC escritos siempre igual.

---

# Observaciones que no reporté como defecto (y por qué)

- **Cortes de palabra o de cifra al final de línea** («US$» / «6.500M» en p. 24; «Montevideo-Can elones» en p. 25; «UR-L1208» / «URL1208»): son efectos de la maqueta y la extracción, no erratas de texto.
- **Etiquetas TEXTUAL / INFERIDO del bloque N2 de la p. 36**: en el texto extraído quedan desplazadas respecto de sus enunciados y hay un «TEXTUAL» final sin enunciado. Puede ser artefacto de la disposición en dos columnas; conviene mirarlo en el PDF paginado antes de tocar nada.
- **Cifras de adopción con universos distintos** (22,5% poblacional, 41,8% CEPE/UTDT, 64% en jóvenes de 18-34, 20% de trabajadores): no se contradicen porque miden poblaciones diferentes, y el Anexo B (p. 38) lo explicita.
- **«data center» / «centro de datos» / «centro de cómputo»**: alternancia de registro aceptada; no la cuento como inconsistencia.

---

*Revisión limitada a las páginas 19-36. Los hallazgos 15, 22, 24 y 28 citan páginas fuera del tramo (p. 41, p. 46, p. 39) solo como evidencia de contraste; el defecto señalado está siempre en una página del tramo.*
