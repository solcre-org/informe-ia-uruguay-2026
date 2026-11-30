# Tramo 1 local — páginas 1 a 9, verificado contra fuentes locales

Corrida del 30-nov-2026, sin LLM (el subagente del tramo 1 murió con HTTP 402). Sólo se
listan las afirmaciones que pude contrastar con las fuentes que están en el servidor.

## Confirmado

| Afirmación del informe | Fuente | Evidencia |
|---|---|---|
| ILIA 2026: Chile 71,4 / Brasil 68,4 / Uruguay 67,0 / Colombia 56,8 | ILIA 2026 | tabla oficial, `ilia2026.txt` l. 776-778 (los cuatro valores, fila por fila) |
| Uruguay 3° con 67,0 puntos | ILIA 2026 | ídem |
| ILIA 2025: Uruguay 62,32 | ILIA 2025 | Gráfico 2, `ilia2025.txt` l. 673 |
| Infraestructura 2025: 70,46 (detrás de Brasil 71,43) | ILIA 2025 | `ilia2025.txt` l. 1281 y 1748 |
| Talento humano 2025: 58,86 (Chile 66,75, Costa Rica 53,62) | ILIA 2025 | `ilia2025.txt` l. 3396 |
| Gobernanza 2025: 77,67 | ILIA 2025 | `ilia2025.txt` l. 10292 |
| El índice tiene **tres** dimensiones | ILIA 2024 y 2025 | `ilia2024.txt` l. 311; `ilia2025.txt` l. 651 |
| Infraestructura, Datos y Talento Humano son **subdimensiones** de Factores Habilitantes | ILIA 2025 | Cuadro 1 «Composición de la dimensión: Factores Habilitantes» |
| «8 de cada 10 uruguayos creen que la IA puede ser peligrosa sin regulación» / 77% | Factum 2025 | `factum-ia.txt` l. 328-351 («8 de cada 10», gráfico 77%) |

## No verificable con lo que hay en el servidor

- **GIRAI 19°→22° y 44,09→56,99**: el texto extraído del PDF no trae esos valores (las
  tablas del informe están como imagen o con otro formato). Hay que abrir la página del
  índice.
- **GARI 2025 (55° global, 58,47 pts, 3° LATAM)**: el PDF de Oxford Insights no está entre
  las fuentes guardadas.
- **Microsoft AI Economy Index, 22,5%**: no está la fuente.
- **PwC Uruguay, 6% de CEOs**: no está la fuente.
- **Nómade, 69,6%**: no está la fuente.
- **ANII, 0,71% del PIB**: `anii-id.pdf` son 1,7 KB y `pdftotext` no extrae nada; el archivo
  guardado no sirve como evidencia.

## Lo que este tramo deja pendiente de criterio

El error metodológico de la p. 8 («pasó a tres dimensiones en lugar de cuatro») y el
desglose de 2026 mal rotulado (67,5 es subdimensión; la dimensión es Factores Habilitantes
61,0) ya están verificados y documentados en §10 del informe de revisión. Falta redactar el
reemplazo exacto, que es lo que haría un validador con criterio.
