# Revisión de corrección del PDF — 30-nov-2026

Revisión a fondo del PDF publicado (`informe-ia-uruguay-2026.pdf`, 54 páginas, A4, generado el
23-nov-2026 12:13 con Chrome headless en la PC de trabajo) y cotejo contra la web del mismo informe.

**Veredicto:** el PDF no tiene faltas de ortografía (cero en las 54 páginas) y la maqueta está limpia
(ningún texto pisado, cortado ni fuera de margen en las páginas revisadas una por una). Lo que sí
tiene son **defectos de redacción y de consistencia de cifras**: 2 que afectan el argumento central,
4 de contenido, 4 mecánicos visibles y una lista de referencias desordenada. Ninguno impide leer el
informe, pero los dos primeros conviene corregirlos antes de que el PDF circule fuera de la agencia.

---

## 1. Instrumentos usados

| Instrumento | Alcance | Resultado |
|---|---|---|
| Lectura completa del texto (54 páginas, orden de lectura limpio) | todo el documento | base de los hallazgos de redacción |
| `hunspell -d es_UY` sobre el texto normalizado | 121.584 caracteres | 0 faltas de ortografía en palabras españolas |
| LanguageTool 6 (español) | 54 páginas, 983 marcas | 857 son nombres propios/siglas; 126 de gramática y estilo, revisadas una por una |
| Extracción de los 48 marcadores del PDF | panel de marcadores | **corregido** (ver §2) |
| Verificación del índice contra la página real de cada sección | 19 entradas | 19/19 correctas |
| Cifras con desglose (sumas que deben cerrar) | 194 tokens numéricos con unidad | 1 no cierra con su desglose |
| Cotejo celda a celda PDF ↔ web | 5 tablas, 4 figuras, 54 filas del Anexo A, 70 referencias, glosario, equipo | 3 discrepancias de dato |
| Render de las 54 páginas a PNG y revisión visual | portada, índice, tablas, anexos, contraportada | sin defectos de maqueta |

Los informes completos de la revisión están en esta misma carpeta:
`hallazgos-01-18.md`, `hallazgos-19-36.md`, `hallazgos-37-54.md`, `hallazgos-web-vs-pdf.md`.

---

## 2. Corregido y publicado (30-nov-2026)

**Marcadores del PDF.** 27 de las 48 entradas del panel de marcadores salían rotas: Chrome las generó
desde el texto y perdió los espacios de los saltos de línea.

| Antes | Ahora |
|---|---|
| `InteligenciaArtificialen Uruguay` | `Inteligencia Artificial en Uruguay` |
| `Marco institucionaly regulatorio` | `Marco institucional y regulatorio` |
| `0101Preparación sinretorno` | `01 · Preparación sin retorno` |
| `03030303El modelo: un«Instituto Pasteur» dela IA` | `03 · El modelo: un «Instituto Pasteur» de la IA` |
| `B.5 · Infraestructura sinI+D: el aeropuerto sinpilotos` | `B.5 · Infraestructura sin I+D: el aeropuerto sin pilotos` |

Se reescribieron sólo los títulos y se completaron los metadatos que faltaban (`Author`, `Subject`,
`Keywords`). **Verificado:** las 54 páginas renderizan idénticas al original (md5 del PNG a 60 dpi
página por página), el texto extraído conserva el mismo md5, las 28 imágenes y los 3 enlaces son los
mismos, y cada marcador apunta a la misma página que antes.

---

## 3. Bloqueantes: dos defectos que tocan el argumento

### 3.1 Dos series de cifras del ILIA mezcladas (p. 7 y p. 28) · alta

En la p. 7, dentro del apartado del ILIA 2026, el texto dice que la infraestructura «subió de 65,27 a
70,46». Esos valores son **2025**; el ILIA 2026 que el propio informe publica en la p. 8 y repite en
la p. 33 da **67,5** en infraestructura. La consecuencia aparece en la conclusión:

> «El período registró avances reales en las tres áreas que este informe documenta: infraestructura,
> ecosistema emprendedor y adopción ciudadana.» (p. 28)

