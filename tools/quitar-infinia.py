"""Saca a Infinia de la canasta de rondas de IA (30-nov-2026).

Infinia no es una startup de IA: su comunicado de ronda (9-jul-2026) y FinTech Global la
describen como capa de infraestructura financiera que conecta la banca tradicional con los
rieles de activos digitales, y la propia Tabla 2 del informe la rotula «Infraestructura
bancaria». El título de la tabla y el texto dicen «startups de IA», así que no corresponde.

Recálculo (montos del propio informe):
  total anterior        56,3M en 9 rondas
  menos Infinia         13,5M  ->  42,8M en 8 rondas
  sin Centinel          41,3M  (antes 54,8M)
  concentración         Zapia + Strike = 32,8M = 77% del total (antes 46,3M = 80%)

Uso: python3 tools/quitar-infinia.py [--seco]
"""
import sys

RUTA = "index.html"

CAMBIOS = [
    ("texto de la sección",
     "El período 2025-2026 registró nueve rondas de inversión en startups uruguayas de IA, verificadas por un total superior a US$ 56 millones (Tabla 2).",
     "El período 2025-2026 registró ocho rondas de inversión en startups uruguayas de IA, verificadas por un total superior a US$ 42 millones (Tabla 2)."),

    ("fila de la tabla",
     '      <tr><td>Infinia</td><td>Serie A</td><td><span tabindex="0" data-source="The SaaS News + El Observador. Jul 2026.">13,5M</span></td><td>Infraestructura bancaria</td><td>Bain Capital, Variant Fund (con Y Combinator)</td></tr>\n',
     ''),

    ("barra de la figura",
     '    <div class="gap-row">\n      <div class="gap-label"><span class="gap-name">Infinia<small>Infraestructura bancaria · Serie A (Bain + Y Combinator, jul 2026)</small></span><span class="gap-val">$13,5M</span></div>\n      <div class="gap-track"><div class="gap-fill" style="--w:70%"></div></div>\n    </div>\n',
     ''),

    ("nota de la figura (rondas)",
     "Nueve rondas verificadas por un total de más de US$ 56M.",
     "Ocho rondas verificadas por un total de más de US$ 42M."),

    ("nota de la figura (suma)",
     "La suma de montos declarados es US$ 56,3M; las seis rondas menores suman US$ 10,0M.",
     "La suma de montos declarados es US$ 42,8M; las seis rondas menores suman US$ 10,0M."),

    ("nota de Centinel",
     "Sin ella, las rondas suman unos US$ 54,8 millones.",
     "Sin ella, las rondas suman unos US$ 41,3 millones."),

    ("cita del Anexo B.4",
     "«Nueve rondas verificadas en startups uruguayas de IA por más de US$ 56 millones (2025–2026),",
     "«Ocho rondas verificadas en startups uruguayas de IA por más de US$ 42 millones (2025–2026),"),

    ("título del B.4 (nav y encabezado)",
     "El capital que llega de afuera: nueve rondas y ningún fondo local",
     "El capital que llega de afuera: ocho rondas y ningún fondo local"),

    ("concentración de cabecera",
     "Concentración de cabecera: Zapia, Strike e Infinia suman US$ 46,3M (~80% del total); las seis restantes, ~US$ 10,0M.",
     "Concentración de cabecera: Zapia y Strike suman US$ 32,8M (~77% del total); las seis restantes, ~US$ 10,0M."),

    ("patrón geográfico",
     "en 4 de 9 casos (Arkimedes, Foliume, Centinel, hiSofi)",
     "en 4 de 8 casos (Arkimedes, Foliume, Centinel, hiSofi)"),

    ("síntesis del B.4",
     "La tabla de nueve rondas es real en su literalidad, con más de US$ 56M verificables",
     "La tabla de ocho rondas es real en su literalidad, con más de US$ 42M verificables"),

    ("suma declarada en el N1 del B.4",
     "La suma de los montos declarados de la Tabla 2 da US$ 56,3M (metaBIX figura con ~US$ 1M).",
     "La suma de los montos declarados de la Tabla 2 da US$ 42,8M (metaBIX figura con ~US$ 1M)."),
]

# nota nueva, se inserta después de la de Centinel
NOTA_ANCLA = "Sin ella, las rondas suman unos US$ 41,3 millones."
NOTA_NUEVA = (" No se incluye a Infinia (Serie A de US$ 13,5M, jul-2026): su producto es "
              "infraestructura financiera que conecta la banca tradicional con los activos "
              "digitales, no inteligencia artificial.")


def main():
    seco = "--seco" in sys.argv
    h = open(RUTA, encoding="utf-8").read()
    original = h
    aplicados, fallidos = [], []

    for nombre, viejo, nuevo in CAMBIOS:
        n = h.count(viejo)
        if n == 0:
            fallidos.append(nombre)
            continue
        h = h.replace(viejo, nuevo)
        aplicados.append((nombre, n))

    if NOTA_ANCLA in h and "No se incluye a Infinia" not in h:
        h = h.replace(NOTA_ANCLA, NOTA_ANCLA + NOTA_NUEVA, 1)
        aplicados.append(("nota de exclusión", 1))

    print(f"aplicados: {len(aplicados)} | sin encontrar: {len(fallidos)}")
    for n, c in aplicados:
        print(f"   + {n} ({c})")
    for n in fallidos:
        print(f"   ! {n}: NO encontrado")

    for prohibido in ["nueve rondas", "US$ 56,3M", "US$ 56 millones", "US$ 54,8"]:
        assert prohibido not in h, f"quedó {prohibido!r}"
    assert "Infinia" in h  # la mención de la nota debe quedar
    assert h.count("<table") == h.count("</table>")

    if seco:
        print("modo seco: no se escribió")
        return
    open(RUTA, "w", encoding="utf-8").write(h)
    print(f"escrito: {len(original)} -> {len(h)} bytes")


if __name__ == "__main__":
    main()
