"""Tanda A: defensa excesiva, muletillas y tríos decorativos.

Basado en la propuesta del 30-nov (grupos 1, 2 y 3). Los cambios que arrastran otras partes
se resuelven en el mismo reemplazo: el cierre del Anexo B pasa de «independientes» a
«distintas» porque la frase que aclaraba que los siete análisis salen de los mismos datos ya
se había quitado; y la salvedad del GIRAI queda remitida a 2.1 en vez de repetirse.

Uso: python3 tools/corregir-defensa-muletillas.py [--seco]
"""
import re
import sys

RUTA = "index.html"

CAMBIOS = [
    # --- 1. el informe se defiende demasiado ---
    ("cap. 4: la defensa",
     "Ninguna de las siete depende de que este informe acierte. Las siete se publican de todos modos, en fuentes que ya existen y con periodicidad conocida, de manera que la próxima edición podrá medir este diagnóstico con el registro en la mano, en lugar de escribir uno nuevo desde cero.",
     "Las siete se publican de todos modos, en fuentes que ya existen y con periodicidad conocida, así que la próxima edición podrá contrastar este diagnóstico con lo que efectivamente pasó, en lugar de escribir uno nuevo desde cero."),

    ("Anexo B: la promesa de Sobre este informe",
     "Es un informe de investigación, no un artículo revisado por pares: los datos verificables y la interpretación van separados, y cada inferencia está marcada como tal.",
     "Es un informe de investigación, no un artículo revisado por pares: los datos verificables van separados de la interpretación, y esa separación se detalla en el Anexo B."),

    ("Anexo B: «independientes» por «distintas»",
     "La repetición de ese patrón en dimensiones independientes (índices, inversión, adopción, legislación)",
     "La repetición de ese patrón en dimensiones distintas (índices, inversión, adopción, legislación)"),

    ("Anexo B: se va la vuelta de tuerca",
     "El séptimo agrega una vuelta de tuerca: en el único terreno donde esa distancia ya produjo un efecto medible",
     "El séptimo agrega un caso: en el único terreno donde esa distancia ya produjo un efecto medible"),

    # --- 2. «conviene» y familia ---
    ("cómo leer: se borra la frase",
     "Este informe usa tres índices internacionales que se parecen entre sí pero miden cosas distintas. Conviene tenerlos separados antes de entrar en los números.",
     "Este informe usa tres índices internacionales que se parecen entre sí pero miden cosas distintas."),

    ("2.1: el GIRAI sin «conviene»",
     "un dato que conviene leer con cuidado: su puntaje absoluto mejoró de 44,09 a 56,99 puntos.",
     "aunque su puntaje absoluto mejoró de 44,09 a 56,99 puntos."),

    ("Tensión 2: la salvedad remite a 2.1",
     "apunta en la misma dirección, con una salvedad que conviene explicitar: el puntaje absoluto de Uruguay subió de 44,09 a 56,99 puntos. Lo que cayó fue la posición, no el puntaje: los demás avanzaron más rápido.",
     "apunta en la misma dirección, aunque, como se vio en 2.1, lo que cayó fue la posición y no el puntaje: los demás avanzaron más rápido."),

    ("Anexo C · 01",
     "Por eso conviene mirarlo de cerca: si funciona, es la primera señal",
     "Si funciona, es la primera señal"),

    ("Anexo C · 06",
     "Hay un detalle de los llamados que conviene tener presente: las bases aclaran",
     "Las bases de los llamados aclaran"),

    ("2.3: se va «merecen mención particular»",
     "Dos hitos empresariales, protagonizados por dos empresas uruguayas distintas, merecen mención particular. dLocal,",
     "Dos hitos empresariales de dos empresas uruguayas distintas. dLocal,"),

    ("B.7: se va «vale la pena mirarla»",
     "Esta ya lo produjo, y es pequeño, reversible y perfectamente documentado. Por eso vale la pena mirarla: es el ensayo general de lo que viene.",
     "Esta ya lo produjo, y es pequeño, reversible y perfectamente documentado."),

    # --- 3. tríos decorativos ---
    ("conclusión: el trío de «hay»",
     "hay renta, hay empleo calificado y hay prestigio internacional.",
     "hay renta, empleo calificado y prestigio."),

    ("conclusión: «las tres áreas»",
     "El período registró avances reales en las tres áreas que este informe documenta: infraestructura, ecosistema emprendedor y adopción ciudadana.",
     "El período registró avances reales en infraestructura, ecosistema emprendedor y adopción ciudadana."),

    ("2.6: el trío de la oferta",
     "Todo lo anterior mide la oferta: carreras que abren, cursos que se dictan, docentes que adoptan.",
     "Todo lo anterior mide lo que ofrecen las instituciones y lo que adoptan los docentes."),

    # --- 4. etiquetas y predicciones ---
    ("B.4: el 100% de las rondas es cálculo propio",
     '<span class="badge b-ok">TEXTUAL</span> El 100% de las rondas fue liderado por fondos extranjeros',
     '<span class="badge b-mix">INFERIDO</span> El 100% de las rondas fue liderado por fondos extranjeros'),

    ("B.6: la predicción se va",
     "La paradoja se va a resolver cuando el costo político de no legislar supere al de legislar, o cuando un daño concreto fuerce la agenda.",
     ""),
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