La única de las tres áreas que el índice propio muestra en retroceso (70,46 → 67,5) es justamente la
que la frase presenta como avance. **Corrección:** rotular el párrafo de la p. 7 como el tramo
2024-2025 y, en la p. 28, decir «avances en inversión en infraestructura» o reconocer la caída del
puntaje. **Salvedad que hay que citar:** el propio informe advierte en la p. 8 que la edición 2026
amplió la medición a 126 subindicadores y que las cifras no son directamente comparables. Eso no
salva la contradicción —si la serie no es comparable, tampoco lo es la suba total de 62,32 a 67,0 que
el informe presenta como buena noticia—; el arreglo honesto es aplicar la misma vara a las subas y a
las bajas.

### 3.2 Los «US$ 6.500M en centros de datos» incluyen US$ 200M de una planta solar · alta

La p. 21 descompone el proyecto de Solaria: US$ 5.500M de centros de datos + US$ 200M de planta solar
en Florida. La suma con Google (850) da 6.350M en centros de datos; los 6.500 sólo se alcanzan
contando la planta solar. El rótulo «en centros de datos» aparece cuatro veces (pp. 20, 21, 24 y en la
matriz de la p. 33). **Corrección:** «más de US$ 6.400M en centros de datos (Google, Solaria y
Antel)» —850 + 5.500 + 70 = 6.420, y el Antel ya está contado en la p. 20— o «unos US$ 6.350M en
centros de datos (Google y Solaria)». En la p. 24 hay que reescribir la oración completa, porque ahí
la suma está escrita de forma explícita.

---

## 4. Contenido y redacción: los cuatro que hay que tocar

| # | Pág. | Frase | Problema |
|---|---|---|---|
| 1 | 25 | «…sin un criterio público sobre a cambio de qué.» | Frase torpe: quedaron pegados dos giros. Se entiende, pero suena a error. Última frase del capítulo 3, antes de la caja de síntesis. |
| 2 | 26 | «A noviembre de 2026, cuatro meses después del cierre de la tabla, ya se ven los primeros movimientos.» | La tabla que se acaba de presentar cierra en **noviembre de 2027**: la referencia temporal es imposible. |
| 3 | 12 | «En todo el ecosistema, no solo en IA, los socios de Urucap … invirtieron más de US$ 43 millones» | El «total del ecosistema» queda por debajo de los US$ 56M que el párrafo anterior atribuye sólo a IA. Son 43M de los socios de Urucap, no del ecosistema. |
| 4 | 20 | «En el período se construyó el data center de Google … cuyas obras … estaban prácticamente terminadas» | «Se construyó» afirma obra terminada y la misma oración dice que no lo está. |

### 4.1 Precisión que conviene revisar (no bloqueante)

- **p. 24** «El país no retrocedió, avanzó más lento que sus pares.» — coma entre dos oraciones
  independientes; corresponde dos puntos.
- **p. 24** «…de modo que firmó el convenio antes de contar con la legislación nacional…» — el
  «de modo que» presenta como consecuencia algo que no se sigue, y repite «firmó».
- **p. 20 vs p. 24** el BID «enmarca» las inversiones en una página y «se agrega» en la otra: un
  lector que sume en la p. 24 llega a US$ 11.500M, cifra que el informe no sostiene.
- **p. 30 y 32** la leyenda define «Confirmado = al menos dos fuentes independientes» y hay filas
  CONFIRMADO con una sola (deepfakes, ASSE, dLocal, UdelaR-FCS).
- **p. 37** «arrastra el total (64,98 → 62,3)»: el resto del informe usa **62,32**.
- **p. 11 y p. 47** «con la Secretaría Nacional de Ciencia (SENCI) y la ANII como socio
  implementador» — dos sujetos, atributo en singular.
- **p. 40** «Zapia: seed US$ 7,5M en mar-2025 + extensión US$ 7M» frente a los **US$ 19,3M**
  acumulados de la Tabla 2: la diferencia son ~US$ 5M de la ronda de BrainLogic de **agosto de 2023**,
  que la p. 13 sí explica. El problema real no es la suma, es que esa ronda de 2023 queda contada
  dentro de un período que la Tabla 2 titula «2025-2026».
