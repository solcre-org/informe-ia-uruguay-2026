#!/usr/bin/env python3
"""Genera la landing de cambios del informe IA Uruguay 2026.

Una página autocontenida con cada cambio aplicado: qué decía, qué dice, por qué y con qué fuente.
Más lo que se evaluó y se rechazó, con el motivo, y lo que quedó sin verificar.

Uso: python3 build.py [carpeta_salida]
"""
import html
import json
import os
import sys

SALIDA = sys.argv[1] if len(sys.argv) > 1 else "/root/caddy/data/informe-ia-2026/cambios"

# tipo: dato | redaccion | interfaz | etiqueta
CAMBIOS = [
    # ---------- datos ----------
    ("dato", "2.1", "El ILIA pasó de cuatro dimensiones a tres",
     "pasó a tres dimensiones en lugar de cuatro",
     "amplió la medición a 126 subindicadores",
     "El ILIA tuvo tres dimensiones en 2024, 2025 y 2026. La edición 2024 no cambió el número de dimensiones: sumó subindicadores.",
     "ILIA 2024, p. 44 (l.311); ILIA 2025 (l.651); ILIA 2026 (l.725)", "ronda 2"),
    ("dato", "2.1", "El 67,5 no es una dimensión",
     "infraestructura tecnológica: 67,5 frente al promedio regional",
     "factores habilitantes 61,0 (67,5 corresponde a la subdimensión de infraestructura)",
     "67,5 es una subdimensión; la dimensión que la contiene mide 61,0. Publicarlo como dimensión inflaba la comparación.",
     "Tabla oficial ILIA 2026 (l.776); desglose de subdimensiones (l.1650)", "ronda 3"),
    ("dato", "2.3", "Infinia no es una ronda de IA",
     "nueve rondas por US$ 56 millones",
     "ocho rondas por US$ 42 millones",
     "El producto de Infinia es infraestructura financiera, no inteligencia artificial. La propia Tabla 2 la rotulaba «Infraestructura bancaria».",
     "Comunicado de Infinia (9-jul-2026); FinTech Global", "decisión editorial"),
    ("dato", "2.3", "Los inversores estaban cruzados",
     "FinTech Collective, Bain Capital, Y Combinator",
     "Prosus Ventures, FinTech Collective, NXTP Ventures",
     "Bain y Y Combinator invirtieron en Infinia, que salió de la tabla. Se estaban atribuyendo a la ronda de Zapia.",
     "Tabla 2 del propio informe, cruzada contra el comunicado de Prosus", "ronda 2"),
    ("dato", "2.3", "Los porcentajes de Advice no existen",
     "+192% en 2024 y +174% en 2025 de demanda de perfiles de IA",
     "se eliminan",
     "Ninguno de los dos porcentajes figura en las ediciones del Monitor Laboral TI. La fuente muestra un crecimiento de 12,7% en IA, no un enfriamiento.",
     "Monitor Laboral TI, CUTI (jul-2026)", "ronda 4"),
    ("dato", "2.4", "GanaderIA no fue en Uruguay ni fue una validación",
     "validada por Bunge en la Expo Rural 2026",
     "se presentó en el panel que encabezó Bunge en la 138.ª Exposición Rural de Palermo",
     "El hecho ocurrió en Argentina. Llamarlo «validación» en la Expo Rural uruguaya le daba un respaldo que no tuvo.",
     "Programa Validagro, Bunge", "ronda 4"),
    ("dato", "2.5", "El alcance de la encuesta de Ceibal",
     "entre adolescentes",
     "entre alumnos de sexto de primaria y el último año de bachillerato",
     "La población relevada es más amplia que «adolescentes»: incluye a niños de primaria.",
     "Ceibal (2025), difundido por El Observador (25-jun-2025)", "iteración 1"),
    ("dato", "2.7", "El contrato de 64 MW no existe",
     "Google contrató con UTE un suministro de 64 MW",
     "acordó un consumo máximo de 420 GWh/año",
     "64 MW es el resultado de dividir 560 GWh entre las horas del año. No hay ningún contrato de 64 MW: es una cuenta, no un documento.",
     "Informe técnico de la Dirección Nacional de Ambiente", "ronda 4"),
    ("dato", "2.7", "Los 8 millones de Pando no son el data center",
     "Antel opera el data center de Pando (US$ 8 millones)",
     "sumó allí infraestructura de IA por US$ 8 millones",
     "Los 8 millones corresponden al equipamiento de IA, no al costo del data center.",
     "Presidencia (feb-2026)", "ronda 4"),
    ("dato", "2.7", "Los 250 empleos son de obra",
     "250 empleos directos",
     "unos 250 empleos durante la construcción",
     "Son puestos de construcción; los permanentes rondan los 60.",
     "gub.uy (11-ago-2026)", "ronda 4"),
    ("dato", "2.7", "Las fases de Solaria estaban mal mapeadas",
     "primera fase de 200 MW en Canelones y una segunda en San José",
     "200 MW en Canelones y 300 en San José, más 350 MW solares",
     "La distribución por departamento y la potencia solar estaban invertidas respecto del anuncio.",
     "Infobae (14-oct-2026); MercoPress (16-oct-2026)", "ronda 4"),
    ("dato", "2.7", "La Estrategia País del BID no se suma",
     "a lo que se agrega la Estrategia País del BID",
     "es el programa de desembolsos del propio banco: no enmarca ni se suma a esa inversión",
     "Sumarla al total de anuncios insinuaba US$ 11.500 millones de inversión que no existen: es el marco de desembolsos del propio préstamo.",
     "Comunicado del BID (ago-2026)", "ronda 4"),
    ("dato", "2.8", "La pregunta de Nómade no era por ley",
     "69,6% respalda una regulación por ley",
     "69,6% respalda regularla con leyes u otras normativas",
     "La encuesta ofrecía «leyes u otras normativas». Atribuirle solo la opción «ley» endurecía el resultado.",
     "Nómade (ago-2025)", "ronda 4"),
    ("dato", "Conclusión", "El GIRAI: baja de puesto, sube de puntaje",
     "Brasil alcanza 92,9 puntos en esa dimensión y Chile 83,2",
     "se quitan las cifras; queda el puntaje uruguayo de 77,67",
     "Las dos cifras no figuran en la matriz de evidencia y la de Brasil no aparece en el PDF del ILIA 2025.",
     "ILIA 2025, Gráfico 78", "iteración 3"),
    ("dato", "Anexo A", "Etiquetas que prometían más de lo que había",
     "diez filas marcadas «Confirmado» con una sola fuente",
     "pasan a «Verificado»: contrastado contra fuente primaria",
     "La leyenda del Anexo A define «Confirmado» como «al menos dos fuentes independientes». Diez filas no lo cumplían.",
     "Leyenda del Anexo A, cotejada fila por fila", "iteración 7"),
    ("dato", "Anexo A", "Citas que decían TEXTUAL sin serlo",
     "seis citas marcadas «TEXTUAL» sobre paráfrasis",
     "pasan a «INFERIDO»",
     "«TEXTUAL» afirma que la frase está copiada del documento. En seis casos era una deducción del equipo.",
     "Cotejo contra los PDF de origen", "ronda 3"),
    ("dato", "Anexo B.4", "Tres versiones del mismo préstamo",
     "CCLIP del BID de US$ 300M, primer tramo de US$ 30M, préstamo de US$ 20M",
     "el préstamo del BID para el CENDIA, de US$ 10 millones, ejecutado por la ANII",
     "El informe tenía tres descripciones distintas del mismo financiamiento. La fuente dice: «recibimos un préstamo del BID por un total de US$ 10 millones, ejecutado a través de la ANII, con un plazo de cuatro años y medio».",
     "Forbes Uruguay (2-nov-2026), declaraciones de Garagorry", "iteraciones 4 y 5"),
    ("dato", "Anexo C", "Las remuneraciones del CENDIA",
     "$65.800 y $183.600",
     "$65.799 y $183.000",
     "Las cifras exactas del llamado son otras; el redondeo cambiaba el salario publicado.",
     "El Observador (1-oct-2026)", "ronda 4"),
    ("dato", "Anexo C", "El CV de Di Martino",
     "doctorado en aprendizaje automático entre Uruguay y Francia; docente de la Udelar",
     "doctorado en ingeniería y procesamiento de señales en la Udelar; hoy es profesor titular en la Universidad Católica",
     "Su propio CV dice otra cosa. Además, ya no es docente de la Udelar.",
     "matiasdm.github.io (CV del propio Di Martino)", "ronda 3"),
    ("dato", "Glosario", "El nombre de la SENCI",
     "Secretaría Nacional de Ciencia",
     "Secretaría Nacional de Ciencia y Valorización del Conocimiento",
     "Es el nombre oficial del organismo.",
     "gub.uy", "ronda 3"),
    ("dato", "Glosario", "El nombre de la UTE",
     "UTE: Usinas y Trasmisiones Eléctricas",
     "Administración Nacional de Usinas y Trasmisiones Eléctricas",
     "El nombre oficial incluye «Administración Nacional».",
     "UTE", "ronda 3"),
    ("dato", "Referencias", "La fuente de Ceibal daba 404",
     "enlace a ceibal.edu.uy",
     "nota de la diaria (12-may-2026)",
     "El dominio de Ceibal no sirve páginas de article; el enlace no abría.",
     "diaria / ANEP", "ronda 4"),

    # ---------- etiquetas y consistencia ----------
    ("etiqueta", "Anexo A", "Cuesta Duarte: de Confirmado a No verificable",
     "Confirmado",
     "No verificable",
     "Ninguna fuente primaria publica las cifras que se le atribuyen al instituto.",
     "Búsqueda en el sitio del Instituto Cuesta Duarte", "ronda 3"),
    ("etiqueta", "Anexo B.7", "Una etiqueta fuera de su propio esquema",
     "PARCIALMENTE CONFIRMADO",
     "TEXTUAL, con la nota de datos preliminares en el texto",
     "El Anexo B declara usar TEXTUAL e INFERIDO. Había una sola etiqueta de otro sistema en 120 bloques.",
     "Esquema declarado al inicio del Anexo B", "iteración 6"),
    ("etiqueta", "Portada · En cifras", "El contador de fuentes",
     "70 en el índice y 71 en la tarjeta de la sección",
     "70 en los dos",
     "La bibliografía tiene 70 entradas. El número y la palabra estaban en etiquetas distintas, así que una búsqueda de texto no lo detectaba.",
     "Conteo de las 70 entradas de #referencias", "iteración 7"),
    ("etiqueta", "2.1", "Dos cifras de adopción sin explicar la diferencia",
     "22,5% (Microsoft) en el cuerpo y 41,8% (CEPE/UTDT) en la matriz",
     "la matriz aclara que son metodología y muestra distintas",
     "Un lector atento encuentra las dos cifras y no hay nada que explique por qué difieren tanto.",
     "Microsoft AI Economy Index 2S-2025; CEPE/UTDT/Fundar ago-sep 2025", "iteración 4"),

    # ---------- redacción ----------
    ("redaccion", "Cap. 4", "El informe se defendía de más",
     "Un diagnóstico vale poco cuando no hay forma de comprobar después si era correcto. […] Ninguna de las siete depende de que este informe acierte.",
     "La lista siguiente propone siete señales concretas, con la fuente que las publicará en cada caso.  ·  (la primera versión del cambio agregaba «fuentes identificables y una periodicidad conocida»; se quitó después, en la iteración 6, porque repetía la idea del párrafo siguiente)",
     "Se conserva el dato útil y se va el tono de defensa. La frase sobre las fuentes se probó y se retiró: el registro queda actualizado con lo que efectivamente se publicó.",
     "—", "ronda 3"),
    ("redaccion", "Anexo B", "Una validación que el informe no tiene",
     "Que siete análisis converjan en el mismo diagnóstico indica que el patrón está en los datos y no en la redacción de un pasaje",
     "se elimina la frase",
     "Los siete análisis salen de los mismos datos: no son independientes, así que no prueban nada sobre la redacción.",
     "—", "ronda 3"),
    ("redaccion", "Anexo B", "«dimensiones independientes»",
     "La repetición de ese patrón en dimensiones independientes",
     "en dimensiones distintas (índices, inversión, adopción, legislación)",
     "No son independientes entre sí; decir «distintas» es exacto y no promete más.",
     "—", "ronda 3"),
    ("redaccion", "Sobre este informe", "Una promesa que solo se cumple en un anexo",
     "cada inferencia está marcada como tal",
     "la separación entre datos e interpretación se detalla en el Anexo B",
     "En el cuerpo hay inferencias sin marcar. La frase prometía algo que el informe no hace en todas partes.",
     "—", "ronda 3"),
    ("redaccion", "2.5", "Negación retórica",
     "No es que falte demanda de IA: es que el mercado tecnológico dejó de crecer como un bloque",
     "La demanda se partió en dos: la de IA sigue subiendo mientras el resto del sector se enfría",
     "La fórmula «no es X: es Y» arma una idea falsa para darla vuelta. Se afirma directamente.",
     "—", "ronda 3"),
    ("redaccion", "2.7", "Negación retórica",
     "no es un recurso ilimitado que el país pueda seguir ofreciendo indefinidamente: es un stock finito",
     "Cada data center consume una parte de esa energía barata y limpia, que es finita, y todavía no hay un criterio público para repartirla",
     "Mismo caso: describe el hecho en vez de corregir una idea que nadie planteó.",
     "—", "ronda 3"),
    ("redaccion", "Conclusión", "«La única buena noticia que este informe puede ofrecer»",
     "esa es probablemente la única buena noticia que este informe puede ofrecer con evidencia",
     "Ninguna de las tres decisiones es irreversible todavía.",
     "El informe no debería calificar su propio aporte.",
     "—", "iteración 2"),
    ("redaccion", "Varias", "Muletillas de divulgación",
     "«conviene» (6 veces), «vale la pena», «merecen mención particular»",
     "se eliminan o se reescriben",
     "Son fórmulas que señalan importancia en lugar de mostrarla.",
     "—", "ronda 3"),
    ("redaccion", "Anexo A", "Notas de edición visibles al lector",
     "La versión anterior presentaba… (dos notas)",
     "se eliminan",
     "Son apuntes del equipo, no información del informe.",
     "—", "ronda 3"),
    ("redaccion", "Varias", "El informe hablando de su propio proceso",
     "Este estudio no encontró… / No encontramos información pública sobre…",
     "Hasta esa fecha no se registraba… / No había información pública disponible sobre…",
     "El sujeto es el estado de la evidencia, no el equipo que la buscó.",
     "—", "iteración 6"),
    ("redaccion", "2.1", "Serie mal atribuida (error introducido por una corrección)",
     "Uruguay pasa de 64,98 puntos en 2025 a 62,32 y a 67,0",
     "pasa de 64,98 puntos en 2024 a 62,32 en 2025 y a 67,0 en 2026",
     "La corrección de la iteración anterior movió el año del puntaje. La serie del ILIA es 54,99 (2023) → 64,98 (2024) → 62,32 (2025) → 67,0 (2026).",
     "ILIA 2024, tabla de evolución", "iteración 8"),
    ("redaccion", "Conclusión", "Un dato retirado que volvía por la redacción (error introducido por una corrección)",
     "Brasil, que aventajaba en gobernanza e infraestructura",
     "Brasil, que en 2025 pasó a liderar la subdimensión de infraestructura con 71,43",
     "El 92,9 de Brasil en gobernanza se había retirado por no figurar en la matriz, y la reescritura lo reintrodujo como afirmación.",
     "ILIA 2025: «Brasil, con 71,43, pasó a liderar la subdimensión»", "iteración 8"),

    # ---------- interfaz ----------
    ("interfaz", "Anexo B", "Las pestañas N1-N4 no funcionaban",
     "veintiocho paneles se mostraban a la vez",
     "un panel por vez",
     "La regla `.nivel{display:grid}` anulaba el atributo hidden.",
     "Verificado en navegador: 28 de 28 pestañas", "ronda 3"),
    ("interfaz", "Navegación", "Los enlaces profundos volvían a la portada",
     "al entrar a #capitulo desde un link externo, la página subía al inicio",
     "el ancla se respeta",
     "Un scrollTo(0,0) al cerrar el cargador pisaba el destino del enlace.",
     "Verificado con 132 enlaces internos", "ronda 3"),
    ("interfaz", "2.7", "El semáforo de Energía contradecía su propia tarjeta",
     "Cambió",
     "Se consolida",
     "La Tabla 4 del propio informe define esa señal como «se consolida».",
     "Tabla 4", "ronda 3"),

    # ---------- última pasada ----------
    ("dato", "2.3", "Un conteo que no cerraba",
     "El período 2025-2026 registró ocho rondas de inversión",
     "La Tabla 2 reúne ocho rondas de inversión del período 2025-2026",
     "Roma AI cerró su ronda a fines de agosto de 2026, también dentro del período, y está descrita después del cierre de la tabla. Decir «el período registró ocho» dejaba esa ronda fuera del conteo.",
     "Tabla 2 y nota posterior sobre Roma AI", "iteración 9"),
    ("dato", "Anexo A", "Atribución del ILIA 2026",
     "ILIA 2026 (20-oct-2026)",
     "ILIA 2026 (CENIA, 20-oct-2026)",
     "La matriz atribuía esa edición a CENIA/CEPAL 2025. El ILIA 2026 es de CENIA.",
     "CENIA (20-oct-2026)", "iteración 9"),
    ("redaccion", "2.1", "Ecosistema donde el índice mide países",
     "el tercer ecosistema de IA mejor preparado de América Latina",
     "el tercer país de América Latina mejor preparado para la IA",
     "El ILIA clasifica países por preparación; llamarlo «ecosistema» amplía lo que la fuente dice.",
     "ILIA 2026", "iteración 9"),
    ("redaccion", "Anexo B", "Citas concatenadas",
     "(BID, 2026a; ANII, 2023; Subrayado, 2026)(La Mañana, 2026)",
     "(BID, 2026a; ANII, 2023; Subrayado, 2026; La Mañana, 2026)",
     "Dos paréntesis seguidos se leen como un error de tipeo y vuelven ambigua la atribución. Lo mismo pasaba con «(Factum, 2025; Nómade, 2025; Poder Ejecutivo, 2025)(Adams et al., 2026)».",
     "—", "iteración 9"),
    ("redaccion", "Anexo C", "Concordancia",
     "Al momento de la reunión, el centro eran sus dos directores.",
     "Al momento de la reunión, el centro estaba compuesto por sus dos directores.",
     "Sujeto singular con verbo en plural.",
     "—", "iteración 9"),
    ("dato", "2.5", "Dos cifras sin fuente",
     "las cinco sedes de UTEC en el interior y la cobertura de Ceibal, que llega al 96% de las escuelas urbanas pero al 70% de las rurales",
     "la presencia de UTEC en el interior y la cobertura de Ceibal, alta en las escuelas urbanas y menor en las rurales",
     "Ni las cinco sedes ni los dos porcentajes tienen fuente en el informe ni en la matriz. Los números pueden ser correctos, pero sin cita no pueden quedar publicados.",
     "—", "iteración 9"),
    ("dato", "2.7", "Una cifra de empleo sin respaldo",
     "los cerca de cincuenta empleos permanentes previstos",
     "los empleos permanentes previstos",
     "La cifra no aparece en la fuente citada.",
     "gub.uy (11-ago-2026)", "iteración 9"),
# ---------- cierre ----------
    ("redaccion", "Anexo B", "Grupos de fuentes sin unificar",
     "(Microsoft, 2025; PwC Uruguay, 2026; Deloitte Uruguay, 2026)(UdelaR-FCS, 2026)",
     "(Microsoft, 2025; PwC Uruguay, 2026; Deloitte Uruguay, 2026; UdelaR-FCS, 2026)",
     "Dos paréntesis seguidos en la línea de fuente. Pasaba igual en B.6 con «(AGESIC, 2024; Poder Ejecutivo, 2025; UNESCO, 2026)(AGESIC, 2026; Adams et al., 2026)».",
     "—", "iteración 10"),
    ("dato", "2.7", "Un «máximo» menor que la demanda",
     "acordó con UTE un consumo máximo de 420 GWh/año; a plena capacidad demanda 560 GWh/año",
     "acordó con UTE un suministro de 420 GWh/año; a plena capacidad el proyecto demanda del orden de 560 GWh/año",
     "Llamarlo «máximo» contradecía la frase siguiente: si a plena capacidad demanda 560, el máximo no puede ser 420. El contrato cubre 420 GWh y la demanda plena es mayor.",
     "Informe técnico de la Dirección Nacional de Ambiente", "iteración 10"),
# ---------- revisión editorial externa ----------
    ("dato", "2.7", "El contrato de 64 MW seguía vivo en otro párrafo",
     "el contrato de Google es de 64 MW, de modo que…",
     "el consumo acordado por Google equivale a unos 48 MW de potencia media (420 GWh al año), de modo que…",
     "La corrección se había aplicado en el capítulo 2.7 pero no en el párrafo de Gili, 400 palabras más abajo. 420 GWh al año dividido entre las 8.760 horas del año da 47,9 MW de media.",
     "Informe técnico de la Dirección Nacional de Ambiente", "revisión externa"),
    ("dato", "En cifras y Anexo A", "«Adolescentes» donde la encuesta dice otra cosa",
     "Entre adolescentes pasó del 12% al 25% / 25% de adolescentes usa IA para estudiar",
     "Entre alumnos de sexto de primaria y el último año de bachillerato / 25% de los alumnos relevados",
     "Se había corregido en el capítulo 2.5 y quedaba en la tarjeta de la portada y en la fila de la matriz.",
     "Ceibal (2025)", "revisión externa"),
    ("dato", "Anexo A y Tensión 3", "«Regulación por ley» donde la encuesta decía «leyes u otras normativas»",
     "69,6% apoya una regulación por ley",
     "69,6% apoya regularla con leyes u otras normativas",
     "La encuesta ofrecía varias opciones normativas. La corrección se había hecho en 2.8 y quedaba en otros dos lugares.",
     "Nómade (ago-2025)", "revisión externa"),
    ("dato", "Tabla 3", "Las cifras de Ceibal retiradas seguían en la tabla",
     "Ceibal: pensamiento computacional e IA (96% de escuelas urbanas; 70% de rurales)",
     "Ceibal: pensamiento computacional e IA",
     "Se habían retirado del cuerpo por no tener fuente, pero la tabla las conservaba.",
     "—", "revisión externa"),
    ("dato", "Anexo B.5", "Los empleos que se habían retirado seguían en los niveles",
     "Google: ~50 empleos permanentes (300–400 durante la construcción); Antel: ~250 empleos",
     "Google: 300 a 400 empleos durante la construcción; Antel: unos 250 empleos durante la construcción",
     "La cifra de Google no tenía respaldo y se retiró del capítulo 4, pero los paneles N1 del Anexo B la conservaban.",
     "gub.uy (11-ago-2026)", "revisión externa"),
    ("dato", "Cap. 4 y Anexo C", "«Primer tramo» cuando el préstamo no tiene tramos",
     "Ejecución del primer tramo de US$ 10 millones",
     "Ejecución del préstamo de US$ 10 millones",
     "El préstamo del BID para el CENDIA es de 10 millones en total, no el primer tramo de una serie mayor.",
     "Forbes Uruguay (2-nov-2026)", "revisión externa"),
    ("etiqueta", "Anexo A", "El GARI decía «PDF oficial» sin tener el PDF",
     "Confirmado · PDF oficial GARI 2025 (p.22-23, 67)",
     "Verificado · página de lanzamiento de Oxford Insights, una sola fuente",
     "El informe del GARI se entrega tras un formulario y no está en poder del equipo. La fila citaba un PDF con número de página que no se podía mostrar.",
     "oxfordinsights.com", "revisión externa"),
    ("etiqueta", "Anexo A", "Tres cifras centrales no estaban en la matriz",
     "la matriz prometía «cada afirmación del informe con su fuente» y no tenía filas para el 22,5%, el 6% ni el 0,71%",
     "se agregan tres filas: adopción ciudadana, retorno empresarial e inversión en I+D",
     "La portada promete «cada dato con fuente y estado de validación». El 22,5% de Microsoft, el 6% de PwC y el 0,71% del PIB son cifras centrales del informe y no tenían fila. La matriz pasa de 54 a 57 entradas.",
     "Microsoft AI Economy Index 2S-2025; PwC Uruguay 2026; ANII 2023", "revisión externa"),
    ("redaccion", "Conclusión", "El proyecto de deepfakes aparece como ley",
     "la ley contra los deepfakes sexuales sigue esperando en el Senado",
     "el proyecto de ley contra los deepfakes sexuales sigue esperando en el Senado",
     "Tiene media sanción: es un proyecto, no una ley vigente. Aparecía así en En cifras, en 2.8 y en el capítulo 4.",
     "Carpeta 1007/2025", "revisión externa"),
    ("redaccion", "Varias", "Concordancias y precisiones",
     "«sustentado en», «fue aprobada… y postergada» (el expediente), «entre Brasil y Chile», «18+ meses», «cinco veces inferior», «contracara adulta», «cambió de signo»",
     "«sustentada en», «fue aprobado… y postergado», «frente a Brasil y Chile», «dos años», «una quinta parte», «correlato adulto», «se invirtió»",
     "Siete correcciones de gramática y de precisión. De noviembre de 2024 a noviembre de 2026 hay 24 meses, no «18+».",
     "—", "revisión externa"),
("redaccion", "Todo el texto", "«data center» y «centro de datos» convivían",
     "data center (24 casos) y centro de datos (10 casos), a veces en el mismo párrafo",
     "centro de datos en toda la prosa",
     "Se unificó al castellano. No se tocaron los títulos de las obras citadas ni el bloque de referencias, donde el original se respeta.",
     "—", "estilo"),
    ("redaccion", "Todo el texto", "«UdelaR» y «Udelar»",
     "UdelaR en la prosa y en las claves de cita",
     "Udelar en la prosa; UdelaR-FCS se conserva en las citas",
     "La forma que usa la propia universidad es Udelar. Las claves de cita quedan intactas para no romper la correspondencia con la bibliografía.",
     "—", "estilo"),
    ("redaccion", "Todo el texto", "«sólo» con tilde",
     "sólo (4 casos) junto a solo (17)",
     "solo en todo el texto",
     "La RAE no acentúa el adverbio desde 2010 y el informe ya usaba la forma sin tilde en la mayoría de los casos.",
     "—", "estilo"),
    ("redaccion", "Introducción, Anexos y Glosario", "El documento se llamaba de tres maneras",
     "«este estudio», «este trabajo» y «este informe» para el mismo documento",
     "«este informe» en todos los casos",
     "Alternaban tres registros. Los «estudio» que designan investigaciones ajenas —el de Factum, el de la Udelar— se conservan.",
     "—", "estilo"),
    ("redaccion", "Discusión y Anexos B y C", "Primera persona del plural",
     "«lo que inferimos», «distinguimos explícitamente», «le sumamos lo que pasó después»",
     "«lo que se infiere», «se distingue», «se suma»",
     "El registro del informe es impersonal: el sujeto es el estado de la evidencia, no el equipo que la reunió.",
     "—", "estilo"),
# ---------- segunda revisión ----------
    ("dato", "2.7", "La cuenta de Gili quedó desfasada (error propio)",
     "el consumo acordado equivale a unos 48 MW… entre tres y seis veces ese consumo",
     "unos 48 MW… entre cuatro y ocho veces ese consumo",
     "Al corregir los 64 MW por 48 MW no se ajustó la comparación: 200-400 MW sobre 48 son entre cuatro y ocho veces. El «tres y seis» venía de la cifra anterior.",
     "Estimación sobre el informe técnico de Ambiente", "revisión 2"),
    ("etiqueta", "Anexo A", "Tres filas de la matriz en el anexo equivocado (error propio)",
     "las filas de Microsoft, PwC e I+D estaban dentro del Anexo B; el Anexo A seguía con 54",
     "las tres filas están en el Anexo A, que ahora tiene 57",
     "Al agregarlas se insertaron antes del cierre del bloque siguiente. La matriz que promete «cada afirmación con su fuente» no las tenía.",
     "—", "revisión 2"),
    ("dato", "En pocas palabras, En cifras y 2.7", "US$ 6.500 millones «en centros de datos»",
     "anuncios de centros de datos por más de US$ 6.500 millones",
     "anuncios de centros de datos y su generación asociada por más de US$ 6.500 millones",
     "De los 5.700 millones de Solaria, 200 son la planta solar que alimenta el centro. En centros de datos estrictos son unos 6.300; la cifra cierra solo si se incluye la generación.",
     "Infobae (14-oct-2026); MercoPress (16-oct-2026)", "revisión 2"),
    ("dato", "En pocas palabras y En cifras", "Las notas «excelente» no eran de una facultad",
     "En una facultad de la Udelar, las notas excelente saltaron del 11,9% al 48,3%",
     "En un curso de la Udelar… y los docentes pidieron anularlos o darles menor peso",
     "El dato es de un curso de Neurobiología de la Mente, no de toda la facultad. Y los docentes pidieron anular los parciales o darles menor peso.",
     "Facultad de Psicología, Udelar", "revisión 2"),
    ("etiqueta", "Anexo A", "Zapia: la matriz decía otra cosa que el cuerpo",
     "acciones legales y fallos favorables",
     "acciones legales y medidas cautelares",
     "El cuerpo describe medidas cautelares; la matriz hablaba de fallos, que es un paso posterior.",
     "El Observador; Montevideo Portal", "revisión 2"),
    ("redaccion", "Anexo B.1", "Un país que «lidera los rankings»",
     "Preparación regional: un país que lidera los rankings y no investiga",
     "Preparación regional: tercero en el ranking y sin investigación",
     "El ILIA lo ubica tercero: decir que lidera los rankings es más de lo que el dato sostiene.",
     "ILIA 2026", "revisión 2"),
    ("dato", "Anexo B.5", "«Décimas de punto por década»",
     "avanza a razón de décimas de punto por década",
     "avanza a razón de medio punto por década",
     "La serie citada va de 0,42% en 2018 a 0,71% en 2023: 0,29 puntos en cinco años, cerca de medio punto por década.",
     "ANII, serie de I+D", "revisión 2"),
    ("redaccion", "Anexo B, cierre", "El cierre contradecía su propio nivel 3",
     "nadie tenía la potestad de arreglarlo",
     "no había una regla que permitiera arreglarlo",
     "El N3 del mismo bloque dice que la decisión quedaba en el consejo de la facultad. Lo que faltaba era la regla, no la potestad.",
     "—", "revisión 2"),
    ("etiqueta", "Anexo A", "«3/5 fuentes» en la matriz",
     "3/5 fuentes (Poder Ejecutivo, 2025)",
     "tres de cinco fuentes consultadas (Poder Ejecutivo, 2025)",
     "Es jerga del equipo de revisión, no información para el lector.",
     "—", "revisión 2"),
    ("dato", "Referencias", "La nota del préstamo del BID no tenía entrada",
     "citada como (Forbes Uruguay, 2-nov-2026) sin entrada bibliográfica",
     "Forbes Uruguay (2026e), con su entrada en la lista",
     "La bibliografía tiene entradas de Forbes de 2026a a 2026d; la del 2 de noviembre —la que sostiene el préstamo de 10 millones— no estaba.",
     "Forbes Uruguay (2-nov-2026)", "revisión 2"),
("etiqueta", "Anexo A", "Los contadores de la matriz quedaron en 54 con 57 filas",
     "54 afirmaciones · Confirmado 33 · Verificado 15",
     "57 afirmaciones · Confirmado 22 · Verificado 29 · Parcial 5 · No verificable 1",
     "Al agregar las tres filas no se actualizaron ni el encabezado ni el gráfico de reparto. El desglose se volvió a medir fila por fila.",
     "—", "revisión 3"),
    ("etiqueta", "Referencias", "El contador de fuentes",
     "70 fuentes en el índice y 70 en la tarjeta",
     "71 fuentes en los dos",
     "Se agregó Forbes Uruguay (2026e) y la lista pasó a 71 entradas.",
     "—", "revisión 3"),
    ("etiqueta", "Glosario", "CENIA y CEPAL no tenían entrada",
     "aparecían solo dentro de la definición de ILIA, sin desarrollar",
     "entradas propias: CENIA (el instituto chileno) y CEPAL (la comisión de la ONU)",
     "El glosario promete reunir las siglas del informe. Estas dos aparecían entre paréntesis en otra definición. El contador pasa de 16 a 18.",
     "—", "revisión 3"),
    ("redaccion", "Introducción", "Las tres preguntas iban en prosa y la tercera traía su respuesta",
     "tres preguntas seguidas en un párrafo, con la tercera respondida en la misma oración",
     "lista numerada, sin la respuesta incluida",
     "La Conclusión retoma las preguntas en ese orden; conviene que se lean como preguntas.",
     "—", "revisión 3"),
    ("redaccion", "2.1", "El desglose del ILIA se repetía en el mismo párrafo",
     "los tres puntajes aparecían una vez en el cuerpo y otra al final del párrafo",
     "una sola mención, y la Figura 1 se explica por el cambio de medición",
     "La repetición duplicaba cifras. Y la causa no era que el ILIA publicara el desglose, sino que la edición 2026 amplió la medición a 126 subindicadores.",
     "ILIA 2026", "revisión 3"),
    ("redaccion", "2.4", "Un párrafo para cuatro sectores",
     "agro, salud, finanzas e industria en un mismo bloque de 3.100 caracteres",
     "partido en tres párrafos, uno por sector",
     "Es el párrafo más largo del informe. No cambia ninguna cifra.",
     "—", "revisión 3"),
("redaccion", "2.2", "El relato saltaba del país al exterior y volvía",
     "estrategia → Convenio de Europa → «sin embargo, se interrumpió» → CENDIA → España → ética",
     "estrategia → interrupción → deepfakes → CENDIA → plano internacional fundido → ética",
     "El «Sin embargo» del tercer párrafo respondía al primero, no al segundo. Ahora dice «El camino hacia una ley se interrumpió» y los dos párrafos internacionales van juntos, al final.",
     "—", "estructura"),
    ("redaccion", "2.3", "La oración de Zapia tenía cuatro ideas encadenadas",
     "una sola oración con usuarios, demanda judicial, medidas cautelares y caso testigo",
     "cuatro oraciones",
     "Se leía como un bloque. No cambia ninguna cifra.",
     "—", "estructura"),
    ("redaccion", "2.3", "El párrafo de los hitos arrancaba sin verbo",
     "«Dos hitos empresariales de dos empresas uruguayas distintas: dLocal…»",
     "«Dos empresas ya consolidadas completan el panorama.» + Descoins presentado como CEO de Tryolabs",
     "La frase inicial no tenía verbo y había cuatro hitos, no dos. Alan Descoins aparecía sin presentación.",
     "—", "estructura"),
    ("redaccion", "2.5", "Tres temas en un párrafo",
     "demanda del mercado, brecha educativa y brecha de género en un bloque de 1.200 caracteres",
     "tres párrafos, uno por tema",
     "No cambia ninguna cifra ni ninguna fuente.",
     "—", "estructura"),
("redaccion", "Conclusión", "La Introducción prometía algo que la Conclusión no hacía",
     "«La Conclusión las retoma en ese orden», pero la Conclusión no respondía las tres preguntas",
     "la Conclusión responde una por una: adopción sí y retorno no, estrategia sin ley, y lo que falta para producir",
     "Una promesa sin cumplir se lee peor que no haberla hecho. Se resolvió reescribiendo la Conclusión, no borrando la frase.",
     "—", "revisión 4"),
    ("etiqueta", "Anexo A", "Los filtros decían 54, 33 y 15",
     "Todas 54 · Confirmado 33 · Verificado 15",
     "Todas 57 · Confirmado 22 · Verificado 29",
     "El encabezado ya se había corregido pero los botones de filtro, justo debajo, seguían con los números viejos.",
     "conteo fila por fila", "revisión 4"),
    ("redaccion", "2.3", "Puntuación suelta en Zapia",
     "«en enero de 2026, . Obtuvo medidas cautelares»",
     "«en enero de 2026. Obtuvo medidas cautelares»",
     "La coma y el punto quedaron de un corte anterior.",
     "—", "revisión 4"),
    ("redaccion", "Conclusión", "Una decisión no tomada no puede ser irreversible",
     "«Las tres decisiones siguen sin tomarse, pero ninguna es irreversible todavía»",
     "«Las tres decisiones siguen sin tomarse, y todavía hay margen para tomarlas»",
     "La frase contradecía su propia premisa.",
     "—", "revisión 4"),
    ("dato", "2.2", "Firmar no es ratificar",
     "la firma «agudiza el contraste» y a la vez «no asumió obligaciones exigibles»",
     "la firma refuerza la posición; las obligaciones nacen con la ratificación, que no se registró",
     "Las dos ideas se contradecían en la misma oración. Ahora distingue el acto de firmar del de ratificar.",
     "Consejo de Europa; coe.int", "revisión 4"),
    ("redaccion", "2.8", "Una oración que respondía a algo que el texto ya no dice",
     "«No hay estudios públicos que midan el impacto de los deepfakes en la aprobación presidencial»",
     "se elimina",
     "Se quitó la frase que planteaba esa relación; la aclaración quedó sin antecedente.",
     "—", "revisión 4"),
    ("dato", "Tensión 1", "Una hipótesis presentada como hecho",
     "el 6% «indica que el país está en el tramo descendente de la curva»",
     "«es compatible con un país que está en el tramo descendente»",
     "El dato es compatible con esa lectura, no la demuestra.",
     "PwC Uruguay, 2026", "revisión 4"),
    ("dato", "Tensión 3", "El total de 6.500 millones incluye la planta solar",
     "US$ 6.500M en centros de datos anunciados",
     "US$ 6.500M en centros de datos y generación asociada",
     "De los 5.700 millones de Solaria, 200 son la planta solar de 350 MW que abastece el centro. Faltaba en la tarjeta y en el texto de la tensión.",
     "Infobae (14-oct-2026); MercoPress (16-oct-2026)", "revisión 4"),
    ("redaccion", "2.7", "Un párrafo con cinco temas",
     "Google, los vecinos, Antel, ClusterUY y Microsoft en un bloque de 3.400 caracteres",
     "tres párrafos: el proyecto de Google, la controversia y el resto de las iniciativas",
     "El párrafo más largo del informe. No cambia ninguna cifra.",
     "—", "revisión 4"),
    ("redaccion", "Tensión 2", "Una tensión en un solo bloque",
     "demanda, convenio, asincronía global y paradoja uruguaya en 1.650 caracteres",
     "cuatro párrafos",
     "No cambia ninguna cifra ni ninguna fuente.",
     "—", "revisión 4"),
    ("redaccion", "Tensiones 1 y 3", "Seguían como bloques de un párrafo",
     "1.850 y 1.750 caracteres en un solo bloque cada una",
     "cuatro párrafos cada una, con el mayor en 620 caracteres",
     "La Tensión 2 ya se había partido; las otras dos no. Es el mismo criterio: un tema por párrafo.",
     "—", "revisión 4"),
    ("redaccion", "2.8", "Un párrafo con tres temas",
     "encuestas, deepfakes y derechos de autor",
     "tres párrafos, uno por tema",
     "No cambia ninguna cifra.",
     "—", "revisión 4"),
    ("redaccion", "Capítulo 4", "«Energía: Se consolida» se leía como buena noticia",
     "Energía: Se consolida",
     "Energía: la tensión se consolida",
     "El estado describía el empeoramiento con una fórmula que suena a avance. Las tarjetas también pasan a oración: «Se ejecuta el préstamo…», «Ingresa un proyecto…».",
     "—", "revisión 4"),
    ("etiqueta", "Anexo A", "«Ley de deepfakes sexuales»",
     "Ley de deepfakes sexuales: aprobada en Diputados",
     "Proyecto de ley de deepfakes sexuales: aprobado en Diputados",
     "Tiene media sanción: no es ley.",
     "Carpeta 1007/2025", "revisión 4"),
    ("etiqueta", "Anexo A", "La fila del GARI se contradecía",
     "«una sola fuente: no se pudo cotejar con el PDF» y a la vez cifras de dos versiones",
     "las dos cifras salen de la página de lanzamiento; el PDF se entrega tras un formulario",
     "El texto daba a entender que las cifras de 2024 venían del PDF que decía no tener.",
     "oxfordinsights.com", "revisión 4"),
    ("etiqueta", "Referencias", "Cinco entradas que nadie citaba",
     "71 entradas en la lista",
     "66, todas citadas en el texto",
     "FMI, International Science Council, Maslej et al. (Stanford AI Index), MCTI Brasil y Cifra no aparecían en ninguna parte, ni en los tooltips. La de Cifra quedó sin uso al quitar la oración sobre la aprobación presidencial.",
     "—", "revisión 5"),
    ("redaccion", "Anexo B", "Dos bloques con el mismo título",
     "«Cómo leer este anexo» aparecía dos veces",
     "el segundo pasa a «Lo que muestran los siete análisis»",
     "Dos rótulos iguales en el mismo anexo confunden la navegación.",
     "—", "revisión 4"),
    ("dato", "Anexo B.3", "La síntesis daba como uruguayo un dato global",
     "«solo el 25% de las empresas trasladó más del 40% de sus pilotos a producción»",
     "«a nivel global, solo el 25% de las empresas trasladó más del 40% de sus pilotos a producción (Deloitte, sin dato equivalente para Uruguay)»",
     "El cuerpo, en 2.1, sí aclara que es global; la síntesis de B.3 lo omitía y se leía como cifra uruguaya. Lo marcó el panel de cinco lectores.",
     "Deloitte, promedio global", "panel de lectores"),
    ("redaccion", "En pocas palabras", "Una afirmación que excede el dato",
     "«Las empresas usan la IA para automatizar tareas y bajar costos; casi ninguna creó con ella una línea de negocio nueva»",
     "«…el 19% de los CEO uruguayos redujo costos con ella, mientras solo el 6% dice haber facturado algo gracias a la IA»",
     "PwC mide ingresos y reducción de costos, no creación de líneas de negocio. La frase afirmaba más de lo que el dato sostiene.",
     "PwC Uruguay, encuesta anual de CEOs (enero de 2026)", "panel de lectores"),
    ("etiqueta", "Anexo B", "Cinco citas decían TEXTUAL y eran inferencia",
     "cinco bloques marcados TEXTUAL: la suma de la Tabla 2, el único actor local, la cuenta de 1,55×, la comparación de avance legislativo y la lectura de la Ley 18.331",
     "los cinco pasan a INFERIDO",
     "TEXTUAL significa que la frase está copiada del documento citado. En estos cinco casos el contenido es una operación aritmética, una comparación o una interpretación del equipo. Los marcó el lector pro en la misma pasada.",
     "—", "panel de lectores"),
    ("dato", "Anexo B.6", "Una afirmación con fecha de más que su fuente",
     "«a noviembre de 2026 no existe un proyecto de ley marco de IA en la agenda legislativa»",
     "«y a noviembre de 2026 no había ingresado un proyecto de ley marco de IA»",
     "La fuente que lo sostiene es de julio de 2026. La observación de noviembre es del equipo, no de la fuente.",
     "Gobierno (jul-2026)", "panel de lectores"),
]

