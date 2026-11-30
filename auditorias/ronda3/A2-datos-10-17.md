# Auditoría A2 — páginas 10 a 17 (2.2, 2.3, 2.4 y 2.5)

**Informe «Inteligencia Artificial en Uruguay 2026» (2.ª edición).** Verificación sin edición del original.
**Fecha:** 30 de noviembre de 2026.
**Alcance:** pp. 10-17 del PDF. Cuatro encargos: (1) Tabla 2 ronda por ronda y encaje «startup de IA»; (2) Advice/CUTI; (3) casos de uso; (4) BID UR-L1208.
**Restricciones cumplidas:** no se modificó ningún archivo del informe. Solo se escribió este documento.
**Presupuesto:** **34 invocaciones web** (21 `web_search` + 8 `web_extract` + 5 de navegador) sobre un tope de 35; ~45 URL tocadas. Registro completo al final.

> **Advertencia de método, otra vez.** El backend de búsqueda devolvió resultados no pertinentes (pornografía, diccionarios, foros de autos) en **17 de 21** consultas, sobre todo en consultas en inglés y con cifras sueltas. Bing y Google bloquearon o devolvieron resultados degradados; el RSS de Bing devolvió contenido basura. La verificación se hizo yendo a **fuente primaria por URL conocida** (sitio de la empresa, comunicado, página de proyecto del BID, PDF del monitor) y no por búsqueda de la frase. Donde no se pudo abrir la fuente, se dice.

> **Lo que NO se auditó.** El relato institucional de pp. 10-11 (aprobación de la Estrategia, Cumbre BRICS, Decreto 276/2025, Convenio de Europa, renuncia de Mordecki, deepfakes, memorando con España, Consejo Empresarial de Ética) quedó fuera de estos cuatro encargos y **no se re-verificó**. Tampoco se auditaron una por una las filas de Horizon AI, Arkimedes y hiSofi (solo se comprobó su aritmética). No debe leerse este documento como cobertura completa de las ocho páginas.

---

## 1. Tabla de veredictos

