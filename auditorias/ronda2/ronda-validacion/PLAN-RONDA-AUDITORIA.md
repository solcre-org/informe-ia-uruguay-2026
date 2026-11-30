# Ronda de auditoría total — plan para lanzar

Once agentes independientes sobre el informe publicado (web `index.html` + PDF de 54
páginas). Cada uno entrega su propio informe; después se evalúa todo con Antonio.

**Estado:** plan listo, **no lanzado**. La cuenta de DeepSeek está en US$ 0,02 y la tanda
anterior murió con `HTTP 402`. Se lanza cuando haya saldo.

---

## Reglas comunes a los once

1. **Nadie modifica nada.** Sólo leen y escriben su informe en
   `/root/revision-informe-ia/ronda3/<agente>.md`.
2. **Cada afirmación se valida o se refuta**, sin zona gris. Veredictos posibles:
   `CORRECTO`, `INCORRECTO`, `IMPRECISO`, `SIN FUENTE LOCALIZABLE`.
3. **Máxima cantidad de fuentes por afirmación.** Mínimo dos búsquedas independientes por
   dato; si sólo hay una, se dice y se marca como fuente única.
4. **Sin navegador** (`browser_exec`): `web_search` y `web_extract` con tope de 40 llamadas
   por agente, anotando cada URL consultada.
5. **Prohibido inventar.** Si no se puede abrir la fuente, el veredicto es
   `SIN FUENTE LOCALIZABLE`, no una suposición.
6. **Ojo con el buscador**: rinde mal con frases en español compuesto. Ir a la fuente
   primaria (organismo, PDF oficial, comunicado) antes que a la búsqueda de la frase.

## Formato obligatorio de entrega (los cinco auditores)

Una tabla por tramo, con estas columnas exactas:

| # | Afirmación del informe (texto literal + página/sección) | Veredicto | Evidencia (fuente, fecha, enlace) | Análisis | Reemplazo propuesto |
|---|---|---|---|---|---|

Y al final de cada informe:

- **Conteo**: total de afirmaciones, cuántas correctas, incorrectas, imprecisas, sin fuente.
- **Las cinco más graves**, con el daño concreto que le hacen al lector.
- **Lista de URLs consultadas**, todas, con fecha.

---

## Los cinco auditores de datos

| # | Tramo | Qué tiene que cerrar |
|---|---|---|
| A1 | pp. 1-9 · resumen, siete cifras, posicionamiento | ILIA 2024/2025/2026 (podio, 62,32, 70,46, 58,86, 77,67, 61,0/65,1/79,4), GARI 2025, GIRAI 19→22, Microsoft 22,5%, PwC 6%, Factum 77%, Nómade 69,6%, ANII 0,71%. **Y que ninguna página vuelva a tratar una subdimensión como dimensión.** |
| A2 | pp. 10-17 · marco, rondas, casos de uso, talento | Tabla 2 ronda por ronda (¿es de IA? ¿es del período?), Advice/CUTI +192/+174/−5,8, GanaderIA/Bunge, TBOY, ASSE, dLocal, Tryolabs, BID UR-L1208. **Y si Strike, Centinel, metaBIX y Foliume son realmente de IA**, que es lo que quedó abierto. |
| A3 | pp. 18-28 · estudiantes, infraestructura, discusión | Ceibal 12→25%, Psicología 11,9→48,3% y la cita de la coordinadora, los 64 MW de Google con UTE, Pando US$ 8M, Antel Canales, Solaria «con su propia generación», el BID (¿enmarca o se suma?), deepfakes 38×. |
| A4 | pp. 29-45 · Anexos A y B | Las 54 filas de la matriz: fuente por fuente, cuáles cumplen la leyenda. Las citas TEXTUAL, una por una contra su fuente. Las cifras de N1-N4. |
| A5 | pp. 46-54 + web · Anexo C, glosario, referencias, cotejo | Biografías completas, cronología del CENDIA, el préstamo del BID, las 16 siglas, las 70 referencias (que el enlace abra la nota que dice) y el cotejo dato por dato contra la web. |

## Los tres de redacción y anti-slop

| # | Tramo | Qué busca |
|---|---|---|
| R1 | pp. 1-18 | Clichés de IA, frases meta-de-honestidad («el diseño es honesto», «hay un detalle que sorprende», «on one point»), voz pasiva innecesaria, repeticiones, adjetivos vacíos. |
| R2 | pp. 19-36 | Ídem, más coherencia de registro: que el informe no pase de técnico a coloquial dentro del mismo párrafo. |
| R3 | pp. 37-54 + web | Ídem, más los textos de interfaz de la web: rótulos, tooltips, botones y mensajes de carga. |

Cada uno entrega una tabla: `cita literal | problema | por qué es slop | reescritura propuesta`. Y **no toca cifras**: si una frase es slop pero el dato está bien, se reescribe la frase.

## Los tres de diseño y QA

Recorren la página **como un humano**, con navegador real, en escritorio y en móvil:

| # | Foco | Qué prueba |
|---|---|---|
| D1 | Navegación y enlaces | Los 132 enlaces internos, las 46 anclas del índice, los 5 externos (que abran lo que dicen), el botón «volver arriba», los saltos entre capítulos. |
| D2 | Interacción | Los filtros del Anexo A (Todas 54 / Confirmado 33 / Verificado 15 / Parcial 5 / No verificable 1), el buscador, las pestañas N1-N4 de cada bloque B, los carruseles de fotos y los videos (que arranquen, que pausen). Teclado: tabular por toda la página y que el foco se vea. |
| D3 | Contenido y lectura | Que no aparezca nada interno (nombres de archivos, notas de proceso, «revisar», «pendiente»), contraste de texto, cortes raros a 360 px, que los tooltips de fuente se lean y no tapen el texto, y que la página cargue sin errores de consola. |

## Lo que ya está hecho de ese QA (sin gastar API)

Corrido el 30-nov sobre la página publicada:

- **132 enlaces internos, 0 rotos.** 5 externos, ninguno vacío ni en `http://`.
- **Filtros del Anexo A**: Todas 54 · Confirmado 33 · Verificado 15 · Parcial 5 · No verificable 1 (suma 54).
- **Buscador** presente con su placeholder.
- **Sin apuntes internos**: las coincidencias de «TODO», «revisar» e «interno» son texto legítimo («todo el ecosistema», «evita revisar el diseño», «mercado interno»).
- **Sin errores de JavaScript** en la carga.

Queda para los agentes de diseño lo que necesita ojos y manos: móvil real, teclado, videos,
carruseles y contraste medido.
