# Auditoría de datos — «Inteligencia Artificial en Uruguay 2026» (Solcre, 2ª edición)

Fecha: 17-nov-2026 · Auditado: `informe-ia-uruguay-2026.pdf` (56 pág.) y la versión web publicada
(`/informe-ia-2026/`) · Texto extraído: `/root/auditoria-informe-ia/informe.txt`

## Cómo se hizo (y qué falló)

Se lanzó un grupo de 5 agentes para verificar por bloques (posicionamiento regional, marco
institucional, ecosistema, infraestructura, talento/percepción). **Los 5 murieron al arrancar** con
HTTP 401: heredaron el provider de la sesión (opencode-go, key …JCLt) en vez de
`delegation.provider: deepseek` que está en `config.yaml`. No hicieron una sola búsqueda y no
dejaron archivos `hallazgos-A*.json`.

La verificación se hizo entonces desde esta sesión, **contra los documentos primarios descargados**
(no contra prensa): ILIA 2024, ILIA 2025, ILIA 2026 (PDF CEPAL), GIRAI 2026 (arXiv), informe Factum
2025, earnings dLocal 4Q25, gub.uy y ANII/uypress. El buscador web del entorno está degradado:
devuelve resultados basura (pornografía, ajedrez, series) para casi cualquier consulta con marcas, y
sólo responde con consultas de 2-4 palabras. Eso limitó la cobertura: **todo lo que no está marcado
como verificado acá quedó sin verificar, no «validado por omisión».**

---

## 1. Errores de dato (el informe dice algo que la fuente contradice)

### E-1 · Talento regional: Chile y Brasil intercambiados — SEVERIDAD ALTA
- **Informe** (Anexo B, N2): «Uruguay mantiene el 2° lugar regional en talento (**Brasil 66,75**; Costa Rica 53,62; **Chile 46,29**)».
- **Fuente** (ILIA 2025, PDF oficial, p. 40): «El país con mayor puntaje es **Chile (66,75)**, seguido por Uruguay (58,86) y Costa Rica (53,62). A estos se suman **Colombia (46,29)**, Argentina (40,59), Perú (39,22) y México (37,67)».
- **Qué está mal**: 66,75 es de Chile (1°) y 46,29 es de Colombia. Brasil no aparece en el grupo de talento que supera el promedio regional. El sentido de la frase («2° lugar, deterioro absoluto con sostenimiento relativo») se sostiene, pero la evidencia que la respalda está mal atribuida.
- **Corrección**: «Uruguay mantiene el 2° lugar regional en talento (Chile 66,75; Uruguay 58,86; Costa Rica 53,62)».

### E-2 · Gobernanza 2025: Chile y Brasil intercambiados — SEVERIDAD ALTA
- **Informe** (Cap. 5, Conclusión): «Brasil alcanza **92,9** puntos en esa dimensión y Chile **83,2**, frente a los 77,67 de Uruguay».
- **Fuente** (ILIA 2025, Gráfico 78 «Puntaje dimensión: Gobernanza»): **Chile 92,88**, **Brasil 83,24**, y 77,67 tercero (Uruguay).
- **Corrección**: «Chile alcanza 92,9 puntos en esa dimensión y Brasil 83,2, frente a los 77,67 de Uruguay».
- Nota menor: el Anexo A cita el «Gráfico 78 (p.157)»; en el PDF el gráfico es de la p. 156 y el índice lo registra como 156.

### E-3 · Antel: US$ 70M y US$ 78M para el mismo data center — SEVERIDAD ALTA
- **70M** en: cuerpo 2.7, matriz del Anexo A, Anexo B.5 (N1) y cierre del B.5 («Antel US$ 70M VALIDADOS»); también en la web.
- **78M** en: cuerpo 2.7 («Sin contar al BID… Google ~US$ 850M; Antel US$ 78M»), afirmación central del B.5 y dos pasajes de la web.
- **Fuente oficial** (Presidencia, gub.uy, 11-ago-2026): «**Antel invertirá 70 millones de dólares** para construir centro de datos de inteligencia artificial en Canelones».
- **Corrección**: 70M en todas las menciones; 78M es el error.

