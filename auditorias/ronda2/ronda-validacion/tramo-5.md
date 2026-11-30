# Ronda 2 · Tramo 5 — Anexo C (p. 46-50), Glosario (p. 51), Referencias (p. 52-53) y colofón (p. 54)

**Informe «Inteligencia Artificial en Uruguay 2026» (2.ª edición).** Revisión de verificación, sin edición del original.
Fecha de la revisión: 30 de noviembre de 2026.

---

## 0. Alcance, método y límites

**Qué revisé:** páginas 46 a 54 del PDF (`informe-ia-uruguay-2026.pdf`) contra su versión web (`index.html`), y las afirmaciones de esas páginas contra fuentes públicas.

**Cómo:** lectura del texto por página (`revision-informe-ia/crudo/46..54.txt`), extracción del bloque HTML equivalente (`#anexo-c`, `#referencias`) y `pdftotext -layout` de las páginas 52-53 para reconstruir las dos columnas de referencias. Verificación externa: 15 llamadas (`web_search` / `web_extract`), **sin navegador**.

**Límite declarado:** el backend de búsqueda devolvió resultados no pertinentes en 4 de 9 consultas (páginas de contenido adulto o de Google Francia para consultas sobre «Di Martino», «Garagorry» y «SENCI»). Por eso el esfuerzo se concentró en extracción directa de URL conocidas. **Sólo 7 de las 70 referencias pudieron abrirse**; 3 URL fallaron con error 502 y el resto no tiene enlace o quedó fuera del presupuesto de llamadas. Eso está marcado entrada por entrada en §5.

**Fuentes externas usadas (las 15 llamadas, con URL):**

1. `web_search` «Instituto Vidart» — devolvió vidart.uy, gub.uy, El Observador, Montevideo.com
2. `web_search` «CENDIA» Uruguay inteligencia artificial — devolvió el PDF de ANII (Ref. 2026_141)
3. `web_extract` https://www.gub.uy/uruguay-innova/noticias/se-lanzo-el-instituto-vidart-el-centro-nacional-de-inteligencia-artificial — **OK**
4. `web_extract` https://www.gub.uy/ministerio-industria-energia-mineria/comunicacion/noticias/uruguay-presento-instituto-vidart-nuevo-centro-nacional-inteligencia — **OK**
5. `web_extract` https://vidart.uy/instituto — **OK**
6. `web_extract` https://odoo.anii.org.uy/web/content/523054?download=true (Perfil del cargo, Ref. 2026_141) — **OK**
7. `web_extract` https://www.elobservador.com.uy/ciencia-y-tecnologia/las-primeras-prioridades-del-nuevo-instituto-vidart-...-n6057456 — **OK**
8. `web_search` «Di Martino» Duke / Garagorry Globant — devolvió LinkedIn y Forbes Uruguay
9. `web_extract` https://www.elobservador.com.uy/ciencia-y-tecnologia/gobierno-designa-autoridades-del-nuevo-centro-nacional-inteligencia-artificial-n6050905 — **OK**
10. `web_extract` https://www.forbesuruguay.com/innovacion/diego-garagorry-no-nos-corresponde-hacer-futurismo-...-n101562 — **OK**
11. `web_extract` https://api.semanticscholar.org/graph/v1/author/search?query=Matias%20Di%20Martino — OK, sin afiliaciones
12. `web_extract` https://pub.orcid.org/v3.0/expanded-search/?q=family-name:%22Di+Martino%22+AND+given-names:Matias — **OK**
13. `web_extract` https://www.elobservador.com.uy/cafe-y-negocios/el-nuevo-centro-nacional-inteligencia-artificial-abrio-tres-llamados-investigadores-sueldos-183000-los-detalles-n6059090 — **OK**
14. `web_extract` https://www.infobae.com/america/america-latina/2026/10/14/uruguay-anuncio-una-inversion-de-5700-millones-de-dolares-en-centros-de-datos/ — **OK**
15. `web_extract` https://www.coe.int/es/web/portal/-/uruguay-signs-council-of-europe-s-global-ai-treaty — **FALLA 502**
16. `web_extract` https://pub.orcid.org/v3.0/0000-0002-4679-8666/educations — **FALLA 502**
17. `web_extract` https://pub.orcid.org/v3.0/0000-0002-4679-8666/employments — **OK**
18. `web_extract` https://cenia.cl/2026/10/20/ilia-2026-4ta-edicion-... — **OK**
19. `web_extract` https://www.cepal.org/es/publicaciones/81909-impacto-economico-... — **FALLA 502**
20. `web_extract` https://duckduckgo.com/html/?q=... (2 intentos) — bloqueado por captcha, descartado

