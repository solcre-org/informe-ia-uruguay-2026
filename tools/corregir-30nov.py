"""Correcciones del 30-nov-2026 sobre index.html (idempotente).

Aplica sólo los cambios verificados contra la fuente primaria o contra el propio
informe, y que no obligan a recalcular ninguna otra cifra:

1. «71 fuentes» -> «70 fuentes». La lista de referencias tiene 70 entradas, iguales
   a las 70 del PDF. Es un error de conteo del contador.
2. Panel de cifras: «US$ 6.550M» -> «US$ 6.500M» (2 apariciones). El texto del
   propio informe dice «más de US$ 6.500 millones» cinco veces; el 6.550 sólo
   existía en los dos paneles y contaba además la planta solar.
3. Tooltip de la tarjeta del ILIA: se agrega «Colombia 56,8», que está en la tabla
   oficial del índice (ilia2026.txt l.776) y era el único número del gráfico sin
   respaldo en su propia nota.
4. «sin un criterio público sobre a cambio de qué» -> «sin un criterio público
   sobre qué se gana y a cambio de qué»: la preposición doble quedó de dos
   versiones del párrafo pegadas.

Uso:
    python3 tools/corregir-30nov.py            # aplica
    python3 tools/corregir-30nov.py --seco     # sólo informa
"""
import sys

RUTA = "index.html"

CAMBIOS = [
    ("contador de fuentes",
     '<span class="pl-meta">71 fuentes</span>',
     '<span class="pl-meta">70 fuentes</span>'),
    ("panel: data centers (1)",
     '<b>US$ 6.550M</b></div><div class="dg-fila yo"><span class="dg-et">I+D nacional por año</span>',
     '<b>US$ 6.500M</b></div><div class="dg-fila yo"><span class="dg-et">I+D nacional por año</span>'),
    ("panel: data centers (2)",
     '<b>US$ 6.550M</b><span>en data centers anunciados</span>',
     '<b>US$ 6.500M</b><span>en data centers anunciados</span>'),
    ("tooltip ILIA: Colombia",
     'Uruguay 67,0; 20 países.',
     'Uruguay 67,0; Colombia 56,8; 20 países.'),
    ("frase de la plataforma",
     'sin un criterio público sobre a cambio de qué.',
     'sin un criterio público sobre qué se gana y a cambio de qué.'),
]


def main():
    seco = "--seco" in sys.argv
    h = open(RUTA, encoding="utf-8").read()
    original = h
    aplicados, ya = [], []

    for nombre, viejo, nuevo in CAMBIOS:
        if nuevo in h and viejo not in h:
            ya.append(nombre)
            continue
        n = h.count(viejo)
        if n == 0:
            print(f"  ! {nombre}: no encontrado (¿ya aplicado o cambió el HTML?)")
            continue
        h = h.replace(viejo, nuevo)
        aplicados.append((nombre, n))

    print(f"aplicados: {len(aplicados)} | ya estaban: {len(ya)}")
    for nombre, n in aplicados:
        print(f"   + {nombre} ({n} ocurrencia/s)")
    for nombre in ya:
        print(f"   = {nombre} (ya aplicado)")

    # controles: los errores no pueden quedar, y el resto del archivo no puede encogerse
    for prohibido in ["71 fuentes", "US$ 6.550M", "sobre a cambio de qué"]:
        assert prohibido not in h, f"quedó {prohibido!r}"
    assert abs(len(h) - len(original)) < 400, "el archivo cambió de tamaño fuera de lo esperado"
    assert h.count("<html") == 1 and h.count("</html>") == 1

    if seco:
        print("modo seco: no se escribió nada")
        return
    if h != original:
        open(RUTA, "w", encoding="utf-8").write(h)
        print(f"escrito {RUTA}: {len(original)} -> {len(h)} bytes")
    else:
        print("sin cambios")


if __name__ == "__main__":
    main()