- **p. 50** «El capítulo 4 propone tres señales»: la Tabla 4 tiene siete; las tres del CENDIA son un
  subconjunto.
- **p. 47** «en siete meses»: son seis hasta el lanzamiento y siete si se cuenta hasta los llamados
  del 1-oct.
- **pp. 15-16** la fila «Educación» de la Tabla 3 («Ceibal: pensamiento computacional e IA, 96% de
  escuelas urbanas y 70% de rurales») mide cobertura del programa, no el uso docente que cuenta el
  texto del 2.4; el dato se explica recién en la p. 25, en el capítulo de la brecha territorial.
- **p. 22** el total de deepfakes cubre enero-julio y la serie mensual que lo acompaña termina en junio.

---

## 5. Defectos mecánicos visibles (se arreglan en un solo paso del build)

1. **Cuatro líneas de fuente con dos paréntesis pegados** — pp. 38, 41, 42 y 43:
   `Fuente: (Microsoft, 2025; …)(UdelaR-FCS, 2026)`. Falta el separador entre las dos citas.
2. **Referencias fuera de orden alfabético** — p. 52: `Solcre. (2026)` está entre `ANII` y `BID`;
   además `Ceibal. (2026)` va antes que `Ceibal. (2025)` y `BNamericas` aparece después de `Jung`.
   No es sólo esa entrada: hay un bloque entero de referencias agregado al final de la lista, fuera
   de la secuencia.
3. **El aparato de fuentes no cierra en las dos direcciones** — siete entradas nunca se citan en el
   cuerpo (FMI 2025, MCTI Brasil 2025, Ministerio de Ciencia de Chile 2025, República Argentina 2025,
   Maslej et al. 2026, International Science Council 2025, Búsqueda 2-nov-2026) y cinco fuentes
   citadas no tienen entrada (CUTI/CPA Ferrere en la p. 39, ClusterUY en la 41, los montos de la
   p. 46, la transcripción de la reunión con la CUTI en la 47).
4. **Siglas sin desarrollar en su primera aparición**: CENIA y CEPAL (p. 4, pie de la primera cifra),
   ANII / LATU / BID (pp. 4 y 11), ANEP (p. 26, única aparición en todo el informe), FCS (pp. 9 y 17).
   El glosario de la p. 51 no reemplaza la primera mención.
5. **Estilo interno inconsistente**: `Udelar` / `UdelaR` —con la salvedad de que 7 de las 9 apariciones
   de `UdelaR` son la clave de cita `UdelaR-FCS`, así que el texto corrido es más parejo de lo que
   parece—; `sólo` con y sin tilde en la misma página 6; «data center», que aparece unas 20 veces en el
   cuerpo y no sólo en la Tabla 1; y `US$ 850 millones` en el texto frente a `US$ 850M` en tablas.

---

## 6. Cotejo PDF ↔ web: tres datos no coinciden

| Dato | PDF | Web |
|---|---|---|
| Inversión en centros de datos | «más de US$ 6.500M», 5 veces | «US$ 6.550M» en dos paneles; el propio texto de la web dice 6.500 |
| Puntaje ILIA de Colombia | no existe en el PDF | **56,8** en el gráfico de barras, sin fuente declarada (su propio tooltip no lo incluye) |
| Cantidad de fuentes | la lista tiene 70 entradas | «71 fuentes» |

Todo lo demás coincide: mismas 18 secciones en el mismo orden, mismas 5 tablas y 4 figuras, las 54
filas del Anexo A con su mismo estado de validación, las 70 referencias, el glosario de 16 siglas,
los 4 cargos del equipo y las 41 fechas.

Además, las notas al pasar el cursor de la web publican tres cifras que el PDF no trae y que cambian
la magnitud: una **ronda seed posterior de US$ 3M** para metaBIX (la Tabla 2 dice ~1M), **1,2 millones
de euros** para Centinel (la Tabla 2 dice ~1,5M US$) y **US$ 800 mil anuales** de Forbes para el
Microsoft AI for Good Lab (la p. 20 dice US$ 400.000). No contradicen el PDF, pero tampoco están en él.