RECHAZADOS = [
    ("«70 fuentes» debe ser 71", "gpt-5.6-luna",
     "La lista tiene 70. El evaluador insistió tres rondas y en la tercera tenía razón por otro motivo: había un 71 en la tarjeta de la sección. Se corrigió, y el rechazo quedó marcado como error real."),
    ("Los «adolescentes» de Ceibal", "gpt-5.6-luna",
     "Válido y aplicado. Queda anotado para que no se vuelva a proponer."),
    ("dLocal: Confirmado → Verificado", "gpt-5.6-luna",
     "Válido y aplicado en la iteración 1."),
    ("«Es un informe de investigación, no un artículo revisado por pares» es meta-honestidad", "luna y Claude",
     "Informa al lector que el documento no pasó revisión de pares, lo que cambia cómo debe leerlo. Es una advertencia editorial legítima."),
    ("Reescribir «quien quiera discutir el diagnóstico debería empezar por ahí»", "gpt-5.6-luna",
     "Orienta al lector sobre dónde está la evidencia. La reescritura propuesta era más seca y perdía el matiz."),
    ("Cuesta Duarte figura como Verificado", "claude-sonnet",
     "La fila lleva data-estado b-bad, «No verificable». El evaluador leyó el badge del artículo anterior."),
    ("Roma AI no tiene estado de validación", "claude-sonnet",
     "Está como Verificado nov-2026. El texto que citó es el mensaje oculto del filtro de búsqueda."),
    ("«La diferencia no la fija ningún índice» es negación retórica", "claude-sonnet",
     "Es una de las tres negaciones que el equipo decidió conservar: cierra el informe y la negación aporta."),
    ("Ceibal aparece como Verificado en el Anexo A", "deepseek-v4-pro y claude",
     "Las 54 filas del anexo tienen una sola entrada de Ceibal y es b-mix. Los modelos leyeron la tarjeta de la portada, que no lleva estado."),
    ("Espacios antes del punto («productividad .»)", "pro y luna",
     "Artefacto de nuestro extractor de texto: al quitar una etiqueta inline dejaba un espacio. El HTML estaba bien. El extractor ya normaliza la puntuación."),
    ("El título «5 Conclusión» aparece duplicado", "gpt-5.6-luna",
     "No hay duplicado visible: el número está en el índice del riel y el título en el encabezado de la sección."),
    ("Las cifras de brecha de género no tienen fuente", "claude-sonnet",
     "La tienen: el tooltip del span siguiente declara CUTI (33/24/22) y MIMCIT (30% STEM)."),
]

