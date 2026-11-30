# F3 — Verificación de las 70 referencias (ronda 4, Firecrawl)

Fecha: 30-nov-2026. Fuente de la lista: bloque `#referencias` de `/root/repo-informe-ia-2026/index.html` (70 entradas), contrastado con pp. 52-53 del PDF (`crudo/52.txt`, `crudo/53.txt`). Coinciden.

Método: `scrape` de Firecrawl sobre cada URL; para las que no tienen URL, `map` del dominio de la fuente con palabras del título, sitemaps de los medios (El Observador, Búsqueda, Subrayado, Forbes, La Diaria) y, cuando existía, la URL canónica del documento. Crossref para los DOI. Nada se dio por bueno sin abrir la página.

Aviso de alcance: **cepal.org, coe.int y publications.iadb.org rechazan esta IP** (Cloudflare "Sorry, you have been blocked"), con Firecrawl y también con un navegador real. Esas tres no se pueden verificar desde acá; se marcan como tales. `gov.br` devuelve HTTP 500 a Firecrawl en rutas internas (la portada sí abre en navegador).

---

## Tabla

| # | Referencia (autor, año, título) | ¿URL? | ¿Abre? | ¿Coincide? | Acción |
|---|---|---|---|---|---|
| 1 | Adams, Adeleke et al. (2026) Global Index on Responsible AI 2026 | Sí, portada | Sí | Sí: arXiv:2607.14782 existe y es el informe (16-jul-2026, autores Adams/Adeleke/Alayande…) | Corregir URL → `https://arxiv.org/abs/2607.14782` |
| 2 | Advice/CUTI (2026) Monitor Laboral TI 1T-2026 | No | — | No localizado en cuti.org.uy | Sin localizar: dejar sin URL o sacar |
| 3 | AGESIC (2024) Estrategia Nacional de IA 2024-2030 | No | — | No localizado (map de gub.uy/agesic no crawlea) | Sin localizar: agregar URL oficial si se consigue |
| 4 | AGESIC (2026) Consejo Empresarial para la ética de la IA (22-may-2026) | No | — | No localizado en el listado de noticias de AGESIC | Sin localizar |
| 5 | ANII (2023) Indicadores de inversión en I+D | No | — | anii.org.uy no crawlea | Sin localizar |
| 6 | BID (2026a) Estrategia País Uruguay 2026-2030 | No | — | iadb.org bloquea esta IP | No verificable |
| 7 | BID (2026b) fAIr LAC | Sí, portada | No (403) | Es la portada de publicaciones, no el documento | Reemplazar por URL del documento (no verificable acá) |
| 8 | Bloomberg Línea (2026, 22 oct) Países más preparados según Cepal | Sí | Sí | Sí: título exacto, 22-oct-2026, ranking ILIA/Cepal | Dejar |
| 9 | BNamericas (2026) Uruguay 1.6GW, 500kV | No | — | bnamericas devuelve 500 a Firecrawl | Sin localizar |
| 10 | Brynjolfsson, Rock y Syverson (2021) Productivity J-Curve | Sí (DOI) | DOI resuelve | Sí: Crossref — AEJ:Macro 13(1) 333-372, 2021, tres autores | Dejar |
| 11 | Búsqueda (2026, 2 nov) Gurméndez y los deepfakes | Sí | Sí | Sí: `<time datetime="2026-11-02">` | Dejar |
| 12 | Ceibal (2025) Relevamiento uso IA en estudiantes | No | — | ceibal.edu.uy responde "sitio no encontrado" en todo el sitio | Sin localizar; el dominio está roto |
| 13 | Ceibal (2026) Tres de cada cuatro docentes usan IA | Sí | **No: 404** | Página "Sitio no encontrado" | **Sacar** (o reemplazar por nota de prensa) |
| 14 | CENIA/CEPAL (2025) ILIA 2025 | Sí, portada | Sí | La portada hoy es la edición 2026 (IV); ILIA 2025 está en `/home-2025` | Corregir URL → `https://indicelatam.cl/home-2025` |
| 15 | CENIA/CEPAL (2026) ILIA 2026 (20-oct-2026) | Sí | Sí | Sí: nota CENIA del 20-oct-2026 | Dejar |
| 16 | CEPE/UTDT/Fundar (2025) Encuesta uso IA | No | — | No localizado | Sin localizar |
| 17 | Cifra (2026) Aprobación de gestión, agosto | No | — | No localizado en cifra.com.uy | Sin localizar |
| 18 | Consejo de Europa (2025) Uruguay firma el Convenio Marco IA | Sí | No (403 Cloudflare) | No verificable desde esta IP | No verificable |
| 19 | Dealroom/Forbes/El País (2026) Arkimedes US$2M | No | — | No aparece en Forbes Uruguay 2025-12→2026-11 | Sin localizar |
| 20 | Deloitte Uruguay (2026) State of AI in the Enterprise | No | — | No localizado | Sin localizar |
| 21 | DPL News (2026, nov) España y Uruguay cooperación digital | Sí | Sí | Sí: 4-nov-2026, nota completa | Dejar |
| 22 | El Observador (2025) Zapia acciones legales contra Meta | No | — | Localizada: `…/ciencia-y-tecnologia/la-startup-uruguaya-zapia-presenta-acciones-legales-contra-meta-brasil-y-europa-exigirle-abandonar-whatsapp-n6026774` (dic-2025) | Agregar URL |
| 23 | El Observador (2026a) Gobierno designa autoridades del CENDIA | No | — | Localizada: `…/gobierno-designa-autoridades-del-nuevo-centro-nacional-inteligencia-artificial-n6050905` (15-jul-2026) | Agregar URL |
| 24 | El Observador (2026b) Director del CENDIA con el ecosistema | No | — | Localizada: `…/el-nuevo-director-del-centro-nacional-ia-se-reunio-el-ecosistema-emprendedor-…-n6053353` (7-ago-2026) | Agregar URL |
| 25 | El Observador (2026c) Tryolabs adquirida por Qubika | No | — | Localizada: `…/la-pionera-ia-tryolabs-fue-adquirida-la-empresa-uruguaya-qubika-n6053904` (12-ago-2026; el título real dice "anunció su venta") | Agregar URL |
| 26 | El Observador (2026d) Urucap US$23M | No | — | Localizada: `…/mas-us-23-millones-…-socios-urucap-…-n6046123` (3-jun-2026; título real más largo) | Agregar URL |
| 27 | El Observador (2026e) Roma AI US$1,2M | Sí | Sí | Sí: 28-ago-2026 | Dejar |
| 28 | El Observador (2026f) CENDIA abrió tres llamados | Sí | Sí | Sí: 1-oct-2026 | Dejar |
| 29 | El Observador/Búsqueda/Infobae (2025) Psicología pide anular parciales | No | — | Localizada en Búsqueda: `…/docentes-facultad-psicologia-piden-anular-resultados-parcial-uso-masivo-inteligencia-artificial-n5400453` (jun-2025) | Agregar URL (es de Búsqueda, no de El Observador) |
| 30 | Factum (2025a) Encuesta percepción IA, sep-2025 (campo ago-2025) | No | — | Es el mismo estudio que la 31 (Monitor Social IA, campo agosto 2025) | **Duplicado**: fusionar con 31 |
| 31 | Factum (2025b) Monitor Social IA, 900 casos | Sí, portada | Sí | El informe está en `/publicaciones/monitor-social-inteligencia-artificial-2025`; PDF con "900 casos", campo agosto 2025 | Corregir URL → esa publicación |
| 32 | FMI (2025) Staff Country Report 25/288 | No | — | imf.org responde 403 | Sin localizar |
| 33 | Forbes Uruguay (2026a) Microsoft AI for Good Lab en el LATU | No | — | Localizada: `…/innovacion/por-uruguay-fue-elegido-microsoft-su-primer-ai-for-good-lab-sudamerica-como-funcionara-n87995` (mar-2026) | Agregar URL |
| 34 | Forbes Uruguay (2026b) Centinel | No | — | No aparece en Forbes 2025-12→2026-11 | Sin localizar |
| 35 | Forbes Uruguay (2026c) Zapia US$7M (2-mar-2026) | No | — | Localizada: `…/innovacion/zapia-capto-us-7-millones-acelera-lanzamiento-zapia-max-su-asistente-ia-autonoma-n87058` (mar-2026) | Agregar URL |
| 36 | Forbes Uruguay (2026d) Roma AI US$1,2M | Sí | Sí | Sí (ago-2026) | Dejar |
| 37 | Gili (2026) Declaraciones capacidad energética y data centers | No | — | Localizada en Búsqueda: `…/tecnologia/bruno-gili-uruguay-podria-atraer-dos-o-tres-nuevos-data-centers-pero-la-energia-condiciona-proyectos-ia-n5411507` (fecha exacta no visible en la página) | Agregar URL y verificar el mes |
| 38 | Infobae (2026, 14 oct) US$5.700M en data centers | Sí | Sí | Sí: 14-oct-2026, Solaria/US$5.700M | Dejar |
| 39 | Instituto Cuesta Duarte (2025) Impacto de la IA en el empleo | No | — | cuta.org.uy no crawlea | Sin localizar |
| 40 | International Science Council (2025) Case study Uruguay | Sí, portada | Parcial (la raíz 403; /news/ abre) | La raíz es la portada del ISC, no un documento sobre Uruguay | Reemplazar por URL del documento o sacar |
| 41 | Jobin, Ienca y Vayena (2019) Global landscape of AI ethics guidelines | Sí (DOI) | DOI resuelve | Sí: Crossref — Nature Machine Intelligence 1(9) 389-399, 2019 | Dejar |
| 42 | Jung y Katz (2026) Impacto económico de la IA en A. Latina (CEPAL) | Sí | No (403 Cloudflare) | No verificable desde esta IP | No verificable |
| 43 | la diaria (2026, 20 oct) Uruguay en el grupo pionero | Sí | Sí | Sí: 20-oct-2026 | Dejar |
| 44 | La Mañana y Economía Sustentable (2026) Vecinos contra data center de Google | No | — | lamanana.com.uy no crawlea | Sin localizar |
| 45 | Maslej et al. (2026) Stanford AI Index 2026 | Sí | Sí | Título y año sí (el PDF es de 2026); la autoría no figura en la página | Dejar; confirmar autoría en el PDF |
| 46 | MCTI Brasil (2025) PBIA | Sí, portada | Portada sí (navegador); 500 en rutas internas | Es la portada del ministerio, no el PBIA | Reemplazar por URL del PBIA |
| 47 | MercoPress (2026, 16 oct) US$5.7bn con Solaria | Sí | Sí | Sí: 16-oct-2026 | Dejar |
| 48 | Microsoft (2025) AI Economy Index 2S-2025 | No | — | No localizado | Sin localizar |
| 49 | Min. Ciencia Chile (2025) Política Nacional de IA | Sí, portada | Sí (redirige a minctci.gob.cl) | Es la portada del ministerio; no hay página de la PNIA en la ruta probada | Reemplazar por URL de la política |
| 50 | MTDFP España (2026, 4 nov) España y Uruguay cooperación digital | Sí | Sí | Sí: 04/11/2026 | Dejar |
| 51 | Nómade (2025) Encuesta regulación de IA | No | — | No localizado | Sin localizar |
| 52 | Oxford Insights (2025) Government AI Readiness Index 2025 | Sí | Sí | Sí la página oficial de la edición 2025; el dato "55°, 58,47, 3° LATAM" no es visible (informe tras formulario) | Dejar; dato a confirmar en el PDF |
| 53 | Poder Ejecutivo (2025) Decreto 276/2025 (sandboxes IA) | No | — | Localizado: `https://www.impo.com.uy/bases/decretos/276-2025` — Decreto 276/025, reglamenta arts. 74-75 Ley 20.212, promulgado 02/12/2025 | Agregar URL |
| 54 | Prensa Latina (2026, 21 oct) Uruguay y la IA empresarial | Sí | Sí | Sí: 21-oct-2026 | Dejar |
| 55 | Prensa Mercosur (2026) Carrera por los data centers | No | — | **prensamercosur.com está en venta** (redirige a hugedomains) | **Sacar** o reemplazar por otra cobertura |
| 56 | Prosus (2026) From apps to agents: Zapia (9-jun-2026) | No | — | No localizado (la URL probada en prosus.com da 404) | Sin localizar |
| 57 | PwC (2025) Global Workforce Hopes and Fears 2025 (49.843 / 48 países) | No | — | La portada de PwC hoy sirve la edición **2026**; la de 2025 ya no está enlazada | Agregar URL del PDF 2025 |
| 58 | PwC (2026) 29th Global CEO Survey | No | — | Localizado: `https://www.pwc.com/gx/en/issues/c-suite-insights/ceo-survey.html` — 4.454 CEOs, 95 países, 19-ene-2026 | Agregar URL |
| 59 | PwC Uruguay (2026) Encuesta anual de CEOs | No | — | No localizado | Sin localizar |
| 60 | República Argentina (2025) PENIA | No | — | argentina.gob.ar devuelve 502/404 en las rutas probadas | Sin localizar |
| 61 | Revelum (2026) Deepfakes publicitarios en Uruguay | No | — | No localizado (no se identificó el sitio de la fuente) | Sin localizar |
| 62 | SGAE/Know Media/UC3M (2025) IA y derechos de autor musicales | No | — | agadu.org no respondió (timeout) | Sin localizar |
| 63 | Solcre (2025) IA en Uruguay, informe abril 2025 | No | — | No localizado | Sin localizar |
| 64 | Solcre (2026) CENDIA: diseño institucional (Anexo C) | Interna `#anexo-c` | Sí (ancla interna) | Es un anexo del propio informe, no una fuente externa | Dejar (o marcar como anexo propio) |
| 65 | Startups Latam y Espacio Tech (2026) hiSofi US$1M | No | — | La búsqueda en startupslatam.com no devuelve la nota | Sin localizar |
| 66 | Subrayado (2026, 11 ago) Data center IA en Canelones, US$70M | No | — | Localizada: `…/ejecutivo-anuncio-creacion-data-center-inteligencia-artificial-canelones-inversion-usd70millones-n1014979` (11-ago-2026) | Agregar URL |
| 67 | Umpiérrez, Pérez y Cabrera (2025) Uso de IA en enseñanza superior | Sí (DOI) | Sí | Sí: Educación y Educadores 27(3) e2732, 2025; tres autoras | Dejar |
| 68 | UNESCO (2026) Consejo Empresarial por la Ética de la IA | Sí, portada | Sí | Es la portada de UNESCO, no la nota | Reemplazar por URL de la nota o sacar |
| 69 | Udelar FCS (2026) Encuesta uso de IA en el trabajo (ANII) | No | — | Localizada: `https://cienciassociales.edu.uy/todas-las-noticias/resultados-de-la-encuesta-nacional-sobre-sistemas-digitales-avanzados-y-trabajo/` (27-may-2026, financiada por ANII) | Agregar URL |
| 70 | Uruguay Innova (2026, 7 sep) Instituto Vidart | Sí | Sí | Sí: 07/09/2026 | Dejar |

