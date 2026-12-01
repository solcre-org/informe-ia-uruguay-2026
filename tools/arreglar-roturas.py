"""Arregla lo que rompió la tanda anterior (reportado por Antonio).

1. B.1: la síntesis quedó duplicada — la frase vieja y la nueva dicen lo mismo.
2. Cap. 4: «de todos modos» quedó sin antecedente al borrarse la frase anterior, y seguía
   la otra frase defensiva («Un diagnóstico vale poco…»).
3. Anexo B: al sacar la advertencia quedó la afirmación, y el informe se atribuye una
   validación que no tiene (los siete análisis salen de los mismos datos).
4. 2.3: «Dos hitos empresariales de dos empresas uruguayas distintas.» es una frase sin verbo.
5. B.5: Google y Solaria son privadas, Antel es estatal; y sobra la línea del BID en el N1.

Uso: python3 tools/arreglar-roturas.py [--seco]
"""
import re
import sys

RUTA = "index.html"

CAMBIOS = [
    ("B.1 · se borra la frase duplicada",
     "El tercer puesto es un hecho textualmente confirmado, pero es la punta de un perfil asimétrico: fortaleza de Estado digital, datos y adopción, contra debilidad persistente en I+D, talento avanzado y sector tecnológico privado. El tercer puesto se apoya en el Estado digital, los datos y la adopción; la I+D y el talento avanzado siguen débiles, y el puntaje agregado no lo muestra.",
     "El tercer puesto se apoya en el Estado digital, los datos y la adopción; la I+D y el talento avanzado siguen débiles, y el puntaje agregado no lo muestra."),

    ("cap. 4 · se va la frase defensiva",
     "<p>Un diagnóstico vale poco cuando no hay forma de comprobar después si era correcto. Las tres tensiones descritas admiten desenlaces opuestos,",
     "<p>Las tres tensiones descritas admiten desenlaces opuestos,"),

    ("cap. 4 · se va «de todos modos»",
     "Las siete se publican de todos modos, en fuentes que ya existen y con periodicidad conocida, así que la próxima edición podrá contrastar este diagnóstico con lo que efectivamente pasó, en lugar de escribir uno nuevo desde cero.",
     "Las siete se publican en fuentes que ya existen y con periodicidad conocida, así que la próxima edición podrá contrastar este diagnóstico con lo que efectivamente pasó, en lugar de escribir uno nuevo desde cero."),

    ("Anexo B · se va la afirmación de validación",
     " Que siete análisis converjan en el mismo diagnóstico indica que el patrón está en los datos y no en la redacción de un pasaje.",
     ""),

    ("2.3 · frase sin verbo",
     "<p>Dos hitos empresariales de dos empresas uruguayas distintas. dLocal,",
     "<p>Dos hitos empresariales de dos empresas uruguayas distintas: dLocal,"),

    ("B.5 · Antel es estatal",
     "«Uruguay acumula inversión privada en infraestructura de IA (Google ~US$ 850M, Solaria ~US$ 5.700M, Antel US$ 70M) mientras la inversión nacional en I+D permanece en 0,71% del PIB (meta: 1%)»",
     "«Uruguay acumula inversión en infraestructura de IA (Google ~US$ 850M y Solaria ~US$ 5.700M, privadas; Antel US$ 70M, estatal) mientras la inversión nacional en I+D permanece en 0,71% del PIB (meta: 1%)»"),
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
