"""Discusión: los pares de cifras de fuentes distintas se aclaran, como pide «Cómo leer las cifras».

«Cuando en este informe aparecen dos cifras juntas, solo se comparan si salen del mismo
estudio y miden a la misma población; cuando no es así, se aclara.» El diagrama lateral de
la Discusión y las tarjetas de las tres tensiones ponían juntos datos de fuentes distintas
(22,5% de Microsoft frente a 6% de PwC, entre otros) sin decirlo.

Uso: python3 tools/corregir-discusion.py [--seco]
"""
import sys

RUTA = "index.html"

CAMBIOS = [
    ("diagrama: adopción y retorno",
     '<b>6%</b></div></div><div class="dg-grupo"><span class="dg-sub">Demanda y ley</span>',
     '<b>6%</b></div><small>Dos encuestas distintas: población (Microsoft, 2025) y CEO (PwC, 2026). '
     'Se leen en paralelo, no se restan; la comparación directa es 6% frente al 30% global de la misma encuesta.</small>'
     '</div><div class="dg-grupo"><span class="dg-sub">Demanda y ley</span>', 1),
    ("diagrama: demanda y ley",
     '<b>0</b></div></div><div class="dg-grupo"><span class="dg-sub">Cómputo e investigación</span>',
     '<b>0</b></div><small>Encuesta de Factum (2025) y proyectos ingresados al Parlamento a noviembre de 2026.</small>'
     '</div><div class="dg-grupo"><span class="dg-sub">Cómputo e investigación</span>', 1),
    ("diagrama: cómputo e investigación",
     '<small>Google y Solaria; I+D de 2023 (ANII).</small>',
     '<small>Inversión anunciada por Google y Solaria, a ejecutar en varios años; gasto en I+D de un solo año (2023, ANII).</small>', 1),
    ("tarjetas de las tensiones",
     '<h3>Tres tensiones</h3><p>Para cada una, el dato que la muestra y lo que implica.</p>',
     '<h3>Tres tensiones</h3><p>Para cada una, el dato que la muestra y lo que implica. '
     'Las dos cifras de cada tarjeta vienen de fuentes distintas: marcan un contraste, no se restan.</p>', 1),
]


def main():
    seco = "--seco" in sys.argv
    h = open(RUTA, encoding="utf-8").read()
    fallidos = []
    for nombre, viejo, nuevo, esperado in CAMBIOS:
        n = h.count(viejo)
        if n != esperado:
            fallidos.append(f"{nombre} (encontrado {n})")
            continue
        h = h.replace(viejo, nuevo)
        print(f"   + {nombre}")
    for f in fallidos:
        print(f"   ! {f}  <-- revisar")
    assert h.count("<div") == h.count("</div>")
    if seco or fallidos:
        sys.exit("no se escribe" if fallidos else 0)
    open(RUTA, "w", encoding="utf-8").write(h)
    print("escrito")


if __name__ == "__main__":
    main()
