# Tramo 3 local — pp. 18-28, coherencia interna y aritmética

Corrida del 30-nov-2026, sin LLM (el subagente del tramo 3 murió con HTTP 402). Lo que
sigue se verifica con el propio informe: sumas, fechas y coherencia entre la Tabla 4 y la
Tabla 5. Lo que requiere abrir una nota externa queda marcado como pendiente.

## Confirmado: las cuentas cierran

| Afirmación | Verificación |
|---|---|
| Google ~850M + Solaria 5.700M = «más de 6.500M» | 850 + 5.700 = 6.550 ✔ (pero incluye la planta solar: ver abajo) |
| Solaria: 5.500M de centros de datos + 200M de planta solar | 5.500 + 200 = 5.700 ✔ |
| «Casi multiplica por siete la inversión de Google» | 5.700 / 850 = 6,7 ✔ |
| BID: 4.200M = 2.700M público + 1.500M BID Invest | 2.700 + 1.500 = 4.200 ✔ |
| Deepfakes: crecimiento 38× | 1.244 / 33 = 37,7 ✔ |
| «1 de 7 señales avanzaba» | la Tabla 5 tiene una sola con AVANZA (CENDIA) ✔ |

## Hallazgo nuevo, verificado contra las dos tablas del informe

**La fila «Energía» de la Tabla 5 contradice los criterios de la Tabla 4.** La Tabla 4 define
las dos señales de esa fila:

- **cede:** «Se publica un criterio de asignación de capacidad eléctrica para data centers, o
  avanza el plan de 1,6 GW y 500 kV»
- **se consolida:** «Se aprueban nuevas instalaciones **sin marco de asignación**, hasta
  agotar el margen de red»

La Tabla 5 marca esa fila como **«CAMBIÓ»** y explica: «Solaria suma 200 MW de centros de
datos con generación solar propia». Eso es exactamente la segunda señal —instalaciones
nuevas sin marco—, no un cambio neutro. Además «CAMBIÓ» no es ninguno de los estados que la
propia Tabla 4 define, así que el lector no puede saber en qué dirección leerlo.

**Reemplazo propuesto:** estado «SE CONSOLIDA», y en «qué pasó»: «Solaria suma 200 MW de
centros de datos sin que exista un criterio publicado de asignación de capacidad».

## Ya verificado antes y sigue en pie

- **p. 26:** «A noviembre de 2026, cuatro meses después del cierre de la tabla» — la Tabla 4
  cubre hasta noviembre de 2027. Referencia temporal imposible.
- **p. 20-24:** los «más de US$ 6.500M en centros de datos» incluyen los 200M de la planta
  solar; en centros de datos son 6.350M (6.420M sumando Antel).
- **p. 20 y 24:** el BID «enmarca» en una página y «se agrega» en la otra.

## Pendiente de fuente externa (no verificable acá)

- El **12% → 25%** de estudiantes: el tramo 7 lo dio por confirmado con salvedades (El
  Observador, 25-jun-2025, datos preliminares de Ceibal, muestra «no necesariamente
  representativa»). El informe ya lo marca como preliminar y de una sola fuente.
- El **11,9% → 48,3%** de Psicología: es de un curso (Neurobiología de la Mente), no de toda
  la facultad. Requiere abrir la nota para confirmar el alcance.
- Los **64 MW** contratados con UTE y el **data center de Pando (US$ 8M)**: sin fuente local;
  el verificador externo los marca como imprecisos (el 64 MW parece derivado de los 560
  GWh/año, y los US$ 8M serían la infraestructura de IA dentro de Pando, no el data center).
- La afirmación «llega con su propia generación» sobre Solaria: el verificador señala que el
  proyecto se conecta a la red de 500 kV y tiene PPA con UTE.