SIN_VERIFICAR = [
    ("GIRAI: 44,09 puntos y puesto 19 en la primera edición", "Se citan de segunda mano. El sitio de GIRAI no permite bajar el informe sin registro."),
    ("GARI 2025: 58,47 puntos, puesto 55", "Las cifras están en el PDF, no en la página. El PDF se entrega tras un formulario."),
    ("0,71% del PIB en I+D (ANII, 2023)", "El PDF guardado (anii-id.pdf) no extrae texto: es una imagen. El dato se sostiene por tres notas de prensa que lo citan."),
    ("Microsoft: 22,5% de adopción poblacional", "Confirmado por prensa que reproduce el índice; el documento original no es público."),
    ("PwC: 6% de los CEO facturó con IA; 19% redujo costos", "Confirmado por la nota de prensa de PwC Uruguay; el informe completo es de circulación restringida."),
    ("Nómade: 69,6% respalda regular la IA", "Confirmado por Búsqueda y Montevideo Portal; la ficha técnica no está publicada."),
    ("Doce datos del Anexo C", "Salen de la transcripción de la reunión con la CUTI (3-ago-2026), que hizo Solcre y no está publicada. Nadie de afuera puede verificarlos."),
]

COLORES = {"dato": "#CC4700", "redaccion": "#7A4FA0", "interfaz": "#0F6E8C",
           "etiqueta": "#A86400"}
