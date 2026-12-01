# Informe IA Uruguay 2026 — landing publicada

Sitio de una sola página con la segunda edición del informe «Inteligencia Artificial en Uruguay 2026»
(Solcre Technology Solutions) y el PDF descargable.

- **Publicado en:** https://tarsterminal.duckdns.org/informe-ia-2026/
- **Este repo es la fuente de verdad del sitio publicado**, web y PDF: el repo contiene el
  `index.html` que se sirve (md5 verificado contra CASE) y el `informe-ia-uruguay-2026.pdf`
  descargable, que es el archivo exacto que la página entrega.

## Estructura

```
index.html                 la página publicada (autocontenida: CSS y JS embebidos)
img/                       imágenes, posters y los 8 videos referenciados por la página
informe-ia-uruguay-2026.pdf el PDF descargable: versión artículo (49 páginas, A4), generada desde pdf-articulo/
pdf-articulo/              el informe diagramado para PDF, editable, y el generador (ver su README)
tools/corregir-landing.py  aplica las correcciones del cliente sobre un index.html (idempotente)
tools/verificar.sh         comprueba que lo servido sea idéntico a este repo + centinelas
auditorias/                qué se auditó, qué se corrigió y qué quedó afuera
```

## Publicar

El sitio se sirve desde CASE (`root@100.76.81.111`), en `/root/caddy/data/informe-ia-2026/`,
sin autenticación.

```bash
scp -i /root/.ssh/tars_key index.html root@100.76.81.111:/root/caddy/data/informe-ia-2026/index.html
scp -i /root/.ssh/tars_key informe-ia-uruguay-2026.pdf root@100.76.81.111:/root/caddy/data/informe-ia-2026/
bash tools/verificar.sh
```

`verificar.sh` compara el md5 del archivo servido con el del repo, exige HTTP 200, comprueba que
los assets respondan 200 y que las correcciones del 18-nov-2026 estén presentes (y que no haya
quedado texto viejo). Sin eso no se da por publicado.

## Estado de la versión

- **18-nov-2026 · ronda 1 de correcciones aplicadas (32 reemplazos).** Detalle en
  `auditorias/INFORME-DE-CORRECCION-2026-11-18.md` y en `tools/corregir-landing.py`.
- **18-nov-2026 · segunda auditoría en curso** (datos, información, redacción). Sus hallazgos se
  agregan en `auditorias/ronda2/`.
- **30-nov-2026 · PDF incorporado al repo y revisado a fondo.** El PDF que entrega la web
  (54 páginas, generado el 23-nov-2026 con Chrome headless en la PC de trabajo) quedó versionado
  con su md5. Se corrigieron los marcadores del PDF —27 de 48 entradas venían con las palabras
  pegadas y los números de rótulo duplicados— y se completaron `Author`, `Subject` y `Keywords`;
  las 54 páginas renderizan idénticas al original. La revisión de corrección completa —ortografía,
  gramática, consistencia de cifras y cotejo PDF↔web— está en `auditorias/ronda2/REVISION-30NOV.md`,
  con los defectos de texto que todavía no están corregidos en el PDF.
- **1-dic-2026 · PDF reemplazado por la versión artículo.** `informe-ia-uruguay-2026.pdf` pasa a
  ser la versión artículo (49 páginas, A4) generada con `pdf-articulo/generador/build_full.py` desde
  el `index.html` actual: incluye las correcciones de redacción, gráficas y aclaración de fuentes de
  ese día. Reemplaza al PDF de 54 páginas del 23-nov-2026. El punto 1 de pendientes se refería a
  ese PDF viejo; el nuevo sale del mismo texto que la web.

## Pendientes conocidos

1. **Defectos de texto del PDF sin corregir** (lista cerrada en `auditorias/ronda2/REVISION-30NOV.md`).
   Se corrigen en la fuente con la que se genera el PDF (PC de trabajo, Windows) y se regenera; no
   se pueden arreglar desde el repo porque el PDF no se produce acá.
2. **Tres datos no coinciden entre la web y el PDF**: `US$ 6.550M` en dos paneles de la web contra
   «más de US$ 6.500M» del texto de ambas piezas; el puntaje «Colombia 56,8» que sólo publica el
   gráfico de la web y no tiene fuente declarada; y «71 fuentes» en la web cuando la lista tiene 70.
3. **La copia fuente del escritorio** (`10-landing-2026/index.html`) sigue con el texto anterior:
   al prenderse esa máquina hay que correr `tools/corregir-landing.py` sobre ella para no pisar la
   web con una versión vieja.
4. Sin `canonical` ni `twitter:title/description` (hallazgos A4-14 y A4-15 de la ronda 1): cambios
   de metadatos, no de contenido.
