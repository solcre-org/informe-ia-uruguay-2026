# Tramo 4 local — Anexo A (matriz) y Anexo B (citas), sin LLM

Corrida del 30-nov-2026 con `tramo4_local.py` y una segunda pasada de búsqueda por
secuencia de seis palabras. Reemplaza al subagente del tramo 4, que murió con HTTP 402
(saldo de la API en US$ 0,02).

## Anexo A — matriz de evidencia

- **54 filas** con estado, igual que las 54 afirmaciones del anexo.
- **33 marcadas CONFIRMADO.**
- **9 de esas 33 declaran una sola fuente** en la columna FUENTE PRINCIPAL, cuando la
  leyenda de la p. 30 define «Confirmado = al menos dos fuentes independientes». Son:

| Pág. | Fila | Fuente declarada |
|---|---|---|
| 31 | Estrategia Nacional de IA 2024-2030 | (AGESIC, 2024); gub.uy |
| 31 | Decreto 276/2025: sandboxes | 3/5 fuentes (Poder Ejecutivo, 2025) |
| 31 | Sin ley marco de IA en la agenda | Presidencia / Uruguay Innova (2026) |
| 32 | dLocal: US$ 1.094M de ingresos 2025 | Earnings 4Q25 (PDF oficial) |
| 32 | Google: data center en Canelones | ambiente.gub.uy + prensa |
| 32 | Deepfakes: ~4.000 anuncios ene-jul | (Revelum, 2026) |
| 32 | UdelaR (FCS): 20% de uso frecuente | FCS-UdelaR (UdelaR-FCS, 2026) |
| 32 | ASSE: red de telemedicina, 156 nodos | Presidencia (gub.uy) |
| 32 | Tryolabs se asocia con Google Cloud | Tryolabs Newsroom |

El verificador externo hablaba de **15** filas; el conteo automático da **9**. La diferencia
es de criterio —cuánto pesa «ambiente.gub.uy + prensa» o «Presidencia/Uruguay Innova» como
dos fuentes independientes—, así que hay que resolverlo fila por fila antes de corregir la
leyenda o las etiquetas. Lo que está fuera de discusión es el caso de dLocal, Revelum y
UdelaR-FCS: una sola fuente, y en el caso de UdelaR la fuente es la que produjo el dato.

## Anexo B — citas entre comillas

- **50 citas** entre comillas en las páginas 36-45.
- **46 aparecen literalmente** en las fuentes locales (ILIA 2024/2025/2026, GIRAI, Factum,
  PwC), verificadas por secuencia de seis palabras.
- **4 no aparecen**, y están todas marcadas **INFERIDO**: «La complacencia del top-3»,
  «La adopción individual precede naturalmente a la empresarial», «Fundar para vender a un
  jugador global es el camino natural» y el fenómeno del aula de la p. 44. Son modelos
  mentales que el informe presenta como creencias a desmontar, no como citas de fuente:
  **no son hallazgos**.
- **La única TEXTUAL que no es literal** es la de la p. 38: «las estrategias nacionales
  carecen de presupuesto, implementación y evaluación, declaraciones sin acción». El ILIA
  2025 (línea 10114) dice: «se corre el riesgo de que estos documentos se conviertan en
  visiones declarativas con escasa vinculación presupuestaria, sin indicadores de impacto ni
  mecanismos de evaluación». Cambia el modo (riesgo → carencia) y el sujeto (los documentos
  → las estrategias).

## Pendiente de este tramo

- Resolver a mano las 9 (o 15) filas CONFIRMADO con una sola fuente: decidir si se agrega la
  segunda fuente o se cambia la etiqueta a «Verificado».
- La cita de la coordinadora del curso (p. 44), marcada INFERIDO pero atribuida a una
  declaración: la versión publicada sería «los resultados no se corresponden con las
  tendencias anteriores». Requiere abrir la nota de prensa; no está en las fuentes locales.