---

## 7. En qué pieza está cada defecto (para no corregir una y dejar la otra)

El cuerpo de la web es copia del texto del PDF, así que **casi todos los defectos de redacción y de
cifras están en las dos piezas**. Se verificó hallazgo por hallazgo contra el `index.html` publicado:

| Defecto | PDF | Web |
|---|:--:|:--:|
| ILIA: «subió de 65,27 a 70,46» junto al 67,5 de 2026 (§3.1) | sí | sí |
| Conclusión «avances reales … en infraestructura» (§3.1) | sí | sí |
| «más de US$ 6.500M en centros de datos» que incluyen la planta solar (§3.2) | sí | sí |
| US$ 43M del «ecosistema entero» por debajo de los 56M de IA | sí | sí |
| «sin un criterio público sobre a cambio de qué» | sí | sí |
| «se construyó» + «prácticamente terminadas» | sí | sí |
| 62,3 · Zapia 7,5+7 · «tres señales» · «en siete meses» · 13/19 · «socio implementador» · «se le dan» · Tabla de Educación | sí | sí |
| **«cuatro meses después del cierre de la tabla»** | **sí** | **no** (la web dice otra cosa en ese párrafo) |
| **Lista de referencias desordenada** (`Solcre` entre ANII y BID) | **sí** | **no** (en la web el orden alfabético está bien) |
| **Marcadores y metadatos del archivo** | **sí** | no aplica |
| **US$ 6.550M** en dos paneles | no | **sí** |
| **Colombia 56,8** sin fuente en el gráfico | no | **sí** |
| **«71 fuentes»** cuando la lista tiene 70 | no | **sí** |

Conclusión operativa: las dos piezas no salen hoy del mismo texto —comparten el 95%, pero hay
párrafos tocados en una sola—. Corregir pieza por pieza multiplica el trabajo y deja diferencias
nuevas; lo correcto es corregir la fuente de la que salen ambas y regenerar.

---

## 8. Qué falta para dar el PDF por cerrado

Los defectos de §3, §4 y §5 están en el texto, y el PDF **no se genera desde este repo**: su fuente
vive en la PC de trabajo (Windows) y se compone con Chrome headless. Para corregirlos hay que
editar esa fuente, regenerar el PDF y volver a publicarlo; después, este repo recibe el archivo nuevo
con su md5 nuevo. Los tres datos de §6 son de la web y se pueden corregir acá.

Mientras tanto, el PDF servido tiene el contenido del 23-nov-2026 y los marcadores arreglados.

---

## 9. Verificación externa de esta revisión (30-nov-2026)

Antonio pasó esta lista a un verificador independiente (artifact «Verificación de los apuntes de
revisión»). Resultado sobre 24 puntos: **15 se confirman, 6 son correctos con algún dato a ajustar y
3 son falsos positivos** (C2, C5 y C6 de la numeración original). Lo verificado se aplicó a este
documento.

**Falsos positivos retirados, comprobados contra el texto del informe:**

| Punto | Por qué se retira |
|---|---|
| Zapia: «faltan US$ 4,8M» | Los ~US$ 5M son la ronda de BrainLogic de agosto de 2023, que la p. 13 explica («Zapia incluye la ronda de BrainLogic AI, ~US$ 5M»). 7,5 + 7 + 5 ≈ 19,3. El problema real es otro y quedó registrado: esa ronda de 2023 cae dentro de un período que la Tabla 2 titula «2025-2026». |
| 19 vs 20 países | Son ediciones distintas del índice: el ILIA 2025 midió 19 países y el 2026 mide 20. La p. 4 ya lo aclara. |
| Ceibal 96% / 70% | Es la cobertura del programa Pensamiento Computacional e IA y se explica en la p. 25. Se mantiene sólo el desajuste con el texto del 2.4, no la falta de explicación. |

**Correcciones a lo que esta revisión decía mal:**

