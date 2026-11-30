"""Tramo 4 local (sin LLM): matriz del Anexo A y citas TEXTUAL del Anexo B.

1) Anexo A (pp. 30-34): reconstruye las filas de la tabla con -layout y cuenta, para cada
   fila marcada CONFIRMADO, cuántas fuentes distintas declara en la columna FUENTE PRINCIPAL.
   La leyenda (p. 30) define CONFIRMADO = al menos dos fuentes independientes.
2) Anexo B (pp. 36-45): extrae las frases entre comillas y busca literalmente un fragmento
   distintivo en los .txt de fuentes locales, para separar las citas reales de las paráfrasis.
"""
import re
import glob
import json

LAYOUT = "/root/revision-informe-ia/paginas"
FUENTES = "/root/auditoria-informe-ia/fuentes"
SALIDA = "/root/revision-informe-ia/ronda2/tramo-4-local.json"

# ---------- 1. Anexo A ----------
filas = []
for p in range(30, 35):
    txt = open(f"{LAYOUT}/{p:02d}.txt", encoding="utf-8").read()
    for linea in txt.split("\n"):
        if "CONFIRMADO" in linea or "VERIFICADO" in linea or "PARCIAL" in linea or "NO VERIFICABLE" in linea:
            filas.append((p, re.sub(r"\s{2,}", " | ", linea.strip())))

# el conteo de fuentes se hace sobre la linea cruda: cada fuente se separa por «;», «+» o «,»
def n_fuentes(linea):
    # quitar el estado y la etiqueta
    s = re.sub(r"CONFIRMADO|VERIFICADO[^·]*|PARCIALMENTE CONFIRMADO|NO VERIFICABLE", " ", linea)
    partes = re.split(r";|\+| y |,", s)
    # una fuente "real" tiene un nombre con mayuscula o un año
    cand = [x.strip() for x in partes if len(x.strip()) > 3 and re.search(r"[A-ZÁÉÍÓÚÑ]", x)]
    return len(cand), cand

confirmado = [f for f in filas if "CONFIRMADO" in f[1] and "PARCIAL" not in f[1]]
una_sola = []
for p, linea in confirmado:
    n, cand = n_fuentes(linea)
    if n <= 1:
        una_sola.append({"pagina": p, "linea": linea[:150], "fuentes_detectadas": cand})

# ---------- 2. Anexo B: citas entre comillas ----------
citas = []
for p in range(36, 46):
    txt = open(f"{LAYOUT}/{p:02d}.txt", encoding="utf-8").read()
    for m in re.finditer(r"«([^»]{25,400})»", txt):
        citas.append({"pagina": p, "cita": re.sub(r"\s+", " ", m.group(1)).strip()})

fuentes_txt = {f.split("/")[-1]: open(f, encoding="utf-8", errors="ignore").read().lower()
               for f in glob.glob(f"{FUENTES}/*.txt")}

def buscar(cita):
    # fragmento distintivo: las 6 palabras mas largas
    palabras = [w for w in re.findall(r"[a-záéíóúñü]{5,}", cita.lower())]
    if not palabras:
        return None
    palabras.sort(key=len, reverse=True)
    frag = palabras[0]
    for nombre, txt in fuentes_txt.items():
        if frag in txt:
            return nombre
    return None

for c in citas:
    c["fuente_local"] = buscar(c["cita"])

res = {
    "anexoA": {
        "filas_con_estado": len(filas),
        "confirmado": len(confirmado),
        "confirmado_con_una_sola_fuente": len(una_sola),
        "detalle": una_sola,
    },
    "anexoB": {
        "citas": len(citas),
        "con_fuente_local": sum(1 for c in citas if c["fuente_local"]),
        "sin_fuente_local": [c for c in citas if not c["fuente_local"]],
    },
}
json.dump(res, open(SALIDA, "w"), ensure_ascii=False, indent=1)

print(f"Anexo A: {len(filas)} lineas con estado, {len(confirmado)} CONFIRMADO, "
      f"{len(una_sola)} con una sola fuente detectable")
for d in una_sola[:12]:
    print(f"   p{d['pagina']}: {d['linea'][:110]}")
print(f"\nAnexo B: {len(citas)} citas entre comillas; "
      f"{res['anexoB']['con_fuente_local']} aparecen en fuentes locales")
print("   sin coincidencia literal:")
for c in res["anexoB"]["sin_fuente_local"][:15]:
    print(f"   p{c['pagina']}: «{c['cita'][:110]}…»")
print("guardado:", SALIDA)
