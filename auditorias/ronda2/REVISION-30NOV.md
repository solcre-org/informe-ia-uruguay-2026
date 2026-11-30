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
puntaje.

### 3.2 Los «US$ 6.500M en centros de datos» incluyen US$ 200M de una planta solar · alta

La p. 21 descompone el proyecto de Solaria: US$ 5.500M de centros de datos + US$ 200M de planta solar
en Florida. La suma con Google (850) da 6.350M en centros de datos; los 6.500 sólo se alcanzan
contando la planta solar. El rótulo «en centros de datos» aparece cuatro veces (pp. 20, 21, 24 y en la
matriz de la p. 33). **Corrección:** «más de US$ 6.400M en centros de datos» o «más de US$ 6.500M de
inversión anunciada en infraestructura, incluida la generación solar».

---

## 4. Contenido y redacción: los cuatro que hay que tocar

| # | Pág. | Frase | Problema |
|---|---|---|---|
| 1 | 25 | «…sin un criterio público sobre a cambio de qué.» | Frase rota: quedaron pegados dos giros. Última frase del capítulo 3, antes de la caja de síntesis. |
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
- **pp. 15-16** la fila «Educación» de la Tabla 3 dice «Ceibal: pensamiento computacional e IA (96%
  de escuelas urbanas; 70% de rurales)», pero el texto presenta el caso de los «tres de cada cuatro
  docentes»: son dos indicadores distintos y las cifras 96/70 no se explican en el cuerpo.
- **p. 11 y p. 47** «con la Secretaría Nacional de Ciencia (SENCI) y la ANII como socio
  implementador» — dos sujetos, atributo en singular.
- **p. 40** «Zapia: seed US$ 7,5M en mar-2025 + extensión US$ 7M» no cierra con los **US$ 19,3M**
  acumulados que le asignan la Tabla 2 y la Figura 3: falta explicar US$ 4,8M.
- **p. 50** «El capítulo 4 propone tres señales»: la Tabla 4 tiene siete; las tres del CENDIA son un
  subconjunto.
- **p. 47** «en siete meses»: de marzo a septiembre de 2026 son seis.
- **p. 37** «13/19 países» / «11/19» convive con «20 países» del ILIA 2026 (pp. 4 y 7); la p. 4 aclara
  que la edición amplió la medición, pero los denominadores distintos quedan sin explicar.
- **p. 22** el total de deepfakes cubre enero-julio y la serie mensual que lo acompaña termina en junio.

---

## 5. Defectos mecánicos visibles (se arreglan en un solo paso del build)

1. **Cuatro líneas de fuente con dos paréntesis pegados** — pp. 38, 41, 42 y 43:
   `Fuente: (Microsoft, 2025; …)(UdelaR-FCS, 2026)`. Falta el separador entre las dos citas.
2. **Referencias fuera de orden alfabético** — p. 52: `Solcre. (2026)` está entre `ANII` y `BID`;
   además `Ceibal. (2026)` va antes que `Ceibal. (2025)` y `BNamericas` aparece después de `Jung`.
3. **El aparato de fuentes no cierra en las dos direcciones** — siete entradas nunca se citan en el
   cuerpo (FMI 2025, MCTI Brasil 2025, Ministerio de Ciencia de Chile 2025, República Argentina 2025,
   Maslej et al. 2026, International Science Council 2025, Búsqueda 2-nov-2026) y cinco fuentes
   citadas no tienen entrada (CUTI/CPA Ferrere en la p. 39, ClusterUY en la 41, los montos de la
   p. 46, la transcripción de la reunión con la CUTI en la 47).
4. **Siglas sin desarrollar en su primera aparición**: CENIA y CEPAL (p. 4, pie de la primera cifra),
   ANII / LATU / BID (pp. 4 y 11), ANEP (p. 26, única aparición en todo el informe), FCS (pp. 9 y 17).
   El glosario de la p. 51 no reemplaza la primera mención.
5. **Estilo interno inconsistente**: `Udelar` / `UdelaR` (4 apariciones), `sólo` con y sin tilde en la
   misma página 6, «data centers» en la Tabla 1 y «centros de datos» en el cuerpo, y `US$ 850 millones`
   en el texto frente a `US$ 850M` en tablas y recuadros.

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
