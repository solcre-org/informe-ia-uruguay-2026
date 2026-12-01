#!/usr/bin/env python3
"""Reordena la sección 2.2 para que el relato vaya de lo nacional a lo internacional.

Estado actual: estrategia → convenio de Europa → «sin embargo, se interrumpió» → CENDIA →
España → gobernanza ética. El «sin embargo» del tercer párrafo responde al primero, no al
segundo, y el lector salta del país al exterior y vuelve.

Orden nuevo: estrategia → interrupción → deepfakes → CENDIA → plano internacional (los dos
párrafos fundidos) → gobernanza ética. No agrega ni quita datos: mueve bloques existentes.
"""
import re
import sys

RUTA = "/root/repo-informe-ia-2026/index.html"

h = open(RUTA, encoding="utf-8").read()
i = h.find('id="marco-institucional-y-regulatorio"')
j = h.find('id="ecosistema-emprendedor"')
if i < 0 or j < 0:
    sys.exit("no encontré la sección 2.2")

seg = h[i:j]
ps = re.findall(r"<p[^>]*>.*?</p>", seg, re.S)
if len(ps) != 6:
    sys.exit(f"esperaba 6 párrafos en 2.2 y hay {len(ps)}")

p1, p_int, p_cendia, p_esp, p_etica = ps[0], ps[2], ps[3], ps[4], ps[5]
p_conv = ps[1]

# 1. el «Sin embargo» queda sin antecedente en el orden nuevo
p_int2 = p_int.replace("<p>Sin embargo, el proceso regulatorio se interrumpió con la",
                       "<p>El camino hacia una ley se interrumpió con la", 1)
if p_int2 == p_int:
    sys.exit("no pude reemplazar el «Sin embargo»")

# 2. el párrafo de la interrupción se parte en dos: interrupción y deepfakes
corte = "En contraste, la Cámara de Diputados aprobó"
k = p_int2.find(corte)
if k < 0:
    sys.exit("no encontré el corte de deepfakes")
p_interrupcion = p_int2[:k].rstrip() + "</p>"
resto = p_int2[k:]
p_deepfakes = "<p>" + resto.replace("En contraste, la Cámara", "La Cámara", 1)

# 3. los dos párrafos internacionales se funden en uno
p_intl = p_conv.replace("En el plano internacional, Uruguay fue", "Uruguay fue", 1)
p_intl = p_intl.rstrip()[:-4].rstrip() + " " + p_esp.replace(
    "<p>En el plano internacional, el 4 de noviembre de 2026 Uruguay y España",
    "El 4 de noviembre de 2026, además, Uruguay y España", 1).replace("<p>", "", 1)

nuevo = "\n\n  ".join([p1, p_interrupcion, p_deepfakes, p_cendia, p_intl, p_etica])

# reconstruir la sección reemplazando el tramo de los seis párrafos
ini = seg.find(ps[0])
fin = seg.find(ps[5]) + len(ps[5])
nueva_seg = seg[:ini] + nuevo + seg[fin:]

h = h[:i] + nueva_seg + h[j:]
open(RUTA, "w", encoding="utf-8").write(h)

# comprobaciones
print("párrafos en 2.2 ahora:", len(re.findall(r"<p[^>]*>", nueva_seg)))
for frag in ["El camino hacia una ley", "La Cámara de Diputados aprobó", "Uruguay fue",
             "El 4 de noviembre de 2026, además", "gobernanza ética"]:
    print(f"  {'✓' if frag in nueva_seg else '✗'} {frag}")
print(f"  {'✗ aun presente' if 'Sin embargo, el proceso regulatorio' in nueva_seg else '✓ sin «Sin embargo»'}")
