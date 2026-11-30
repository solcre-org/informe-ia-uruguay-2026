# Mesa de evaluación — 30-nov-2026

Once agentes over the published report (web + PDF de 54 páginas). Cada uno entregó su
informe en `auditorias/ronda3/`. Acá está el estado de todo: lo aplicado, lo que necesita
decisión y lo que sólo se cierra regenerando el PDF.

## Los once informes

| Agente | Alcance | Archivo | Rendimiento |
|---|---|---|---|
| A1 | pp. 1-9 · resumen y posicionamiento | `A1-datos-1-9.md` | 48 filas: 25 correctas · 7 imprecisas · 2 incorrectas · 14 sin fuente |
| A2 | pp. 10-17 · marco, rondas, casos, talento | `A2-datos-10-17.md` | 25 filas · cerró las 4 empresas · 45 URLs |
| A3 | pp. 18-28 · estudiantes, infraestructura | `A3-datos-18-28.md` | 28 filas: 3 limpias · 8 imprecisas · 6 incorrectas · 5 sin verificar |
| A4 | pp. 29-45 · Anexos A y B | `A4-anexos-A-B.md` | 14 de 33 «Confirmado» no cumplen la leyenda · 6 TEXTUAL son inferencia |
| A5 | pp. 46-54 · Anexo C y referencias | `A5-anexoC-referencias.md` | 125 elementos: 34 confirmados · 18 con error · 61 sin verificar |
| D1 | navegación y enlaces | `D1-navegacion.md` | 132/132 enlaces OK · 1 falla crítica (arreglada) |
| D2 | interacción | `D2-interaccion.md` | 18 casos · 2 críticas (una arreglada, una abierta) |
| D3 | contenido y lectura | `D3-contenido-lectura.md` | 24 filas · 532 elementos con contraste bajo AA |
| R1 | redacción pp. 1-18 | `R1-redaccion-1-18.md` | 39 marcas, sobre todo meta-honestidad |
| R2 | redacción pp. 19-36 | `R2-redaccion-19-36.md` | 42 marcas, sobre todo auto-referencia |
| R3 | redacción pp. 37-54 + interfaz | `R3-redaccion-37-54-web.md` | 42 marcas · 12 en textos de interfaz |

## Lo aplicado hoy en la web (12 correcciones, cada una verificada)

1. Contador de fuentes: «71» → «70».
2. Paneles de cifras: US$ 6.550M → 6.500M (dos).
3. Tooltip del ILIA con Colombia 56,8 y su fuente.
4. «sobre a cambio de qué» → «sobre qué se gana y a cambio de qué».
5. Fuera Infinia de la canasta de IA: nueve → ocho rondas, 56 → 42 millones (13 reemplazos).
6. «pasó a tres dimensiones en lugar de cuatro» → la ampliación a 126 subindicadores.
7. Desglose 2026: 67,5 como subdimensión; 61,0 como dimensión de factores habilitantes.
8. Título de la Figura 1: «Dimensiones» → «Subdimensiones».
9. SENCI con su nombre oficial completo (cuerpo y glosario).
10. Di Martino: doctorado, Francia, Duke y universidad actual.
11. Tabla 5: Energía «Cambió» → «Se consolida» (tarjeta y semáforo).
12. Cita del Anexo B.2 reemplazada por la literal del ILIA 2025.

Más las dos fallas de diseño: pestañas N1-N4 funcionando y enlaces profundos que ya no
vuelven a la portada.

## Decisiones que necesito de Antonio

| # | Tema | Opciones | Mi recomendación |
|---|---|---|---|
| 1 | **Contraste** | 532 elementos bajo AA: gris #8C8585 en 3,62:1 (296 usos) y naranja claro #FFA44F en 1,97:1 | Oscurecer los dos tonos hasta 4,5:1 sin cambiar la paleta. Es accesibilidad, no rediseño |
| 2 | **Tooltips** | 16 de 75 tapan el texto que se lee | Arreglar el posicionador (usa el bloque en vez del ancla) |
| 3 | **Tablas a 360 px** | 234 px ocultos sin señal de scroll | Agregar indicador de desplazamiento |
| 4 | **Cargador** | bloquea la lectura 8,32 s | Bajarlo a ~2 s o dejarlo pasar al hacer scroll |
| 5 | **Redacción** | 123 marcas entre los tres redactores | Aplicar las 15 peores + barrer la muletilla «conviene» (6 casos). El resto es cosmético |
| 6 | **Cifras de las rondas** | El informe del período: ¿ocho rondas y 38,0M (con la ronda de 2023 fuera) o 42,8M (sin sacarla)? | 38,0M: la tabla dice «2025-2026» y la ronda es de agosto de 2023 |

