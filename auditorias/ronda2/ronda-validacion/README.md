# Ronda de validación del informe — 30-nov-2026

Siete tramos sobre el PDF completo y la web. La tanda de subagentes murió con **HTTP 402
(saldo de la API en US$ 0,02)**: dos tramos alcanzaron a entregar su informe antes del
corte y cinco se rehicieron después con scripts locales, sin gastar API.

## Estado por tramo

| Tramo | Cobertura | Archivo | Cómo se hizo |
|---|---|---|---|
| 1 · pp. 1-9 | cifras del resumen y posicionamiento | `tramo-1-local.md` | local (Python + fuentes guardadas) |
| 2 · pp. 10-17 | Tabla 2 de rondas | `tramo-2-local.md` | local (aritmética y recálculo) |
| 3 · pp. 18-28 | estudiantes, infraestructura, Tablas 4 y 5 | `tramo-3-local.md` | local (coherencia interna) |
| 4 · pp. 29-45 | Anexos A y B | `tramo-4-local.md` + `.json` | local (conteo de filas y citas) |
| 5 · pp. 46-54 | Anexo C, glosario, referencias | `tramo-5.md` | subagente (terminó antes del corte) |
| 6 · web vs PDF | cifras, tablas, integridad del HTML | `tramo-6-local.json` | local |
| 7 · datos externos | Advice/CUTI, biografías, Ceibal, Infinia | `tramo-7.md` | subagente (terminó antes del corte) |

## Hallazgos cerrados con fuente

1. **El ILIA siempre tuvo tres dimensiones.** `ilia2024.txt` l. 311 y `ilia2025.txt` l. 651.
   El informe afirma «pasó a tres dimensiones en lugar de cuatro». Infraestructura y talento
   humano son subdimensiones de Factores Habilitantes.
2. **El desglose 2026 está mal rotulado.** Tabla oficial (`ilia2026.txt` l. 776): Uruguay
   67,0 total / Factores habilitantes 61,0 / I+D+A 65,1 / Gobernanza 79,4. El informe
   publica 67,5 (que es la subdimensión Infraestructura) como si fuera una dimensión.
3. **Infinia no es una startup de IA**: su propia fila dice «Infraestructura bancaria» y su
   comunicado la describe como capa de infraestructura financiera.
4. **La canasta de rondas no cierra con el período declarado**: incluye una ronda de
   BrainLogic de agosto de 2023. Recálculo: 51,3M sacando sólo esa; 37,8M sacando también
   Infinia (ocho y siete rondas, no nueve).
5. **La cita del Anexo B.2 (p. 38) no es literal** y cambia el sentido: el ILIA 2025 plantea
   un riesgo sobre los documentos, no una carencia categórica de las estrategias.
6. **Di Martino**: el doctorado fue en Ingeniería y Procesamiento de Señales en la Udelar, y
   hoy es profesor de la Universidad Católica, no de la Udelar (CV propio).
7. **SENCI** es «Secretaría Nacional de Ciencia y Valorización del Conocimiento».
8. **Los US$ 10M del BID** son el préstamo total, no una «partida inicial» (Forbes Uruguay).
9. **La fila Energía de la Tabla 5** marca «CAMBIÓ» y describe justo la señal que la Tabla 4
   define como «se consolida».
10. **Advice/CUTI**: el +192% y el +174% no son verificables; el −5,8% es de la demanda TI
    total, no de especialistas de IA, y el segmento IA creció en 2026.

## Lo que sigue sin fuente

- GIRAI (19°→22°, 44,09→56,99), GARI 2025 y el 0,71% de ANII: el `anii-id.pdf` guardado son
  1,7 KB y no extrae texto.
- Microsoft (22,5%), PwC (6%) y Nómade (69,6%).
- Los 64 MW de Google con UTE, el data center de Pando y «Solaria llega con su propia
  generación».
- El alcance exacto del caso de Psicología y la literalidad de la cita de la coordinadora.
- 48 de las 70 referencias no tienen enlace comprobable.

## Reproducir

```bash
python3 cotejar_local.py      # web vs PDF e integridad del HTML
python3 tramo4_local.py       # Anexo A (filas y fuentes) y Anexo B (citas)
```
