# Tramo 2 local — Tabla 2 de rondas, aritmética y recálculo

Corrida del 30-nov-2026, sin LLM (el subagente del tramo 2 murió con HTTP 402). Lo que
sigue sale de los datos de la propia Tabla 2 y la Figura 3 del informe; no requiere fuentes
externas.

## La tabla, tal como está

| Startup | Monto (US$) | Sector según el propio informe |
|---|---:|---|
| Zapia (BrainLogic AI) | 19,3M | Asistente IA · múltiples rondas |
| Strike | 13,5M | Ciberseguridad · Serie A (FinTech Collective, mar 2025) |
| Infinia | 13,5M | **Infraestructura bancaria** · Serie A (Bain + Y Combinator, jul 2026) |
| Horizon AI | 3,5M | IA organizacional |
| Arkimedes | 2,0M | IA para private equity |
| Centinel | 1,5M | Automatización contable |
| metaBIX Biotech | 1,0M | Biotecnología |
| Foliume | 1,0M | Insurtech |
| hiSofi | 1,0M | Hub regional de IA y datos |

## Las sumas del informe cierran

- Total declarado: 19,3 + 13,5 + 13,5 + 3,5 + 2,0 + 1,5 + 1,0 + 1,0 + 1,0 = **56,3** ✔
- «Las seis rondas menores suman US$ 10,0M»: 3,5 + 2,0 + 1,5 + 1,0 + 1,0 + 1,0 = **10,0** ✔
- «Sin Centinel, las rondas suman unos US$ 54,8 millones»: 56,3 − 1,5 = **54,8** ✔

La aritmética del informe está bien. El problema es qué entra en la canasta.

## El recálculo con las dos exclusiones

**1. La ronda de BrainLogic de agosto de 2023 (~US$ 5M).** La p. 13 aclara que Zapia «incluye
la ronda de BrainLogic AI (~US$ 5M)». El período que declara la tabla es 2025-2026, así que
esa ronda no pertenece:

- Zapia del período: 19,3 − 5,0 = **14,3M**
- Total del período: 56,3 − 5,0 = **51,3M**

**2. Infinia.** Su propia fila dice «Infraestructura bancaria», y el comunicado de la
empresa (9-jul-2026) la describe como capa de infraestructura financiera que conecta la
banca tradicional con los rieles de activos digitales. No es una startup de IA:

- Total sin Infinia: 56,3 − 13,5 = **42,8M**

**3. Las dos cosas juntas:**

- Total: 56,3 − 5,0 − 13,5 = **37,8M**
- Rondas: **ocho**, no nueve

## Qué habría que cambiar, si se acepta

| Dónde | Dice | Debería decir |
|---|---|---|
| p. 12, texto | «nueve rondas … por un total superior a US$ 56 millones» | «ocho rondas … por un total superior a US$ 51 millones» (sacando sólo 2023) o «siete rondas … más de US$ 37 millones» (sacando también Infinia) |
| p. 13, nota de la Figura 3 | «Nueve rondas verificadas por un total de más de US$ 56M» | ídem |
| p. 14, recuadro de síntesis | «US$ 56M en nueve rondas verificadas» | ídem |
| Tabla 2 y Figura 3 | Infinia como ronda de IA | sacarla de la tabla de IA, o dejarla con una nota que diga que es infraestructura fintech |
| Anexo A, filas 39-40 | los totales | ídem |

El recálculo cambia el titular de la sección, así que no se aplica sin decidir primero cuál
de los dos criterios se adopta (sólo sacar la ronda de 2023, o sacar también Infinia).

## Lo que no se puede resolver acá

- **Advice/CUTI** (+192%, +174%, −5,8%): el tramo 7 ya lo cerró con búsqueda externa. Las dos
  primeras no son verificables en las ediciones públicas del Monitor Laboral, y el −5,8%
  corresponde a la demanda TI **total**, no a especialistas de IA.
- **Los casos de uso** (GanaderIA/Bunge, TBOY, ASSE, dLocal, Tryolabs): requieren abrir cada
  nota; no están entre las fuentes guardadas.
- **BID UR-L1208**: el tramo 5 encontró que los US$ 10M son el préstamo total y no una
  «partida inicial» (Forbes Uruguay, 2-nov-2026).