### E-4 · «US$ 6.550M» de la web no cierra con sus propias partes — SEVERIDAD ALTA
- La portada web rotula «Data centers anunciados **US$ 6.550M**». Ese número es exactamente Google 850 + Solaria 5.700: **excluye a Antel**.
- El resumen del PDF dice «más de US$ 6.500 millones» **incluyendo** Antel (850 + 5.700 + 70 = **6.620**).
- **Corrección**: usar 6.620 (o «más de US$ 6.600 millones») y que web y PDF cuenten lo mismo.

### E-5 · Conclusión atribuye 67,0 pts a Brasil — SEVERIDAD MEDIA
- **Informe**: «con Uruguay a 1,4 puntos de **Brasil (67,0 pts)**».
- **Fuente** (ILIA 2026, PDF CEPAL): Uruguay 67,0; **Brasil 68,4**.
- **Corrección**: «…a 1,4 puntos de Brasil (68,4 pts)», o mover el paréntesis: «(Uruguay 67,0)».

### E-6 · Urucap: «>US$ 43M — CONFIRMADO» con una referencia que dice 23M — SEVERIDAD ALTA
- Matriz del Anexo A: «Urucap: >US$ 43M acumulados 2025-2026 — **CONFIRMADO** — El Observador + Ámbito».
- La referencia del propio informe (El Observador, 2026d) se titula «**Más de US$ 23 millones**: la cifra que invirtieron en lo que va del año los socios de Urucap». El Anexo B.5 además admite «desglose discrepante entre El Observador y Ámbito».
- **Corrección**: bajar el estado a PARCIALMENTE CONFIRMADO y declarar el rango (23M publicado vs 43M acumulado) con qué incluye cada uno.

### E-7 · Rondas: «más de US$ 56M» en el PDF, «US$ 54,8M» en la web — SEVERIDAD MEDIA
- PDF (2.3): «Nueve rondas verificadas por un total de más de US$ 56M».
- Web: «Sin ella, las rondas suman unos US$ 54,8 millones».
- **Corrección**: fijar qué ronda entra y qué ronda no, y usar la misma cifra en ambos soportes.

### E-8 · Zapia: la ronda de mar-2026 tiene tres cifras públicas — SEVERIDAD MEDIA
- Prosus (comunicado): «Zapia raises **$7M** seed extension». LatamList: «$7.25M». Forbes Uruguay: «US$ **7,5** millones».
- El informe usa el acumulado (US$ 19,3M) y no fija la cifra de esa ronda, lo que evita el problema, pero la tabla de rondas suma sobre datos que no son unánimes.
- **Corrección**: anotar el rango 7–7,5M y decir que la cifra del comunicado es 7M.

### E-9 · Cargo de Descoins: «chief AI officer» — SEVERIDAD BAJA
- **Fuente** (Qubika, 12-ago-2026, Austin): «Alan Descoins … **asume el liderazgo de la estrategia de IA**». No lo nombra chief AI officer.
- **Corrección**: usar la fórmula de la fuente.

### E-10 · Dato que sólo existe en la web: Microsoft AI for Good Lab US$ 800.000/año — SEVERIDAD MEDIA
- La landing afirma «US$ 800.000/año de inversión público-privada». No está en el PDF ni en la matriz: o falta declarar su fuente, o es un dato sin validar en la versión pública.

---

## 2. Datos que verifiqué y están bien (para que no se toquen)

