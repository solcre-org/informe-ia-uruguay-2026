# A5 · Auditoría de referencias y fuentes — «Inteligencia Artificial en Uruguay 2026»

Objeto: landing https://tarsterminal.duckdns.org/informe-ia-2026/ (`/root/pub-ia-sync/index.html`) y PDF (56 pág.).
Fecha de la auditoría: 18-nov-2026 · Sólo lectura. Material: `texto-landing.txt`, `informe.txt` (Referencias L2314-2472), `anexoA-matriz.txt`, HTML, y las fuentes primarias en `fuentes/`.

## 0. Resumen

- **67 hallazgos**: 7 alta · 22 media · 22 baja · 16 informativos.
- **54 filas del Anexo A** verificadas una por una (el informe tiene 54, no ~40).
- **76 atribuciones data-source** en la web: **ninguna tiene URL**. La página entera tiene 5 enlaces externos y sólo 3 apuntan a una fuente de un dato.
- **71 referencias en el PDF**: 29 con URL (41%), 42 sin URL (59%); 7 de esas 29 apuntan sólo a la portada de un dominio.
- Lo más grave no son citas falsas sino **estados de validación inflados**: un CONFIRMADO desmentido por su propia fuente (Urucap), una fila que atribuye a la teleultrasonografía de ASSE la red de telemedicina (156 nodos cuando la red de ultrasonografía tiene 3), y 5 filas donde las «dos fuentes» son el mismo estudio, el mismo medio o el mismo entrevistado.
- **17 filas quedan sin fuente localizable** (16 NO LOCALIZADA + 1 que ya se declara de fuente única): no son «falsas», están citadas sin URL y no hay forma de abrirlas.

### Instrumento y límites (declarados)

| Vía | Resultado |
|---|---|
| `curl` con UA de navegador | 30 URLs probadas: 23 → 200, 6 → 403 de WAF, 1 → 000 por cadena TLS incompleta |
| Navegador real (CDP) | coe.int e iadb.org bloquean por Cloudflare desde esta IP; ceibal.edu.uy responde su propia página 404 |
| `r.jina.ai` como proxy de lectura | permitió leer iadb.org (ficha UR-L1208) |
| archive.org | 429 persistente: no se pudo leer la versión de dic-2025 del GARI |
| Buscador | degradado, como se avisó: devuelve pornografía y ruido para consultas con marcas; sólo respondió con 2-6 palabras |

Criterio: si una fuente no se encontró, el veredicto es **NO LOCALIZADA**, no «falsa».


## 1. Inventario de fuentes citadas

### 1.1 Versión web — 76 atribuciones `data-source`

Ninguna incluye URL. «Tipo» clasifica la fuente declarada por su propio texto.