| # | Afirmación (texto literal + página) | Veredicto | Evidencia (fuente, fecha, enlace) | Análisis |
|---|---|---|---|---|
| 1 | «El período 2025-2026 registró nueve rondas de inversión en startups uruguayas de IA, verificadas por un total superior a US$ 56 millones» (p. 12) | **IMPRECISO — cifra inflada** | BID/LatamList/Foliume/metaBIX (ver filas 4-8) + nota propia de la p. 13 | El total no es del período ni del universo que el título declara: incluye Infinia (US$ 13,5M, ya excluida del informe por no ser de IA) y, dentro de Zapia, la ronda de BrainLogic de **agosto de 2023** (~US$ 5M). El total 2025-2026 real es **US$ 38,0M en ocho rondas** (§4). |
| 2 | «US$ 56M en nueve rondas verificadas de startups uruguayas de IA entre 2025 y 2026» (p. 14, panel «En síntesis») | **IMPRECISO — cifra inflada** | Ídem fila 1 | Misma cifra, repetida en el cierre del capítulo: el error no queda en la tabla, se convierte en el titular del apartado. |
| 3 | «La suma de montos declarados es US$ 56,3M; las seis rondas menores suman US$ 10,0M» (p. 13, nota de la Figura 3) | **CONFIRMADO (aritmética), sobre un universo erróneo** | Cálculo propio: 19,3+13,5+13,5+3,5+2,0+1,5+1,0+1,0+1,0 = 56,3; 3,5+2,0+1,5+1,0+1,0+1,0 = 10,0 | Las cuentas cierran. El problema no es la suma sino qué se suma. |
| 4 | «Strike · Serie A · 13,5M · Ciberseguridad · FinTech Collective» (p. 12) y «Serie A (FinTech Collective, mar 2025)» (p. 13) | **CONFIRMADO** (monto e inversor); IA **parcial** | LatamList, 1-abr-2025: «Uruguayan cybersecurity startup Strike raised a $13.5M Series A round led by FinTech Collective»; participaron Galicia Ventures, Greyhound, FJ Labs, Canary y Carao. https://latamlist.com/strike-raises-13-5m-series-a-led-by-fintech-collective/ · Sitio propio: https://strike.sh | Monto, etapa, inversor principal, país y sector: correctos. La ronda se publicó el **1-abr-2025** (no «mar 2025», diferencia no sustantiva). IA: los fondos se destinaban a lanzar **Strike 360**, «AI-powered attack simulations and automated retesting»; hoy el sitio vende «DEEP TEST EXECUTION WITH AI / EXPERT VERIFICATION». Es una empresa de **ciberseguridad con IA**, no una empresa de IA. |
| 5 | «Centinel (Madrid y Montevideo) · Pre-seed · ~1,5M · Automatización contable · Boost Capital Partners, Lanai VC, Abac Capital» (p. 13) y «se fundó en Madrid en 2025 y la prensa española la presenta como hispano-argentina» (p. 13) | **CONFIRMADO con correcciones** | Cinco Días, 10-abr-2026: «ronda pre-seed de 1,2 millones de euros» con Boost Capital, Lanai VC y Abac. https://cincodias.elpais.com/companias/2026-04-10/la-start-up-centinel-cierra-una-ronda-pre-seed-de-12-millones-para-su-ia-de-contabilidad-de-grandes-empresas.html · Madrid Startup Radar: «AI platform focused exclusively on automating accounting processes for large enterprises», fundada por Tomás Clark, Alan Donaldson y Tomás Piaggio | IA: **sí, IA nativa**. Monto: **€1,2M**, no US$ 1,5M — el «US$ 1,5 millones» aparece en El Empresario (10-abr-2026), que es de donde probablemente salió la cifra; es una conversión, no un monto declarado. Fecha: **lanzada en enero de 2026**, no «fundada en 2025». Equipo: 7 personas, **4 en Montevideo y 3 en Madrid** (El Empresario) — el paréntesis «Madrid y Montevideo» es correcto. |
| 6 | «metaBIX Biotech · Seed + ext. · ~1M · Biotecnología · AIR Capital, Danta Fund, Dalus Capital» (p. 13) | **CONFIRMADO con corrección de monto y de estructura** | Uruguay XXI, 31-oct-2025 (citando El País): «más de US$ 1 millón», con AIR Capital, Danta Fund, The Board Perú y Angel Hub. https://www.uruguayxxi.gub.uy/es/noticias/articulo/la-uruguaya-metabix-biotech-atrae-inversion-internacional-y-proyecta-expansion-global/ · Forbes Uruguay: «cerró una ronda de **US$ 1.3 millones**», con Dalus, EWA Capital, matching de Uruguay Innovation Hub, TheBoard, Angel Hub, AIR y Danta. https://www.forbesuruguay.com/innovacion/la-startup-uruguaya-metabix-biotech-cerro-una-ronda-us-13-millones-escalar-brasil-n87507 | IA: **sí** — «combinamos biotecnología e inteligencia artificial para predecir brotes» (Laura Macció, CEO); plataforma de bio-vigilancia ambiental con «análisis predictivo basado en IA». Pero es **biotecnología/deep tech con IA como componente**, no una empresa de IA: el sector de la tabla es honesto. Monto: **US$ 1,3M en una sola ronda**, no «~1M + extensión». Faltan tres inversores (EWA, TheBoard, Uruguay Innovation Hub). |
| 7 | «Foliume · Semilla · 1,0M · Insurtech · Pitchdrive, Íope Ventures» (p. 13) | **CONFIRMADO (IA e inversores); monto no verificado** | Foliume, «About us»: «technology company that builds AI agents for insurance distribution»; oficinas en **Madrid y Montevideo**; inversores: Pitchdrive, Íope Ventures (CVC de Telefónica), TinySeed, **ANII** y ángeles. https://www.foliume.com/about-us · https://www.foliume.com | IA: **sí, IA nativa** (agente «Wilbert», agentes de voz). Es la única de las cuatro cuyo producto *es* IA de punta a punta. La lista de inversores está **incompleta** (faltan TinySeed y ANII, que sí figuran en el sitio). El monto de US$ 1,0M no se pudo abrir en fuente: **NO VERIFICADO**. Dato para el informe: opera con **150+ corredurías en España**, no en Uruguay. |
| 8 | «Zapia incluye la ronda de BrainLogic AI (~US$ 5M), producto de la misma empresa (por eso no aparece como barra separada)» (p. 13, nota de Figura 3) | **CONFIRMADO como dato interno, pero incompatible con el título de la tabla** | Nota de la propia Figura 3 + Anexo B.4 («seed US$ 7,5M en mar-2025 + extensión US$ 7M»): 7,5+7,0 = 14,5; el residuo hasta 19,3 es 4,8 | El informe **declara** que mete una ronda de 2023 en una tabla titulada «(2025-2026)». La coherencia interna existe; la coherencia con el título, no. |
| 9 | «Sin ella [Centinel], las rondas suman unos US$ 54,8 millones» (p. 13) | **CONFIRMADO** | 56,3 − 1,5 = 54,8 | Aritmética correcta. |
| 10 | «+192% en 2024» (p. 17) | **NO VERIFICABLE** | No aparece en el Monitor Laboral jul-2026 (PDF primario, pp. 4-11) ni en el Informe Anual 2025 (+15,1% de demanda **total**). https://observatorioti.cuti.org.uy/wp-content/uploads/2026/08/Monitor-Laboral-AdviceCUTI-Julio-2026.pdf · https://cuti.org.uy/destacados/advice-monitor-laboral-diciembre-informe-anual-2025/ | No se encontró ninguna publicación de Advice/CUTI con esa tasa. Tampoco se pudo confirmar la hipótesis de que sea un **acumulado desde noviembre de 2022**: ninguna fuente consultada lo dice. Si existe, está en un PDF anterior (Anual 2024 o ediciones mensuales de 2024) que no se abrió. No se lo puede dar por bueno ni por falso. |
| 11 | «+174% en 2025» (p. 17) | **NO VERIFICABLE, y en tensión con la fuente pública** | Informe Anual 2025, 27-ene-2026: «La demanda laboral creció un 15,1% en 2025. Con más de 85.000 oportunidades de empleo, fue un año récord» | El lugar donde debería estar el +174% reporta +15,1%. O el +174% es de otro indicador (¿vacantes de IA sobre base muy chica?), o no existe. El informe no lo aclara. |
| 12 | «las vacantes para especialistas en IA cayeron 5,8% en el primer trimestre de 2026» (p. 17) | **IMPRECISO — mal atribuido** | El −5,8% se reconstruye con las cifras del Monitor de abril-2026: 1T-26 = 26.427−6.557 = 19.870; 1T-25 = 27.992−6.888 = 21.104 → **−5,85%**. Es la caída de la demanda laboral **total**, no de especialistas en IA. https://cuti.org.uy/destacados/monitor-laboral-abril-2026/ | El número existe; el sujeto es otro. Se le atribuye al segmento IA la caída del mercado agregado. |
| 13 | «Tras dos años de crecimiento explosivo… la oferta educativa se expande justo cuando la demanda se enfría» (p. 17) | **CONTRADICHO para el segmento IA** | Monitor Laboral jul-2026 (1S-2026): demanda TI total −10%; **Ciencia de Datos e IA +10,2%** en empresas TI, **+27,9%** en otros sectores, **+12,7% agregado** | La demanda de IA **siguió creciendo a dos dígitos en 2026**. El enfriamiento es del mercado TI agregado. La tesis del párrafo («formar gente ya no alcanza») se apoya en el indicador equivocado. |
| 14 | Referencia «Advice/CUTI. (2026). Monitor Laboral TI, primer trimestre 2026» (p. 52) | **NO LOCALIZABLE** | La página equivalente en CUTI devuelve «No se han encontrado resultados» (verificado 30-11-2026 en navegador): https://cuti.org.uy/destacados/monitor-laboral-1er-trimestre-2026/ | La fuente citada no existe con ese nombre en el sitio. Lo que sí existe es el monitor mensual/semestral. Una referencia que no se puede abrir no sostiene tres cifras. |
| 15 | «GanaderIA … fue validada por Bunge en la Expo Rural 2026» (p. 15) y «GanaderIA: pesaje con drones e IA · Operativo» (Tabla 3, p. 16) | **IMPRECISO — lugar equivocado (o ambiguo de un modo que engaña)** | Bunge llevó el programa de ganadería inteligente con startups (Pastech y GanaderIA) a la **138.ª Exposición Rural de Palermo, Buenos Aires, julio de 2026**: La Nación (17-jul-2026) https://www.lanacion.com.ar/economia/campo/ganaderia-inteligente-una-de-las-mayores-agroexportadoras-llego-con-una-fuerte-apuesta-a-la-rural-nid17072026/ · Clarín: «Bunge Argentina participó por primera vez como sponsor en la Exposición Rural de Palermo» · https://www.agrohoy.com.ar/agro/bunge-valida-ia-y-drones-con-startups-en-rural-2026/ | «Expo Rural 2026» sin país se lee, en un informe uruguayo, como la Rural del Prado de Montevideo (septiembre). La validación fue en **Palermo**. Además, no se pudo acreditar que GanaderIA sea uruguaya. El estado «Operativo» de la Tabla 3 descansa en una validación argentina. |
| 16 | «la red de telemedicina de ASSE … alcanzó a fines de 2025 los 156 nodos de atención remota, con meta de 200 en 2026» (p. 15; repetido en Tabla 3 y panel de p. 16) | **NO VERIFICABLE** | Ninguna fuente accesible con el par 156/200. Las consultas devolvieron el club AS Saint-Étienne y la asociación de plomería ASSE (homónimos) | Sin fuente abierta no se puede confirmar ni refutar. Es un dato de gestión interna de ASSE: o se cita el comunicado/rendición de cuentas, o se saca. |
| 17 | «Ceibal reporta que tres de cada cuatro docentes de educación primaria y media ya utilizan IA en sus prácticas educativas» (p. 15-16) | **NO VERIFICABLE — la referencia citada está rota** | La URL de la referencia (p. 52: ceibal.edu.uy/institucional/articulos/tres-de-cada-cuatro-docentes-…) devuelve **404** («No podemos encontrar la página que buscas», verificado en navegador el 30-11-2026); el scraper además da 502 | El dato no tiene fuente abrible: el enlace que el propio informe da está muerto. No es que la cifra sea falsa; es que hoy no se puede comprobar. Es la misma familia de problema que la fila Ceibal 12%→25% de la ronda 2 (una sola fuente, muestra no representativa). |
| 18 | «dLocal … cerró 2025 con US$ 1.094 millones de ingresos (+47% interanual)» (p. 14) | **CONFIRMADO** | 4Q25 Earnings Release dLocal (archivo local `fuentes/dlocal-4q25.txt`, p. 19): Revenue 2025 **1.094** / 2024 **746** / **+47%**; en moneda constante 1.038 / +39% | Correcto. Precisión para el pie: el +47% es **as reported**; a moneda constante es +39%. Si el informe quiere hablar de crecimiento real, corresponde el segundo. |
| 19 | «la empresa atribuye a la automatización con IA una productividad equivalente a cerca del 7% de su plantilla (El Observador, 2026)» (p. 14) | **NO VERIFICABLE** | No se abrió la nota de El Observador; no está entre las fuentes locales | Dato atribuido a tercero sin enlace ni fecha en el cuerpo. Queda pendiente de apertura. |
| 20 | «En agosto de 2026, Tryolabs fue adquirida por la tecnológica uruguaya Qubika, que nombró a Descoins chief AI officer» (p. 14) | **CONFIRMADO** | Comunicado Qubika, **12-ago-2026**, Austin: «Qubika … anunció hoy la adquisición de Tryolabs»; «Alan Descoins, reconocido en TIME100 AI 2025, asume el liderazgo de la estrategia de IA». https://qubika.com/press/qubika-adquiere-tryolabs/ · https://tryolabs.com/newsroom/qubika-acquires-tryolabs | Fecha, adquirente y rol: correctos. El comunicado dice «liderazgo de la estrategia de IA»; el título «chief AI officer» no aparece literal en la nota de prensa (sí el rol). |
| 21 | «Tryolabs, la consultora de inteligencia artificial fundada en Montevideo en 2009» (p. 14) | **IMPRECISO (un año)** | Qubika: «16 años de especialización exclusiva en IA aplicada» (ago-2026 → 2010); ecosistemastartup: «fundada en 2010 por Martín Alcalá Rubí, Raúl Garreta y Ernesto Rodríguez Di Paolo» | 2009 vs 2010. Menor, pero es el tipo de dato que el sector corrige. Verificar contra el propio sitio de Tryolabs antes de publicar. |
| 22 | «se asoció con Google Cloud en abril de 2026 para acelerar la adopción de IA empresarial» (p. 14) | **NO VERIFICABLE** | No se abrió ninguna fuente sobre la alianza | Pendiente. |
| 23 | «TBOY» | **NO LOCALIZABLE en el informe** | Búsqueda en `crudo/`, `pdf-crudo.txt`, `texto-plano.txt` y la versión web: **cero apariciones**. La única ocurrencia en todo el árbol de revisión es una nota OCR ilegible del revisor previo (`caps/final-8000.txt`, línea 427: «M34 p.15-16 (texto y Ta TBOY<O - Chatear ?diticia 100%…») | No hay afirmación que auditar: TBOY no está en las páginas 10-17 ni en el resto del informe. Si el encargo venía de esa nota, el sujeto de M34 era otro (probablemente PrestAI, «créditos 100% automatizada»); el «TBOY» es basura de captura de pantalla. |
| 24 | «financiado con un préstamo del BID de US$ 30 millones (Programa de Fomento a la Innovación en Uruguay, UR-L1208)» (p. 11) | **IMPRECISO — atribución del préstamo al centro** | BID, ficha del proyecto UR-L1208: **Costo total USD 36.611.000**; contrapartida nacional **USD 6.611.000**; **monto aprobado USD 30.000.000**; operación 6074/OC-UR, aprobada 12-nov-2025, firmada 9-abr-2026. https://www.iadb.org/es/proyecto/UR-L1208 | Los US$ 30M **son del programa entero** (línea de crédito condicional para innovación productiva: ANII, Uruguay Innova, internacionalización), no del CENDIA. El préstamo no es «para el centro»: el centro es un componente. Además el costo total del programa es 36,6M, cifra que el informe no menciona. |
| 25 | «con una partida inicial de US$ 10 millones para el centro» (p. 11) | **NO VERIFICABLE** | La ficha del BID no publica asignación por componente; no se abrió la propuesta de préstamo (CCLIP) ni el contrato | La pregunta del encargo —¿30M de programa + 10M de partida, o 10M de préstamo total?— se responde así: **el préstamo es de US$ 30M para el programa**; los US$ 10M para el CENDIA son, como máximo, una **asignación dentro** de ese programa, y hoy no tienen fuente abierta. No es un préstamo de 10M. Si no se consigue la fuente, la frase debe quedar en «una partida dentro del programa, cuyo monto el BID no detalla en la ficha pública». |

---

## 2. Conteo

| Veredicto | N |
|---|---|
| CONFIRMADO | 7 (#3, #4, #7, #8, #9, #18, #20) |
| CONFIRMADO con corrección | 2 (#5, #6) |
| IMPRECISO | 6 (#1, #2, #12, #15, #21, #24) |
| CONTRADICHO | 1 (#13) |
| NO VERIFICABLE | 7 (#10, #11, #16, #17, #19, #22, #25) |
| NO LOCALIZABLE | 2 (#14, #23) |
| **Total** | **25** |

**Lectura del conteo.** De 25 afirmaciones, **9 se sostienen** (7 exactas + 2 con corrección menor de monto o fecha). **7 no se pueden verificar** y **2 no existen** (una referencia y una empresa fantasma en el encargo). Las **6 imprecisiones** no son errores de tipeo: tres cambian el sujeto del dato (IA vs total), una cambia el país (Palermo vs Montevideo), una atribuye al CENDIA el préstamo de todo un programa y dos inflan el total del capítulo.

---

## 3. Las cinco más graves

1. **El +192% / +174% / −5,8% de la p. 17 (filas 10-13).** Es el único párrafo del capítulo que afirma una **tendencia** y lo hace con tres cifras de las cuales **dos no existen en fuentes públicas** y la tercera **mide otra cosa**. Peor: la conclusión que el informe extrae («la demanda se enfría») está **contradicha por el propio Monitor Laboral**, que muestra +12,7% en ciencia de datos e IA en el 1S-2026. Aquí no hay que retocar un número: hay que reescribir la tesis del apartado 2.5.
2. **El total del capítulo: «US$ 56M en nueve rondas» (p. 12 y p. 14).** Suma dos universos que el propio informe declara fuera de lugar: Infinia (no es de IA) y la ronda de BrainLogic de agosto de 2023. Aritmética correcta, período y sector incorrectos. El número aparece **tres veces** (texto, nota, panel de síntesis), así que el error viaja.
3. **El préstamo del BID atribuido al CENDIA (p. 11).** «Financiado con un préstamo del BID de US$ 30 millones» convierte el financiamiento de un programa país (innovación productiva, costo total 36,6M) en el financiamiento de un instituto. Es la clase de error que un lector del BID detecta en diez segundos, y compromete la credibilidad del Anexo C entero.
4. **GanaderIA «validada por Bunge en la Expo Rural 2026» (p. 15-16).** La validación fue en **Palermo, Buenos Aires**. En un informe sobre Uruguay, la omisión del país hace que el caso se lea como adopción local; y la Tabla 3 lo marca «Operativo» sobre esa base.
5. **Ceibal: «tres de cada cuatro docentes» con la referencia en 404 (p. 15-16 y p. 52).** Un dato de titulación alta sostenido por un enlace muerto, sin fuente alternativa. No es falso; es **incomprobable**, que para un informe de este tipo es casi lo mismo.

*(Mención aparte, porque no es error sino hueco: **ASSE 156/200 nodos** no tiene ninguna fuente abrible. Es el único caso de la Tabla 3, junto con Ceibal, que queda sin respaldo.)*

---

## 4. Las cuatro empresas: ¿son startups de IA?

**Cierre del encargo. Ninguna de las cuatro se cae; una sola (Infinia) no era de IA y ya está excluida.**

| Empresa | ¿Usa IA en el producto? | Qué es en realidad | Veredicto para la Tabla 2 |
|---|---|---|---|
| **Strike** | **Sí, pero como rasgo del producto nuevo.** La Serie A financió «Strike 360: AI-powered attack simulations and automated retesting» (LatamList). Hoy vende «deep test execution with AI + expert verification». | Ciberseguridad / **pentesting as a service** (PTaaS), fundada en 2022 por Santiago Rosenblatt, uruguaya, 100+ clientes en 20 países. | **Se queda.** Sector «Ciberseguridad» es exacto. Si el título de la tabla es «startups de IA», conviene decir «ciberseguridad con IA» en la nota. |
| **Centinel** | **Sí, IA nativa.** «AI platform focused exclusively on automating accounting processes for large enterprises» (Madrid Startup Radar); agentes de IA para contabilidad de grandes empresas. | Start-up **hispano-argentina**, lanzada en **enero de 2026**, €1,2M pre-seed (abr-2026), 7 personas: **4 en Montevideo**, 3 en Madrid. | **Se queda con dos correcciones**: monto €1,2M (no US$1,5M) y «lanzada en enero de 2026», no «fundada en 2025». El informe ya la señala como no estrictamente uruguaya: bien. |
| **metaBIX Biotech** | **Sí, IA como componente.** Bio-vigilancia ambiental: muestreo de aire + diagnóstico molecular + **analítica predictiva con IA** para anticipar brotes en granjas. | **Biotecnología / deep tech** uruguaya (2022, CEO Laura Macció). Clientes en Brasil, India y EE.UU. (C-Vale). Ronda: **US$ 1,3M** (Forbes), una sola. | **Se queda**, sector «Biotecnología» correcto. Corregir monto (1,3M) y quitar «+ ext.»: no hay dos rondas acreditadas. El tooltip web que habla de «ronda seed posterior de US$ 3M» **no tiene respaldo**. |
| **Foliume** | **Sí, IA nativa de punta a punta**: agente «Wilbert» (siniestros, renovaciones, comisiones) y agentes de voz. | Insurtech con oficinas en **Madrid y Montevideo**; 150+ corredurías en España; respaldada por Pitchdrive, Íope Ventures (CVC de Telefónica), TinySeed y **ANII**. | **Se queda**, sector «Insurtech» correcto. Añadir TinySeed y ANII a los inversores. Monto US$1,0M **sin verificar**. |

**Conclusión del punto 1 del encargo:** el problema de la Tabla 2 no es que haya cuatro empresas que no son de IA — las cuatro usan IA. El problema es (a) que **Infinia** seguía sumando, (b) que una ronda de **2023** viaja dentro de Zapia, y (c) que los montos de dos filas están mal (Centinel y metaBIX). Tres de esas cuatro correcciones cambian el total.

### El total real del período 2025-2026

| Concepto | US$ |
|---|---|
| Suma impresa en la tabla | 56,3 |
| − Infinia (no es de IA; ya excluida del informe) | −13,5 |
| − Ronda de BrainLogic AI de **agosto de 2023** (dentro de Zapia) | −4,8 |
| **Total 2025-2026, ocho rondas** | **38,0** |

Verificación: Zapia 2025-2026 = 7,5 (seed mar-2025) + 7,0 (extensión) = **14,5**; resto = 13,5 (Strike) + 3,5 + 2,0 + 1,5 + 1,0 + 1,0 + 1,0 = **23,5**; 14,5 + 23,5 = **38,0**.

Si se prefiere el «~US$ 5M» que el propio informe declara para la ronda de 2023, el total es **US$ 37,8M**. Con Infinia incluida y descontada solo la ronda de 2023: **US$ 51,5M**.

**Redacción propuesta (p. 12, p. 13 nota y p. 14):**
> «El período 2025-2026 registró **ocho rondas** de inversión en startups uruguayas de IA, verificadas por un total de **US$ 38 millones** (Tabla 2). La cifra excluye Infinia (US$ 13,5M, infraestructura financiera, no IA) y la ronda de BrainLogic AI de agosto de 2023 (~US$ 5M) que integra el acumulado de Zapia.»

---

## 5. Advice/CUTI: respuesta directa a las tres preguntas

**a) ¿Existen públicamente el +192% (2024), el +174% (2025) y el −5,8% (1T-2026)?**
- **+192% (2024): no.** No está en el Monitor Laboral jul-2026 (PDF primario) ni en el Anual 2025 ni en las páginas de CUTI consultadas.
- **+174% (2025): no.** El Anual 2025 publica **+15,1%** de demanda total y récord de 85.000 oportunidades.
- **−5,8% (1T-2026): sí, pero es otra cosa.** Se reconstruye exactamente (−5,85%) con las cifras del Monitor de abril-2026, y corresponde a la **demanda laboral total** del trimestre, no a «vacantes para especialistas en IA».

**b) ¿El +192% es acumulado desde noviembre de 2022?**
**No se pudo confirmar ni descartar.** Ninguna fuente consultada —ni en esta ronda ni en la anterior— menciona un acumulado desde noviembre de 2022. La hipótesis es plausible (nov-2022 es un punto de partida típico de las series de Advice, que arrancan con el cambio de metodología de portales), pero **no hay documento público que la sostenga**. Si el autor la tiene, debe citarla; si no, la cifra no puede quedar.

**c) ¿La demanda de IA siguió creciendo en 2026?**
**Sí.** Monitor Laboral jul-2026, 1S-2026: demanda TI total **−10%** (7.255 vs 8.064), pero **Ciencia de Datos e IA +10,2%** en empresas TI, **+27,9%** en empresas de otros sectores y **+12,7%** agregado. El «enfriamiento» es del mercado TI agregado; el segmento IA crece a dos dígitos. La frase «la oferta educativa se expande justo cuando la demanda se enfría» es defendible para el agregado y **falsa para IA**.

**Reemplazo propuesto (p. 17, todo el pasaje de demanda):**
> «La demanda del mercado cambió de composición dentro del propio período. En el primer semestre de 2026 la demanda laboral vinculada a las TI cayó 10% interanual (7.255 oportunidades frente a 8.064), mientras que la demanda de especialistas en ciencia de datos e inteligencia artificial creció 12,7% —10,2% en empresas del sector TI y 27,9% en empresas de otros sectores— (Advice/CUTI, 2026). El enfriamiento es del mercado tecnológico en su conjunto; el segmento de IA sigue absorbiendo gente, sobre una base todavía pequeña.»

Y, si se quiere conservar una cifra de crecimiento anual, usar la única publicada: **+15,1% en 2025** (Informe Anual 2025, 27-ene-2026).

---

## 6. Registro de URLs (todas consultadas el 30-11-2026)

**Fuentes que sostienen veredictos**

1. https://latamlist.com/strike-raises-13-5m-series-a-led-by-fintech-collective/ — LatamList, 1-abr-2025. **OK**
2. https://latamlist.com/?s=strike+series+a — índice. **OK**
3. https://strike.sh — sitio oficial (PTaaS, IA + verificación humana). **OK**
4. https://cincodias.elpais.com/companias/2026-04-10/la-start-up-centinel-cierra-una-ronda-pre-seed-de-12-millones-para-su-ia-de-contabilidad-de-grandes-empresas.html — Cinco Días, 10-abr-2026 (vía resultado de búsqueda). **Sólo snippet**
5. https://www.expansion.com/expansion-empleo/emprendedores/2026/04/10/69d8baf9e5fdea173b8b4571.html — Expansión, 10-abr-2026. **Sólo snippet**
6. https://www.pressreader.com/uruguay/el-empresario/20260410/281526527619554 — El Empresario, 10-abr-2026 («US$ 1,5 millones»; 4 de 7 en Montevideo). **Sólo snippet**
7. https://ecosystem.madrimasd.org/news/feed/centinel-raises-1-3m-to-automate-accounting-for-large-enterprises-with-ai-agents — Madrid Startup Radar. **Sólo snippet**
8. https://www.uruguayxxi.gub.uy/es/noticias/articulo/la-uruguaya-metabix-biotech-atrae-inversion-internacional-y-proyecta-expansion-global/ — Uruguay XXI, 31-oct-2025. **OK**
9. https://www.forbesuruguay.com/innovacion/la-startup-uruguaya-metabix-biotech-cerro-una-ronda-us-13-millones-escalar-brasil-n87507 — Forbes Uruguay (US$ 1,3M). **OK**
10. https://www.foliume.com — sitio oficial (agentes de IA, 150+ corredurías en España). **OK**
11. https://www.foliume.com/about-us — equipo, oficinas Madrid/Montevideo, inversores (Pitchdrive, Íope, TinySeed, ANII). **OK**
12. https://www.iadb.org/es/proyecto/UR-L1208 — ficha BID: costo total 36.611.000; contrapartida 6.611.000; aprobado 30.000.000. **OK**
13. https://www.iadb.org/en/project/UR-L1208 — ídem en inglés. **OK**
14. https://www.lanacion.com.ar/economia/campo/ganaderia-inteligente-una-de-las-mayores-agroexportadoras-llego-con-una-fuerte-apuesta-a-la-rural-nid17072026/ — La Nación, 17-jul-2026, 138.ª Rural de Palermo. **Sólo snippet**
15. https://www.agrohoy.com.ar/agro/bunge-valida-ia-y-drones-con-startups-en-rural-2026/ — AgroHoy. **Sólo snippet**
16. https://ecosistemastartup.com/bunge-valida-ia-y-drones-con-startups-en-rural-2026/ — ídem. **Sólo snippet**
17. https://www.clarin.com/rural/bunge-argentina-participo-primera-vez-sponsor-exposicion-rural-palermo_0_xaFMsSrXkL.html — Clarín. **Sólo snippet**
18. https://qubika.com/press/qubika-adquiere-tryolabs/ — comunicado, 12-ago-2026. **Sólo snippet**
19. https://tryolabs.com/newsroom/qubika-acquires-tryolabs — ídem, en inglés. **Sólo snippet**
20. https://www.uruguayxxi.gub.uy/es/noticias/articulo/qubika-adquiere-la-uruguaya-tryolabs-y-amplia-sus-capacidades-globales-en-ia/ — Uruguay XXI. **Sólo snippet**
21. https://ecosistemastartup.com/tryolabs-se-vende-a-qubika-la-consolidacion-de-ia-en-uruguay-2026/ — fundación 2010. **Sólo snippet**
22. https://observatorioti.cuti.org.uy/wp-content/uploads/2026/08/Monitor-Laboral-AdviceCUTI-Julio-2026.pdf — PDF primario (citado de la ronda 2; no reabierto en esta ronda por tope). **No abierto hoy**
23. https://cuti.org.uy/destacados/advice-monitor-laboral-diciembre-informe-anual-2025/ — Anual 2025 (+15,1%). **Citado de ronda 2**
24. https://cuti.org.uy/destacados/monitor-laboral-abril-2026/ — base del cálculo del −5,8%. **Citado de ronda 2**
25. https://observatorioti.cuti.org.uy/destacados/talento-e-inteligencia-artificial-en-la-industria-ti/ — 15-oct-2026 (contexto cualitativo, no trae las tasas). **OK**
26. Fuente local: `/root/auditoria-informe-ia/fuentes/dlocal-4q25.txt`, p. 19 (Revenue 1.094 / 746 / +47%).

**Fuentes que fallaron o no sirvieron**

27. https://centinel.ai — **502**
28. https://ceibal.edu.uy/institucional/articulos/tres-de-cada-cuatro-docentes-en-uruguay-ya-utilizan-inteligencia-artificial-en-sus-practicas-educativas/ — **502 en scraper; 404 en navegador**
29. https://cuti.org.uy/destacados/monitor-laboral-1er-trimestre-2026/ — **«No se han encontrado resultados»**
30. https://www.qubika.com/ — OK pero sin la noticia de la adquisición en portada
31. https://duckduckgo.com/html/?q=… — **captcha**
32. https://www.google.com/search?q=… — **captcha**
33. https://www.mojeek.com/search?q=… — **403**
34. https://search.brave.com/search?q=… — vacío
35. https://www.bing.com/search?q=… (+ `&format=rss`) — resultados degradados/basura (foros de autos, pornografía)
36-45. Consultas `web_search` sin resultado pertinente: «Strike cybersecurity Series A» (x3), «Centinel pre-seed» (x1), «Foliume seguros» (x1), «ASSE 156 nodos» (x2), «Ceibal tres de cada cuatro» (x2), «Advice 192%» (x1), «Qubika Tryolabs» (x2).

---

## 7. Lo que queda abierto (para la próxima ronda, con presupuesto)

1. **ASSE 156 nodos / meta 200:** buscar en `asse.com.uy` (sala de prensa) y en la rendición de cuentas 2025; si no aparece, quitar el número y dejar «red en expansión».
2. **Ceibal «tres de cada cuatro»:** la URL citada está muerta; hay que encontrar la publicación original (¿presentación? ¿encuesta SEA 2026?) o sustituir por el dato verificado 12%→25% de estudiantes (El Observador, 25-jun-2025).
3. **Partida de US$ 10M del CENDIA:** abrir la propuesta de préstamo CCLIP (UR-L1208, 29-oct-2025) y el contrato (13-abr-2026), que están enlazados en la ficha del BID.
4. **dLocal «7% de la plantilla»:** abrir la nota de El Observador citada.
5. **Fundación de Tryolabs (2009 vs 2010)** y **alianza con Google Cloud (abr-2026).**
6. **Horizon AI, Arkimedes, hiSofi:** no auditadas en esta ronda (solo aritmética). Si el total se recalcula, conviene verificarlas una por una.
