"""Corrección de redacción: ortografía, puntuación, tipografía y uniformidad.

No cambia contenido ni cifras. Criterios (RAE / Fundéu):
- ordinales con punto y º/ª voladita (3.º, 17.ª), no el signo de grados;
- «CEO» como plural invariable; «Udelar»; «EE. UU.»; «coinversión»;
- coma antes de «pero» cuando une oraciones;
- «de» en las fechas dentro del texto corrido;
- extranjerismos crudos en cursiva (fuera de las referencias y de los tooltips).

Uso: python3 tools/corregir-redaccion.py [--seco]
"""
import re
import sys

RUTA = "index.html"

# (nombre, viejo, nuevo, apariciones esperadas)
CAMBIOS = [
    # --- ortografía y gramática ---
    ("currícula", "actualizó su currícula", "actualizó su currículo", 1),
    ("advertir de", "advirtiendo por un rendimiento", "advirtiendo sobre un rendimiento", 1),
    ("hispanoargentina", "hispano-argentina", "hispanoargentina", 1),
    ("coinversión", "co-inversión", "coinversión", None),
    ("EE. UU.", "EE.UU.", "EE. UU.", 2),
    ("artículo faltante", "en el medio (dic-2025) y sucesora que", "en el medio (dic-2025) y una sucesora que", 1),

    # --- puntuación ---
    ("coma ante pero (curva J)", "que no aparece en las cuentas pero condiciona",
     "que no aparece en las cuentas, pero condiciona", 1),
    ("coma ante pero (B.3 cita)", "IA generativa (22,5%) pero solo", "IA generativa (22,5%), pero solo", 1),
    ("coma ante pero (B.3 N3)", "(ahorrar costos) pero rara vez", "(ahorrar costos), pero rara vez", 1),
    ("coma ante pero (B.6 N4)", "ya existe (77%/69,6%) pero no tiene", "ya existe (77%/69,6%), pero no tiene", 1),
    ("coma por dos puntos (B.5)", "y ahora los centros de datos, en cada ciclo",
     "y ahora los centros de datos: en cada ciclo", 1),
    ("punto faltante (B.5)", "EE. UU. 3,45% <br>", "EE. UU. 3,45%. <br>", 1),
    ("punto final cita B.7", "sin que mediara ninguna decisión de política»</span>",
     "sin que mediara ninguna decisión de política».</span>", 1),
    ("vs.", "Zapia vs Meta", "Zapia vs. Meta", 1),
    ("omisión en cita", "«22 Uruguay ... 56.99»", "«22 Uruguay […] 56.99»", 1),
    ("p. 157", "(p.157)", "(p. 157)", 1),
    ("p. 81", "(p.81)", "(p. 81)", 1),
    ("mayúscula fuente decreto", "<span>Fuente</span>tres de cinco fuentes",
     "<span>Fuente</span>Tres de cinco fuentes", 1),
    ("mayúscula señal energía", "Nov. 2026: la tensión se consolida", "Nov. 2026: La tensión se consolida", 1),

    # --- fechas en el texto corrido ---
    ("fecha intro", "período julio 2025 a noviembre 2026", "período de julio de 2025 a noviembre de 2026", 1),
    ("fecha BRICS", "Cumbre de BRICS (julio 2025)", "Cumbre de BRICS (julio de 2025)", 1),
    ("fecha carreras", "(inicio: marzo 2024)", "(inicio: marzo de 2024)", 1),
    ("fecha Tabla 1", "entre abril 2025 y noviembre 2026", "entre abril de 2025 y noviembre de 2026", 1),

    # --- uniformidad ---
    ("Seed (tabla)", "<td>Foliume</td><td>Semilla</td>", "<td>Foliume</td><td>Seed</td>", 1),
    ("Seed (figura)", "Insurtech · Semilla (Pitchdrive", "Insurtech · Seed (Pitchdrive", 1),
    ("glosario UTE antes que UTEC",
     "    <li><strong>UTEC</strong>: Universidad Tecnológica del Uruguay.</li>\n"
     "    <li><strong>UTE</strong>: Administración Nacional de Usinas y Trasmisiones Eléctricas (empresa estatal de energía).</li>",
     "    <li><strong>UTE</strong>: Administración Nacional de Usinas y Trasmisiones Eléctricas (empresa estatal de energía).</li>\n"
     "    <li><strong>UTEC</strong>: Universidad Tecnológica del Uruguay.</li>", 1),
]

