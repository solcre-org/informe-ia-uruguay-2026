# Versión artículo para PDF

Diagramación del informe pensada para leer en PDF (A4, 49 páginas): mismo contenido, colores,
tipografías y logo que la web, sin videos, carruseles ni pestañas.

## Archivos

```
informe-articulo.html   el documento completo, editable: tapa, índice, capítulos y anexos
informe-articulo.css    estilos de impresión (página A4, pie con logo y número, componentes)
assets/                 fotos recortadas de las aperturas, fotos del equipo y logos
generador/              scripts que arman todo esto a partir del index.html de la web
```

## Editar y sacar el PDF

1. Editar `informe-articulo.html` (texto) o `informe-articulo.css` (diseño).
2. Abrir el HTML en Chrome y elegir Imprimir → Guardar como PDF, con:
   - Tamaño A4, márgenes «Predeterminado»
   - «Gráficos de fondo» activado
   - «Encabezados y pies de página» desactivado (el pie lo dibuja el CSS)

Requiere Chrome 131 o posterior (el pie usa cajas de margen de `@page`). Las tipografías
Poppins y Open Sans se cargan desde Google Fonts; sin conexión hay que tenerlas instaladas.

En pantalla el HTML se ve como una tira continua; los saltos de página reales aparecen en la
vista previa de impresión.

## Dos cosas a tener en cuenta

- **Los números de página del índice están escritos a mano en el HTML.** Si una edición mueve
  el comienzo de un capítulo a otra página, hay que corregir el número en el bloque
  `<div class="toc">`.
- **Este HTML es una copia del contenido de `index.html` al commit `0518070`.** Si la web
  cambia, o se repite la edición acá, o se regenera con los scripts.

## Regenerar desde la web

```
cd pdf-articulo/generador
pip install beautifulsoup4 lxml pillow pypdf playwright
python3 build_full.py ../.. /tmp/informe-articulo.pdf   # lee ../../index.html, arma el PDF y calcula el índice
python3 make_editable.py ..                              # reescribe informe-articulo.html, .css y assets/
python3 verify.py ../../index.html ../informe-articulo.html   # lista texto de la web que no esté en el HTML
```

`build_full.py` busca Chrome en `/usr/bin/google-chrome`; en otra máquina hay que ajustar esa
ruta. Regenerar pisa cualquier edición hecha a mano en el HTML y el CSS de esta carpeta.
`verify.py` siempre lista navegación propia de la web (botones, filtros, rótulos duplicados);
lo que importa es que no aparezcan párrafos, filas ni títulos del informe.