NOMBRES = {"dato": "Dato", "redaccion": "Redacción", "interfaz": "Interfaz",
           "etiqueta": "Etiqueta"}


def e(t):
    return html.escape(str(t))


def tarjeta(c):
    tipo, sec, titulo, antes, despues, porque, fuente, origen = c
    return f"""
    <article class="c" data-tipo="{tipo}">
      <header>
        <span class="tag t-{tipo}">{NOMBRES[tipo]}</span>
        <span class="sec">{e(sec)}</span>
        <span class="org">{e(origen)}</span>
      </header>
      <h3>{e(titulo)}</h3>
      <div class="diff">
        <div class="lado antes"><span>Antes</span><p>{e(antes)}</p></div>
        <div class="lado ahora"><span>Ahora</span><p>{e(despues)}</p></div>
      </div>
      <p class="porque"><b>Por qué</b> {e(porque)}</p>
      <p class="fuente"><b>Fuente</b> {e(fuente)}</p>
    </article>"""


def main():
    n = len(CAMBIOS)
    por_tipo = {t: sum(1 for c in CAMBIOS if c[0] == t) for t in NOMBRES}

    doc = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Registro de cambios · Inteligencia Artificial en Uruguay 2026</title>
<meta name="description" content="Cada corrección del informe, con qué decía, qué dice, por qué y con qué fuente. Más lo que se evaluó y se rechazó, y lo que quedó sin verificar.">
<meta property="og:type" content="article">
<meta property="og:title" content="Registro de cambios · Inteligencia Artificial en Uruguay 2026">
<meta property="og:description" content="{n} correcciones con su fuente, {len(RECHAZADOS)} hallazgos rechazados con motivo y {len(SIN_VERIFICAR)} datos que ningún equipo externo puede verificar.">
<meta property="og:url" content="https://tarsterminal.duckdns.org/informe-ia-2026/cambios/">
<meta property="og:image" content="https://tarsterminal.duckdns.org/informe-ia-2026/cambios/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='6' fill='%23CC4700'/><text x='16' y='23' font-size='18' font-family='sans-serif' font-weight='700' fill='white' text-anchor='middle'>UY</text></svg>">
<style>
:root{{
  --naranja:#CC4700; --naranja-vivo:#FF6614; --tinta:#272525; --linea:#ECE6E2;
  --crema:#FAF6F3; --muted:#6b6360;
  --f-display:'Poppins',system-ui,sans-serif; --f-body:'Open Sans',system-ui,sans-serif;
}}
@font-face{{font-family:'Poppins';src:local('Poppins');font-display:swap}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--crema);color:var(--tinta);font-family:var(--f-body);line-height:1.6;-webkit-font-smoothing:antialiased}}
.wrap{{max-width:1100px;margin:0 auto;padding:0 max(20px,4vw) 80px}}
header.top{{padding:56px 0 28px;border-bottom:2px solid var(--tinta)}}
.eyebrow{{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--naranja);font-weight:700;margin:0 0 10px}}
h1{{font-family:var(--f-display);font-size:clamp(28px,4.4vw,46px);line-height:1.08;margin:0 0 14px;letter-spacing:-.02em}}
.lead{{font-size:17px;max-width:70ch;color:#3d3838;margin:0 0 20px}}
.volver{{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:600;color:var(--naranja);text-decoration:none;border:1px solid var(--linea);background:#fff;padding:9px 16px;border-radius:6px}}
.volver:hover{{border-color:var(--naranja)}}
.cifras{{display:flex;flex-wrap:wrap;gap:1px;background:var(--linea);margin:32px 0 12px;border:1px solid var(--linea)}}
.cif{{background:#fff;flex:1 1 150px;padding:18px 20px}}
.cif b{{display:block;font-family:var(--f-display);font-size:30px;line-height:1;color:var(--naranja)}}
.cif span{{font-size:12.5px;color:var(--muted);display:block;margin-top:6px}}
.filtros{{position:sticky;top:0;z-index:20;background:var(--crema);padding:14px 0;border-bottom:1px solid var(--linea);display:flex;gap:8px;flex-wrap:wrap;align-items:center}}
.filtros button{{font:inherit;font-size:13.5px;font-weight:600;padding:8px 15px;border-radius:100px;border:1px solid var(--linea);background:#fff;color:var(--tinta);cursor:pointer;transition:.15s}}
.filtros button:hover{{border-color:var(--naranja);color:var(--naranja)}}
.filtros button[aria-pressed="true"]{{background:var(--tinta);color:#fff;border-color:var(--tinta)}}
.filtros .cuenta{{margin-left:auto;font-size:13px;color:var(--muted)}}
h2.sec-tit{{font-family:var(--f-display);font-size:clamp(20px,2.4vw,27px);margin:56px 0 6px;letter-spacing:-.01em}}
.sub{{color:var(--muted);font-size:14.5px;margin:0 0 22px;max-width:68ch}}
article.c{{background:#fff;border:1px solid var(--linea);border-left:3px solid var(--linea);padding:22px 24px;margin:0 0 12px}}
article.c[data-tipo="dato"]{{border-left-color:#CC4700}}
article.c[data-tipo="redaccion"]{{border-left-color:#7A4FA0}}
article.c[data-tipo="interfaz"]{{border-left-color:#0F6E8C}}
article.c[data-tipo="etiqueta"]{{border-left-color:#A86400}}
article.c header{{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:10px}}
.tag{{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:3px 8px;border-radius:3px;color:#fff}}
.t-dato{{background:#CC4700}} .t-redaccion{{background:#7A4FA0}} .t-interfaz{{background:#0F6E8C}} .t-etiqueta{{background:#A86400}}
.sec{{font-size:12.5px;font-weight:600;color:var(--muted)}}
.org{{margin-left:auto;font-size:11.5px;color:var(--muted);border:1px solid var(--linea);padding:2px 8px;border-radius:100px}}
article.c h3{{font-family:var(--f-display);font-size:17.5px;margin:0 0 14px;line-height:1.3}}
.diff{{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--linea);border:1px solid var(--linea);margin-bottom:14px}}
.diff>div{{padding:12px 14px;background:#fff}}
.diff span{{display:block;font-size:10.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin-bottom:5px;color:var(--muted)}}
.diff p{{margin:0;font-size:14px;line-height:1.5}}
.lado.antes p{{color:#8a4a4a;text-decoration:line-through;text-decoration-color:rgba(138,74,74,.4)}}
.lado.ahora{{background:#FBFDF9}} .lado.ahora p{{color:#2d5a2d;font-weight:500}}
.porque,.fuente{{font-size:14px;margin:0 0 7px;color:#3d3838}}
.porque b,.fuente b{{display:inline-block;min-width:66px;color:var(--tinta);font-size:11.5px;letter-spacing:.06em;text-transform:uppercase}}
.fuente{{font-size:13.5px;color:var(--muted)}}
table{{width:100%;border-collapse:collapse;font-size:14px;background:#fff;border:1px solid var(--linea)}}
th,td{{text-align:left;padding:11px 14px;border-bottom:1px solid var(--linea);vertical-align:top}}
th{{font-size:11.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);background:var(--crema);font-weight:700}}
td.q{{font-weight:600;width:34%}}
tr:last-child td{{border-bottom:0}}
.nota{{border-left:3px solid var(--naranja);background:#fff;padding:16px 20px;font-size:14.5px;margin:20px 0}}
footer{{margin-top:64px;padding-top:24px;border-top:1px solid var(--linea);font-size:13px;color:var(--muted)}}
footer a{{color:var(--naranja)}}
@media(max-width:720px){{.diff{{grid-template-columns:1fr}}.org{{margin-left:0}}}}
@media(prefers-reduced-motion:reduce){{*{{transition:none!important}}}}
</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <p class="eyebrow">Inteligencia Artificial en Uruguay 2026 · Segunda edición</p>
  <h1>Registro de cambios</h1>
  <p class="lead">Cada corrección aplicada al informe, con qué decía, qué dice ahora, por qué se cambió y con qué fuente. Incluye los hallazgos que se evaluaron y se rechazaron con su motivo, y los datos que quedaron sin verificar.</p>
  <a class="volver" href="/informe-ia-2026/">← Volver al informe</a>

  <div class="cifras">
    <div class="cif"><b>{n}</b><span>correcciones aplicadas</span></div>
    <div class="cif"><b>{por_tipo['dato']}</b><span>de datos, con fuente</span></div>
    <div class="cif"><b>{len(RECHAZADOS)}</b><span>rechazos con motivo</span></div>
    <div class="cif"><b>{len(SIN_VERIFICAR)}</b><span>puntos sin verificar</span></div>
  </div>
</header>

<div class="filtros">
  <button type="button" data-f="todo" aria-pressed="true">Todo ({n})</button>
  <button type="button" data-f="dato" aria-pressed="false">Datos ({por_tipo['dato']})</button>
  <button type="button" data-f="etiqueta" aria-pressed="false">Etiquetas ({por_tipo['etiqueta']})</button>
  <button type="button" data-f="redaccion" aria-pressed="false">Redacción ({por_tipo['redaccion']})</button>
  <button type="button" data-f="interfaz" aria-pressed="false">Interfaz ({por_tipo['interfaz']})</button>
  <span class="cuenta" id="cuenta">{n} de {n}</span>
</div>

<h2 class="sec-tit">Lo que se corrigió</h2>
<p class="sub">Ordenado por sección. La columna «antes» es el texto publicado; «ahora» es el que está en línea hoy.</p>

<div id="lista">
{''.join(tarjeta(c) for c in CAMBIOS)}
</div>

<h2 class="sec-tit">Lo que se evaluó y se rechazó</h2>
<p class="sub">Cada uno de estos hallazgos lo propuso un evaluador y el equipo decidió no aplicarlo. El motivo queda escrito para que no vuelva en la próxima ronda.</p>
<table>
<thead><tr><th>Hallazgo</th><th>Lo propuso</th><th>Por qué no se aplicó</th></tr></thead>
<tbody>
{''.join(f"<tr><td class='q'>{e(h)}</td><td>{e(q)}</td><td>{e(m)}</td></tr>" for h,q,m in RECHAZADOS)}
</tbody>
</table>

<h2 class="sec-tit">Lo que no se pudo verificar</h2>
<p class="sub">Ninguno de estos datos está desmentido. Son cifras cuyo dueño es otra organización y que no se publican de forma abierta.</p>
<table>
<thead><tr><th>Dato</th><th>Situación</th></tr></thead>
<tbody>
{''.join(f"<tr><td class='q'>{e(d)}</td><td>{e(s)}</td></tr>" for d,s in SIN_VERIFICAR)}
</tbody>
</table>

<div class="nota">
  <b>Sobre el PDF.</b> Este registro cubre la página publicada. El PDF de 54 páginas se compone con Chrome desde otra máquina y todavía no tiene estas correcciones: hasta que se regenere, las dos piezas dicen cosas distintas en los puntos listados arriba.
</div>

<footer>
  <p>Inteligencia Artificial en Uruguay 2026 · Solcre Technology Solutions · Montevideo.</p>
  <p><a href="/informe-ia-2026/">Informe</a> · Registro de cambios actualizado el 1 de diciembre de 2026.</p>
</footer>
</div>
<script>
const btns=[...document.querySelectorAll('.filtros button')],art=[...document.querySelectorAll('article.c')],cuenta=document.getElementById('cuenta');
btns.forEach(b=>b.addEventListener('click',()=>{{
  btns.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
  const f=b.dataset.f; let v=0;
  art.forEach(a=>{{const ok=f==='todo'||a.dataset.tipo===f;a.hidden=!ok;if(ok)v++;}});
  cuenta.textContent=v+' de '+art.length;
}}));
</script>
</body>
</html>"""
    os.makedirs(SALIDA, exist_ok=True)
    open(os.path.join(SALIDA, "index.html"), "w", encoding="utf-8").write(doc)
    print(f"{SALIDA}/index.html · {len(doc):,} bytes · {n} cambios · {len(RECHAZADOS)} rechazos · {len(SIN_VERIFICAR)} sin verificar")


if __name__ == "__main__":
    main()