# Puntos finales que faltaban en las tarjetas de «Siete señales»
SENALES = [
    "sin ejecución presupuestal ni contrataciones",
    "íntegramente fondos extranjeros",
    "mientras crece la inversión en infraestructura",
    "hasta agotar el margen de red",
    "y la evaluación remota se abandona sin reemplazo",
    "desde el 30%",
    "en una startup de IA",
    "y se acerca a la meta histórica del 1%",
    "o avanza el plan de 1,6 GW y 500 kV",
    "el consejo de Psicología publica su resolución",
    "sube del 6% actual",
]

# Extranjerismos que van en cursiva (solo en el texto visible, fuera de referencias)
CURSIVAS = [
    r"machine learning", r"private equity", r"chief AI officer", r"matching funds",
    r"exit", r"inputs", r"outputs", r"offshoring", r"capex", r"country manager",
    r"spin-offs", r"startups?", r"fintech", r"[Ii]nsurtech", r"sandboxes",
]


def regex_fuera_de_codigo(h, patron, reemplazo):
    """Aplica una regex en todo el HTML salvo dentro de <script> y <style>."""
    partes = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", h, flags=re.S)
    n = 0
    for i in range(0, len(partes), 2):
        partes[i], k = re.subn(patron, reemplazo, partes[i])
        n += k
    return "".join(partes), n


def cursivas(h):
    """Envuelve extranjerismos en <em> solo en nodos de texto visibles."""
    ini = h.index('id="referencias"')
    cuerpo, refs = h[:ini], h[ini:]
    trozos = re.split(r"(<[^>]+>)", cuerpo)
    pat = re.compile(r"(?<![\w«-])(" + "|".join(CURSIVAS) + r")(?![\w»-])")
    pila_codigo = 0
    en_em = 0
    n = 0
    for i, t in enumerate(trozos):
        if t.startswith("<"):
            tag = t.lower()
            if re.match(r"<(script|style|title)\b", tag):
                pila_codigo += 1
            elif re.match(r"</(script|style|title)>", tag):
                pila_codigo -= 1
            elif re.match(r"<(em|i)\b", tag):
                en_em += 1
            elif re.match(r"</(em|i)>", tag):
                en_em -= 1
            continue
        if pila_codigo or en_em or not t.strip():
            continue
        trozos[i], k = pat.subn(r"<em>\1</em>", t)
        n += k
    return "".join(trozos) + refs, n


def main():
    seco = "--seco" in sys.argv
    original = open(RUTA, encoding="utf-8").read()
    h = original
    ok, fallidos = [], []

    for nombre, viejo, nuevo, esperado in CAMBIOS:
        n = h.count(viejo)
        if n == 0 or (esperado is not None and n != esperado):
            fallidos.append(f"{nombre} (encontrado {n})")
            continue
        h = h.replace(viejo, nuevo)
        ok.append((nombre, n))

    for fin in SENALES:
        viejo, nuevo = fin + "</p>", fin + ".</p>"
        n = h.count(viejo)
        if n != 1:
            fallidos.append(f"punto en señal «…{fin}» (encontrado {n})")
            continue
        h = h.replace(viejo, nuevo)
        ok.append((f"punto en señal «…{fin[-25:]}»", 1))

    for nombre, patron, nuevo in [
        ("ordinal con signo de grados", r"(\d)°", r"\1.º"),
        ("ordinal sin punto", r"(\d)([ªº])", r"\1.\2"),
        ("CEO invariable", r"\bCEOs\b", "CEO"),
        ("Udelar", r"\bUdelaR\b", "Udelar"),
    ]:
        h, n = regex_fuera_de_codigo(h, patron, nuevo)
        (ok.append((nombre, n)) if n else fallidos.append(nombre))

    h, n = cursivas(h)
    ok.append(("extranjerismos en cursiva", n))

    print(f"aplicados {len(ok)} | sin encontrar {len(fallidos)}")
    for nm, c in ok:
        print(f"   + {nm} ({c})")
    for nm in fallidos:
        print(f"   ! {nm}  <-- revisar")

    for prohibido in ["°", "CEOs", "UdelaR", "currícula", "EE.UU.", "co-inversión", "vs Meta"]:
        assert prohibido not in re.sub(r"<script\b.*?</script>|<style\b.*?</style>", "", h, flags=re.S), \
            f"quedó {prohibido!r}"
    assert h.count("<em>") + len(re.findall(r"<em ", h)) == h.count("</em>")
    assert h.count("<div") == h.count("</div>")

    if seco:
        print("modo seco")
        return
    if fallidos:
        sys.exit("hay cambios sin aplicar: no se escribe")
    open(RUTA, "w", encoding="utf-8").write(h)
    print(f"escrito: {len(original)} -> {len(h)}")


if __name__ == "__main__":
    main()
