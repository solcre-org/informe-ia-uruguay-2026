"""Tanda B: las síntesis del Anexo B se escriben como hipótesis.

Regla: una frase con lo que muestran los datos y otra con la hipótesis, presentada como
hipótesis. Sin aforismos ni predicciones. Se mantiene la estructura de cuatro niveles: sacar
el N4 implicaba cambiar el título, el índice, la figura B.1, la introducción y el cierre.

Uso: python3 tools/anexoB-hipotesis.py [--seco]
"""
import re
import sys

RUTA = "index.html"

CAMBIOS = [
    ("B.1 · el tercer puesto",
     "Lo que sostiene ese tercer puesto son insumos institucionales, no resultados científicos, y esa diferencia es justamente la que el ranking no muestra.",
     "El tercer puesto se apoya en el Estado digital, los datos y la adopción; la I+D y el talento avanzado siguen débiles, y el puntaje agregado no lo muestra."),

    ("B.2 · las dos curvas",
     "Uruguay optimiza lo declarable y descuida lo construible: la gobernanza sube porque declarar estrategias y comités es barato, rápido y puntuable; el talento cae porque formarlo exige décadas, presupuesto e incentivos que ningún ranking ni ciclo electoral recompensa. Las dos curvas llevan años separándose, y el país comunica la que sube mientras pierde la que baja.",
     "Hipótesis: la gobernanza sube más rápido porque crear estrategias y comités es barato y suma en los índices, mientras que formar talento lleva años de inversión que ningún ciclo de gobierno ve terminar. Entre 2024 y 2025 las dos curvas se separaron."),

    ("B.4 · el modelo mental",
     "El modelo mental dominante («mercado chico, capital extranjero es la única vía, fundar para el mundo es lo natural») reproduce la dependencia que dice explicar, porque nadie diseña la capa financiera local que el propio relato declara inexistente.",
     "Hipótesis: mientras se dé por hecho que en un mercado chico el capital grande solo puede venir de afuera, nadie tiene incentivos para armar un fondo local que lidere rondas grandes."),

    ("B.5 · el patrón de la celulosa",
     "El patrón es el de la celulosa, el puerto y las zonas francas: el país plataforma provee territorio y energía, y lo que captura es empleo. Si los incentivos no cambian, el contraste se va a profundizar, y el país que fue plataforma logística será plataforma de cómputo.",
     "Hipótesis: el patrón se parece al de otras grandes inversiones extranjeras, como la celulosa o las zonas francas. El país aporta territorio y energía y se queda con empleo y renta; si se mantiene, el cómputo seguiría el mismo camino."),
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
    if seco:
        print("seco")
        return
    open(RUTA, "w", encoding="utf-8").write(h)
    print(f"escrito {len(original)} -> {len(h)}")


if __name__ == "__main__":
    main()