| Dato del informe | Fuente primaria | Veredicto |
|---|---|---|
| ILIA 2026: Uruguay 67,0; Chile 71,4; Brasil 68,4; 20 países; «pioneros» >60 | PDF CEPAL LC/TS.2026/97, Gráfico 1 + CENIA 20-oct-2026 | CONFIRMADO |
| Gobernanza Uruguay 2026: 79,4 | mismo PDF (Uruguay: 67,0 / 61,0 / 65,1 / **79,4**) | CONFIRMADO (el informe lo tenía «parcial») |
| Infraestructura Uruguay 2026: 67,5 (Brasil 72,2; Chile 64,5) | mismo PDF, subdimensión infraestructura | CONFIRMADO (el informe lo tenía «parcial») |
| «126 subindicadores» en la edición 2026 | mismo PDF: «amplía la medición a 126 subindicadores, 27 de ellos nuevos» | CONFIRMADO |
| ≈50% de las grandes empresas usa IA; regional 27,6%; lidera en los tres tamaños | mismo PDF: «el país con una mayor adopción en este tramo es Uruguay … (49,8%)»; «Uruguay, Chile y Brasil lideran la adopción en los tres segmentos» | CONFIRMADO |
| ILIA 2025: 62,32; Chile 70,56; Brasil 67,39 | PDF ILIA 2025 | CONFIRMADO |
| Gobernanza 69,43 → 77,67 | ILIA 2024 (ficha Uruguay: gobernanza 35,19 → 69,43) + ILIA 2025 Gráfico 78 (77,67) | CONFIRMADO |
| Infraestructura 65,27 → 70,46 y pérdida del 1° regional (Brasil 71,43) | ILIA 2024 (58,59 → 65,27) + ILIA 2025 | CONFIRMADO |
| Talento 62,11 → 58,86 | ILIA 2024 (52,1 → 62,11) + ILIA 2025 (58,86, 2° regional) | CONFIRMADO |
| Total ILIA 2024 = 64,98 (y 54,99 en 2023) | ILIA 2024, ficha Uruguay | CONFIRMADO |
| GIRAI 2026: Uruguay 22°, 56,99 | PDF GIRAI 2026 (tabla: «22 Uruguay Central 56,99») | CONFIRMADO |
| 77% cree que la IA es peligrosa sin regulación; 900 casos | Informe FACTUM «Monitor Social IA 2025» (factum.uy): «8 de cada 10 … creen que la IA puede ser peligrosa sin regulación», 77%, 900 casos | CONFIRMADO |
| 0,71% del PBI en I+D (US$ 548M) | ANII (informe 2023, publicado mar-2025) difundido por Uypress 15-nov-2025 | CONFIRMADO |
| dLocal: US$ 1.094M de ingresos 2025, +47% | dLocal 4Q25 Earnings (PDF oficial): Revenue 1.093,6M, +47% YoY | CONFIRMADO |
| Tryolabs adquirida por Qubika el 12-ago-2026 | Qubika press room, Austin, 12-ago-2026 | CONFIRMADO |
| Descoins en TIME100 AI 2025 | Qubika press room (lo menciona) | CONFIRMADO |
| Antel US$ 70M (11-ago-2026) | Presidencia (gub.uy) | CONFIRMADO |

---

## 3. Problemas de método (no son cifras falsas: son estados de validación inflados)

- **M-1 · «CONFIRMADO» con una sola fuente primaria + su propia cobertura.** El Anexo A define CONFIRMADO = «al menos dos fuentes independientes». Para Factum 77%, Ceibal (12→25%), FCS-UdelaR (20%) y Psicología (11,9→48,3%) las «dos fuentes» son el estudio y notas de prensa que reproducen ese estudio. No son independientes. Corresponde PARCIALMENTE CONFIRMADO o renombrar el criterio.
- **M-2 · Dos estados demasiado conservadores.** Gobernanza 79,4 e infraestructura 67,5 figuran como PARCIALMENTE CONFIRMADO («una sola fuente, la diaria») cuando están en el PDF oficial del ILIA 2026. Se pueden subir a CONFIRMADO citando el PDF.
- **M-3 · Comparaciones entre poblaciones distintas.** 22,5% (población, Microsoft) y 6% (CEOs, PwC) conviven en «El informe en siete cifras». El texto lo advierte en el gráfico, pero el resumen los pone al mismo nivel y se leen como la misma magnitud.
- **M-4 · Dato de I+D con año viejo.** El 0,71% es 2023 y aparece sin año en el resumen («destina el 0,71% de lo que produce»). Correcto, pero conviene fecharlo en el titular.
- **M-5 · «No verificable» bien manejado.** Instituto Cuesta Duarte (600.000 empleos) está marcado NO VERIFICABLE y fuera del cuerpo: eso está bien hecho y conviene mantenerlo así.