| # | Afirmación (extracto) | Fuente declarada (extracto) | Tipo |
|---|---|---|---|
| 1 | 67,0 puntos | CENIA/CEPAL, ILIA 2026, presentado el 20-oct-2026. Confirmado con CENIA, Bloomberg Línea y la diaria: Chile 71,4; Brasil 68,4; Uruguay 67,0; 20 países | prensa/secundaria |
| 2 | 62,32 puntos | 5 de 5 relevamientos. ILIA 2025 (CENIA/CEPAL). Uruguay: 62,32 pts, 3° regional. | interna (5 relevamientos) |
| 3 | confirma la tercera posición latinoamericana | 2 de 5 relevamientos. GARI 2025 (Oxford Insights): Uruguay 55° global, 58,47 pts, 3° LATAM. | interna (5 relevamientos) |
| 4 | de 69,43 a 77,67 puntos | PDF oficial ILIA 2025 (CENIA/CEPAL), Gráfico 78, p. 157. Confirmado contra la fuente primaria. La re-verificación web lo reporta como 77,7. | primaria |
| 5 | cayó de 62,11 a 58,86 puntos | PDF oficial ILIA 2025 (CENIA/CEPAL), p. 81. Confirmado contra la fuente primaria. | primaria |
| 6 | descendió tres posiciones | PDF oficial GIRAI 2026 (Adams et al.), tabla A1, p. 81; arXiv 2607.14782. Puesto 22 con 56,99 pts. 1ª edición 2024: 19° con 44,09 (AGESIC, gub.uy). Co | primaria |
| 7 | 79,4 puntos en gobernanza y 67,5 en infraestructura | la diaria (20-oct-2026), con datos del ILIA 2026. Una sola fuente para los puntajes por dimensión. | prensa/secundaria |
| 8 | cerca de la mitad de sus grandes empresas la usa | Prensa Latina (21-oct-2026), con declaraciones de Pablo Barceló (CENIA): 50% de las grandes empresas uruguayas usa IA, frente a 27,6% de promedio regi | prensa/secundaria |
| 9 | 22,5% de la población | Microsoft AI Economy Index, 2° sem 2025: Uruguay 22,5%; Colombia 22,0%; Chile 20,8%; Argentina 19,6%; promedio global 16,3%. Mide qué parte de la pobl | prensa/secundaria |
| 10 | 25% de las empresas | Deloitte (ene-2026, Davos): 25% trasladó 40%+ de pilotos a producción. | prensa/secundaria |
| 11 | apenas el 20% | 1 de 5 relevamientos. UdelaR-Ciencias Sociales (2026): 20% uso frecuente. Brecha educativa: 41% formación terciaria vs. 4% menor nivel. | interna (5 relevamientos) |
| 12 | aprobada el 21 de noviembre de 2024 por el Comité Estratégico del Sector Público para la IA y Datos | AGESIC. Aprobada 21-nov-2024 por el Comité Estratégico del Sector Público para la IA y Datos (art. 74 de la Ley 20.212/2023). | prensa/secundaria |
| 13 | Decreto 276/2025 | 3 de 5 relevamientos. Decreto 276/2025. | interna (5 relevamientos) |
| 14 | primer país de América Latina en firmar el Convenio Marco del Consejo de Europa sobre inteligencia artificial, | Consejo de Europa + AGESIC. Convenio Marco sobre IA, derechos humanos, democracia y Estado de derecho. Firma: septiembre de 2025. ✅ Verificado 26-ago- | primaria |
| 15 | renuncia de Daniel Mordecki | Presidencia. Renuncia aceptada por Resolución S/N/025 (dic-2025). | prensa/secundaria |
| 16 | el gobierno confirmó que no existe proyecto de ley en la agenda legislativa | 2 de 5 relevamientos. Gobierno (jul 2026): no hay proyecto de ley en agenda legislativa. | interna (5 relevamientos) |
| 17 | sin votarse en el Senado | Búsqueda (2-nov-2026) + Montevideo Portal: aprobado por unanimidad en Diputados; en el Senado volvió a comisión tras objeciones de empresas de interne | prensa/secundaria |
| 18 | Centro Nacional de Inteligencia Artificial (CENDIA) | BID UR-L1208 + Búsqueda + Uruguay XXI. Préstamo US$ 30M (Programa de Fomento a la Innovación); partida inicial US$ 10M. | prensa/secundaria |
| 19 | designó oficialmente a Diego Garagorry (dirección ejecutiva) y Matías Di Martino (dirección científica) | El Observador + Búsqueda. Designación oficial 15-jul-2026. | prensa/secundaria |
| 20 | Instituto Vidart | Uruguay Innova (gub.uy, 7-sep-2026) + Presidencia + El Observador. Iniciativa de Uruguay Innova, SENCI y AGESIC con apoyo de ANII. | prensa/secundaria |
| 21 | tres llamados para investigadores | El Observador (oct-2026): llamados de posdoctorado, doctorado y maestría. Una fuente de prensa; las bases están en el portal de ANII. | prensa/secundaria |
| 22 | memorando de entendimiento | Ministerio para la Transformación Digital de España (4-nov-2026) + DPL News. Firmado por Óscar López y Fernanda Cardona; cuatro años, renovable. | prensa/secundaria |
| 23 | primer Consejo Empresarial por la Ética de la IA, Capítulo Uruguay | UNESCO + AGESIC. 22/24-may-2026. Piloto regional. | prensa/secundaria |
| 24 | traspasó la presidencia del Grupo de Trabajo Regional de Ética de la IA | UNESCO confirma la Tercera Cumbre Ministerial y de Altas Autoridades sobre Ética de la IA en Santo Domingo (unesco.org). El traspaso específico de la  | prensa/secundaria |
| 25 | más de US$ 43 millones | 3 de 5 relevamientos. Urucap: más de US$ 43M en startups uruguayas (2025-2026). | interna (5 relevamientos) |
| 26 | 19,3M | Forbes Uruguay (2026c) + Prosus, comunicado «From apps to agents» (9-jun-2026). US$ 19,3M acumulados. Confirmado con 2 fuentes. | primaria |
| 27 | 13,5M | Startups Latam + Contxto (mar-2025). Serie A liderada por FinTech Collective. Confirmado con 2 fuentes. | prensa/secundaria |
| 28 | 13,5M | The SaaS News + El Observador. Jul 2026. | prensa/secundaria |
| 29 | 3,5M | Verificado 27-ago-2026 con 6 fuentes: DPL News, Startups Latam, Funds Society, El Observador, Forbes Uruguay y Entorno VC. Ronda semilla de US$ 3,5M c | prensa/secundaria |
| 30 | 2,0M | Dealroom + Forbes UY + El País. may-2026. | prensa/secundaria |
| 31 | ~1,5M | 2 de 5 relevamientos. Forbes Uruguay, abr 2026. ✅ Validado: automatización contable, no ciberseguridad. | interna (5 relevamientos) |
| 32 | ~1M | El País + Uruguay XXI. «Más de US$ 1M» (sep-2025); ronda seed posterior de US$ 3M. | prensa/secundaria |
| 33 | 1,0M | Verificado 27-ago-2026 con 5 fuentes: Startups Latam, Forbes Uruguay, El Observador, elreferente.es y foliume.com. US$ 1M (908.525 euros) en ronda lid | prensa/secundaria |
| 34 | 1,0M | Startups Latam + Espacio Tech. ago-2026. | prensa/secundaria |
| 35 | Centinel se fundó en Madrid en 2025 y la prensa española la presenta como hispano-argentina | Capital Riesgo y El Referente (abr-2026): ronda pre-seed de 1,2 millones de euros con Boost Capital Partners, Lanai VC y Abac Capital; fundada en Madr | prensa/secundaria |
| 36 | ronda de US$ 1,2 millones | El Observador + Forbes Uruguay (ago-2026): ronda de US$ 1,2M liderada por Invexor Venture Partners (Chile). | prensa/secundaria |
| 37 | superó los 7 millones de usuarios en América Latina | Prosus + El País. jun-2026. | prensa/secundaria |
| 38 | medidas cautelares favorables de la autoridad de competencia italiana (AGCM, diciembre de 2025) y de la brasil | El Observador. Medidas cautelares AGCM Italia (dic-2025) y CADE Brasil (mar-2026); el fondo del caso sigue abierto. | prensa/secundaria |
| 39 | US$ 1.094 millones de ingresos | 1 de 5 relevamientos. dLocal 2025: US$ 1.093,6M de ingresos (+47% sobre US$ 746,0M de 2024). Earnings 4Q25, comunicado oficial 18-mar-2026. ✅ Re-verif | interna (5 relevamientos) |
| 40 | se asoció con Google Cloud en abril de 2026 para acelerar la adopción de IA empresarial | Tryolabs Newsroom, comunicado «Tryolabs partners with Google Cloud to accelerate Enterprise AI adoption», 22-abr-2026. | primaria |
| 41 | TIME100 AI 2025 | TIME, TIME100 AI 2025, ficha de Alan Descoins (time.com) + Tryolabs Newsroom. CONFIRMADO con fuente primaria. | prensa/secundaria |
| 42 | adquirida por la tecnológica uruguaya Qubika | Tryolabs + El Observador + El País. 12-ago-2026. | prensa/secundaria |
| 43 | Es una consolidación entre empresas uruguayas, aunque Qubika tiene detrás a un fondo estadounidense | Qubika, comunicado «Qubika acquires Tryolabs», ago-2026 (qubika.com/press); Uruguay XXI. Qubika nació en 2023 de la fusión de Moove It y December Labs | primaria |
| 44 | un sistema que se propone identificar por satélite qué chacras tienen soja sembrada, con una meta declarada de | Convenio LATU + Latitud (Fundación LATU) + URUPOV, firmado el 5-sep-2025. El 97% es el objetivo declarado del desarrollo, no un resultado medido: las  | primaria |
| 45 | 156 nodos de atención remota, con meta de 200 en 2026 | Presidencia (gub.uy, 26-ene-2026). Red de telemedicina: 156 nodos; meta ~200 en 2026. | prensa/secundaria |
| 46 | tres de cada cuatro docentes de educación primaria y media ya utilizan IA | Ceibal (2026). Fuente textual: ceibal.edu.uy/institucional/articulos/tres-de-cada-cuatro-docentes-en-uruguay-ya-utilizan-inteligencia-artificial-en-su | prensa/secundaria |
| 47 | 41% de las personas con formación terciaria y el 4% | 1 de 5 relevamientos. UdelaR-Ciencias Sociales (2026): 41% formación terciaria vs. 4% menor nivel. | interna (5 relevamientos) |
| 48 | alrededor del 30% de quienes se gradúan en carreras STEM | MIMCIT (2025): ~30% de graduados universitarios en carreras STEM; 24% en ingeniería/tecnología. CUTI: 33% empleo TI / 24% roles tech / 22% dirección. | prensa/secundaria |
| 49 | el 25% usa IA para estudiar, frente al 12% del año anterior | Ceibal (2025), datos preliminares del relevamiento a 6.500+ alumnos, difundidos por El Observador. PARCIALMENTE CONFIRMADO: una sola fuente pública al | interna (5 relevamientos) |
| 50 | entre los jóvenes de 18 a 34 años, el 64% declara espontáneamente que usa IA y el 88% lo reconoce cuando se le | Factum, Monitor Social, informe público sobre IA (campo agosto 2025, 900 casos). PDF oficial factum.uy. CONFIRMADO (fuente primaria). | primaria |
| 51 | la calificación de «excelente» pasó del 11,9% de los estudiantes en 2024 al 48,3% en 2025 | El Observador + Búsqueda + Infobae (3-jun-2025) + Facultad de Psicología, Udelar. Neurobiología de la Mente: excelente 11,9%→48,3%; muy bueno 20,2%→26 | prensa/secundaria |
| 52 | autorización ambiental se otorgó en junio de 2024 | ambiente.gub.uy + El Observador + El País. AAP otorgada jun-2024; obras iniciadas ago-2024 y prácticamente terminadas en jul-2026; suministro UTE ampl | prensa/secundaria |
| 53 | cuatro familias de Canelones presentaron un recurso ante el Ministerio de Ambiente para anular la autorización | La Mañana + Economía Sustentable. jul-2026. | prensa/secundaria |
| 54 | US$ 8 millones | 2 de 5 relevamientos. ✅ Validado 31-jul-2026: US$ 8M documentado por Presidencia feb 2026. | interna (5 relevamientos) |
| 55 | data center de IA en Canelones por US$ 70 millones | Subrayado + Somos Uruguay + gub.uy. 11-ago-2026. | prensa/secundaria |
| 56 | ClusterUY | cluster.uy (Centro Nacional de Supercomputación). 2.240 CPU, 100.352 GPU, 602 TFlops pico. | primaria |
| 57 | Microsoft AI for Good Lab | 2 de 5 relevamientos. ✅ Validado: Forbes Uruguay confirma US$ 800K/año. | interna (5 relevamientos) |
| 58 | inicialmente por US$ 4.200 millones y ampliada a ~US$ 5.000 millones en agosto de 2026 | BID (iadb.org). Proyección original US$ 4.200M, ampliada a ~US$ 5.000M en ago-2026. | prensa/secundaria |
| 59 | 0,71% del PIB | ANII, Inversión en I+D y actividades de ciencia y tecnología en Uruguay 2023 (informe de marzo de 2025) + Ámbito + ADM. US$ 548M = 0,71% del PIB, máxi | prensa/secundaria |
| 60 | el país podría alojar dos o tres data centers más | Bruno Gili en Búsqueda (n5411507) + Prensa Mercosur (9-ago-2026) + Ámbito (n6248171). CONFIRMADO con 3 fuentes: Uruguay podría alojar 2 o 3 data cente | prensa/secundaria |
| 61 | 2.000 MW de capacidad instalada, alrededor del 40% de la generación nacional | Prensa Mercosur (9-ago-2026) + Ámbito (n6248171). ~2.000 MW privados, ~40% de la generación nacional, más de US$ 4.000M invertidos. CONFIRMADO con 2 f | prensa/secundaria |
| 62 | plan de generación de 1,6 GW y transmisión en 500 kV | BNamericas (29-jul-2026): plan de generación de 1,6 GW y transmisión en 500 kV; UTE podría anunciar a fin de año el primer lote de proyectos financiad | prensa/secundaria |
| 63 | US$ 5.700 millones | Infobae (14-oct-2026) + MercoPress (16-oct-2026): US$ 5.700M (US$ 5.500M en centros de datos y US$ 200M en la planta solar); primera fase de 200 MW en | prensa/secundaria |
| 64 | 3.100 puestos durante la obra | MercoPress (16-oct-2026): 3.100 puestos durante la construcción según el gobierno; el Partido Nacional cuestionó las cifras y pidió información sobre  | prensa/secundaria |
| 65 | 77% de la población considera que la IA es peligrosa sin regulación | 1 de 5 relevamientos. Factum (sept 2025). ✅ Validado 31-jul-2026: campo agosto 2025. | interna (5 relevamientos) |
| 66 | 69,6% respalda una regulación por ley | Nómade (ago 2025). ✅ Validado 31-jul-2026: encuesta de Nómade solamente. | interna (5 relevamientos) |
| 67 | aproximadamente 4.000 deepfakes publicitarios | 1 de 5 relevamientos. Revelum: ~4.000 deepfakes (ene-jul 2026), crecimiento 38×. | interna (5 relevamientos) |
| 68 | reducir hasta un 28% los ingresos por derechos de autor musicales | Estudio SGAE España (Know Media/Univ. Carlos III, sept 2025). Cifra referencial para España, no específica de Uruguay. | prensa/secundaria |
| 69 | En mayo de 2026 la Unidad Reguladora y de Control de Datos Personales (URCDP) firmó, junto con otras 60 autori | Global Privacy Assembly, Joint Statement on AI-Generated Imagery and the Protection of Privacy (mayo de 2026), con el apoyo del Supervisor Europeo de  | prensa/secundaria |
| 70 | «Uruguay es el tercer país de América Latina en preparación para IA (ILIA 2026: 67,0 pts; ILIA 2025: 62,32 pts | ILIA 2025 (CENIA/CEPAL, 2025) + GARI 2025 (Oxford Insights, 2025). Confirmado. | prensa/secundaria |
| 71 | «La gobernanza de IA de Uruguay mejoró de 69,43 a 77,67 puntos mientras el talento humano cayó de 62,11 a 58,8 | ILIA 2025 (CENIA/CEPAL, 2025) + GIRAI 2026 (Adams et al., 2026). Confirmado. | prensa/secundaria |
| 72 | «Uruguay lidera Sudamérica en adopción de IA generativa (22,5%) pero solo el 6% de los CEOs reporta ingresos p | Microsoft AI Economy Index (Microsoft, 2025) + PwC Uruguay (PwC Uruguay, 2026) + Deloitte (Deloitte Uruguay, 2026). Confirmado. | prensa/secundaria |
| 73 | «Nueve rondas verificadas en startups uruguayas de IA por más de US$ 56 millones (2025–2026), con los mayores  | Tabla 2 del paper. Rondas confirmadas en Anexo A. | prensa/secundaria |
| 74 | «Uruguay acumula inversión en infraestructura de IA (Google ~US$ 850M, Solaria ~US$ 5.700M, Antel US$ 78M, BID | Sección 3.7 + Discusión (Tensión 3). Componentes confirmados en Anexo A. | prensa/secundaria |
| 75 | «El 77% de la población considera que la IA es peligrosa sin regulación, el 69,6% apoya una regulación por ley | Factum (Factum, 2025a) + Nómade (Nómade, 2025) + Decreto 276/2025 (Poder Ejecutivo, 2025) + AGESIC/Gobierno. Confirmado. | primaria |
| 76 | «El uso de IA entre estudiantes uruguayos se duplicó en un año y desarmó un instrumento de evaluación universi | Ceibal (2025) + Factum Monitor Social (ago-2025) + El Observador, Búsqueda e Infobae (3-jun-2025) sobre el caso de la Facultad de Psicología. Verifica | prensa/secundaria |

**Recuento:** 11 primarias declaradas, 50 de prensa/secundarias, 15 internas («N de 5 relevamientos»). Las internas remiten a un documento propio sin publicar (Solcre 2026a).


### 1.2 PDF — 71 entradas de Referencias

| # | Entrada | URL | Fecha | Tipo | Deficiencia |
|---|---|---|---|---|---|
| 1 | Adams, R., Adeleke, F., et al. (2026). GIRAI 2026 report. arXiv:2607.14782 | https://www.global-index.ai/ | 2026 | primaria | sólo portada |
| 2 | AGESIC (2024). Estrategia Nacional de IA 2024-2030 | — | 21-nov-2024 | primaria | sin URL |
| 3 | AGESIC (2026). Consejo Empresarial para la ética de la IA | — | 22-may-2026 | primaria | sin URL |
| 4 | Advice/CUTI (2026). Monitor Laboral TI, 1T 2026 | — | 2026 | secundaria | sin URL |
| 5 | ANII (2023). Indicadores de inversión en I+D: Uruguay 2023 | — | 2023 | primaria | sin URL |
| 6 | Solcre (2026a). Informe Académico Unificado julio 2026 | — | jul-2026 | auto-cita | sin URL; autocita sin publicar |
| 7 | Solcre (2026b). El CENDIA: diseño institucional... (Anexo C) | — | nov-2026 | auto-cita | sin URL; autocita sin publicar |
| 8 | BID (2026a). Estrategia País Uruguay 2026-2030 | — | 2026 | primaria | sin URL |
| 9 | BID (2026b). fAIr LAC | https://publications.iadb.org/ | s/f | primaria | sólo portada |
| 10 | Brynjolfsson, Rock y Syverson (2021). The Productivity J-Curve | https://doi.org/10.1257/mac.20180386 | 2021 | académica | varias fuentes en una cita |
| 11 | Ceibal (2026). Tres de cada cuatro docentes... | https://ceibal.edu.uy/institucional/articulos/tres-de-cada-cuatro-doce | 12-may-2026 | primaria | — |
| 12 | Ceibal (2025). Relevamiento uso de IA en estudiantes (preliminar) | — | 2025 | primaria | sin URL |
| 13 | CENIA/CEPAL (2025). ILIA 2025 | https://indicelatam.cl/ | 2025 | primaria | sólo portada |
| 14 | CEPE/UTDT/Fundar (2025). Encuesta Nacional sobre Adopción de IA en Uruguay | — | ago-sep-2025 | primaria | sin URL |
| 15 | Cifra (2026). Encuesta de aprobación de la gestión presidencial | — | ago-2026 | secundaria | sin URL |
| 16 | Consejo de Europa (2025). Uruguay firma el Convenio Marco sobre IA | https://www.coe.int/es/web/portal/-/uruguay-signs-council-of-europe-s- | sep-2025 | primaria | — |
| 17 | Dealroom, Forbes Uruguay y El País (2026). Arkimedes US$ 2M | — | may-2026 | secundaria | sin URL; varias fuentes en una cita |
| 18 | Deloitte Uruguay (2026). The State of AI in the Enterprise | — | ene-2026 | primaria | sin URL |
| 19 | El Observador (2025). Zapia presenta acciones legales contra Meta | — | dic-2025 | secundaria | sin URL |
| 20 | El Observador (2026a). Gobierno designa autoridades del CENDIA | — | 15-jul-2026 | secundaria | sin URL |
| 21 | El Observador (2026b). El nuevo director del CENDIA se reunió con el ecosistema | — | 7-ago-2026 | secundaria | sin URL |
| 22 | El Observador (2026c). Tryolabs fue adquirida por Qubika | — | 12-ago-2026 | secundaria | sin URL |
| 23 | El Observador (2026d). Más de US$ 23 millones... Urucap | — | 3-jun-2026 | secundaria | sin URL |
| 24 | Factum (2025a). Encuesta sobre percepción de IA en Uruguay | — | sep-2025 | primaria | sin URL |
| 25 | Factum (2025b). Monitor Social: IA (900 casos) | https://factum.uy/ | ago-2025 | primaria | sólo portada |
| 26 | FMI (2025). Staff Country Report N° 25/288: Uruguay | — | 2025 | primaria | sin URL |
| 27 | El Observador, Búsqueda e Infobae (2025). Psicología Udelar: parciales | — | 3-jun-2025 | secundaria | sin URL |
| 28 | Forbes Uruguay (2026a). El Microsoft AI for Good Lab en el LATU | — | mar-2026 | secundaria | sin URL |
| 29 | Forbes Uruguay (2026b). Centinel | — | abr-2026 | secundaria | sin URL |
| 30 | Forbes Uruguay (2026c). Zapia captó US$ 7 millones | — | 2-mar-2026 | secundaria | sin URL |
| 31 | Gili, B. (2026). Declaraciones sobre capacidad energética y data centers | — | ago-2026 | testimonio | sin URL; testimonio sin pieza |
| 32 | Instituto Cuesta Duarte (2025). Impacto de la IA en el empleo | — | dic-2025 | primaria | sin URL |
| 33 | International Science Council (2025). AI paper, case study Uruguay | https://council.science/ | 2025 | primaria | sólo portada |
| 34 | Jobin, Ienca y Vayena (2019). The global landscape of AI ethics guidelines | https://doi.org/10.1038/s42256-019-0088-2 | 2019 | académica | varias fuentes en una cita |
| 35 | Jung y Katz (2026). Impacto económico de la IA en América Latina | https://www.cepal.org/es/publicaciones/81909-impacto-economico-la-inte | 2026 | primaria | — |
| 36 | BNamericas (2026). Uruguay sets out 1.6GW generation, 500kV plan | — | 29-jul-2026 | secundaria | sin URL |
| 37 | La Mañana y Economía Sustentable (2026). Vecinos de Canelones recurren | — | jul-2026 | secundaria | sin URL |
| 38 | Maslej et al. (2026). Stanford AI Index Report 2026 | https://hai.stanford.edu/ai-index/2026-ai-index-report | 2026 | primaria | — |
| 39 | MCTI Brasil (2025). Plano Brasileiro de IA (PBIA) | https://www.gov.br/mcti/ | 2025 | primaria | — |
| 40 | Microsoft (2025). AI Economy Index, 2° semestre 2025 | — | 2S-2025 | primaria | sin URL |
| 41 | Ministerio de Ciencia, Chile (2025). Política Nacional de IA | https://www.minciencia.gob.cl/ | 2025 | primaria | sólo portada |
| 42 | Nómade (2025). Encuesta sobre regulación de IA | — | ago-2025 | primaria | sin URL |
| 43 | Oxford Insights (2025). Government AI Readiness Index 2025 | https://oxfordinsights.com/ai-readiness/government-ai-readiness-index- | 2025/ene-2026 | primaria | — |
| 44 | Prensa Mercosur (2026). La carrera por los data centers | — | 9-ago-2026 | secundaria | sin URL |
| 45 | Poder Ejecutivo (2025). Decreto 276/2025, sandboxes | — | 2-dic-2025 | primaria | sin URL |
| 46 | Prosus (2026). From apps to agents: why Prosus is betting on Zapia | — | 9-jun-2026 | primaria | sin URL |
| 47 | PwC (2025). Global Workforce Hopes and Fears Survey 2025 | — | nov-2025 | primaria | sin URL |
| 48 | PwC (2026). 29th Annual Global CEO Survey | — | ene-2026 | primaria | sin URL |
| 49 | PwC Uruguay (2026). Encuesta anual de CEOs | — | ene-2026 | primaria | sin URL |
| 50 | República Argentina (2025). PENIA | — | dic-2025 | primaria | sin URL |
| 51 | Revelum (2026). Informe de deepfakes publicitarios ene-jul 2026 | — | 2026 | primaria (empresa) | sin URL |
| 52 | SGAE, Know Media y UC3M (2025). Impacto de la IA en derechos de autor musicales | — | sep-2025 | primaria | sin URL; varias fuentes en una cita |
| 53 | Solcre (2025). Inteligencia Artificial en Uruguay: Informe abril 2025 | — | abr-2025 | auto-cita | sin URL; autocita sin publicar |
| 54 | Startups Latam y Espacio Tech (2026). hiSofi levanta US$ 1M | — | ago-2026 | secundaria | sin URL |
| 55 | Subrayado (2026). Data center de IA en Canelones por US$ 70M | — | 11-ago-2026 | secundaria | sin URL |
| 56 | Umpiérrez, Pérez y Cabrera (2025). Uso de IA en estudiantes de enseñanza superior | https://doi.org/10.5294/edu.2024.27.3.2 | 2025 | académica | varias fuentes en una cita |
| 57 | UNESCO (2026). Uruguay lanza el primer Consejo Empresarial por la Ética de la IA | https://www.unesco.org/ | may-2026 | primaria | sólo portada |
| 58 | UdelaR, Facultad de Ciencias Sociales (2026). Encuesta uso de IA generativa en el trabajo | — | s/f | primaria | sin URL |
| 59 | Bloomberg Línea (2026). Los países más preparados para la IA | https://www.bloomberglinea.com/tecnologia/los-paises-de-america-latina | 22-oct-2026 | secundaria | — |
| 60 | Búsqueda (2026). Gurméndez reclama aprobar la ley contra los deepfakes | https://www.busqueda.com.uy/informacion/gurmendez-reclama-aprobar-la-l | 2-nov-2026 | secundaria | — |
| 61 | CENIA/CEPAL (2026). ILIA 2026 | https://cenia.cl/2026/10/20/ilia-2026-4ta-edicion-revela-que-america-l | 20-oct-2026 | primaria | — |
| 62 | DPL News (2026). España y Uruguay acuerdan reforzar la cooperación digital | https://dplnews.com/?p=336045 | nov-2026 | secundaria | — |
| 63 | El Observador (2026e). Roma AI cerró ronda de US$ 1,2M | https://www.elobservador.com.uy/cafe-y-negocios/empresa-uruguaya-roma- | ago-2026 | secundaria | — |
| 64 | El Observador (2026f). El CENDIA abrió tres llamados para investigadores | https://www.elobservador.com.uy/cafe-y-negocios/el-nuevo-centro-nacion | oct-2026 | secundaria | — |
| 65 | Forbes Uruguay (2026d). Roma AI cerró ronda de US$ 1,2M | https://www.forbesuruguay.com/negocios/roma-ai-startup-uruguaya-crea-a | ago-2026 | secundaria | — |
| 66 | Infobae (2026). Uruguay anunció inversión de 5.700 millones en centros de datos | https://www.infobae.com/america/america-latina/2026/10/14/uruguay-anun | 14-oct-2026 | secundaria | — |
| 67 | la diaria (2026). Uruguay integra el grupo de países pioneros en IA | https://ladiaria.com.uy/futuro/articulo/2026/10/uruguay-integra-el-gru | 20-oct-2026 | secundaria | — |
| 68 | MercoPress (2026). Uruguay signs a US$ 5.7 billion data centre investment with Solaria | https://en.mercopress.com/2026/10/16/uruguay-signs-a-us-5.7-billion-da | 16-oct-2026 | secundaria | — |
| 69 | Ministerio para la Transformación Digital y de la Función Pública (2026). España y Uruguay acuerdan intensific | https://digital.gob.es/comunicacion/notas-prensa/mtdfp/2026/11/espana- | 4-nov-2026 | primaria | — |
| 70 | Prensa Latina (2026). Uruguay destaca por incorporación de IA a nivel empresarial | https://www.prensa-latina.cu/2026/10/21/uruguay-destaca-por-incorporac | 21-oct-2026 | secundaria | — |
| 71 | Uruguay Innova (2026). Se lanzó el Instituto Vidart | https://www.gub.uy/uruguay-innova/noticias/se-lanzo-el-instituto-vidar | 7-sep-2026 | primaria | — |

**Recuento:** 71 entradas · 29 con URL (22 enlaces profundos + 7 portadas) · 42 sin URL · 3 autocitas · 1 testimonio.
**Sin autor identificable o sin fecha:** Advice/CUTI (sin autoría), La Mañana y Economía Sustentable (dos medios, sin autor), UdelaR-FCS (sin título, autores ni fecha), Gili (testimonio), Dealroom et al. (tres fuentes juntas).


## 2. Verificación del Anexo A, fila por fila (54)

Leyenda de veredicto: **CONFIRMADO** (dice literalmente lo atribuido) · **PARCIAL** (parte no se sostiene o falta) · **NO LOCALIZADA** (la fuente no se pudo abrir) · **NO VERIFICABLE HOY** (bloqueo técnico) · **CONTRADICHO** · **CIRCULAR** (las «dos fuentes» son una).

| ID | Afirmación | Estado declarado | Veredicto | Severidad | Prueba |
|---|---|---|---|---|---|
| A-01 | ILIA 2025: Uruguay 3° regional, 62,32 pts (Chile 70,56 / Brasil 67,39) | CONFIRMADO | **CONFIRMADO** | info | ilia2025.txt L671-673: «70,56 / 70 67,39 / 62,32» (tabla de puntajes totales). El propio PDF dice que evalúa 19 países (L644), por lo que el 3° se sigue del orden Chile>Brasil>Uruguay. |
| A-02 | Gobernanza de IA: 69,43 → 77,67 | CONFIRMADO | **CONFIRMADO — CITA IMPRECISA** | baja | Valores OK: ilia2024.txt L16523 «Puntaje Gobernanza 35,19 69,43»; ilia2025.txt L10292 «80 77,67 77,55 76,01 74,36». Pero el índice del PDF dice «Gráfico 78 ... 156» (ilia2025.txt L234): la página es 156, no 157. |
| A-03 | Infraestructura: 65,27 → 70,46; pierde el 1° regional (Brasil 71,43) | CONFIRMADO | **CONFIRMADO** | info | ilia2024.txt L1402: «de Uruguay (65,27), Chile (67,19) y Brasil»; ilia2025.txt L1281: «Brasil (71,43), Uruguay (70,46)» y L1748 «Brasil (71,43), Uruguay (70,46), Chile (63,81)». |
| A-04 | Talento humano: 62,11 → 58,86 | CONFIRMADO | **CONFIRMADO — CITA IMPRECISA** | baja | Valores OK: ilia2024.txt L1407 «Chile (74,30), Uruguay (62,11)»; ilia2025.txt L1611 gráfico «Uruguay 70,46 / 61,88 / 58,86». El gráfico está en la p.80 (marcador de página en L1649), no 81. |
| A-05 | GIRAI: Uruguay 22° (56,99); 1ª ed. 2024: 19° (44,09) | CONFIRMADO | **PARCIAL** | media | 22°/56,99 verificado en el PDF: girai.txt L3637 «22 Uruguay Central 56.99 50.6 61.66 49.95 64.32 70.29 53.58 20.43 83.9», con pie de página «GIRAI 2ND EDITION REPORT · 81». El 19°/44,09 de la 1ª edición NO está en ese PDF (no hay ninguna mención a 2024) y global-index.ai solo publica la edición 2026: NO LOCALIZADA. |
| A-06 | GARI 2025: Uruguay 55° global, 58,47 pts, 3° LATAM; 2024: 62,21/puesto 47 | CONFIRMADO | **CONFIRMADO** | baja | El dataset embebido en la página oficial da «"name":"Uruguay" ... "total":58.47, "governance":84.5, "public_sector_adoption":83.22, "development_diffusion":31.19» y el texto «Uruguay ranks 55nd (with a score of 58.47)». Cálculo sobre los 195 registros: 1 BR 69,55 / 2 CL 59,30 / 3 UY 58,47 (AR 58,25). Los valores de la edición 20 |
| A-07 | Estrategia Nacional de IA 2024-2030 aprobada 21-nov-2024 por el Comité Estratégico (no por ley) | CONFIRMADO | **CONFIRMADO** | baja | gub.uy (AGESIC), publicado 22/11/2024: «Durante la sesión del 21 de noviembre de 2024, el Comité Estratégico del Sector Público para la Inteligencia Artificial y Datos aprobó la nueva Estrategia», «de acuerdo con lo establecido en el artículo 74 de la Ley N° 20.212». |
| A-08 | Uruguay, primer país de América Latina en firmar el Convenio Marco del Consejo de Europa (sep-2 | VERIFICADO 26-AGO | **NO VERIFICABLE HOY** | media | coe.int devuelve 403 Cloudflare tanto por curl como en navegador real («Sorry, you have been blocked», Ray a5c765583859d140) y r.jina.ai recibe CAPTCHA. La existencia de la firma está corroborada por la referencia MercoPress, pero el orden «primer país de LatAm» no se pudo leer en la fuente primaria. |
| A-09 | Decreto 276/2025: sandboxes regulatorios | CONFIRMADO | **CONFIRMADO** | baja | IMPO, Decreto N° 276/025: «Promulgación: 02/12/2025», «REGLAMENTACION DE LOS ARTS. 74 Y 75 DE LA LEY 20.212, RELATIVOS A LA PROMOCION DE PROYECTOS INNOVADORES ... INTELIGENCIA ARTIFICIAL», con «entornos controlados de prueba». |
| A-10 | Renuncia de Mordecki (dic-2025); Zubillaga asume abr-2026 | CONFIRMADO | **NO LOCALIZADA** | media | La referencia no tiene URL ni número de resolución identificable («S/N/025» no es un identificador buscable) y no se localizó el acto en gub.uy. No es falsa: es inverificable tal como está citada. |
| A-11 | Sin ley marco de IA en la agenda legislativa (nov-2026) | CONFIRMADO | **DÉBIL** | media | Es una afirmación negativa sostenida en una fuente de prensa institucional sin URL ni fecha exacta. El propio informe la etiqueta «2 de 5 relevamientos», lo que sugiere que la evidencia es un chequeo interno, no una publicación. |
| A-12 | CENDIA: préstamo BID US$ 30M (UR-L1208); partida inicial US$ 10M | CONFIRMADO | **PARCIAL** | media | iadb.org/es/proyecto/UR-L1208 (leído vía r.jina.ai por bloqueo Cloudflare): «Fecha de aprobación Noviembre 12, 2025», «Costo Total USD 36,611,000.00», «Financiamiento de Contrapartida del País USD 6,611,000.00», «Cantidad USD 30,000,000.00», operación 6074/OC-UR. Los US$ 10M de «partida inicial» NO figuran en la ficha del proyec |
| A-13 | CENDIA: designación oficial de Garagorry y Di Martino (jul-2026) | VALIDADO 2ª RONDA | **CIRCULAR** | alta | Las dos referencias que respaldan la fila son del MISMO medio: «El Observador. (2026a) ... 15 de julio de 2026» y «El Observador. (2026b) ... 7 de agosto de 2026». No hay una segunda fuente independiente: la fila no cumple su propio criterio. El hecho sí está corroborado por gub.uy (7-sep-2026), que nombra a Garagorry como direc |
| A-14 | Consejo Empresarial por la Ética de la IA (UNESCO + AGESIC, may-2026) | VALIDADO 2ª RONDA | **CONFIRMADO** | baja | gub.uy/Presidencia, cobertura 24/05/2026 (actualizada 23/05/2026): «[Unesco] presentó, en la Torre Ejecutiva, el Consejo Empresarial por la Ética de la Inteligencia Artificial, capítulo Uruguay». |
| A-15 | Zapia: US$ 19,3M acumulados | CONFIRMADO | **NO LOCALIZADA** | media | La referencia citada (Forbes Uruguay, 2026c) es «Zapia captó US$ 7 millones ...» (2-mar-2026): documenta una ronda de 7M, no un acumulado de 19,3M. No hay en el informe ninguna fuente que sume 19,3M. |
| A-16 | Zapia: >7 millones de usuarios y desembarco en Europa | VALIDADO 2ª RONDA | **NO LOCALIZADA** | baja | Prosus (9-jun-2026) figura sin URL; El País sin URL ni fecha. No se pudo abrir ninguna de las dos. |
| A-17 | Zapia vs Meta por WhatsApp: acciones legales y fallos favorables | VALIDADO 2ª RONDA | **NO LOCALIZADA** | media | El Observador (2025) «La startup uruguaya Zapia presenta acciones legales contra Meta. Diciembre 2025» no tiene URL; Montevideo Portal tampoco. El data-source de la web añade un dato que la referencia no respalda: «medidas cautelares AGCM Italia (dic-2025) y CADE Brasil (mar-2026)» atribuidas a una sola nota de El Observador. |
| A-18 | Strike: Serie A US$ 13,5M (FinTech Collective, mar-2025) | CONFIRMADO | **NO LOCALIZADA** | media | Ninguna de las dos referencias tiene URL ni fecha exacta (la fila dice mar-2025). No verificable tal como está citada. |
| A-19 | Infinia: Serie A US$ 13,5M (Bain Capital + Variant, con Y Combinator) | VALIDADO 2ª RONDA | **NO LOCALIZADA** | baja | Ambas referencias sin URL. Además el data-source de la web fecha la operación en «Jul 2026» mientras la fila no da fecha. |
| A-20 | Tryolabs: adquirida por Qubika (12-ago-2026); Descoins chief AI officer | VALIDADO 2ª RONDA | **PARCIAL** | baja | La adquisición está corroborada por dos notas de El Observador con URL propia (2026c) y por el comunicado de Qubika (qubika.com/press, sin URL completa). El cargo «chief AI officer» no aparece en la fuente: Qubika dice que Descoins «asume el liderazgo de la estrategia de IA» (E-9 de la auditoría previa). |
| A-21 | hiSofi: US$ 1M para hub regional de IA (ago-2026) | VALIDADO 2ª RONDA | **NO LOCALIZADA** | baja | Ninguna de las dos referencias tiene URL; la entrada de Referencias es un título sin enlace. |
| A-22 | Arkimedes: US$ 2M pre-seed (Newtopia VC, may-2026) | VALIDADO 2ª RONDA | **NO LOCALIZADA** | baja | La entrada agrupa tres medios en una sola cita sin URL ni fecha por medio; Dealroom no publica una ficha abierta verificable. |
| A-23 | dLocal: US$ 1.094M de ingresos 2025 (+47% interanual) | CONFIRMADO | **CONFIRMADO** | info | dlocal-4q25.txt L423: «Total Revenue 337.9 100% 204.5 100% 1,093.6 100% 746.0 100%»; L542: «Revenue ... 1,093.6 746.0 47%». |
| A-24 | Urucap: >US$ 43M acumulados 2025-2026 | CONFIRMADO | **CONTRADICHO** | alta | La fuente citada se titula «Más de US$ 23 millones destinados a startups: lo que invirtieron en lo que va del año los socios de Urucap» (El Observador, indexada; cuerpo con muro de pago). El propio Anexo B.5 admite «desglose discrepante entre El Observador y Ámbito». Un CONFIRMADO cuyo titular dice 23M no se sostiene. |
| A-25 | Google: data center en Canelones ~US$ 850M; AAP jun-2024; obras casi terminadas (jul-2026) | CONFIRMADO | **NO LOCALIZADA** | media | No se pudo abrir la resolución de ambiente.gub.uy ni una nota que fije la AAP en jun-2024. Los US$ 850M sí están corroborados por el anuncio de Google/Infobae (ago-2024). El dato de los 64 MW de UTE que acompaña la web tampoco tiene fuente citada. |
| A-26 | Vecinos de Canelones: recurso contra la autorización ambiental de Google | VALIDADO 2ª RONDA | **NO LOCALIZADA** | baja | Ambas referencias sin URL ni fecha exacta (jul-2026). |
| A-27 | Antel: data center de IA en Canelones por US$ 70M (11-ago-2026) | VALIDADO 2ª RONDA | **CONFIRMADO** | alta | La fuente primaria (Presidencia, 11-ago-2026) dice «Antel invertirá 70 millones de dólares»; verificado en la auditoría previa (E-3). El problema no es la fila: es que la web publica «Antel US$ 78M» en 3.7 y en el pasaje B.5 sin ninguna fuente que lo respalde. |
| A-28 | 77% cree que la IA es peligrosa sin regulación (Factum) | CONFIRMADO | **CONFIRMADO (CIRCULAR)** | media | El valor está en la fuente primaria: factum-ia.txt L351 «77%» y L328 «8 de cada 10 personas»; 900 casos (L32). Pero la «segunda fuente» (El Observador) reproduce ese mismo estudio: no son independientes. |
| A-29 | 69,6% apoya regulación por ley (Nómade); 41,8% usa IA generativa (CEPE/UTDT) | CONFIRMADO | **PARCIAL** | media | 41,8% verificado en el PDF primario de CEPE/UTDT/Fundar (repositorio.utdt.edu, Documento de Políticas Públicas N° 37): «El 41.8% de las personas encuestadas declaran usar IA para fines personales» — es uso PERSONAL, no «usa IA generativa» en general. El 69,6% de Nómade no se localizó (ni montevideo.com.uy ni Búsqueda ofrecen la  |
| A-30 | Deepfakes: ~4.000 anuncios ene-jul 2026; 38× intraperíodo (33→1.244/mes) | CONFIRMADO | **CONFIRMADO (CIRCULAR)** | media | revelum.ai: «casi 4.000 anuncios fraudulentos dirigidos a Uruguay entre enero y julio de 2026, con datos hasta el 22 de julio» y «el volumen mensual pasó de 33 anuncios en enero a 1.244 en junio» (1.244/33 = 37,7 ≈ 38×). Es un CONFIRMADO con UNA sola fuente, y esa fuente es la empresa que vende detección: la cobertura de El Obse |
| A-31 | UdelaR (FCS): 20% uso frecuente de IA generativa; brecha 41% vs 4% | CONFIRMADO | **NO LOCALIZADA** | alta | La referencia no tiene URL, ni título del informe, ni fecha, ni autores; dice solo «Encuesta sobre uso de IA generativa en el trabajo. Financiada por ANII». No se localizó la publicación. El data-source de la web la etiqueta «1 de 5 relevamientos», es decir, un relevamiento propio. |
| A-32 | ASSE: teleultrasonografía con 156 nodos, meta 200 en 2026 | CONFIRMADO | **PARCIAL** | alta | asse.com.uy: «ASSE cuenta con 156 nodos de telemedicina distribuidos en todo el territorio nacional, y el objetivo para este año es alcanzar los 200» — son nodos de TELEMEDICINA. En la misma página: «Hoy la red de teleultrasonografía cuenta con tres nodos: dos fijos ... y un nodo móvil». Atribuir los 156 a teleultrasonografía mu |
| A-33 | LATU/Latitud/URUPOV: identificación satelital de soja; el 97% es meta declarada, no resultado m | CONFIRMADO | **CONFIRMADO** | info | latu.org.uy: «un algoritmo ... que sea capaz de detectar con una precisión del 97% la presencia de soja en los campos uruguayos». El informe hace bien en declararlo objetivo y no resultado. |
| A-34 | Horizon AI: seed de US$ 3,5M con NXTP Ventures | VERIFICADO 27-AGO | **NO LOCALIZADA** | baja | Las seis fuentes se listan sin URL ni fecha; no se pudo abrir ninguna. |
| A-35 | Foliume: US$ 1M (908.525 €) liderada por Pitchdrive e Íope Ventures | VERIFICADO 27-AGO | **NO LOCALIZADA** | baja | Cinco fuentes sin URL ni fecha. |
| A-36 | Tryolabs se asocia con Google Cloud para adopción de IA empresarial (22-abr-2026) | CONFIRMADO | **NO LOCALIZADA** | baja | «Tryolabs Newsroom, comunicado ... 22-abr-2026» sin URL. Es una fuente corporativa única para un anuncio que también debería estar en Google Cloud. |
| A-37 | Alan Descoins (Tryolabs) en la lista TIME100 AI 2025 | VERIFICADO 27-AGO | **NO LOCALIZADA** | baja | Sin URL: la ficha de TIME no se enlaza. |
| A-38 | Uruguay traspasa la presidencia del Grupo de Trabajo Regional de Ética de la IA (3ª Cumbre, San | PARCIALMENTE CONFIRMADO | **HONESTO — SIN CAMBIO** | info | El estado es correcto y el data-source lo explica. Buena práctica: mantener. |
| A-39 | Ceibal: 25% de adolescentes usa IA para estudiar (12% en 2024); ~60% la usa para algo | PARCIALMENTE CONFIRMADO | **NO LOCALIZADA (BIEN DECLARADO)** | baja | La fila declara «una sola fuente pública» y no tiene URL. La nota de El Observador está indexada pero con muro de pago; no se pudo leer el 12→25% ni el ~60%. |
| A-40 | Factum: 18-34 años, 64% declara usar IA (88% con ejemplos); 63% uso diario | VERIFICADO 27-AGO | **CONFIRMADO** | info | factum-ia.txt L96: «aún más (64%→88%, +24 pp)»; L125: «el uso diario llega a 63%»; L32: «900 casos en todo el país». |
| A-41 | Facultad de Psicología (Udelar): «excelente» pasa de 11,9% (2024) a 48,3% (2025) | VERIFICADO 27-AGO | **NO LOCALIZADA** | media | Ninguna de las cuatro referencias tiene URL. Los porcentajes no aparecen en ninguna fuente abierta que haya podido leer. |
| A-42 | Uruguay podría alojar 2 o 3 data centers más; instalaciones de 200-400 MW serían presión consid | VERIFICADO 27-AGO | **CIRCULAR** | media | Las tres «fuentes» son tres coberturas de declaraciones del MISMO consultor (Bruno Gili) en la misma entrevista de Búsqueda (n5411507); Prensa Mercosur y Ámbito la reproducen. Contar tres no equivale a tres fuentes independientes. |
| A-43 | Generación privada: ~2.000 MW (~40% del total), más de US$ 4.000M invertidos | VERIFICADO 27-AGO | **CIRCULAR** | media | Mismo patrón: dos coberturas de la misma entrevista (n6248171 de Ámbito y su reelaboración en Prensa Mercosur). El respaldo primario sería UTE/URSEA/MIEM, que no se cita. |
| A-44 | Plan de generación de 1,6 GW y transmisión en 500 kV (jul-2026) | PARCIALMENTE CONFIRMADO | **HONESTO — SIN CAMBIO** | info | El estado y la nota («cuerpo del artículo tras muro de pago») son correctos. |
| A-45 | Instituto Cuesta Duarte: 600.000 empleos; 26% a 38% de puestos expuestos | NO VERIFICABLE | **HONESTO — SIN CAMBIO** | info | Bien manejado y excluido del cuerpo (M-5 de la auditoría previa). Ejemplo a replicar. |
| A-46 | ILIA 2026: Uruguay 3° regional, 67,0 pts (Chile 71,4 / Brasil 68,4) | VERIFICADO NOV-2026 | **CONFIRMADO** | info | ilia2026.txt L773-776: «Chile 71,4 ... Brasil 68,4 ... Uruguay 67,0»; L536: «amplía su cobertura a 20 países». |
| A-47 | ILIA 2026: lidera la adopción empresarial en los tres tamaños; ~50% de las grandes (regional 27 | VERIFICADO NOV-2026 | **CONFIRMADO** | info | ilia2026.txt L6104-6105: «La tasa de adopción promedio entre las grandes empresas de la región es de 27,6%. El país con una mayor adopción en este tramo es Uruguay ... (49,8%)»; L549: «En promedio, el 27,6%». Medianas: Uruguay 23% vs Chile 19,5% (L6110 ss.). |
| A-48 | ILIA 2026: gobernanza 79,4; infraestructura 67,5; avance de tres posiciones en I+D+A | PARCIALMENTE CONFIRMADO | **SUB-VALIDADO** | baja | Los tres puntajes están en el PDF primario del ILIA 2026: L776 «Uruguay 67,0 61,0 65,1 79,4» y L1650 «Brasil (72,2), Uruguay (67,5) y Chile (64,5)». No hace falta la diaria: la fila puede subir a CONFIRMADO. |
| A-49 | Lanzamiento del Instituto Vidart (CENDIA), 7-sep-2026; líneas visión, lenguaje, IA y sociedad,  | VERIFICADO NOV-2026 | **CONFIRMADO** | info | gub.uy 07/09/2026: «Se llevó a cabo el lanzamiento del Instituto Vidart ... iniciativa conjunta de Uruguay Innova (U+I), la SENCI y Agesic con apoyo de ANII»; «líneas de investigación en áreas clave como Visión, Lenguaje, IA y Sociedad, y Seguridad y Explicabilidad». |
| A-50 | Instituto Vidart: tres llamados para investigadores (oct-2026) | PARCIALMENTE CONFIRMADO | **PARCIAL** | baja | Solo una nota de prensa con URL (n6059090) y la remisión a ANII sin enlace a la convocatoria. El estado declarado es correcto. |
| A-51 | Solaria: US$ 5.700M en centros de datos y planta solar; construcción desde 2027 | VERIFICADO NOV-2026 | **CONFIRMADO** | info | infobae.com (200): «Uruguay anunció una inversión de 5.700 millones de dólares en centros de datos»; en.mercopress.com (200): «Uruguay signs a US$ 5.7 billion data centre investment with Spain's Solaria». |
| A-52 | Ley de deepfakes sexuales: aprobada en Diputados, de nuevo en comisión del Senado (nov-2026) | VERIFICADO NOV-2026 | **CONFIRMADO** | info | busqueda.com.uy (200) devuelve la nota del 2-nov-2026 sobre el reclamo de Gurméndez; el título y la fecha coinciden con lo citado. |
| A-53 | Memorando España–Uruguay en digitalización, IA y conectividad (4-nov-2026) | VERIFICADO NOV-2026 | **CONFIRMADO** | info | digital.gob.es (200) y dplnews.com/?p=336045 (200, canónica /espana-uruguay-cooperacion-digital/). |
| A-54 | Roma AI: ronda de US$ 1,2M liderada por Invexor (Chile), ago-2026 | VERIFICADO NOV-2026 | **CONFIRMADO** | info | Ambas URLs devuelven 200 y los slugs coinciden («roma-ai-cerro-una-ronda-inversion-us-12-millones-n6055438»; «roma-ai-...-cerro-ronda-us-12-m-comprometio-duplicar-facturacion-n96588»). |

### 2.1 Conteo por veredicto (filas del Anexo A)

| Veredicto | Filas |
|---|---|
| CONFIRMADO | 17 |
| NO LOCALIZADA | 16 |
| PARCIAL | 6 |
| CIRCULAR | 3 |
| HONESTO — SIN CAMBIO | 3 |
| CONFIRMADO — CITA IMPRECISA | 2 |
| CONFIRMADO (CIRCULAR) | 2 |
| NO VERIFICABLE HOY | 1 |
| DÉBIL | 1 |
| CONTRADICHO | 1 |
| NO LOCALIZADA (BIEN DECLARADO) | 1 |
| SUB-VALIDADO | 1 |

### 2.2 Las siete de severidad alta

**A-13 · CENDIA: designación oficial de Garagorry y Di Martino (jul-2026)**
- Declarado: VALIDADO 2ª RONDA · Fuente: El Observador + Búsqueda (El Observador, 2026a; El Observador, 2026b)
- Prueba: Las dos referencias que respaldan la fila son del MISMO medio: «El Observador. (2026a) ... 15 de julio de 2026» y «El Observador. (2026b) ... 7 de agosto de 2026». No hay una segunda fuente independiente: la fila no cumple su propio criterio. El hecho sí está corroborado por gub.uy (7-sep-2026), que nombra a Garagorry como director ejecutivo y a Di Martino como director científico.
- Corrección: Reemplazar la segunda fuente por gub.uy/Uruguay Innova o por el acto de designación, y corregir la cita (hoy atribuye a «Búsqueda» lo que es otra nota de El Observador).

**A-24 · Urucap: >US$ 43M acumulados 2025-2026**
- Declarado: CONFIRMADO · Fuente: El Observador + Ámbito (El Observador, 2026d)
- Prueba: La fuente citada se titula «Más de US$ 23 millones destinados a startups: lo que invirtieron en lo que va del año los socios de Urucap» (El Observador, indexada; cuerpo con muro de pago). El propio Anexo B.5 admite «desglose discrepante entre El Observador y Ámbito». Un CONFIRMADO cuyo titular dice 23M no se sostiene.
- Corrección: Bajar a PARCIALMENTE CONFIRMADO y publicar el rango: 23M publicados por El Observador vs 43M acumulados, con qué incluye cada cifra.

**A-27 · Antel: data center de IA en Canelones por US$ 70M (11-ago-2026)**
- Declarado: VALIDADO 2ª RONDA · Fuente: Subrayado + MPP + En Perspectiva (Subrayado, 2026)
- Prueba: La fuente primaria (Presidencia, 11-ago-2026) dice «Antel invertirá 70 millones de dólares»; verificado en la auditoría previa (E-3). El problema no es la fila: es que la web publica «Antel US$ 78M» en 3.7 y en el pasaje B.5 sin ninguna fuente que lo respalde.
- Corrección: Unificar en 70M en la web; el 78M no tiene fuente en todo el inventario.

**A-31 · UdelaR (FCS): 20% uso frecuente de IA generativa; brecha 41% vs 4%**
- Declarado: CONFIRMADO · Fuente: FCS-UdelaR (UdelaR-FCS, 2026)
- Prueba: La referencia no tiene URL, ni título del informe, ni fecha, ni autores; dice solo «Encuesta sobre uso de IA generativa en el trabajo. Financiada por ANII». No se localizó la publicación. El data-source de la web la etiqueta «1 de 5 relevamientos», es decir, un relevamiento propio.
- Corrección: Publicar el informe o el resumen con URL y ficha técnica; mientras tanto, marcarla NO VERIFICABLE como se hizo con Cuesta Duarte.

**A-32 · ASSE: teleultrasonografía con 156 nodos, meta 200 en 2026**
- Declarado: CONFIRMADO · Fuente: Presidencia (gub.uy)
- Prueba: asse.com.uy: «ASSE cuenta con 156 nodos de telemedicina distribuidos en todo el territorio nacional, y el objetivo para este año es alcanzar los 200» — son nodos de TELEMEDICINA. En la misma página: «Hoy la red de teleultrasonografía cuenta con tres nodos: dos fijos ... y un nodo móvil». Atribuir los 156 a teleultrasonografía multiplica por 52 la red real.
- Corrección: «Red de telemedicina de ASSE: 156 nodos (meta 200 en 2026); la red de teleultrasonografía tiene 3 nodos».


## 3. Dependencia circular

El Anexo A define CONFIRMADO como «al menos dos fuentes independientes». En estos casos las dos fuentes comparten origen:

| Caso | Fuente A | Fuente B | Por qué no es independiente |
|---|---|---|---|
| A-13 · Designación Garagorry / Di Martino | El Observador (2026a), 15-jul-2026 | «Búsqueda»… que la referencia identifica como El Observador (2026b), 7-ago-2026 | Las dos entradas son del mismo diario; no hay segunda fuente en la fila |
| A-28 · 77% Factum | PDF Factum (2025a/b), 900 casos | El Observador | La nota reproduce el mismo estudio; el dato es de Factum y de nadie más |
| A-30 · 4.000 deepfakes / 38× | Revelum (informe propio) | El Observador (26-jul-2026) | La nota de El Observador se basa en el informe de Revelum: es la misma medición contada dos veces |
| A-42 · 2-3 data centers más / 200-400 MW | Bruno Gili en Búsqueda (n5411507) | Prensa Mercosur + Ámbito | Tres coberturas de la misma entrevista al mismo consultor |
| A-43 · 2.000 MW privados / US$ 4.000M | Prensa Mercosur (9-ago-2026) | Ámbito (n6248171) | Misma entrevista reelaborada; el respaldo real sería URSEA/MIEM/UTE |
| A-39 · Ceibal 12%→25% | Ceibal (2025), datos preliminares | El Observador | Una sola fuente pública, y el propio informe lo declara PARCIAL |

**Patrón:** cuando la afirmación nace de un estudio, de una empresa interesada o de un único entrevistado, el informe suma coberturas periodísticas y las cuenta como fuentes. En los cinco primeros casos eso convierte una fuente única en un «CONFIRMADO».

**Casos bien resueltos (no tocar):** A-38 (traspaso de presidencia regional, PARCIALMENTE CONFIRMADO con la razón escrita), A-44 (BNamericas tras muro de pago), A-45 (Cuesta Duarte, NO VERIFICABLE y fuera del cuerpo), A-48 (queda corto: el PDF primario sí tiene los puntajes).


## 4. Estado HTTP de las URLs citadas (30)

Medido el 18-nov-2026 con `curl -sSIL/-sSL`, UA de navegador, y comprobado en navegador real cuando el código era ambiguo.

| URL | HTTP | Nota |
|---|---|---|
| https://www.global-index.ai/ | 200 | Portal del GIRAI; sólo publica la edición 2026 |
| https://factum.uy/ | 200 | Portada; el PDF del Monitor Social no está enlazado |
| https://publications.iadb.org/ | 403 | WAF Cloudflare; portada, no el documento |
| https://doi.org/10.1257/mac.20180386 | 403→200 | Resuelve a pubs.aeaweb.org (403 a curl) pero el DOI es válido |
| https://ceibal.edu.uy/institucional/articulos/tres-de-cada-cuatro-docentes-... | 403 / 404 | WAF 403 a curl; en navegador real devuelve la **página 404 del sitio** |
| https://council.science/ | 403 | WAF; portada, no el case study |
| https://doi.org/10.1038/s42256-019-0088-2 | 200 | Resuelve a nature.com |
| https://indicelatam.cl/ | 200 | Portal ILIA (la referencia no apunta al PDF) |
| https://www.cepal.org/es/publicaciones/81909-... | 403 | WAF; el PDF LC/TS.2025/37/Rev.2 no se enlaza |
| https://www.coe.int/es/web/portal/-/uruguay-signs-council-of-europe-s-global-ai-treaty | 403 | Cloudflare bloquea curl y Chrome real; r.jina.ai recibe CAPTCHA |
| https://hai.stanford.edu/ai-index/2026-ai-index-report | 200 |  |
| https://www.gov.br/mcti/ | 200 | Portada del ministerio |
| https://www.minciencia.gob.cl/ | 200→minctci.gob.cl | Redirige; portada |
| https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/ | 200 | Datos embebidos: Uruguay 58.47 / gob. 84.50 / adop. púb. 83.22 / des. y difusión 31.19 |
| .../elobservador.com.uy/.../empresa-uruguaya-roma-ai-cerro-una-ronda-inversion-us-12-millones-n6055438 | 200 |  |
| .../elobservador.com.uy/.../el-nuevo-centro-nacional-inteligencia-artificial-abrio-tres-llamados-investigadores-sueldos- | 200 |  |
| .../forbesuruguay.com/negocios/roma-ai-...-n96588 | 200 |  |
| .../infobae.com/america/america-latina/2026/10/14/uruguay-anuncio-una-inversion-de-5700-millones-de-dolares-en-centros-d | 200 |  |
| .../ladiaria.com.uy/futuro/articulo/2026/10/uruguay-integra-el-grupo-de-paises-pioneros-en-ia-... | 200 |  |
| .../mercopress.com/2026/10/16/uruguay-signs-a-us-5.7-billion-data-centre-investment-with-spain-s-solaria | 200 |  |
| .../digital.gob.es/comunicacion/notas-prensa/mtdfp/2026/11/espana-y-uruguay-acuerdan-intensificar-la-cooperacion-en-digi | 200 |  |
| https://doi.org/10.5294/edu.2024.27.3.2 | 200 | Resuelve a educacionyeducadores.unisabana.edu.co |
| https://www.unesco.org/ | 200 | Portada |
| .../prensa-latina.cu/2026/10/21/uruguay-destaca-por-incorporacion-de-ia-a-nivel-empresarial/ | 200 |  |
| .../gub.uy/uruguay-innova/noticias/se-lanzo-el-instituto-vidart-... | 200 | Contenido verificado (07/09/2026) |
| .../bloomberglinea.com/tecnologia/los-paises-de-america-latina-mas-preparados-... | 200 |  |
| .../busqueda.com.uy/informacion/gurmendez-reclama-aprobar-la-ley-contra-los-deepfakes-...-n5418917 | 200 |  |
| .../cenia.cl/2026/10/20/ilia-2026-4ta-edicion-revela-que-... | 200 |  |
| https://dplnews.com/?p=336045 | 200→/espana-uruguay-cooperacion-digital/ | Redirige a URL canónica |
| https://cluster.uy/ | 000 | **Cadena TLS incompleta**: `Verify return code: 21 (unable to verify the first certificate)`. Con `-k` responde 200 y confirma 2.240 CPU / 100.352 núcleos GPU / 602 TFLOPS. Lo cita un data-source de la web y no está en Referencias. |

**Lectura:** 23 responden 200, 6 dan 403 de WAF (no son enlaces muertos: son muros anti-bot), 1 no completa TLS. **Una referencia está efectivamente rota en su destino**: el artículo de Ceibal (404 del propio sitio). **Una fuente se cae para cualquier cliente estándar**: cluster.uy. El resto de los ceros que aparecen en un primer barrido son WAF, no 404.

Fuera de Referencias, la web cita además `cluster.uy`, `latu.org.uy`, `ambiente.gub.uy`, `qubika.com/press`, `time.com`, `ceibal.edu.uy`, `factum.uy` y `unicef/unesco` sin enlace: no son verificables desde la página.


## 5. Las fuentes que la auditoría previa no pudo verificar (§4)

Estado tras esta ronda. «Resuelta» = se abrió la fuente y dice lo atribuido.

| Pendiente (§4 previo) | Estado | Prueba |
|---|---|---|
| GARI 2025: 55° / 58,47 / 3° LATAM | **RESUELTA** | Dataset embebido de oxfordinsights.com: `"name":"Uruguay", ..., "total":58.47, "governance":84.5, "public_sector_adoption":83.22, "development_diffusion":31.19`; texto: «Uruguay ranks 55nd (with a score of 58.47)». Ranking LATAM calculado sobre los 195 registros: BR 69,55 · CL 59,30 · UY 58,47. |
| GARI 2025 «doble versión» dic-2025 (52°/56,77/26,86) vs ene-2026 (55°/58,47/31,19) | **NO VERIFICABLE** | Sitio sólo publica la versión vigente; archive.org devuelve 429. Indicio de reemplazo: el PDF pasó de «pdf / 10 MB» (captura 21-dic-2025) a «pdf / 8 MB» (hoy). Los valores de enero están confirmados; los de diciembre no. |
| PwC Uruguay 2026: 6% / 30% global / 19% costos | **RESUELTA** | pwc.com.uy: «solo 6% de los CEO locales reporta mayores ingresos derivados del uso de la IA, aunque un 19% sí indica disminución de costos»; «cerca de un tercio de los CEO afirma haber obtenido ingresos adicionales». |
| PwC Global Workforce 2025: 49.843 encuestados | **RESUELTA** | pwc.com (edición 2025): «We surveyed 49,843 workers across 48 countries and regions and 28 sectors from 7 July through 18 August 2025». |
| PwC 29th CEO Survey: 4.454 CEOs / 95 países | **RESUELTA** | pwc.com press release 19-ene-2026: «We surveyed 4,454 CEOs in 95 countries and territories from 30 September to 10 November 2025». |
| Microsoft AI Economy Index: 22,5% / 1° Sudamérica | **RESUELTA** | Tabla oficial (AI Economy Institute, 2S-2025): «Uruguay \| 20.9% \| 22.5% \| 1.6%»; Colombia 22,0; Chile 20,8; Argentina 19,6; «Global adoption ... 16.3 percent». Es uso de IA generativa por población. |
| Nómade: 69,6% apoya regulación por ley | **NO LOCALIZADA** | No hay ficha pública; montevideo.com.uy y Búsqueda no ofrecen el dato en abierto; nomadeconsultora.uy publica servicios, no el informe. |
| CEPE/UTDT/Fundar: 41,8% usa IA generativa | **RESUELTA (con matiz)** | PDF en repositorio.utdt.edu (Documento de Políticas Públicas N° 37): «El 41.8% de las personas encuestadas declaran usar IA para fines personales» — uso personal, no adopción general. |
| Ceibal 2025: 12% → 25%; ~60% para algo | **NO LOCALIZADA** | Nota de El Observador con muro de pago; sin URL en el informe. |
| Ceibal 2026: tres de cada cuatro docentes | **RESUELTA (con URL muerta)** | la diaria 12-may-2026: «tres de cada cuatro docentes uruguayos ya utilizan ... Encuesta Nacional Docente 2025». La URL de Ceibal citada da 404. |
| FCS-UdelaR: 20% uso frecuente; brecha 41% vs 4% | **NO LOCALIZADA** | La referencia no tiene título, autores, fecha ni URL. |
| Psicología Udelar: 11,9% → 48,3% | **NO LOCALIZADA** | Cuatro referencias, ninguna con URL; no se pudo leer los porcentajes. |
| Revelum: ~4.000 anuncios; 38× | **RESUELTA** | revelum.ai: «casi 4.000 anuncios ... entre enero y julio de 2026, con datos hasta el 22 de julio»; «de 33 anuncios en enero a 1.244 en junio» (37,7×). Fuente única empresaria. |
| ASSE: 156 nodos, meta 200 | **RESUELTA (con error de atribución)** | asse.com.uy: «156 nodos de telemedicina ... objetivo para este año es alcanzar los 200»; la red de **teleultrasonografía** tiene «tres nodos». |
| LATU/Latitud/URUPOV: 97% | **RESUELTA** | latu.org.uy: «capaz de detectar con una precisión del 97% la presencia de soja» — es la meta del algoritmo, como el informe dice. |
| Data centers: Google 850M / AAP jun-2024 / Solaria 5.700M / 2.000 MW / 1,6 GW | **PARCIAL** | Solaria confirmada (Infobae 200, MercoPress 200). Google 850M corroborado por el anuncio de ago-2024; la AAP de jun-2024 y los 64 MW de UTE no se localizaron. 2.000 MW y 1,6 GW dependen de un único entrevistado y de BNamericas tras muro. |
| Marco institucional: Estrategia, Convenio COE, Decreto 276, CENDIA, Vidart, tres llamados, deepfakes | **PARCIAL** | Estrategia (gub.uy 21-nov-2024), Decreto 276 (IMPO, 02-dic-2025), BID 30M (iadb UR-L1208), Vidart (gub.uy 07-sep-2026) y ley de deepfakes (Búsqueda 200) verificados. Convenio COE bloqueado (403). «Partida inicial US$ 10M», renuncia de Mordecki y «sin ley en agenda» no localizados. |
| Rondas: Strike, Infinia, hiSofi, Arkimedes, Horizon, Foliume, Roma AI | **PARCIAL** | Roma AI verificada (El Observador y Forbes, 200). Las otras seis no tienen URL en las referencias: no verificables. |

**Saldo:** de 18 pendientes, 8 quedan resueltas, 5 parciales y 5 siguen sin localizar. Las tres más importantes que siguen abiertas son **Nómade 69,6%**, **FCS-UdelaR 20%/41-4%** y **Psicología 11,9→48,3%**: las tres son «CONFIRMADO» o «VERIFICADO» sin una sola URL.


## 6. Hallazgos de referencia (fuera de la matriz)

| ID | Hallazgo | Veredicto | Sev. | Prueba |
|---|---|---|---|---|
| REF-01 | La web «incluye las fuentes de cada dato» (cierre del PDF) y publica 76 atribuciones data-source | **INCUMPLIDO** | alta | De los 76 atributos data-source, 0 contienen una URL. La página entera tiene 5 enlaces externos: solcre.tech (x2), el DOI de Umpiérrez et al., la nota de lanzamiento del Instituto Vidart y la nota de los tres llamados. Ningún dato cuantitativo es clicable a su fuente. |
| REF-02 | Sección Referencias del PDF: 71 entradas | **INCOMPLETO** | media | 71 entradas; 29 con URL (41%) y 42 sin ninguna (59%). De las 29, 7 apuntan solo a la portada de un dominio (global-index.ai, publications.iadb.org, indicelatam.cl, factum.uy, council.science, minciencia.gob.cl, unesco.org). Quedan 22 enlaces profundos para 71 referencias. |
| REF-03 | Referencias sin autor, fecha o título identificable | **DEFICIENTE** | media | Casos: «Advice/CUTI (2026). Monitor Laboral TI» (sin autoría ni URL); «La Mañana y Economía Sustentable (2026)» (dos medios fundidos, sin autor ni URL); «Gili, B. (2026). Declaraciones ... en Búsqueda y Prensa Mercosur» (testimonio, sin pieza concreta); «UdelaR-FCS (2026)» (sin título del informe, a |
| REF-04 | Autocitas: Solcre (2025), Solcre (2026a) y Solcre (2026b) como fuente de afirmaciones centrales | **INAPROPIADO** | media | «Solcre (2026a). Informe Académico Unificado julio 2026. Síntesis de 5 relevamientos asistidos por IA» es un documento interno sin URL que el propio informe usa como respaldo; los data-source «1 de 5 relevamientos» / «5 de 5 relevamientos» remiten a ese material no publicado (14 atribuciones). |
| REF-05 | Criterio «CONFIRMADO = al menos dos fuentes independientes» (Anexo A) | **INCUMPLIDO** | alta | En 6 de 54 filas las dos fuentes no son independientes: A-13 (dos notas del mismo medio, El Observador), A-28 (Factum + la cobertura de Factum), A-30 (Revelum + la cobertura del informe de Revelum), A-42 y A-43 (tres coberturas de la misma entrevista a Bruno Gili), A-39 (una sola fuente, aunque decl |
| REF-06 | Ceibal (2026): URL citada para «tres de cada cuatro docentes» | **MUERTA** | media | La URL devuelve la página 404 del propio sitio («No podemos encontrar la página que buscas») en navegador real; por curl devuelve 403 del WAF. El contenido existe: la diaria (12-may-2026) titula «Tres de cada cuatro docentes uruguayos usan IA ... Encuesta Nacional Docente 2025» y Ceibal publicó la g |
| REF-07 | ClusterUY (cluster.uy) como fuente de «2.240 CPU / 100.352 GPU / 602 TFlops» | **DEGRADADA** | media | El certificado no envía la cadena intermedia: «openssl s_client ... Verify return code: 21 (unable to verify the first certificate)», y curl falla con «SSL certificate problem: unable to get local issuer certificate» (HTTP 000). Con -k responde 200 y el texto confirma «2240 núcleos de cómputo CPU .. |
| REF-08 | GARI 2025 «circula en dos versiones» (dic-2025: 52°/56,77/26,86 vs ene-2026: 55°/58,47/31,19) | **NO VERIFICABLE HOY** | media | La versión vigente está confirmada (58,47 / 55° / gobernanza 84,50 / adopción pública 83,22 / desarrollo y difusión 31,19). La versión de diciembre no se pudo leer: el sitio solo publica la actual y archive.org devuelve 429 desde este host. Evidencia indirecta de que el archivo se reemplazó: el PDF  |
| REF-09 | «1 de 5 relevamientos», «3/5 fuentes», «✅ Validado 31-jul-2026» visibles en la página | **FUGA INTERNA** | baja | 14 atribuciones usan la fórmula «N de 5 relevamientos» y 8 llevan «✅»; el lector no sabe qué son esos 5 relevamientos ni quién valida. Es jerga de control interno expuesta en la versión pública. |
| REF-10 | Orden y consistencia de la lista de Referencias | **DEFECTO DE FORMA** | baja | BNamericas aparece entre Jung & Katz y La Mañana (fuera de orden alfabético); El Observador (2026e) y (2026f), Forbes Uruguay (2026d), Infobae, la diaria, MercoPress, el Ministerio español, Prensa Latina y Uruguay Innova están en un segundo bloque tras Oxford Insights; Oxford Insights se repite como |
| REF-11 | «Solo el 6% de los CEOs reporta ingresos por IA (30% global)» y «22,5% de la población» en la misma serie | **CONFUSO** | media | Verificado: PwC Uruguay dice «solo 6% de los CEO locales reporta mayores ingresos derivados del uso de la IA ... un 19% sí indica disminución de costos»; el global lo describe como «cerca de un tercio» (30% es redondeo aceptable). Pero 22,5% mide población que usó IA generativa y 6% mide CEOs que at |
| REF-12 | Microsoft AI for Good Lab: US$ 800.000/año | **DÉBIL** | baja | Forbes Uruguay (2026a) no tiene URL ni fecha exacta («Marzo 2026»); el dato solo aparece en el data-source («✅ Validado: Forbes Uruguay confirma US$ 800K/año») y en el Anexo B («US$ 400K del gobierno + US$ 400K en cómputo»). No se pudo abrir la nota. |
| REF-13 | URLs que hoy devuelven 403 por WAF (no son enlaces muertos) | **NO VERIFICABLE DESDE ESTE HOST** | info | cepal.org, coe.int, publications.iadb.org, ceibal.edu.uy (artículo), council.science y pubs.aeaweb.org responden 403 a curl y a Chrome real; iadb.org y coe.int bloquean por Cloudflare («Sorry, you have been blocked»). No se computan como referencias caídas. |

### 6.1 Detalle de los de severidad alta

**REF-01 · La web «incluye las fuentes de cada dato» (cierre del PDF) y publica 76 atribuciones data-source**
- Prueba: De los 76 atributos data-source, 0 contienen una URL. La página entera tiene 5 enlaces externos: solcre.tech (x2), el DOI de Umpiérrez et al., la nota de lanzamiento del Instituto Vidart y la nota de los tres llamados. Ningún dato cuantitativo es clicable a su fuente.
- Corrección: Convertir cada data-source en una cita con enlace (o al menos las 20 afirmaciones centrales). Sin eso, la promesa de verificabilidad del PDF no se cumple.

**REF-05 · Criterio «CONFIRMADO = al menos dos fuentes independientes» (Anexo A)**
- Prueba: En 6 de 54 filas las dos fuentes no son independientes: A-13 (dos notas del mismo medio, El Observador), A-28 (Factum + la cobertura de Factum), A-30 (Revelum + la cobertura del informe de Revelum), A-42 y A-43 (tres coberturas de la misma entrevista a Bruno Gili), A-39 (una sola fuente, aunque declarada).
- Corrección: Renombrar el criterio: «CONFIRMADO = existe fuente primaria»; «CORROBORADO = dos fuentes de origen distinto». Reclasificar las 6 filas.

## 7. Qué arreglar, en orden

1. **Bajar estados antes que discutir cifras.** A-13, A-24, A-28, A-30, A-42, A-43 y A-31 no resisten el criterio del propio Anexo A: reclasificar a PARCIALMENTE CONFIRMADO / NO VERIFICABLE. No cambia ni un número; cambia lo que el lector cree que está probado.
2. **ASSE (A-32)**: separar telemedicina (156) de teleultrasonografía (3). Es el error más fácil de detectar por el propio ASSE.
3. **A-31 FCS-UdelaR**: es un «CONFIRMADO» sin URL de un relevamiento propio. O se publica el informe, o se marca NO VERIFICABLE como Cuesta Duarte.
4. **Enlazar las fuentes de la web.** Cero de 76 atribuciones tiene enlace, contra la promesa del PDF («la versión web incluye las fuentes de cada dato»). Con 20 enlaces en las cifras centrales se resuelve el 80% del problema.
5. **Referencias del PDF**: 42 sin URL. Prioridad: las 16 NO LOCALIZADAS.
6. **Corregir dos URLs**: Ceibal (404 → gacetilla) y cluster.uy (TLS roto).
7. **Páginas**: Gráfico 78 es p.156 (no 157); talento es p.80 (no 81).
8. **Limpiar la jerga interna** («1 de 5 relevamientos», «✅», «3/5 fuentes») y ordenar alfabéticamente las Referencias.

## 8. Evidencia y límites

- Textos: `informe.txt` (Referencias L2314-2472), `texto-landing.txt`, `anexoA-matriz.txt`, `referencias.txt`.
- HTML: `/root/pub-ia-sync/index.html` (76 `data-source`, 5 enlaces externos).
- Fuentes primarias locales: `fuentes/ilia2024.txt`, `ilia2025.txt`, `ilia2026.txt`, `girai.txt`, `factum-ia.txt`, `dlocal-4q25.txt` (citas con número de línea en cada fila).
- Fuentes primarias leídas en línea: oxfordinsights.com (dataset 2025), iadb.org/es/proyecto/UR-L1208 (vía r.jina.ai), impo.com.uy (Decreto 276/025), gub.uy (Estrategia Nacional 2024-2030; Instituto Vidart; Consejo Empresarial), microsoft.com AI Economy Institute, pwc.com.uy, pwc.com, repositorio.utdt.edu, asse.com.uy, latu.org.uy, revelum.ai, ladiaria.com.uy.
- **No se pudo abrir**: coe.int (403/CAPTCHA), archive.org (429), Nómade (sin ficha pública), FCS-UdelaR, Psicología Udelar, y toda fuente que el informe cita sin URL.
- Límite honesto: 17 filas sin fuente localizable no están refutadas; están sin evidencia accesible. La auditoría no afirma que sean falsas.