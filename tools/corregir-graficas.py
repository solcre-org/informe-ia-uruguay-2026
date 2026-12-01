"""Gráficas: correcciones de proporciones y enlaces que no coincidían con los datos.

- Semáforo del capítulo 4: la barra apilada tenía 2 rojos y 2 mixtos, pero la lista
  tiene 3 «sin cambios / se consolida» (rojo) y 1 «señal mixta».
- Índice alfabético de Referencias: se había quitado la M, pero hay cuatro entradas con M
  (MercoPress, Microsoft y dos ministerios). Se recupera la letra y su ancla.
- Ícono de la Tensión 3: con la escala de la columna mayor (Solaria, US$ 5.700M), Google
  (US$ 850M) mide 3,0 y no 4,1, y la meta del 1% del PIB (~US$ 772M) va en 2,7, no en 3,3.
  La columna gris de I+D (US$ 548M = 1,9) ya estaba bien.
- Figuras 1 y B.1: pedían «Plus Jakarta Sans», que la página no carga; caían en la fuente
  del sistema. Pasan a Open Sans, la tipografía del cuerpo.

Uso: python3 tools/corregir-graficas.py [--seco]
"""
import sys

RUTA = "index.html"

CAMBIOS = [
    ("semáforo: proporción de estados",
     '<i class="b-bad" style="flex:2"></i><i class="b-flat" style="flex:2"></i><i class="b-mix" style="flex:2"></i>',
     '<i class="b-bad" style="flex:3"></i><i class="b-flat" style="flex:2"></i><i class="b-mix" style="flex:1"></i>', 1),
    ("referencias: vuelve la letra M",
     '<a href="#ref-l">L</a><a href="#ref-n">N</a>',
     '<a href="#ref-l">L</a><a href="#ref-m">M</a><a href="#ref-n">N</a>', 1),
    ("referencias: ancla de la M",
     '<p style="padding-left:2em;text-indent:-2em">MercoPress',
     '<p id="ref-m" style="padding-left:2em;text-indent:-2em">MercoPress', 1),
    ("ícono 3: columna de Google (área)",
     '<path class="ic-area ic-barra" d="M1.5 23.5V19.4H6.5V23.5"/>',
     '<path class="ic-area ic-barra" d="M1.5 23.5V20.5H6.5V23.5"/>', 1),
    ("ícono 3: columna de Google (trazo)",
     '<path class="ic-a" d="M1.5 23.5V19.4H6.5V23.5"/>',
     '<path class="ic-a" d="M1.5 23.5V20.5H6.5V23.5"/>', 1),
    ("ícono 3: meta del 1%",
     '<path class="ic-meta" d="M15.5 20.2H23.5"/>',
     '<path class="ic-meta" d="M15.5 20.8H23.5"/>', 1),
    ("tipografía de las figuras SVG",
     "'Plus Jakarta Sans',sans-serif", "'Open Sans',sans-serif", None),
]


def main():
    seco = "--seco" in sys.argv
    h = open(RUTA, encoding="utf-8").read()
    fallidos = []
    for nombre, viejo, nuevo, esperado in CAMBIOS:
        n = h.count(viejo)
        if n == 0 or (esperado is not None and n != esperado):
            fallidos.append(f"{nombre} (encontrado {n})")
            continue
        h = h.replace(viejo, nuevo)
        print(f"   + {nombre} ({n})")
    for f in fallidos:
        print(f"   ! {f}  <-- revisar")
    assert 'id="ref-m"' in h and h.count('href="#ref-m"') == 1
    if seco or fallidos:
        sys.exit("no se escribe" if fallidos else 0)
    open(RUTA, "w", encoding="utf-8").write(h)
    print("escrito")


if __name__ == "__main__":
    main()