1. **§3.2 — la cuenta estaba mal.** Google + Solaria dan 6.350, y 6.350 no llega a «más de 6.400».
   Para llegar a 6.400 hay que sumar Antel (US$ 70M), que el propio informe cuenta en la p. 20:
   850 + 5.500 + 70 = 6.420.
2. **§4 — B1 no era una frase rota.** Es torpe y suena a error, pero se entiende.
3. **§4 — el arreglo de B2 con «julio de 2026» es una inferencia.** Esa fecha no figura en el informe;
   conviene «al empezar el seguimiento».
4. **§5 — D2 se quedaba corto:** además de `Solcre`, hay un bloque entero de referencias fuera de la
   secuencia alfabética.
5. **§5 — D4 tenía datos imprecisos:** 7 de las 9 apariciones de `UdelaR` son la clave `UdelaR-FCS`, y
   «data center» aparece unas 20 veces en el cuerpo, no sólo en la Tabla 1.
6. **§3.1 — faltaba la salvedad metodológica** que el propio informe da en la p. 8 (126 subindicadores,
   series no comparables).

**Errores del informe que esta revisión no detectó.** El verificador encontró nueve. Dos de peso, que
ya están incorporados arriba: la mezcla de dimensiones y subdimensiones del ILIA (p. 8) y la ronda de
Zapia de 2023 contada dentro de «2025-2026». El detalle de los otros siete está en la pestaña
«Verificación final» del artifact, que no se pudo leer completa desde el servidor; quedan pendientes
de incorporar a este documento.

---

## 10. Segunda pasada: la pestaña «Verificación final» (30-nov-2026)

Antonio pasó el detalle. Son cinco agentes sobre 536 afirmaciones (272 correctas, 36 incorrectas,
114 imprecisas, 114 sin verificar), 17 correcciones de gravedad alta y 40 medias. **No se aplicó nada
sin comprobarlo contra la fuente primaria.** Lo que sigue está verificado por mí, con el archivo y la
línea; lo que no pude comprobar quedó fuera y está listado al final como pendiente.

### 10.1 Verificado contra el PDF oficial del índice

**El ILIA siempre tuvo tres dimensiones, no cuatro.** El informe (p. 8) dice «pasó a tres dimensiones
en lugar de cuatro, así que no se grafica en la misma serie». Las fuentes lo desmienten:

- `ilia2024.txt`, línea 311: «el ILIA organiza los elementos y variables que inciden en el desarrollo de
  los ecosistemas de IA en torno a **tres dimensiones: Factores Habilitantes, I+D+A, y Gobernanza**».
- `ilia2025.txt`, línea 651: «El ILIA se compone de **tres dimensiones**: A) Factores Habilitantes,
  B) Investigación, Desarrollo y Adopción, y C) Gobernanza».

Y las que el informe trata como dimensiones —infraestructura, talento humano— son **subdimensiones**
de Factores Habilitantes: el Cuadro 1 del ILIA 2025 se titula «Composición de la dimensión: Factores
Habilitantes» y agrupa Infraestructura, Datos y Talento Humano. La frase del informe no es un matiz: es
un dato falso sobre la metodología del índice, en el párrafo que explica cómo leerlo.

**El desglose de 2026 está mal rotulado.** Tabla oficial del ILIA 2026 (`ilia2026.txt`, línea 776):

| | ILIA | Factores habilitantes | I+D+A | Gobernanza |
|---|---|---|---|---|
| Uruguay | 67,0 | **61,0** | 65,1 | 79,4 |

El informe publica «gobernanza 79,4; infraestructura 67,5; I+D y adopción 65,1» (pp. 7, 8 y 33). Los
67,5 son la **subdimensión** Infraestructura (`ilia2026.txt`, línea 1650: «Brasil 72,2, Uruguay 67,5 y
Chile 64,5»), y falta la dimensión Factores Habilitantes, que es 61,0. El lector que compare con el
índice no encuentra 67,5 entre las dimensiones.

### 10.2 Verificado contra el propio informe

**Infinia no es una startup de IA.** El texto la cuenta dentro de «nueve rondas de inversión en
startups uruguayas de IA» (p. 12) y suma sus US$ 13,5M al total de US$ 56M, pero la Tabla 2 del mismo
informe la describe como «Infraestructura bancaria · Serie A (Bain + Y Combinator, jul 2026)».