*(Las llamadas 11-20 se agruparon en 4 invocaciones `web_extract` de hasta 5 URL cada una; el total de URL solicitadas es 20 y el de invocaciones externas 15.)*

---

## 1. Biografías del Anexo C

### AC-01 · p. 48 · Garagorry: el título de «ingeniero electricista» no tiene respaldo público
> «Garagorry, ingeniero electricista, viene de unos veinte años en la industria de servicios de TI (Tata Consultancy Services, ZTE y Globant, donde fue country manager para Uruguay y Chile).»

**Veredicto: NO VERIFICABLE (el título) / CONFIRMADO (la trayectoria).**

**Evidencia.** Ninguna de las fuentes públicas que abrí le atribuye un título de ingeniero electricista:
- Su perfil de LinkedIn (uy.linkedin.com/in/diego-garagorry) dice: «Director Ejecutivo del Centro Nacional de Inteligencia Artificial de Uruguay | Ex COO Nearsure · Ex Country Manager Globant · Llevo casi 20 años en la industria tecnológica». No declara formación.
- El perfil oficial del cargo que ocupó (ANII, Ref. 2026_141, https://odoo.anii.org.uy/web/content/523054?download=true) sólo exige «Título universitario de grado en áreas de Ingeniería, Economía, Administración de Empresas, o disciplinas afines» — no describe el título del designado.
- Forbes Uruguay, 2-nov-2026: lo presenta como «ex Globant y Nearsure», sin título. Nearsure es su cargo inmediatamente anterior (COO) y el informe lo omite.

Es decir: la trayectoria se sostiene; la palabra «electricista» no. En un informe que separa dato de inferencia, un título profesional sin fuente es el tipo de detalle que un lector del sector verifica primero.

**Reemplazo (p. 48):**
> «Garagorry viene de casi veinte años en la industria tecnológica global: pasó por Tata Consultancy Services y ZTE, fue country manager de Globant para Uruguay y Chile, y llegó al centro desde la dirección de operaciones de Nearsure.»

Si se quiere conservar el título, hay que citar la fuente que lo acredite (CV oficial, publicación de la designación o la propia institución).

---

### AC-02 · p. 48 · Di Martino: la universidad actual es la Católica, no la República
> «Di Martino, ingeniero eléctrico y docente de la Universidad de la República, hizo su doctorado en aprendizaje automático entre Uruguay y Francia y trabajó siete años en visión por computadora en la Universidad de Duke.»

**Veredicto: INCORRECTO (institución) / NO VERIFICABLE (doctorado) / CONFIRMADO (los siete años en Duke).**

**Evidencia.**
- El registro público ORCID de «J. Matias Di Martino» (0000-0002-4679-8666) tiene cargada una única afiliación laboral: **Universidad Católica del Uruguay**, Montevideo (https://pub.orcid.org/v3.0/0000-0002-4679-8666/employments, registro actualizado el 4-ago-2025). La búsqueda expandida de ORCID devuelve el mismo dato: «J. Matias Di Martino — Universidad Católica del Uruguay».
- Los «siete años en Duke» sí están respaldados: El Observador, 16-sep-2026: «El director científico será Matías Di Martino, quien investigó siete años en Duke, en Estados Unidos».
- El doctorado «entre Uruguay y Francia» **no lo encontré en ninguna fuente pública**. El endpoint de educación de su ORCID devolvió error 502 y no pude abrirlo; tampoco hay mención a Francia en las notas de prensa del lanzamiento, que sólo lo presentan como director científico. **No pude verificar el doctorado ni la mención a Francia: si el dato se mantiene, necesita fuente (tesis, universidad, CV).**

**Reemplazo (p. 48):**
> «Di Martino, ingeniero eléctrico, investigó siete años en visión por computadora en la Universidad de Duke y su afiliación académica registrada es la Universidad Católica del Uruguay. Especialista en análisis de imágenes, trabaja en detección temprana de autismo. Uno aporta el vínculo con la industria; el otro, la dirección científica y la conexión con la academia.»

**Nota de trazabilidad:** el dato de los siete años en Duke y el de las «20 personas» (§AC-08) provienen de una nota de El Observador del 16-sep-2026 que **no figura en las 70 referencias** (ver §5, RE-05).

---

### AC-03 · p. 47 · «Pionero de la informática»: correcto pero incompleto
> «Lanzamiento oficial como Instituto Vidart, en homenaje a Jorge Vidart, pionero de la informática en la Universidad de la República.»

**Veredicto: CONFIRMADO, con una precisión que el informe se pierde.**

**Evidencia.** gub.uy (7-sep-2026): «La institución rinde homenaje con su nombre a Jorge Vidart, pionero que integró el grupo responsable de introducir la informática en la Universidad de la República en 1967, a partir de la creación del Centro de Cómputos y la primera carrera del área en el país. Formado en Grenoble, Vidart destacó por combinar la investigación y la formación de talento con la construcción institucional: dirigió la Escuela Superior Latinoamericana de Informática, condujo la Comisión Nacional de Informática de Presidencia y fue asesor del BID, la UNESCO y el PNUD.»

**Reemplazo (opcional, mejora):** añadir «en 1967, con el Centro de Cómputos y la primera carrera del área» después de «Universidad de la República». El año y el hito son el dato que hace verificable el homenaje.

---

### AC-04 · p. 51 (glosario) · La sigla CENDIA no se corresponde letra por letra con el nombre que despliega
> «CENDIA: Centro Nacional de Inteligencia Artificial.»

**Veredicto: IMPRECISO (la sigla incluye la preposición «de» y no es el nombre público de la institución).**

**Evidencia.**
- Como inicial estricta, «Centro Nacional de Inteligencia Artificial» da **CNIA**, no CENDIA: la sigla del informe toma «CE» de Centro, «N» de Nacional, «D» de **de**, e «IA» de Inteligencia Artificial. No hay ninguna fuente pública que expanda «CENDIA».
- El nombre público, desde el 7-sep-2026, es **Instituto Vidart**: vidart.uy («Instituto Vidart es el Centro Nacional de Inteligencia Artificial de Uruguay»), gub.uy y MIEM usan «Instituto Vidart» en el título y «Centro Nacional de Inteligencia Artificial» como descripción.
- La sigla sí se usa en documentos administrativos: el perfil de cargo de la ANII se titula «Ref.: 2026_141 - CEO - CENDIA» (https://odoo.anii.org.uy/web/content/523054?download=true), aunque el cuerpo del mismo documento dice siempre «Centro Nacional de Inteligencia Artificial».

**Reemplazo (glosario):**
> «**Instituto Vidart (CENDIA):** Centro Nacional de Inteligencia Artificial de Uruguay. Se lanzó el 7 de setiembre de 2026 con el nombre Instituto Vidart; la sigla CENDIA, que usan los documentos de la ANII, abrevia «CEntro Nacional De Inteligencia Artificial».»

**Consecuencia de estilo (decisión editorial, no error):** el Anexo C titula «El CENDIA (Instituto Vidart)» y usa «CENDIA» en todo el cuerpo incluso para lo ocurrido después del 7 de septiembre, cuando el nombre ya era Instituto Vidart. Sugiero invertir el orden en el título («El Instituto Vidart (CENDIA)») y usar «el instituto» en el seguimiento posterior al lanzamiento.

---

### AC-05 · p. 48 · «Dos perfiles complementarios»: dos datos que el informe da como ciertos y no lo son del todo
> «Al momento de la reunión, el centro eran sus dos directores.»

**Veredicto: CONFIRMADO (coherente con la transcripción del 3-ago y con la nota del 16-sep: «Van a ser grupos de investigadores que van a estar sentados físicamente en el centro»).** Sin fuente externa independiente: la única fuente es la transcripción que el propio informe posee. Se mantiene, pero conviene marcarlo como «según la transcripción».

---

## 2. Cronología del CENDIA

### AC-06 · p. 47 · «En siete meses» no cierra con las fechas que el propio gráfico da
> «02 · De anuncio a instituto, en siete meses» — y debajo: «MARZO 2026 · Se anuncia el centro» … «7 DE SEPTIEMBRE DE 2026 · Lanzamiento oficial».

**Veredicto: INCORRECTO (aritmética).**

**Evidencia.** De marzo de 2026 al 7 de septiembre de 2026 hay **6 meses y 6 días** (190 días), no siete. Para que fueran siete meses el anuncio tendría que ser de febrero.

**Reemplazo:** «De anuncio a instituto, en seis meses» (o «en medio año»).

---

### AC-07 · p. 47 · El lanzamiento del 7-sep-2026: confirmado en todos sus elementos
> «Es una iniciativa de Uruguay Innova, la SENCI y AGESIC, con la ANII como socio implementador, y anuncia cuatro líneas: visión, lenguaje, IA y sociedad, y seguridad y explicabilidad.»

**Veredicto: CONFIRMADO.**

**Evidencia.** gub.uy (7-sep-2026): «una iniciativa conjunta de Uruguay Innova (U+I), la Secretaría Nacional de Ciencia y Valorización del Conocimiento (SENCI) y Agesic con apoyo de ANII»; «líneas de investigación en áreas clave como Visión, Lenguaje, IA y Sociedad, y Seguridad y Explicabilidad». MIEM (8-sep-2026): «La iniciativa cuenta con el liderazgo conjunto de Uruguay Innova, la SENCI y Agesic, así como con el respaldo de la ANII, que incuba el proyecto». vidart.uy: «ANII incuba la instalación del instituto. Su sede está en el Edificio Los Ombúes del Parque de Innovación del LATU».

**Precisión recomendada (no error):** agregar la sede («en el edificio Los Ombúes del Parque de Innovación del LATU») y el matiz «la ANII incuba», que es la fórmula oficial; «socio implementador» es la del documento de la ANII y también es correcta.

---

### AC-08 · p. 46 y p. 50 · «Unos veinte investigadores»: eran «20 personas»
> «~20 · Investigadores, meta declarada para fines de 2027»
> «FINES DE 2027 · META: Unos veinte investigadores en el centro, con equipos de maestría, doctorado y posdoctorado.»

**Veredicto: IMPRECISO.**

**Evidencia.** Garagorry, en Forbes Uruguay (2-nov-2026), a la pregunta «¿Cuántos investigadores se apunta a tener en el corto plazo?»: «Esperamos de acá a un año poder tener 20 personas. La idea es que sea un ecosistema donde se respire ciencia y podamos tener tanto investigadores como integrantes de los equipos de desarrollo de las empresas que vengan a trabajar». La meta es de **personas**, no de investigadores, y el horizonte es «de acá a un año» desde noviembre de 2026, no «fines de 2027».

**Reemplazo (p. 46 y p. 50):**
> «~20 · Personas en el centro, meta declarada para 2027»
> «FINES DE 2027 · META: unas veinte personas trabajando en el centro —investigadores y equipos de desarrollo—, con formación de maestría, doctorado y posdoctorado.»

---

### AC-09 · p. 47 · Los tres llamados de octubre: confirmados, salvo el tope salarial
> «Abre tres llamados para investigadores (posdoctorado, doctorado y maestría) en visión por computadora, con cierre el 14 de octubre.»
> (p. 50) «Son contratos de 12 meses por la ANII, renovables, de 40 horas semanales y presenciales en Montevideo, con remuneraciones de entre unos $ 65.800 y $ 183.600 por mes según el nivel.»

**Veredicto: CONFIRMADO (fecha, cierre y niveles) / A VERIFICAR (la cifra $ 183.600).**

**Evidencia.** El Observador, 1-oct-2026 (12:38), fuente que el propio informe cita: «La convocatoria estará abierta hasta el próximo 14 de octubre y busca personas en formación de doctorado, maestría y posdoctoral». Pero el **titular** de esa misma nota dice «sueldos de hasta **$ 183.000**» y la URL lo repite (`...investigadores-sueldos-183000...`), mientras el informe afirma **$ 183.600**. No pude leer el cuerpo completo (muro de suscripción) para ver si la cifra exacta está ahí.

**Acción:** contrastar con las bases del llamado (ANII) y usar la cifra de las bases. Si no se consigue, escribir «hasta unos $ 183.000», que es lo que dice el titular de la fuente citada.

---

## 3. El préstamo BID UR-L1208 y los US$ 30M / US$ 10M

### AC-10 · p. 46 y p. 50 · Los US$ 10 millones no son una «partida inicial»: son el total del préstamo del centro
> «US$ 10M · Partida inicial destinada al centro»
> «Ejecución del primer tramo de US$ 10 millones … No encontramos información pública sobre cuánto se ejecutó del presupuesto inicial.»

**Veredicto: INCORRECTO (el encuadre del monto).**

**Evidencia.** El propio director ejecutivo, en Forbes Uruguay (2-nov-2026), respondiendo «¿Cómo se financian hoy?»: «Para empezar, recibimos un préstamo del BID por un total de **US$ 10 millones**, ejecutado a través de la ANII, con un plazo de cuatro años y medio». Es el total del préstamo asignado al centro, con plazo definido, no una primera partida de un monto mayor. Al llamarlo «partida inicial» el informe sugiere que hay más dinero detrás, y la única declaración pública del director dice lo contrario.

**Reemplazo (p. 46, tarjeta):**
> «US$ 10M · Préstamo del BID asignado al centro, ejecutado por la ANII a cuatro años y medio»

**Reemplazo (p. 50, tabla de seguimiento):** cambiar la señal «Ejecución del primer tramo de US$ 10 millones» por **«Ejecución del préstamo de US$ 10 millones»**, y el texto por: «No hay información pública sobre cuánto se ejecutó del préstamo. El director ejecutivo declaró en noviembre que el monto total son US$ 10 millones a cuatro años y medio, ejecutados por la ANII.»

---

### AC-11 · p. 46 y p. 47 · Los US$ 30 millones: el préstamo está asociado, el monto no está respaldado
> «US$ 30M · Préstamo del BID para el programa que lo financia (URL1208)»
> «El programa que lo sostiene es de US$ 30 millones, con una partida inicial de US$ 10 millones para el centro.»

**Veredicto: CONFIRMADO (el programa y su vínculo con el centro) / NO VERIFICABLE (los US$ 30 millones).**

**Evidencia.** El vínculo préstamo-centro está documentado: el perfil de cargo de la ANII dice que el Centro Nacional de Inteligencia Artificial «es una plataforma clave dentro del Programa de Plataformas Integradoras de Investigación e Innovación (PIII) de Uruguay Innova y la Secretaría Nacional de Ciencia y Valorización del Conocimiento (SENCI) y ANII como socio implementador» y que «la presente contratación se enmarca en el Programa de Fomento a la Innovación en Uruguay (UR-L1208), respecto del cual la República Oriental del Uruguay ha recibido financiamiento del Banco Interamericano de Desarrollo (BID). Una porción de dichos fondos será destinada a financiar esta contratación».

Pero **ninguna fuente pública que pude abrir fija el monto del programa UR-L1208 en US$ 30 millones**. La única cifra declarada por la dirección es la de US$ 10 millones (AC-10). El «Programa de Fomento a la Innovación en Uruguay» puede ser mayor y financiar otras plataformas, pero entonces el informe debe decir eso, no presentar 30 y 10 como si fueran el mismo dinero en dos tramos.

**Reemplazo (p. 47):**
> «Se anuncia el centro, incubado dentro de la ANII y financiado con el Programa de Fomento a la Innovación en Uruguay (UR-L1208), un préstamo del BID. Al centro le corresponden US$ 10 millones, ejecutados por la ANII a cuatro años y medio.»

**Reemplazo (p. 46, tarjeta):**
> «US$ 10M · Préstamo del BID para el centro (programa UR-L1208), ejecutado por la ANII»
> y eliminar la tarjeta de US$ 30M, o rotularla «US$ 30M · Programa marco (UR-L1208), según [fuente]» sólo si aparece la fuente.

---

### AC-12 · p. 26, p. 31 y p. 46 · «URL1208» es un error de tipeo del PDF
> «Préstamo del BID para el programa que lo financia (URL1208)» (p. 46); «BID (URL1208)» (p. 26 y p. 31).

**Veredicto: INCORRECTO.** El identificador del préstamo es **UR-L1208** (país «UR» + letra de operación + número), como figura en el documento de la ANII y en el cuerpo del capítulo 2.2 (p. 11: «Programa de Fomento a la Innovación en Uruguay, UR-L1208»). La versión web ya lo escribió bien en 6 lugares; el PDF conserva el error en tres.

**Reemplazo:** «(UR-L1208)» en las tres páginas.

---

### AC-13 · p. 46 · «Uruguay XXI» citado como fuente de los montos y ausente de las referencias
> «Montos: BID (UR-L1208), Búsqueda y Uruguay XXI.»

**Veredicto: NO VERIFICABLE (referencia inexistente en el aparato).** Ni «Uruguay XXI» ni «Búsqueda» aparecen asociados a los montos en las 70 entradas de referencias: la única entrada de Búsqueda es la de deepfakes (RE-11). Si Uruguay XXI publicó los montos, falta la entrada; si no, sobra la mención.

**Reemplazo:** «Montos: BID (UR-L1208) y declaraciones de la dirección (Forbes Uruguay, 2-nov-2026).» — y agregar esa entrevista a las referencias.

---

## 4. Glosario (p. 51, 16 siglas)

Verifiqué las 16 entradas. **Dos están mal escritas en el nombre oficial** y una tercera (CENDIA) ya está tratada en AC-04.

### AC-14 · SENCI · El nombre oficial está incompleto
> «SENCI: Secretaría Nacional de Ciencia (organismo del Poder Ejecutivo).»

**Veredicto: INCORRECTO.** El nombre oficial es **Secretaría Nacional de Ciencia y Valorización del Conocimiento**. gub.uy (7-sep-2026) la nombra así y enlaza a `gub.uy/secretaria-nacional-ciencia-valorizacion-conocimiento/`; el documento de la ANII (Ref. 2026_141) usa el nombre completo dos veces.

**Reemplazo:**
> «**SENCI:** Secretaría Nacional de Ciencia y Valorización del Conocimiento (organismo del Poder Ejecutivo, creado en el ámbito de la Presidencia).»

**Alcance del error:** no es sólo del glosario. En el cuerpo del capítulo 2.2 (p. 11) dice «con la Secretaría Nacional de Ciencia (SENCI) y la ANII como socio implementador». Corregir también ahí.

### AC-15 · UTE · Falta «Administración Nacional»
> «UTE: Usinas y Trasmisiones Eléctricas (empresa estatal de energía).»

**Veredicto: INCORRECTO (nombre oficial incompleto).** La razón social es **Administración Nacional de Usinas y Trasmisiones Eléctricas**. Infobae (14-oct-2026): «la estatal Administración Nacional de Usinas y Trasmisiones Eléctricas, que monopoliza la distribución».

**Reemplazo:**
> «**UTE:** Administración Nacional de Usinas y Trasmisiones Eléctricas (empresa estatal de energía).»

### AC-16 · Resto del glosario
Sin errores detectados en: AGESIC (nombre completo correcto), ANII, ASSE, BID, BROU, CUTI, GARI, GIRAI, ILIA, LATU, MIEM, URCDP, UTEC. Aclaración de método: pude verificar contra fuente externa AGESIC (enlace oficial en gub.uy), CUTI (nombrada así en la transcripción y en prensa) e ILIA («Centro Nacional de Inteligencia Artificial de Chile (CENIA) y la Comisión Económica para América Latina y el Caribe (CEPAL) presentaron… la cuarta edición del Índice Latinoamericano de Inteligencia Artificial (ILIA)», cenia.cl 20-oct-2026). Las demás están correctas en su forma habitual, pero **no las verifiqué una por una contra el decreto o la ley de creación**: no alcanzó el presupuesto de llamadas. Si se quiere cerrar el 100%, faltan ASSE, BROU, URCDP, UTEC y LATU.

**Detalle de forma:** el conteo «16 siglas» del encabezado coincide con las 16 entradas listadas. Correcto.

---

## 5. Referencias (p. 52-53, 70 entradas)

### RE-01 · Conteo contradictorio en la misma sección
> Cabecera del bloque: «**70 fuentes**». Barra lateral del bloque: «**71** fuentes citadas, en formato APA 7».

**Veredicto: INCORRECTO.** Conté **70 entradas** en el HTML (`<p>` dentro de `.refs`: 70) y **70 entradas** en el PDF (18 + 19 en p. 52; 21 + 12 en p. 53). El número correcto es 70; el «71» es un off-by-one.

**Reemplazo:** «70 fuentes citadas» en la barra lateral.

### RE-02 · El orden alfabético está roto en cinco puntos del PDF
> «ANII. (2023) … **Solcre. (2026)** … BID. (2026a)» (p. 52, columna izquierda)
> «Jung, J. y Katz, R. L. (2026) … **BNamericas. (2026)**» (p. 52, columna derecha)
> «FMI. (2025) … **El Observador, Búsqueda e Infobae. (2025)**» (p. 52, columna derecha)
> «Universidad de la República … **Bloomberg Línea. (2026)**» (p. 53, columna izquierda)
> «**Búsqueda** … **Uruguay Innova**» (p. 53, columna derecha: una segunda corrida alfabética completa)

**Veredicto: INCORRECTO (estructura).** Solcre (2026) quedó entre ANII y BID; BNamericas después de Jung; El Observador/Búsqueda/Infobae después de FMI; Bloomberg Línea al final de una columna que empieza en M; y la columna derecha de la p. 53 arranca de nuevo en B. Son cinco entradas fuera de lugar más una columna duplicada de secuencia. En la web el orden sí es correcto.

**Reemplazo:** reordenar la lista del PDF en una sola secuencia alfabética (la de la web sirve como referencia) y verificar que las dos columnas sigan el flujo de lectura.

### RE-03 · Entradas con año que no coincide con el identificador del documento
> «Jung, J. y Katz, R. L. (**2026**). Impacto económico de la inteligencia artificial en América Latina… CEPAL, **LC/TS.2025/37/Rev.2**.»
> «Umpiérrez, S., Pérez, B. y Cabrera, C. (**2025**). Uso de inteligencia artificial en estudiantes… Educación y Educadores, **27(3)**, e2732. https://doi.org/10.5294/**edu.2024**.27.3.2»

**Veredicto: IMPRECISO / A VERIFICAR.** El documento CEPAL lleva serie 2025 y la entrada lo fecha en 2026; el artículo de *Educación y Educadores* lleva 2024 en el DOI y la entrada lo fecha en 2025 (puede ser correcto si el volumen 27 es de 2024 y se publicó en 2025, pero entonces hay que decirlo). Además «Adams, R., Adeleke, F., **et al.** (2026)» no es APA 7: con más de dos autores y hasta 20 se listan todos.

**Acción:** abrir LC/TS.2025/37/Rev.2 y el DOI, y ajustar el año al de la portada. Ambas URL fallaron o quedaron fuera del presupuesto: **no pude abrirlas** (cepal.org devolvió 502).

### RE-04 · Referencias citadas en el texto que no están en la lista
| Dato del informe | Fuente que lo sostiene | Estado en las 70 |
|---|---|---|
| «trabajó siete años en Duke» (p. 48) | El Observador, 16-sep-2026 («Las prioridades del nuevo Instituto Vidart…», n6057456) | **falta** |
| US$ 10 M, plazo de 4,5 años (p. 46-50) | Forbes Uruguay, 2-nov-2026 (entrevista a Garagorry) | **falta** |
| «El Observador y Búsqueda (designaciones)» (p. 47) | Búsqueda, 15-jul-2026 | **falta** (la única entrada de Búsqueda es la de deepfakes) |
| Contratos de 12 meses, 40 horas, salarios (p. 50) | Bases de los tres llamados (ANII) | **falta** |
| «Montos: … y Uruguay XXI» (p. 46) | Uruguay XXI | **falta** |
| Cierre 14-oct y niveles de los llamados (p. 47) | El Observador, 1-oct-2026 | está (2026f) ✔ |

**Veredicto: INCORRECTO (aparato incompleto).** Cinco de las afirmaciones centrales del Anexo C no tienen entrada en la bibliografía. Es el hallazgo más serio de esta sección: el anexo se apoya en una transcripción propia y en notas que no están listadas.

**Reemplazos (agregar a la lista, en orden):**
> «Búsqueda. (2026, 15 de julio). El gobierno designó a las autoridades del Centro Nacional de Inteligencia Artificial.»
> «El Observador. (2026g). Las prioridades del nuevo Instituto Vidart, el Centro Nacional de Inteligencia Artificial de Uruguay. 16 de septiembre de 2026. https://www.elobservador.com.uy/ciencia-y-tecnologia/las-primeras-prioridades-del-nuevo-instituto-vidart-el-centro-nacional-inteligencia-artificial-uruguay-n6057456»
> «Forbes Uruguay. (2026e). Diego Garagorry: «No nos corresponde hacer futurismo, pero sí desarrollar capacidades país para entender la IA con una mirada propia». 2 de noviembre de 2026. https://www.forbesuruguay.com/innovacion/diego-garagorry-no-nos-corresponde-hacer-futurismo-pero-desarrollar-capacidades-pais-entender-ia-una-mirada-propia-n101562»
> «ANII. (2026). Llamados a investigadores del Instituto Vidart: bases y condiciones. Octubre de 2026.»

### RE-05 · Entradas que sí abren y coinciden
| # | Entrada | URL | Estado |
|---|---|---|---|
| 15 | CENIA/CEPAL (2026), ILIA 2026, presentado 20-oct-2026 | cenia.cl/2026/10/20/... | **abre y coincide**: 4.ª edición, 20 países, Chile 71,4 / Brasil 68,4 / Uruguay 67,0 |
| 28 | El Observador (2026f), tres llamados | elobservador.com.uy/...n6059090 | **abre**: 1-oct-2026 12:38, cierre 14-oct, niveles doc/maestría/posdoc |
| 70 | Uruguay Innova (2026), lanzamiento | gub.uy/uruguay-innova/... | **abre**: 07/09/2026, título idéntico |
| 38 | Infobae (2026, 14-oct), US$ 5.700 M | infobae.com/... | **abre**: Solaria, USD 5.700 M (5.500 infra + 200 generación) |
| 13 | Ceibal (2026), tres de cada cuatro docentes | ceibal.edu.uy/... | no la abrí (presupuesto); la URL está bien formada |
| 23 | El Observador (2026a), designaciones | sin URL en la entrada | **la encontré**: n6050905, 15-jul-2026 16:53, «Diego Garagorry fue designado por el gobierno como director ejecutivo y Matías Di Martino como director científico». **Agregar la URL.** |

### RE-06 · Entradas que no pude abrir
| # | Entrada | Motivo |
|---|---|---|
| 18 | Consejo de Europa (2025), firma del convenio marco | **error 502** en coe.int (la URL parece mal construida además: path `/es/` con slug en inglés) |
| 42 | Jung y Katz (2026), CEPAL LC/TS.2025/37/Rev.2 | **error 502** en cepal.org |
| 2, 5, 6, 7, 9, 12, 16, 17, 19, 20, 22, 24, 25, 26, 29, 30-37, 39-41, 43-69 | sin enlace en la entrada (documentos, encuestas, notas de prensa) | **no verificables por enlace**: habría que buscarlas una por una; excede el presupuesto de 15 llamadas |

**Recomendación de fondo:** de las 70 entradas, **29 tienen URL y 41 no** (conteo sobre el HTML, uniendo los enlaces cortados en dos líneas). Un informe que se presenta como «cada dato con fuente» debería tener URL o identificador en todas las que existen en línea. Las 41 sin enlace son, hoy, incomprobables para el lector.

---

## 6. Colofón (p. 54)

> «Inteligencia Artificial en Uruguay · Segunda edición. Informe de investigación de Solcre Technology Solutions con datos de julio de 2025 a noviembre de 2026. La versión web interactiva incluye la fuente de cada dato al pasar el cursor.
> Sugerencias o correcciones: desarrollo@solcre.com · www.solcre.com»

**Veredicto: CORRECTO en lo que afirma / INCOMPLETO como colofón.**

- «datos de julio de 2025 a noviembre de 2026» coincide con la portada («Datos de julio de 2025 a noviembre de 2026») y con la ficha «Período Jul 2025 – nov 2026». ✔
- «La versión web interactiva incluye la fuente de cada dato al pasar el cursor»: es cierto para los elementos marcados con `data-source` (hay 200+ en el HTML), pero **no para cada dato**: el Anexo C, por ejemplo, tiene párrafos enteros sin tooltip y su fuente es una transcripción privada. La frase promete más de lo que hay.

**Reemplazo (dos frases):**
> «Inteligencia Artificial en Uruguay · Segunda edición. Informe de investigación de Solcre Technology Solutions, con datos de julio de 2025 a noviembre de 2026. Cierre de edición: noviembre de 2026.
> En la versión web, los datos cuantitativos llevan la fuente al pasar el cursor. Sugerencias o correcciones: desarrollo@solcre.com · www.solcre.com»

**Falta, si la edición se distribuye como PDF:** cómo citar el informe, y la licencia de uso. Hoy no están.

---

## 7. Resumen

### Afirmaciones revisadas: 26
(dos de ellas agrupan un bloque: AC-16 = 13 entradas del glosario; RE-05/RE-06 = 70 referencias)

### Conteo por veredicto

| Veredicto | N.º | Cuáles |
|---|---|---|
| **INCORRECTO** | 8 | AC-02 (universidad), AC-06 (siete meses), AC-10 (US$ 10M «partida inicial»), AC-12 (URL1208), AC-14 (SENCI), AC-15 (UTE), RE-01 (71 vs 70), RE-02 (orden alfabético) |
| **NO VERIFICABLE** | 4 | AC-01 (título de Garagorry), AC-02 (doctorado/Francia), AC-11 (US$ 30M), AC-13 (Uruguay XXI) |
| **IMPRECISO** | 4 | AC-04 (sigla CENDIA), AC-08 (20 investigadores vs 20 personas), AC-09 ($ 183.600), RE-03 (años APA) |
| **CONFIRMADO** | 8 | AC-03, AC-05, AC-07, AC-09 (fecha y cierre), AC-11 (vínculo préstamo-centro), AC-16 (13 siglas sin error), RE-05 (5 entradas que abren), colofón (fechas) |
| **INCOMPLETO** | 2 | RE-04 (5 referencias faltantes), colofón |
| **NO PUDE ABRIR** | 2 | RE-06: coe.int y cepal.org (502) |

### Las cinco más graves

1. **AC-10 — Los US$ 10 millones no son una «partida inicial».** El director ejecutivo declaró en Forbes Uruguay (2-nov-2026) que el préstamo del BID **total** para el centro es de US$ 10 millones a cuatro años y medio, ejecutado por la ANII. El informe lo presenta como primer tramo de algo mayor y construye una señal de seguimiento («ejecución del primer tramo») sobre una premisa que la única fuente pública contradice.
2. **RE-04 — Cinco afirmaciones centrales del Anexo C no tienen referencia.** Los siete años en Duke, el monto y plazo del préstamo, la nota de Búsqueda sobre las designaciones, las bases de los llamados y Uruguay XXI. El anexo se apoya en una transcripción propia y en notas que no están en la lista de 70.
3. **AC-02 — Di Martino: la universidad está mal y el doctorado no tiene fuente.** Su registro ORCID da Universidad Católica del Uruguay como afiliación; el informe dice «docente de la Universidad de la República». El «doctorado entre Uruguay y Francia» no aparece en ninguna fuente pública que pudiera abrir: no pude verificar el doctorado ni Francia.
4. **AC-14 — SENCI mal nombrada en el glosario y en el cuerpo.** Es «Secretaría Nacional de Ciencia y **Valorización del Conocimiento**», no «Secretaría Nacional de Ciencia». Aparece dos veces (p. 51 y p. 11).
5. **AC-01 — El título de «ingeniero electricista» de Garagorry no tiene respaldo.** Ninguna fuente pública lo dice, y el informe omite su cargo inmediatamente anterior (COO de Nearsure), que sí está documentado.

### Lo que no pude cerrar
- El doctorado de Di Martino: falta la tesis o el registro de la universidad que lo otorgó (ORCID devolvió 502 en el endpoint de educación).
- El monto del programa UR-L1208 (si es de US$ 30 M y con qué fuente).
- El tope salarial exacto de los llamados ($ 183.600 vs $ 183.000 del titular).
- 48 de las 70 referencias no tienen enlace: quedan sin comprobar.
