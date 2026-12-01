"""Reescritura de las negaciones «No es X: es Y» (propuesta del 30-nov).

Regla aplicada: la negación que corrige un error que el lector cometería se queda (tres casos);
la que arma una idea falsa para darla vuelta se reescribe (trece casos).

Uso: python3 tools/reescribir-negaciones.py [--seco]
"""
import re
import sys

RUTA = "index.html"

CAMBIOS = [
    ("2.5 · la demanda se partió",
     "No es que falte demanda de IA: es que el mercado tecnológico dejó de crecer como un bloque, y la oferta educativa se expande justo cuando el resto del sector se enfría.",
     "La demanda se partió en dos: la de IA sigue subiendo mientras el resto del sector se enfría, y la oferta educativa se expande justo en ese momento."),

    ("2.7 · la energía",
     "La energía barata y limpia no es un recurso ilimitado que el país pueda seguir ofreciendo indefinidamente: es un stock finito que cada data center consume, y todavía no hay un criterio público para repartirlo.",
     "Cada data center consume una parte de esa energía barata y limpia, que es finita, y todavía no hay un criterio público para repartirla."),

    ("Tensión 1 · el cuello de botella",
     "confirma que el cuello de botella está en el modelo de negocio y en la escala, no en la capacidad técnica.",
     "muestra que hay capacidad técnica; el cuello de botella está en el modelo de negocio y en la escala."),

    ("Tensión 2 · la caída del GIRAI",
     "El país no retrocedió, avanzó más lento que sus pares.",
     "Lo que cayó fue la posición, no el puntaje: los demás avanzaron más rápido."),

    ("Tensión 3 · la plataforma",
     "entonces la condición de plataforma no es una posición estable que Uruguay pueda ocupar indefinidamente: es una ventana que se cierra sola, y que se está usando sin un criterio público sobre qué se gana y a cambio de qué.",
     "entonces la condición de plataforma tiene fecha de vencimiento: es una ventana que se cierra sola, y se está usando sin un criterio público sobre qué se gana y a cambio de qué."),

    ("Conclusión · la pregunta",
     "De ahí que la pregunta relevante no sea si Uruguay está preparado, porque los índices ya respondieron que sí. Tampoco es si el país corre el riesgo de convertirse en una plataforma para el desarrollo tecnológico de terceros. La evidencia reunida en este informe indica que <strong>ya lo es</strong>:",
     "Los índices ya respondieron que Uruguay está preparado. Y la evidencia reunida en este informe indica que el país <strong>ya funciona como plataforma</strong> para el desarrollo tecnológico de terceros:"),

    ("Anexo B · la introducción defensiva",
     "Que siete análisis converjan en el mismo diagnóstico no prueba que sea correcto, porque los siete parten del mismo cuerpo de datos. Lo que indica es que el patrón está en los datos y no en la redacción de un pasaje.",
     "Que siete análisis converjan en el mismo diagnóstico indica que el patrón está en los datos y no en la redacción de un pasaje."),

    ("Anexo B · cómo leer",
     "Separar lo textual de lo inferido no es un gesto académico: permite al lector confiar en lo primero y discutir lo segundo.",
     "Separarlos permite al lector confiar en lo primero y discutir lo segundo."),

    ("B.3 · la brecha",
     "La brecha no es un artefacto estadístico ni un mero rezago: es la distancia entre un consumo individual masivo de herramientas gratuitas y una economía productiva que no está configurada para monetizar IA. Por eso la «Tensión 1» no se resuelve con tiempo ni con más difusión. Requiere mover los incentivos",
     "La brecha mide la distancia entre un consumo individual masivo de herramientas gratuitas y una economía productiva que todavía no está organizada para monetizar la IA. Cerrarla requiere mover los incentivos"),

    ("B.4 · el ecosistema",
     "describe un ecosistema de exportación de talento, no de acumulación de capital:",
     "describe un ecosistema que exporta talento y casi no acumula capital propio:"),

    ("B.5 · lo que captura",
     "el país plataforma provee territorio y energía, y captura empleo, no conocimiento.",
     "el país plataforma provee territorio y energía, y lo que captura es empleo."),

    ("B.6 · la asincronía",
     "La asincronía regulatoria no es ignorancia ni falta de demanda: la demanda es alta, la gobernanza blanda es abundante y la institucionalidad técnica existe.",
     "La demanda es alta, la gobernanza blanda es abundante y la institucionalidad técnica existe."),

    ("B.7 · lo que apareció",
     "No apareció una crisis ni un escándalo: apareció una métrica que dejó de medir lo que decía medir,",
     "Lo que apareció fue una métrica que dejó de medir lo que decía medir,"),

    ("Anexo B · el cierre",
     "lo que se rompió no fue un servicio sino un instrumento de medición, y nadie tenía la potestad de arreglarlo.",
     "lo que se rompió fue un instrumento de medición, y nadie tenía la potestad de arreglarlo."),

    ("Anexo C · las preguntas",
     "Ninguna fue de cortesía: todas plantearon un problema operativo, y ninguna tuvo una respuesta cerrada.",
     "Todas plantearon un problema operativo, y ninguna tuvo una respuesta cerrada."),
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