---

## 4. Lo que quedó SIN verificar (no es que esté mal: no lo pude comprobar)

Estos datos dependen de fuentes que no pude abrir con el instrumento disponible (buscador degradado, muros de pago, PDF detrás de formulario). Van como pendientes, no como hallazgos:

- **GARI 2025**: 55° global y 58,47 pts; la «doble versión» (52°/56,77 de dic-2025 vs 55°/58,47 de ene-2026) y el 62,21/puesto 47 de 2024. El reporte está detrás de un formulario de descarga.
- PwC Uruguay 2026 (6% facturó con IA / 30% global / 19% redujo costos) y PwC Global Workforce 2025 (49.843 encuestados).
- Microsoft AI Economy Index (22,5% de población; 1° de Sudamérica).
- Nómade (69,6% apoya regulación por ley) y CEPE/UTDT/Fundar (41,8% usa IA generativa).
- Ceibal 2025 (12% → 25%; ~60% para algo) y Ceibal 2026 (tres de cada cuatro docentes).
- FCS-UdelaR (20% uso frecuente; brecha 41% vs 4%) y Psicología (11,9% → 48,3%).
- Revelum (~4.000 anuncios; 33 → 1.244/mes; 38×).
- ASSE (156 nodos; meta 200 en 2026) y LATU/Latitud/URUPOV (97% como meta declarada).
- Data centers: Google ~US$ 850M, Solaria US$ 5.700M, generación privada ~2.000 MW (~40%), plan de 1,6 GW, «dos o tres centros de datos más».
- Marco institucional: Estrategia Nacional 2024-2030, Convenio del Consejo de Europa, Decreto 276/2025, CENDIA (BID US$ 30M, UR-L1208; partida US$ 10M), Instituto Vidart, tres llamados, ley de deepfakes.
- Rondas: Strike 13,5M, Infinia 13,5M, hiSofi 1M, Arkimedes 2M, Horizon AI 3,5M, Foliume 1M (908.525 €), Roma AI 1,2M.

---

## 5. Prioridad de arreglo

1. **E-3 (Antel 70/78)** y **E-4 (6.550M)**: son cifras que se contradicen dentro del mismo documento y en la portada web. Un lector atento lo ve en dos clics.
2. **E-1 y E-2 (Chile/Brasil)**: el informe invierte los países en dos pasajes; es el tipo de error que un revisor del ILIA detecta de inmediato.
3. **E-6 (Urucap)**: un «CONFIRMADO» que la propia referencia desmiente.
4. **E-5, E-7, E-8, E-9**: redacción y consistencia entre PDF y web.
5. **M-1 y M-2**: reclasificar estados de validación (sube la credibilidad sin cambiar una coma de los datos).

## 6. Evidencia en disco

- `informe.txt`, `texto-landing.txt`, `anexoA-matriz.txt` — texto auditado.
- `fuentes/ilia2024.pdf|.txt`, `fuentes/ilia2025.pdf|.txt`, `fuentes/ilia2026.pdf|.txt` (CEPAL LC/TS.2026/97), `fuentes/girai.pdf|.txt`, `fuentes/factum-ia.pdf|.txt`, `fuentes/dlocal-4q25.pdf|.txt`.
- `hallazgos-coordinador.md` — hallazgos de consistencia interna (C-1…C-8).
