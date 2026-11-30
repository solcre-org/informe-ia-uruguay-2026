"""Tanda final: los tres datos abiertos y las diez correcciones que cerró Firecrawl.

Cada reemplazo está respaldado por la fuente scrapeada; el detalle está en
auditorias/ronda4/ y en MESA-DE-EVALUACION.md.

Uso: python3 tools/corregir-tanda-final.py [--seco]
"""
import re
import sys

RUTA = "index.html"

CAMBIOS = [
    # --- 64 MW: no existe el contrato; es aritmética inversa ---
    ("64 MW en el cuerpo",
     "El proyecto fue rediseñado para refrigeración sin consumo de agua y contrató con UTE un suministro de 64 MW, equivalente a unos 560 GWh/año a plena capacidad.",
     "El proyecto fue rediseñado para refrigeración sin consumo de agua y acordó con UTE un consumo de hasta 420 GWh/año, con un máximo estimado del orden de 560 GWh/año a plena capacidad."),
    ("64 MW en el tooltip",
     "suministro UTE ampliado a 64 MW (~560 GWh/año a plena capacidad).",
     "acuerdo con UTE por hasta 420 GWh/año; el máximo estimado ronda los 560 GWh/año."),

    # --- Solaria: 500 MW en dos fases y 350 solares ---
    ("fases de Solaria",
     "con una primera fase de 200 MW en Canelones y una segunda en San José, y US$ 200 millones para una planta solar en Florida que lo abastecerá",
     "con 200 MW en Canelones y 300 en San José, y US$ 200 millones para 350 MW solares en Florida que lo abastecerán"),
    ("fases de Solaria (tooltip)",
     "primera fase de 200 MW en Canelones; zona franca; construcción desde 2027.",
     "200 MW en Canelones y 300 en San José; 350 MW solares; zona franca; construcción desde 2027."),

    # --- Antel: los US$ 8M no son el data center de Pando ---
    ("Pando",
     "Antel opera el data center de Pando (<span tabindex=\"0\" data-source=\"US$ 8M documentado por Presidencia feb 2026.\">US$ 8 millones</span>) y sumará un",
     "Antel opera el data center de Pando y sumó allí infraestructura de IA por <span tabindex=\"0\" data-source=\"US$ 8M documentado por Presidencia feb 2026: es la infraestructura de IA instalada dentro de Pando, no el costo del data center.\">US$ 8 millones</span>, y sumará un"),
    ("empleos de Antel",
     "(rutas 5 y 48, obras desde el primer trimestre de 2027, 250 empleos directos)",
     "(rutas 5 y 48, obras desde el primer trimestre de 2027, unos 250 empleos durante la construcción)"),

    # --- BID: no enmarca ni se suma ---
    ("BID en la p. 24",
     "suman más de US$ 6.500M en centros de datos, a lo que se agrega la Estrategia País del BID (ampliada a ~US$ 5.000M en agosto de 2026).",
     "suman más de US$ 6.500M en centros de datos. La Estrategia País del BID (ampliada a ~US$ 5.000M en agosto de 2026) es el programa de desembolsos del propio banco: no enmarca ni se suma a esa inversión privada."),
    ("BID en la p. 20",
     "El BID enmarcó estas inversiones en su Estrategia País 2026-2030,",
     "El BID tiene su propia Estrategia País 2026-2030, que no cubre estas inversiones privadas:"),

    # --- Sueldos del CENDIA ---
    ("sueldos de los llamados",
     "con remuneraciones de entre unos $ 65.800 y $ 183.600 por mes según el nivel",
     "con remuneraciones de entre $ 65.799 y $ 183.000 por mes según el nivel"),

    # --- GanaderIA ---
    ("GanaderIA y Bunge",
     "El otro caso agropecuario es GanaderIA, que estima el peso del ganado con drones y fue validada por Bunge en la Expo Rural 2026.",
     "El otro caso agropecuario es GanaderIA, que estima el peso del ganado con drones y se presentó en el panel que encabezó Bunge en la 138.ª Exposición Rural de Palermo, en julio de 2026."),

    # --- Nómade: la pregunta era por leyes u otras normativas ---
    ("Nómade (cuerpo)",
     "el <span tabindex=\"0\" data-source=\"Nómade (ago 2025). encuesta de Nómade solamente.\">69,6% respalda una regulación por ley</span> (Nómade, 2025)",
     "el <span tabindex=\"0\" data-source=\"Nómade (ago 2025). La pregunta era por regular la IA con leyes u otras normativas, no específicamente por una ley.\">69,6% respalda regularla con leyes u otras normativas</span> (Nómade, 2025)"),
    ("Nómade (tarjeta)",
     "Y el 69,6% respalda una regulación por ley.",
     "Y el 69,6% respalda regularla con leyes u otras normativas."),

    # --- Ceibal: la URL del informe está muerta; la nota vive en la diaria ---
    ("Ceibal: URL de la referencia",
     "https://ceibal.edu.uy/institucional/articulos/tres-de-cada-cuatro-docentes-en-uruguay-ya-utilizan-inteligencia-artificial-en-sus-practicas-educativas/",
     "https://ladiaria.com.uy/educacion/articulo/2026/5/tres-de-cada-cuatro-docentes-uruguayos-usan-ia-en-sus-practicas-educativas-segun-estudio-de-ceibal/"),

    # --- Advice/CUTI: las dos cifras que no existen y la conclusión que se cae ---
    ("Advice/CUTI: el párrafo",
     "La demanda del mercado, en cambio, cambió de signo dentro del propio período. Tras dos años de crecimiento explosivo (+192% en 2024, +174% en 2025), las vacantes para especialistas en IA cayeron 5,8% en el primer trimestre de 2026 (Advice/CUTI, 2026). Es un solo trimestre y conviene no sobreinterpretarlo, pero marca el fin de la fase en que bastaba con formar gente para que el mercado la absorbiera: la oferta educativa se expande justo cuando la demanda se enfría.",
     "La demanda del mercado, en cambio, cambió de signo dentro del propio período. Las vacantes del sector TI en su conjunto cayeron 5,8% en el primer trimestre de 2026, mientras las de especialistas en ciencia de datos e IA crecieron: 10,2% en las empresas de tecnología y 27,9% en el resto de los sectores (Advice/CUTI, 2026). No es que falte demanda de IA: es que el mercado tecnológico dejó de crecer como un bloque, y la oferta educativa se expande justo cuando el resto del sector se enfría."),

    ("fila de la Tabla 1: demanda",
     '<tr><td>Demanda especialistas IA</td><td>+192% (2024)</td><td>+174% (2025) · −5,8% vacantes Q1 2026</td><td><span class="badge b-mix">Mixto</span></td></tr>',
     '<tr><td>Demanda del sector TI</td><td>+2% (2024)</td><td>−5,8% vacantes Q1 2026 · IA +12,7% en el 1S</td><td><span class="badge b-mix">Mixto</span></td></tr>'),

    # --- Los 19 deepfakes con Orsi: sin respaldo ---
    ("deepfakes de Orsi",
     "De ese total, 19 utilizaban la imagen del presidente Orsi. ",
     ""),

    # --- La cita de la coordinadora: se atribuye sin comillas ---
    ("cita de la coordinadora (cuerpo)",
     "La coordinadora de la asignatura lo resumió así: «es evidente que los resultados de este año no podían deducirse de las tendencias de los años previos».",
     "Según la coordinación del curso, los resultados de 2025 no podían deducirse de las tendencias de los años previos."),
    ("cita de la coordinadora (anexo)",
     "la coordinadora del curso señala que los resultados «no podían deducirse de las tendencias de los años previos»",
     "según la coordinación del curso, los resultados no podían deducirse de las tendencias de los años previos"),
]


def main():
    seco = "--seco" in sys.argv
    h = open(RUTA, encoding="utf-8").read()
    original = h
    ok, fallidos = [], []
    for nombre, viejo, nuevo in CAMBIOS:
        n = h.count(viejo)
        if n == 0:
            fallidos.append(nombre)
            continue
        h = h.replace(viejo, nuevo)
        ok.append((nombre, n))

    print(f"aplicados {len(ok)} | sin encontrar {len(fallidos)}")
    for n, c in ok:
        print(f"   + {n} ({c})")
    for n in fallidos:
        print(f"   ! {n}  <-- revisar")

    for prohibido in ["+192%", "+174%", "183.600", "19 utilizaban la imagen",
                      "suministro de 64 MW", "validada por Bunge",
                      "respalda una regulación por ley"]:
        assert prohibido not in h, f"quedó {prohibido!r}"
    assert len(re.findall(r"<li[ >]", h)) == h.count("</li>")
    assert h.count("<div") == h.count("</div>")

    if seco:
        print("modo seco")
        return
    open(RUTA, "w", encoding="utf-8").write(h)
    print(f"escrito: {len(original)} -> {len(h)}")


if __name__ == "__main__":
    main()
