"""Correcciones de la revisión de claridad (artifact del 30-nov, segunda tanda).

Casi todas son errores de precisión, y varias las introdujimos al corregir la ronda anterior
(sacar a Infinia dejó a Bain y Y Combinator sin sustento; cambiar la fila del BID en 2.7 no se
propagó al Anexo B.5; la Tabla 1 y el cuerpo mezclan 1S con 1T).

Uso: python3 tools/corregir-claridad.py [--seco]
"""
import re
import sys

RUTA = "index.html"

CAMBIOS = [
    ("concordancia: anular los parciales",
     "la proporción de notas «excelente» pasó del 11,9% al 48,3%, y los propios docentes pidieron anularlos.",
     "la proporción de notas «excelente» pasó del 11,9% al 48,3%, y los propios docentes pidieron anular los parciales."),

    ("doble «mientras»",
     "Mientras la gobernanza de IA mejoró",
     "Entre 2024 y 2025, la gobernanza de IA mejoró"),

    ("GARI: no es una corrección",
     "cifra que corrige la edición anterior, donde figuraba con 62,21 puntos y el puesto 47 global.",
     "frente a los 62,21 puntos y el puesto 47 de la edición 2024, que mide otra metodología."),

    ("inversores sin Infinia",
     "Las rondas de mayor envergadura provinieron de fondos internacionales (FinTech Collective, Bain Capital, Y Combinator), sin un fondo local",
     "Las rondas de mayor envergadura provinieron de fondos internacionales (Prosus Ventures, FinTech Collective, NXTP Ventures), sin un fondo local"),

    ("Zapia es el producto de BrainLogic",
     "Zapia incluye la ronda de BrainLogic AI (~US$ 5M), producto de la misma empresa (por eso no aparece como barra separada).",
     "Zapia es el producto de BrainLogic AI e incluye una ronda de esa empresa (~US$ 5M), por eso no aparece como barra separada."),

    ("B.5: el BID no es inversión en infraestructura",
     "«Uruguay acumula inversión en infraestructura de IA (Google ~US$ 850M, Solaria ~US$ 5.700M, Antel US$ 70M, BID 2026–2030 ~US$ 5.000M) pero la inversión nacional en I+D permanece en 0,71% del PIB (meta: 1%)»",
     "«Uruguay acumula inversión privada en infraestructura de IA (Google ~US$ 850M, Solaria ~US$ 5.700M, Antel US$ 70M) mientras la inversión nacional en I+D permanece en 0,71% del PIB (meta: 1%)»"),

    ("notas internas de edición (LATU)",
     " Convenio del 5-sep-2025. La versión anterior presentaba el 97% como precisión alcanzada",
     " Convenio del 5-sep-2025"),

    ("notas internas de edición (Tryolabs)",
     "Tryolabs Newsroom. La versión anterior decía «una de las nueve AI-native services partners a nivel global, la única de América Latina»: no verificable",
     "Tryolabs Newsroom"),

    ("Tabla 1 y cuerpo: mismo período",
     "−5,8% vacantes Q1 2026 · IA +12,7% en el 1S",
     "−5,8% vacantes 1T 2026 · IA +12,7% en el 1S"),

    ("el desglose del 12,7%",
     "las de especialistas en ciencia de datos e IA crecieron: 10,2% en las empresas de tecnología y 27,9% en el resto de los sectores (Advice/CUTI, 2026)",
     "las de especialistas en ciencia de datos e IA crecieron 12,7% en el semestre: 10,2% en las empresas de tecnología y 27,9% en el resto de los sectores (Advice/CUTI, 2026)"),

    ("Brasil repetido en la conclusión",
     "El podio regional lo lideran Chile (71,4 pts) y Brasil (68,4 pts en el ILIA 2026), con Uruguay (67,0 pts) a 1,4 puntos de Brasil (68,4 pts).",
     "El podio regional lo lideran Chile (71,4 pts) y Brasil (68,4 pts), con Uruguay (67,0) a 1,4 puntos del segundo."),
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
    assert h.count("<div") == h.count("</div>")
    assert len(re.findall(r"<li[ >]", h)) == h.count("</li>")
    if seco:
        print("seco")
        return
    open(RUTA, "w", encoding="utf-8").write(h)
    print(f"escrito {len(original)} -> {len(h)}")


if __name__ == "__main__":
    main()
