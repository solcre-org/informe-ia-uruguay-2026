"""Correcciones verificadas del 30-nov-2026, segunda tanda.

Cada reemplazo está respaldado por fuente primaria comprobada:

1. ILIA — «pasó a tres dimensiones en lugar de cuatro» es falso: el índice tuvo tres
   dimensiones en 2024, 2025 y 2026 (ilia2024.txt l.311; ilia2025.txt l.651;
   ilia2026.txt l.725 y 1025). Y el desglose de 2026 estaba mal rotulado: la tabla oficial
   (ilia2026.txt l.776) da Uruguay 67,0 total / Factores habilitantes 61,0 / I+D+A 65,1 /
   Gobernanza 79,4; los 67,5 son la subdimensión Infraestructura (l.1650).
2. SENCI — el nombre oficial es «Secretaría Nacional de Ciencia y Valorización del
   Conocimiento» (gub.uy, secretaría dependiente de Presidencia).
3. Di Martino — su propio CV: PhD in Engineering and Signal Processing, Universidad de la
   República, 2011-2015; Chercheur Associé en la École Normale Supérieure 2015-2016;
   Postdoctoral Associate y Assistant Research Professor en Duke 2018-2024; hoy Full
   Professor en la Universidad Católica del Uruguay (matiasdm.github.io).
4. Energía (Tabla 5) — la propia Tabla 4 define «se consolida» como «se aprueban nuevas
   instalaciones sin marco de asignación», que es exactamente lo que describe la fila.
5. Cita del Anexo B.2 — el ILIA 2025 (l.10114) no dice lo que el informe pone entre
   comillas: plantea un riesgo sobre los documentos, no una carencia de las estrategias.

Uso: python3 tools/corregir-validados.py [--seco]
"""
import sys

RUTA = "index.html"

CAMBIOS = [
    ("ILIA: desglose y la falsa «cuarta dimensión»",
     "El ILIA 2026 también publica el desglose (gobernanza 79,4; infraestructura 67,5; I+D y adopción 65,1), pero pasó a tres dimensiones en lugar de cuatro, así que no se grafica en la misma serie.",
     "El ILIA 2026 también publica el desglose (gobernanza 79,4; factores habilitantes 61,0; I+D y adopción 65,1), pero amplió la medición a 126 subindicadores, así que no se grafica en la misma serie."),

    ("2.1: la dimensión es Factores habilitantes",
     "79,4 puntos en gobernanza y 67,5 en infraestructura",
     "79,4 puntos en gobernanza y 61,0 en factores habilitantes (67,5 en la subdimensión de infraestructura)"),

    ("título de la Figura 1: son subdimensiones",
     "Figura 1. Dimensiones del ILIA de Uruguay: gobernanza e infraestructura suben, talento humano baja",
     "Figura 1. Subdimensiones del ILIA de Uruguay: gobernanza e infraestructura suben, talento humano baja"),

    ("SENCI: nombre oficial y concordancia",
     "con la Secretaría Nacional de Ciencia (SENCI) y la ANII como socio implementador",
     "con la Secretaría Nacional de Ciencia y Valorización del Conocimiento (SENCI) y la ANII como socios implementadores"),

    ("Di Martino: doctorado, Francia, Duke y universidad actual",
     "Di Martino, ingeniero eléctrico y docente de la Universidad de la República, hizo su doctorado en aprendizaje automático entre Uruguay y Francia y trabajó siete años en visión por computadora en la Universidad de Duke.",
     "Di Martino, ingeniero eléctrico, hizo su doctorado en ingeniería y procesamiento de señales en la Universidad de la República (2011-2015), fue investigador asociado en la École Normale Supérieure de Francia y trabajó como investigador en visión por computadora en la Universidad de Duke; hoy es profesor titular en la Universidad Católica."),

    ("Tabla 5: Energía se consolida, no «cambió»",
     '<i class="punto b-mix"></i>Nov. 2026: Cambió</span></header><h3>Energía</h3>',
     '<i class="punto b-bad"></i>Nov. 2026: Se consolida</span></header><h3>Energía</h3>'),

    ("Tabla 5: el texto del estado de Energía",
     'title="Solaria suma 200 MW de centros de datos con generación solar propia"',
     'title="Solaria suma 200 MW de centros de datos sin un criterio publicado de asignación"'),

    ("Anexo B.2: la cita del ILIA no era literal",
     "El propio ILIA 2025 autocritica su objeto: «las estrategias nacionales carecen de presupuesto, implementación y evaluación, declaraciones sin acción».",
     "El propio ILIA 2025 advierte que «se corre el riesgo de que estos documentos se conviertan en visiones declarativas con escasa vinculación presupuestaria, sin indicadores de impacto ni mecanismos de evaluación»."),
]


def main():
    seco = "--seco" in sys.argv
    h = open(RUTA, encoding="utf-8").read()
    original = h
    ok, fallidos = [], []

    for nombre, viejo, nuevo in CAMBIOS:
        if h.count(viejo) == 0:
            fallidos.append(nombre)
            continue
        n = h.count(viejo)
        h = h.replace(viejo, nuevo)
        ok.append((nombre, n))

    print(f"aplicados {len(ok)} | sin encontrar {len(fallidos)}")
    for n, c in ok:
        print(f"   + {n} ({c})")
    for n in fallidos:
        print(f"   ! {n}")

    for prohibido in ["pasó a tres dimensiones",
                      "aprendizaje automático entre Uruguay y Francia",
                      "Secretaría Nacional de Ciencia (SENCI)",
                      "carecen de presupuesto",
                      "Nov. 2026: Cambió"]:
        assert prohibido not in h, f"quedó {prohibido!r}"
    assert h.count("<div") == h.count("</div>")

    if seco:
        print("modo seco")
        return
    open(RUTA, "w", encoding="utf-8").write(h)
    print(f"escrito: {len(original)} -> {len(h)}")


if __name__ == "__main__":
    main()