---

## Recuento

| Situación | Cantidad |
|---|---|
| Verificadas: abren y coinciden (con URL o localizadas por dominio) | **32** (16 con URL + 3 con salvedad + 13 sin URL localizadas) |
| Con URL que abre pero apunta a portada / no al documento | **7** (7, 14, 31, 40, 46, 49, 68) |
| Rotas | **2** (13 Ceibal 404; 55 dominio en venta) |
| No verificables desde esta máquina (Cloudflare rechaza la IP) | **2** (18, 42) |
| Duplicadas | **1** (30 = 31) |
| Sin localizar (sin URL y sin documento público encontrado) | **25** |
| Enlace interno, no fuente externa | **1** (64) |

Conteo exacto: 70 = 32 verificadas + 7 portada/no-documento + 2 rotas + 2 no verificables + 1 duplicada + 25 sin localizar + 1 interna.

## Lo que hay que arreglar o sacar (resumen para el corrector)

**Sacar:**
- **13 (Ceibal 2026)**: 404 verificado ("Sitio no encontrado"). El sitio de Ceibal está entero caído.
- **30 (Factum 2025a)**: duplicado exacto de la 31.
- **55 (Prensa Mercosur)**: el dominio está en venta (hugedomains).

**Corregir URL (abre, pero no es el documento):**
- 1 → arXiv `2607.14782` (la portada global-index.ai no es la cita)
- 7 → documento fAIr LAC en publications.iadb.org
- 14 → `indicelatam.cl/home-2025` (la portada ya es la edición 2026)
- 31 → `factum.uy/publicaciones/monitor-social-inteligencia-artificial-2025`
- 40, 46, 49, 68 → reemplazar portadas por la nota/política concreta

**Agregar URL (nota localizada y verificada):** 22, 23, 24, 25, 26, 29, 33, 35, 37, 53, 58, 66, 69.

**Revisar dato, no enlace:** 45 (autoría Maslej no consta en la página), 52 (puesto 55 / 58,47 / 3° LATAM no visible sin descargar el informe), 57 (la edición 2025 fue reemplazada por la 2026 en la web de PwC).

**Aparte:** la sección se titula "70 fuentes" en la cabecera pero el panel lateral dice "71 fuentes citadas". Hay 70 entradas reales; conviene unificar el número.

## Evidencia guardada

- `ronda4/refs.json` — las 70 referencias parseadas del HTML (texto + URL).
- `ronda4/res_urls.json` — scrape de las 29 con URL (status, título, markdown).
- `ronda4/res_found1.json`, `ronda4/res_cand.json` — verificaciones de candidatas.
- `ronda4/paginas/` — markdown completo de las páginas clave (factum, ILIA, arXiv, PwC, decreto, Gili, etc.).
- `ronda4/sitemaps/` — sitemaps mensuales usados para localizar notas sin URL.
