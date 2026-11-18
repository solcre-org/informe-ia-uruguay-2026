# Informe IA Uruguay 2026 — landing publicada

Sitio de una sola página con la segunda edición del informe «Inteligencia Artificial en Uruguay 2026»
(Solcre Technology Solutions) y el PDF descargable.

- **Publicado en:** https://tarsterminal.duckdns.org/informe-ia-2026/
- **Este repo es la fuente de verdad de la versión WEB.** El PDF se genera aparte con `build.py`
  (no vive en este repo, ver «Pendientes»).

## Estructura

```
index.html                 la página publicada (autocontenida: CSS y JS embebidos)
img/                       imágenes, posters y los 8 videos referenciados por la página
tools/corregir-landing.py  aplica las correcciones del cliente sobre un index.html (idempotente)
tools/verificar.sh         comprueba que lo servido sea idéntico a este repo + centinelas
auditorias/                qué se auditó, qué se corrigió y qué quedó afuera
```

## Publicar

El sitio se sirve desde CASE (`root@100.76.81.111`), en `/root/caddy/data/informe-ia-2026/`,
sin autenticación.

```bash
scp -i /root/.ssh/tars_key index.html root@100.76.81.111:/root/caddy/data/informe-ia-2026/index.html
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

## Pendientes conocidos

1. **El PDF publicado está desactualizado**: se genera con `build.py` en la PC de trabajo (Windows),
   que hoy está apagada. Las correcciones de esta ronda están sólo en la web hasta que se regenere.
2. **La copia fuente del escritorio** (`10-landing-2026/index.html`) sigue con el texto anterior:
   al prenderse esa máquina hay que correr `tools/corregir-landing.py` sobre ella para no pisar la
   web con una versión vieja.
3. Sin `canonical` ni `twitter:title/description` (hallazgos A4-14 y A4-15 de la ronda 1): cambios
   de metadatos, no de contenido.
