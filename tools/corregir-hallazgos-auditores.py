"""Cuatro correcciones que la ronda de auditores encontró pendientes en la web.

1. Semáforo del capítulo 4: la tarjeta de Energía ya decía «Se consolida», pero el resumen
   en semáforo seguía en «Cambió». La Tabla 4 define «se consolida» como «se aprueban nuevas
   instalaciones sin marco de asignación», que es lo que describe la fila.
2. Definición del ILIA en la p. 6: decía «infraestructura, talento, gobernanza y adopción»,
   que son cuatro cosas y mezcla dimensiones con subdimensiones. El índice tiene tres
   dimensiones (ilia2024 l.311, ilia2025 l.651, ilia2026 l.725).
3. Glosario, SENCI: faltaba «y Valorización del Conocimiento» (gub.uy). Ya estaba corregida
   en el cuerpo, no en el glosario.
4. Glosario, UTE: faltaba «Administración Nacional de».

Uso: python3 tools/corregir-hallazgos-auditores.py [--seco]
"""
import re
import sys

RUTA = "index.html"

CAMBIOS = [
    ("semáforo: Energía se consolida",
     '<li><i class="punto b-mix"></i><span>Energía</span><b>Cambió</b></li>',
     '<li><i class="punto b-bad"></i><span>Energía</span><b>Se consolida</b></li>'),

    ("definición del ILIA en la p. 6",
     "mide, sobre 100 puntos, qué tan preparado está un país latinoamericano para la IA: infraestructura, talento, gobernanza y adopción.",
     "mide, sobre 100 puntos, qué tan preparado está un país latinoamericano para la IA en tres dimensiones: factores habilitantes (infraestructura, datos y talento humano), investigación, desarrollo y adopción, y gobernanza."),

    ("glosario: SENCI",
     "<li><strong>SENCI</strong>: Secretaría Nacional de Ciencia (organismo del Poder Ejecutivo).</li>",
     "<li><strong>SENCI</strong>: Secretaría Nacional de Ciencia y Valorización del Conocimiento (organismo del Poder Ejecutivo).</li>"),

    ("glosario: UTE",
     "<li><strong>UTE</strong>: Usinas y Trasmisiones Eléctricas (empresa estatal de energía).</li>",
     "<li><strong>UTE</strong>: Administración Nacional de Usinas y Trasmisiones Eléctricas (empresa estatal de energía).</li>"),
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
        h = h.replace(viejo, nuevo)
        ok.append(nombre)
    print(f"aplicados {len(ok)} | sin encontrar {len(fallidos)}")
    for n in ok:
        print("   +", n)
    for n in fallidos:
        print("   !", n)
    assert "Energía</span><b>Cambió" not in h
    assert h.count("<div") == h.count("</div>")
    assert len(re.findall(r"<li[ >]", h)) == h.count("</li>")
    if seco:
        print("seco")
        return
    open(RUTA, "w", encoding="utf-8").write(h)
    print(f"escrito {len(original)} -> {len(h)}")


if __name__ == "__main__":
    main()
