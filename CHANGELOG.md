# Cambios

## 2026-11-18 · Versión publicada con la ronda 1 de correcciones

32 reemplazos sobre `index.html` (26 puntos del cliente). Cambios de fondo:

- Antel: US$ 78M → **US$ 70M** (fuente oficial: Presidencia, 11-ago-2026) en los dos lugares.
- Conclusión: «Uruguay a 1,4 puntos de Brasil (67,0 pts)» → **«Uruguay (67,0 pts) a 1,4 puntos de Brasil (68,4 pts)»**.
- Talento (Anexo B): la comparación regional pasa a **Chile 66,75 / Uruguay 58,86 / Costa Rica 53,62**.
- Microsoft AI for Good Lab: US$ 800.000/año de la colaboración → **US$ 400.000 de inversión pública** + aporte de Microsoft sin monto.
- Convenio del Consejo de Europa: «compromiso vinculante» → **firma + la obligación nace con la ratificación**, no registrada a nov-2026.
- ASSE: «teleultrasonografía con 156 nodos» → **red de telemedicina** con 156 nodos (la teleultrasonografía son 3).
- BID: se reemplaza la agregación que no sumaba por **2.700M sector público + 1.500M BID Invest**.
- Infraestructura ILIA: «perdiendo el primer puesto» → **Brasil (71,43) pasó a liderar en 2025 y Uruguay quedó 2°**.
- Deloitte: el 25% se marca como **promedio global sin dato equivalente para Uruguay**.
- «0 proyectos de ley marco» → **«Sin proyecto ingresado (nov-2026)»**; «Pide reglas para la IA» → **«considera peligrosa la IA sin regulación»**.
- Ceibal: «se duplicó» → **12% → 25% entre los alumnos relevados (datos preliminares, una fuente)**.
- Psicología: «las notas se dispararon» → **proporción de «excelente» 11,9% → 48,3%**.
- Centros de datos: el «entran dos o tres más» pasa a **estimación de Bruno Gili**.
- Menores: «multiplica por seis» → «casi siete»; «(PIII)» fuera; «seis análisis» → siete; «primer sector» → único; ANII como socio implementador en todas las menciones; contador del Anexo A desglosado (Confirmado 23 · Validado 2ª ronda 10); +192% con su año; refrigeración «sin consumo de agua».

## 2026-11-18 · Ronda 2 de correcciones (residuos y contradicciones)

18 reemplazos que cierran lo que la ronda 1 había dejado a medias, más las contradicciones
que encontró la segunda auditoría (3 agentes, 50 hallazgos, corroborados uno por uno):

- **Anexo A, ficha de infraestructura**: «pierde el 1° regional» → **2° en ambas ediciones** (2024 Chile 67,19; 2025 Brasil 71,43). El cuerpo ya lo decía; la ficha no.
- **Convenio del Consejo de Europa**: «suscribió obligaciones internacionales» → **firmó el convenio; sin ratificación no hay obligación exigible** (2 lugares, incluida la Tensión 2 y el calco «legislación doméstica» → «nacional»).
- **Figura 1**: se elimina la justificación falsa «la última con desglose oficial» — el ILIA 2026 sí publica el desglose; lo que cambió es que pasó a tres dimensiones.
- **I+D**: «estancamiento» → **«una I+D que no superó el 0,71% del PIB de 2023»** (el último dato disponible).
- **«Cascada de conversión»** → **tres mediciones de poblaciones distintas**, no una tasa de conversión (contradecía el aviso del cuerpo).
- **Adopción empresarial**: «cerca de la mitad la usa» → **«la usaría, según la estimación del ILIA»** (no hay estadísticas oficiales; el propio informe lo estima).
- **Frase rota** «subió de 65,27 a 70,46 ; en 2025 Brasil…» → reescrita con paréntesis y «mientras que».
- **Anexo B.5**: el nivel 1 seguía en ~US$ 800K/año → **~US$ 400K de inversión pública**.
- **Rondas**: «US$ 57,6M» y «~US$ 11,3M» → **US$ 56,3M y US$ 10,0M** (la tabla publica metaBIX en ~1M).
- **I+D regional**: 0,56% → **0,31% del PIB (ILIA 2026)**.
- **Generación privada**: «40% de la generación nacional» → **«de la potencia instalada»** (MW no son GWh), en el texto y en el data-source.
- **Solaria**: «multiplica por seis» → **«casi siete»** (5.700/850 = 6,7).
- **Gobernanza**: «la única dimensión que mejora» → **«la que más mejora (+8,24); la infraestructura también sube (+5,19)»**.
- **BID**: se aclara que **el detalle de la ampliación no está publicado** (el desglose suma 4.200, no 5.000).

## 2026-11-18 · Tooltips de las tablas