## Correcciones de datos que faltan aplicar (todas con fuente)

Estas cambian texto y cifras que hay que propagar, así que no las toqué solo:

1. **BID**: Forbes Uruguay 2-nov-2026 cita a Garagorry: «un préstamo del BID por un total de
   US$ 10 millones». El informe publica 30M de programa + 10M de partida inicial y no hay
   fuente para los 30M del centro. Afecta pp. 26, 46-47, 50 y la Tabla 4.
2. **Advice/CUTI**: el +192% y el +174% no existen en las ediciones públicas; el −5,8% es la
   demanda TI **total**, no de IA; y la demanda de IA creció +12,7% en 2026. La conclusión
   «la demanda se enfría» está contradicha por la fuente. Afecta pp. 6, 9, 17 y la Tabla 1.
3. **GanaderIA y Bunge**: fue la 138.ª Exposición Rural de **Palermo**, no Uruguay. Afecta la
   p. 15 y la fila de la Tabla 3, que la marca «Operativo».
4. **Solaria**: «llega con su propia generación» no se sostiene (350 MW fotovoltaicos cubren
   ~un tercio de la primera fase y el modelo es acceso a la red). Afecta pp. 21 y 24.
5. **Los 64 MW de Google con UTE**: el único documento abierto dice «hasta 420 GWh/año»; los
   560 son un máximo teórico. Afecta la p. 20 y su tooltip.
6. **Ceibal 12→25%**: la fuente dice que la muestra **no es representativa** y el cuerpo omite
   esa salvedad. Afecta la p. 18.
7. **Psicología**: el 11,9→48,3% es del curso Neurobiología de la Mente, no de la facultad; la
   cita de la coordinadora tiene **dos redacciones distintas** y ninguna se pudo verificar.
8. **Matriz del Anexo A**: 14 de 33 filas «Confirmado» no cumplen la leyenda (no 9). Hay que
   agregar la segunda fuente o cambiar la etiqueta.
9. **B.3**: le atribuye a Uruguay el 25% de Deloitte, que es el promedio global.
10. **CENDIA**: la sigla no se deduce de «Centro Nacional de Inteligencia Artificial» y ninguna
    fuente pública la usa: dicen «Instituto Vidart».
11. **Sueldos del Anexo C**: $65.800 y $183.600 contra $65.799 y $183.000 de El Observador.
12. **Garagorry**: Forbes confirma ex Globant (country manager) y ex COO de Nearsure; no
    confirma «ingeniero electricista», «veinte años», TCS ni ZTE.

## El problema de fondo

**El PDF no tiene ninguna de las doce correcciones.** Su fuente vive en la PC de trabajo
(Windows) y se compone con Chrome headless; desde acá no se regenera. Hoy la web y el PDF
dicen cosas distintas en al menos trece puntos, y el PDF es el archivo que se descarga y se
manda por correo.

Para cerrarlo necesito una de dos: que me digas dónde está la carpeta que genera el PDF y la
prendas, o que el equipo que lo compone reciba esta lista.

## Lo que los auditores confirmaron como correcto

Vale decirlo, porque es la mayor parte: el podio del ILIA 2026, 62,32, 70,46, 58,86, 77,67,
el GARI 2025 (58,47 y 55.º, textual en Oxford Insights), la adopción empresarial (49,8% vs
27,6%), el 0,71% del PIB, el 77% de Factum, la Ley 18.331, dLocal (1.094M y +47%), Tryolabs
y Qubika, el data center de Antel en Canales (US$ 70M, 250 empleos), los deepfakes (orden de
magnitud), las 16 siglas del glosario (13 exactas) y las cuatro startups de IA de la tabla
(Strike, Centinel, metaBIX y Foliume **sí** son de IA).
