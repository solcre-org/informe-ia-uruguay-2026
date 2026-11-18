#!/usr/bin/env python3
"""Aplica las correcciones del 18-nov-2026 sobre la landing del informe IA 2026.

Cada entrada es (buscar, reemplazar, veces_esperadas). Si una cadena no aparece,
NO escribe nada y lista las faltantes: mejor no publicar que publicar a medias.
Idempotente: si el reemplazo ya está, lo cuenta como "ya estaba".

Uso: python3 corregir-landing.py <index.html> [--seco]
"""
import sys
from pathlib import Path

# (id, buscar, reemplazar, veces_esperadas | None = al menos una)
CAMBIOS = [
    ("1-antel", "Antel US$ 78M", "Antel US$ 70M", 2),
    ("2-conclusion", "con Uruguay a 1,4 puntos de Brasil (67,0 pts)",
     "con Uruguay (67,0 pts) a 1,4 puntos de Brasil (68,4 pts)", 1),
    ("3-ms-cuerpo", "opera en el LATU con US$ 800.000/año de inversión público-privada.",
     "opera en el LATU con una inversión pública de US$ 400.000, aportada por agencias del sistema de "
     "ciencia, tecnología e innovación, mientras Microsoft aporta especialistas, herramientas y "
     "cofinanciación.", 1),
    ("3-ms-source", "✅ Validado: Forbes Uruguay confirma US$ 800K/año.",
     "Presidencia/gub.uy y El Observador, 12-mar-2026 (US$ 400K de inversión pública); Forbes Uruguay "
     "(20-mar-2026) reporta una inversión de US$ 800 mil anuales para la colaboración.", 1),
    ("4-ms-b5", "Microsoft Lab: US$ 800K/año CONFIRMADO (Forbes Uruguay, 20-mar-2026: US$ 400K del gobierno "
                "+ US$ 400K en cómputo de Microsoft).",
     "Microsoft Lab: US$ 400K de inversión pública CONFIRMADO (Presidencia/gub.uy y El Observador, "
     "12-mar-2026). El aporte de Microsoft (especialistas, herramientas, cofinanciación) no tiene monto público.", 1),
    ("5-talento", "(Brasil 66,75; Costa Rica 53,62; Chile 46,29)",
     "(Chile 66,75; Uruguay 58,86; Costa Rica 53,62)", 1),
    ("6-bid", "superando la proyección original de US$ 4.200M (agregación: soberano US$ 1.850–2.678M + "
              "BID Invest ~US$ 1.500M + BID Lab hasta US$ 60M)",
     "por encima de la proyección original de US$ 4.200M (2.700M sector público + 1.500M BID Invest)", 1),
    ("8-asse", "ASSE: teleultrasonografía con 156 nodos, meta 200 en 2026",
     "ASSE: red de telemedicina con 156 nodos, meta 200 en 2026", 1),
    ("9a-convenio", "Uruguay asumió en septiembre de 2025 el compromiso vinculante más exigente de la región: fue el ",
     "Uruguay fue, en septiembre de 2025, el ", 1),
    ("9b-obligaciones", "asumió obligaciones internacionales antes de contar",
     "suscribió obligaciones internacionales antes de contar", 1),
    ("9c-ratificacion", "Estado de derecho</span>. La firma refuerza",
     "Estado de derecho</span>. La obligación jurídica nace con la ratificación, que a noviembre de 2026 no se "
     "registró. La firma refuerza", 1),
    ("10-deloitte", "Solo el <span tabindex=\"0\" data-source=\"Deloitte (ene-2026, Davos): 25% trasladó 40%+ de "
                    "pilotos a producción.\">25% de las empresas</span> llevó más del 40% de sus pilotos a producción, y",
     "A nivel global, solo el <span tabindex=\"0\" data-source=\"Deloitte (ene-2026, Davos): 25% trasladó 40%+ de "
     "pilotos a producción.\">25% de las empresas</span> llevó más del 40% de sus pilotos a producción (Deloitte); "
     "no existe un dato equivalente para Uruguay, y", 1),
    ("10b-deloitte-anexo", "Aparte, solo el 25% de las empresas llevó más del 40% de sus pilotos a producción.",
     "Aparte, a nivel global solo el 25% de las empresas llevó más del 40% de sus pilotos a producción "
     "(Deloitte); no hay dato equivalente para Uruguay.", 1),
    ("12-reglas", "Pide reglas para la IA", "Considera peligrosa la IA sin regulación", 1),
    ("13-fondo", "en ausencia de un fondo de capital de riesgo local dedicado a IA",
     "sin un fondo local capaz de liderar rondas de US$ 10M o más (el único vehículo con tesis en IA es "
     "IC Ventures, de semilla)", 2),
    ("14-piii", "Uruguay Innova (PIII), con la", "Uruguay Innova, con la", 1),
    ("15-talento-conclusion", "la distancia se explicaba principalmente por su mayor madurez en infraestructura, "
                              "talento e innovación, y por una gobernanza más robusta:",
     "la distancia se explicaba por Chile (ventaja en talento) y por Brasil (gobernanza e infraestructura):", 1),
    ("16-metodo", "verificó en web todo dato nuevo contra al menos dos fuentes",
     "verificó en web cada dato nuevo contra dos fuentes cuando existían; los casos de fuente única se "
     "declaran en el Anexo A", 1),
    ("18-ceibal-1", "El uso de IA para estudiar entre adolescentes se duplicó en un año",
     "El uso de IA para estudiar entre adolescentes pasó del 12% al 25% entre los alumnos relevados (datos "
     "preliminares, una sola fuente)", 1),
    ("19-gili", "Con la red eléctrica actual entran dos o tres centros de datos más",
     "Según una estimación de Bruno Gili, la red actual admitiría dos o tres centros de datos más", 1),
    ("20-psico", "las notas de los parciales virtuales se dispararon tanto que los propios docentes pidieron anularlos",
     "la proporción de notas «excelente» pasó del 11,9% al 48,3%, y los propios docentes pidieron anularlos", 1),
    ("21-chillers", "enfriarse sin agua (chillers)", "refrigeración sin consumo de agua", 1),
    ("22-infra", "(aunque perdiendo el primer puesto regional)",
     "; en 2025 Brasil (71,43) pasó a liderar la subdimensión y Uruguay quedó 2°", 1),
    ("23a-siete", "seis análisis separados converjan en el mismo diagnóstico no prueba que sea correcto, porque "
                  "los seis parten",
     "siete análisis separados converjan en el mismo diagnóstico no prueba que sea correcto, porque los siete "
     "parten", 1),
    ("23b-unico", "Es el primer sector donde el país puede observar",
     "Es el único sector donde el país puede observar", 1),
    ("24-leyenda", "<li><i class=\"punto b-ok\"></i>Confirmado<b>33</b></li>",
     "<li><i class=\"punto b-ok\"></i>Confirmado <b>23</b> · Validado 2ª ronda <b>10</b></li>", 1),
    ("24-chip", ">Confirmado <i>33</i>", ">Confirmado + 2ª ronda <i>33</i>", 1),
    ("11-ley-marco", "<span class=\"crono-cero\">0 proyectos de ley marco</span>",
     "<span class=\"crono-cero\">Sin proyecto ingresado (nov-2026)</span>", 1),
    ("12b-reglas-tablero", "<b>77%</b><span>pide reglas para la IA</span>",
     "<b>77%</b><span>considera peligrosa la IA sin regulación</span>", 1),
    ("17-tabla-anio", "<td>+192%</td>", "<td>+192% (2024)</td>", 1),
    ("18b-ceibal-2", "El uso de IA entre estudiantes uruguayos se duplicó en un año",
     "El uso de IA entre estudiantes uruguayos pasó del 12% al 25% entre los alumnos relevados (datos "
     "preliminares, una sola fuente)", 1),
    ("23c-anii", "con apoyo de la ANII, y anuncia cuatro líneas",
     "con la ANII como socio implementador, y anuncia cuatro líneas", 1),
]


def main():
    ruta = Path(sys.argv[1])
    seco = "--seco" in sys.argv
    t = ruta.read_text(encoding="utf-8")
    aplicados, ya, faltan = [], [], []
    for cid, viejo, nuevo, veces in CAMBIOS:
        n = t.count(viejo)
        if n == 0:
            (ya if nuevo in t else faltan).append(cid)
            continue
        if veces is not None and n != veces:
            faltan.append(f"{cid} (esperaba {veces} y encontró {n})")
            continue
        t = t.replace(viejo, nuevo)
        aplicados.append(f"{cid} ({n})")
    print(f"aplicados: {len(aplicados)} -> {', '.join(aplicados) if aplicados else '—'}")
    print(f"ya estaban: {len(ya)} -> {', '.join(ya) if ya else '—'}")
    if faltan:
        print(f"NO ENCONTRADOS: {len(faltan)} -> {', '.join(faltan)}")
        return 1
    if seco:
        print("(--seco: no se escribió nada)")
        return 0
    ruta.write_text(t, encoding="utf-8")
    print(f"escrito {ruta} ({len(t)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