El tooltip de fuente de las celdas aparecía **arriba** del dato y en la primera fila tapaba el título
de la tabla («Tabla 2. Rondas de inversión verificadas…»). En `.table-wrap` ahora se abre **debajo** de
la celda, alineado a su izquierda y con ancho máximo 300 px, así que el título queda libre y el globo
no se sale por el borde. Verificado en el navegador con hover real sobre la primera y la última celda.

## 2026-11-18 · Favicon

El isotipo de Solcre no se veía en pestañas con tema oscuro. Se reemplaza por el **mapa de Uruguay en
naranja (#FF6614) con fondo transparente**: `img/favicon-uruguay.svg` (silueta simplificada a 49
puntos, generada desde el contorno real del país), más `favicon-uruguay-32.png` y
`favicon-uruguay-180.png` para navegadores sin SVG y para el icono de iOS.

## 2026-11-18 · Limpieza del proceso interno y cinco datos

Se quita del sitio toda marca del trabajo interno y se corrigen cinco datos:

- **Fuera los 7 recuadros «Cómo se validó»** del Anexo B y las fuentes «s/d» (ahora «Elaboración propia»).
- **Fuera «Validado 2ª ronda», «N de 5 relevamientos», ✅, fechas de verificación y «NO VERIFICABLE»**: las 10 filas se suman a «Confirmado» (33) y el contador queda `Confirmado 33 · Verificado 15 · Parcial 5 · No verificable 1`.
- Se reescribe el párrafo de método del Anexo B y se borra la referencia «Solcre (2026a)» (la 2026b pasa a 2026).
- **30 notas al pasar el mouse** limpiadas una por una; «CONFIRMADO» → «Confirmado», «La re-verificación web» → «Otras fuentes», «Sección 3.x» → «capítulo 2.x».
- **Datos**: «meta oficial del 1%» → **meta histórica**; Mordecki **renunció** (no fue destituido); en la Cumbre de BRICS **Uruguay asistió como invitado**; el Convenio del Consejo de Europa **será vinculante cuando se ratifique**.

Control final sobre lo publicado: las 15 cadenas prohibidas dan 0.
Prueba: `bash tools/verificar.sh` y el control de cadenas del script `correcciones-sitio.py`.
Pendiente: regenerar el PDF (vive fuera de este repo, en la máquina de trabajo).

## 2026-11-18 · Filtros y buscador de la matriz (Anexo A)

Los cinco botones de estado y el buscador no hacían nada: no había ningún manejador en el JS.
Se agrega un script que filtra las 54 fichas por `data-estado` y por texto, sincroniza
`aria-pressed` y la clase `.activo`, y muestra «No hay afirmaciones que coincidan» cuando no queda
ninguna. El buscador además pasa a 340 px (antes 211) para que el texto de ayuda no se corte.
Verificado en el navegador: Confirmado 33 · Verificado 15 · Parcial 5 · No verificable 1 · Todas 54,
y buscar «dLocal» deja 1.

## 2026-11-18 · Tooltip único para toda la página

Los 76 elementos con `data-source` dibujaban su propio globo con `::after`. Eso producía dos problemas:
tapaba el contenido de arriba (el título de la Tabla 2 y el título del bloque B.1) y generaba hasta
103 px de scroll horizontal. Se reemplaza por **un solo globo flotante** (`.tip-src`, `position:fixed`)
que posiciona un script:

- se abre **arriba** del elemento si hay lugar y **abajo** si no;
- se aparta del **bloque que contiene la cita** (título, párrafo, celda), no sólo del span, así que
  nunca tapa el texto;
- se limita al ancho de la pantalla (8 px de margen) y, en ≤640 px, va fijo abajo como antes;
- escucha hover y foco (teclado) y se reubica al scrollear o redimensionar.

Verificado en el navegador: sin solapamiento con el elemento **ni con su bloque** en el título de B.1,
en un párrafo y en una celda de la Tabla 2; scroll horizontal **0**.

## 2026-11-18 · Recorrido de usuario y enlaces

Prueba de la página como la usa un visitante:

- **132 enlaces internos** (anclas): todos con destino existente. **0 rotos.**
- Archivos internos (favicons, póster, PDF): todos 200.
- **7 enlaces externos**: doi.org, El Observador, gub.uy y solcre.com/es responden 200; los dos
  `preconnect` a Google Fonts son de origen, no enlaces navegables.
- Botón «Leer el informe»: scrollea (0 → 4012 px). Menú de capítulos: abre y cierra.
  Índice: navega. Rail: 9 ítems, todos con destino. Anexos A/B/C: abren y cierran por separado.
- Filtros: 33/15/5/1/54. Buscador: filtra y avisa cuando no hay resultados.
- PDF: 200, `application/pdf`, 6,28 MB, `target=_blank` con `rel=noopener`.
- **Copiar el correo**: si el navegador bloquea el portapapeles, ahora dice «Copiá con ⌘C / Ctrl+C»
  en vez de no dar ninguna señal.
