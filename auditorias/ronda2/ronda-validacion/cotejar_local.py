"""Cotejo web vs PDF e integridad del HTML — corrida local, sin LLM.

Reemplaza el tramo 6 de la ronda (que murió por falta de saldo en la API) usando sólo
Python: inventario de cifras de las dos piezas, cruce, integridad de etiquetas y anclas.
"""
import re
import html as H
import json

WEB = "/root/repo-informe-ia-2026/index.html"
PDF = "/root/revision-informe-ia/texto-crudo-plano.txt"
SALIDA = "/root/revision-informe-ia/ronda2/tramo-6-local.json"

h = open(WEB, encoding="utf-8").read()

# ---------- 1. texto visible de la web ----------
t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
t = re.sub(r"<[^>]+>", " ", t)
t = H.unescape(t)
t = re.sub(r"\s+", " ", t)
# sumar los tooltips (data-source) que son parte de la obra
t += " " + " ".join(re.findall(r'data-source="([^"]*)"', h))

p = open(PDF, encoding="utf-8").read()
p = re.sub(r"\s+", " ", p)

PATRONES = {
    "pct": r"\b\d{1,3}(?:,\d)?%",
    "usd": r"US\$\s?\d[\d.,]*(?:\s?(?:millones|mil|M))?",
    "pts": r"\b\d{1,3},\d{1,2}\s?pts\b",
    "grado": r"\b\d{1,2}°\b",
    "gwh": r"\b\d[\d.,]*\s?(?:GWh|MW|kV|TFlops)\b",
}


def inventario(txt):
    out = {}
    for k, pat in PATRONES.items():
        out[k] = sorted(set(re.findall(pat, txt)))
    return out


inv_web, inv_pdf = inventario(t), inventario(p)
solo_web = {k: sorted(set(inv_web[k]) - set(inv_pdf[k])) for k in PATRONES}
solo_pdf = {k: sorted(set(inv_pdf[k]) - set(inv_web[k])) for k in PATRONES}

# ---------- 2. integridad del HTML ----------
etiquetas = ["div", "span", "section", "article", "p", "table", "tr", "td", "script", "style", "button", "details"]
balance = {}
for e in etiquetas:
    ab = len(re.findall(rf"<{e}[\s>]", h))
    ce = len(re.findall(rf"</{e}>", h))
    balance[e] = {"abre": ab, "cierra": ce, "ok": ab == ce}

# anclas del indice vs ids existentes
ids = set(re.findall(r'id="([^"]+)"', h))
anclas = sorted(set(re.findall(r'href="#([^"]+)"', h)))
rotas = [a for a in anclas if a not in ids]

# ---------- 3. los cuatro cambios de hoy ----------
cambios = {
    "70 fuentes presente": h.count("70 fuentes"),
    "71 fuentes ausente": h.count("71 fuentes") == 0,
    "US$ 6.500M x2": h.count("US$ 6.500M"),
    "US$ 6.550M ausente": h.count("US$ 6.550M") == 0,
    "Colombia 56,8 en tooltip": h.count("Colombia 56,8"),
    "frase nueva": h.count("qué se gana y a cambio de qué"),
    "frase vieja ausente": h.count("sobre a cambio de qué") == 0,
}

# ---------- 4. referencias: contador vs entradas ----------
refs = h.split('id="referencias"')[1].split("</section>")[0] if 'id="referencias"' in h else ""
entradas = re.findall(r"\(20\d\d[a-z]?[,)]", refs)

res = {
    "cifras_solo_en_web": {k: v for k, v in solo_web.items() if v},
    "cifras_solo_en_pdf": {k: v for k, v in solo_pdf.items() if v},
    "balance_etiquetas": balance,
    "anclas_rotas": rotas,
    "total_anclas": len(anclas),
    "cambios_de_hoy": cambios,
    "referencias_entradas_detectadas": len(entradas),
    "largo_texto_web": len(t),
    "largo_texto_pdf": len(p),
}
json.dump(res, open(SALIDA, "w"), ensure_ascii=False, indent=1)

print("== cifras que están SOLO en la web ==")
for k, v in res["cifras_solo_en_web"].items():
    print(f"  {k}: {v[:12]}{' …' if len(v) > 12 else ''}")
print("== cifras que están SOLO en el PDF ==")
for k, v in res["cifras_solo_en_pdf"].items():
    print(f"  {k}: {v[:12]}{' …' if len(v) > 12 else ''}")
print("\n== etiquetas desbalanceadas ==")
mal = {k: v for k, v in balance.items() if not v["ok"]}
print("  ", mal if mal else "ninguna")
print("\n== anclas rotas ==", rotas if rotas else f"ninguna (de {len(anclas)} anclas)")
print("\n== cambios de hoy ==")
for k, v in cambios.items():
    print(f"  {k}: {v}")
print("\n== referencias: entradas detectadas ==", len(entradas))
print("guardado:", SALIDA)