**La cita del Anexo B.2 no es literal, y cambia el sentido.** El informe (p. 38) escribe, entre
comillas y marcado TEXTUAL: «las estrategias nacionales carecen de presupuesto, implementación y
evaluación, declaraciones sin acción». Lo que dice el ILIA 2025 (`ilia2025.txt`, línea 10114) es:

> «se corre el riesgo de que estos documentos se conviertan en visiones declarativas con escasa
> vinculación presupuestaria, sin indicadores de impacto ni mecanismos de evaluación»

No es una cita textual —el original plantea un riesgo y habla de los documentos, no de las
estrategias— y en un anexo que clasifica cada línea como TEXTUAL o INFERIDO, presentarla así daña la
trazabilidad de todo el apartado.

### 10.3 Corrige una afirmación de esta revisión

**Colombia 56,8 es un dato correcto.** Está en la tabla oficial del ILIA 2026. Lo que falta no es el
dato sino la fuente en la tarjeta de la web: el tooltip que la respalda lista Chile, Brasil y Uruguay,
sin Colombia.

### 10.4 Pendiente de verificar (no incorporado)

El verificador señala además, y yo **no pude comprobar** desde acá porque no tengo la fuente a mano:
las cifras de Advice/CUTI (+192%, +174%, −5,8% de vacantes), la biografía de Matías Di Martino y parte
de la de Diego Garagorry, el salto del 12% al 25% en estudiantes de Ceibal, las 15 filas marcadas
«Confirmado» que tendrían una sola fuente, el monto exacto de las rondas una vez sacadas las de fuera
de período, y las 40 correcciones de gravedad media (M1–M40). No se incorporan hasta verificarlas una
por una.

---

## 11. Aplicado en la web (30-nov-2026)

Con el OK de Antonio («el informe es nuestro, si están 100 % validados aplicalos»), se aplicaron a
`index.html` las cuatro correcciones que no obligan a recalcular ninguna otra cifra. Script
idempotente: `tools/corregir-30nov.py` (falla si los textos viejos sobreviven o si el archivo cambia
de tamaño fuera de lo esperado).

| Cambio | Antes | Ahora | Respaldo |
|---|---|---|---|
| Contador de referencias | «71 fuentes» | «70 fuentes» | la lista tiene 70, las mismas del PDF |
| Paneles de cifras (2) | «US$ 6.550M» | «US$ 6.500M» | el texto del informe dice 6.500 cinco veces |
| Tooltip de la tarjeta del ILIA | sin Colombia | «…Uruguay 67,0; Colombia 56,8; 20 países» | tabla oficial del ILIA 2026 |
| Frase del capítulo 3 | «sobre a cambio de qué» | «sobre qué se gana y a cambio de qué» | frase torpe por dos versiones pegadas |

**Verificado desde afuera:** HTTP 200, `md5 602487c0` idéntico al del repo, los cuatro centinelas
presentes y los cuatro textos viejos ausentes, los assets (og, PDF, imágenes) responden 200, la página
renderiza sin errores JS y el texto visible sigue completo (116.561 caracteres). Respaldo del archivo
anterior en CASE: `index.html.bak-30nov`.

**No aplicado todavía, y por qué:** las correcciones que cambian cifras y obligan a propagarlas
—el desglose del ILIA (67,5 es subdimensión; la dimensión es Factores Habilitantes 61,0), la exclusión
de Infinia y de la ronda de 2023 del total de rondas de IA, y el rótulo «en centros de datos» de los
US$ 6.500M— siguen en verificación con una ronda de siete validadores que corre en paralelo sobre el
PDF y la web. Se aplican cuando cada reemplazo esté cerrado con su fuente y su propagación completa.

**El PDF no se puede corregir desde acá:** su fuente vive en la PC de trabajo (Windows) y se compone
con Chrome headless. La web y el PDF ya no son idénticos: la web tiene las cuatro correcciones de
arriba y el PDF no.
