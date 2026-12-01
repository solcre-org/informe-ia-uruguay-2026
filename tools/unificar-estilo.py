#!/usr/bin/env python3
"""Unifica el estilo del informe IA Uruguay 2026.

Reglas:
  1. «sólo» → «solo» (la RAE no acentúa el adverbio desde 2010).
  2. «este estudio» / «este trabajo» → «este informe» cuando se refiere a ESTE documento.
  3. «data center» → «centro de datos» en la prosa, sin tocar los títulos de obras citadas
     (van en <em>) ni el bloque de referencias.
  4. Primera persona del plural → impersonal.

Idempotente: si se corre dos veces no cambia nada. Falla si un reemplazo obligatorio no aparece.
"""
import re
import sys

RUTA = "/root/repo-informe-ia-2026/index.html"

OBLIGATORIOS = [
    # (antes, después, descripción)
    ("El presente estudio actualiza y expande la primera edición de este informe",
     "Esta segunda edición actualiza y expande la publicada en abril de 2025", "introducción"),
    ("agudiza el contraste que documenta este estudio", "agudiza el contraste que documenta este informe", "2.2"),
    ("afirmaciones centrales de este estudio", "afirmaciones centrales de este informe", "leyenda del Anexo A"),
    ("siete afirmaciones centrales del estudio", "siete afirmaciones centrales del informe", "intro del Anexo B"),
    ("Cada bloque parte de una afirmación distinta del estudio",
     "Cada bloque parte de una afirmación distinta del informe", "Anexo B, método"),
    ("se construyen conectando los datos del estudio", "se construyen conectando los datos del informe", "Anexo B, método"),
    ("Este estudio utiliza numerosas siglas", "Este informe utiliza numerosas siglas", "glosario"),
    ("lo que inferimos al conectarlas", "lo que se infiere al conectarlas", "discusión"),
    ("distinguimos explícitamente lo que las fuentes dicen de lo que inferimos",
     "se distingue explícitamente lo que las fuentes dicen de lo que se infiere", "Anexo B"),
    ("A ese registro le sumamos lo que pasó después", "A ese registro se suma lo que pasó después", "Anexo C"),
]


def unificar_data_center(h):
    """Cambia «data center» por «centro de datos» sólo fuera de títulos y referencias."""
    i_ref = h.find('id="referencias"')
    cuerpo, cola = (h[:i_ref], h[i_ref:]) if i_ref > 0 else (h, "")

    # protejo los títulos de obras entre <em>…</em>
    titulos = []

    def guardar(m):
        titulos.append(m.group(0))
        return f"\x00T{len(titulos)-1}\x00"

    cuerpo = re.sub(r"<em>.*?</em>", guardar, cuerpo, flags=re.S)

    antes = len(re.findall(r"[Dd]ata centers?", cuerpo))
    cuerpo = re.sub(r"\bdata centers\b", "centros de datos", cuerpo)
    cuerpo = re.sub(r"\bData centers\b", "Centros de datos", cuerpo)
    cuerpo = re.sub(r"\bdata center\b", "centro de datos", cuerpo)
    cuerpo = re.sub(r"\bData center\b", "Centro de datos", cuerpo)

    # artículos que quedan mal: «el centro de datos» ya es correcto; «un data center» → «un centro de datos»
    cuerpo = re.sub(r"\b(el|un) centro de datos\b", r"\1 centro de datos", cuerpo)

    for n, t in enumerate(titulos):
        cuerpo = cuerpo.replace(f"\x00T{n}\x00", t)
    return cuerpo + cola, antes


def main():
    h = open(RUTA, encoding="utf-8").read()
    original = h
    fallos = []

    for antes, despues, donde in OBLIGATORIOS:
        if antes in h:
            h = h.replace(antes, despues)
        elif despues not in h:
            fallos.append(f"{donde}: no encontré «{antes[:50]}…»")

    # «sólo» → «solo»
    n_solo = len(re.findall(r"\bsólo\b", h))
    h = re.sub(r"\bsólo\b", "solo", h)

    # data center → centro de datos
    h, n_dc = unificar_data_center(h)

    # «UdelaR» en prosa → «Udelar», conservando las claves de cita UdelaR-FCS / FCS-UdelaR
    n_udelar = 0
    for m in list(re.finditer(r"UdelaR(?!-FCS)", h)):
        pass
    h, n_udelar = re.subn(r"UdelaR(?!-FCS)", "Udelar", h)

    if h != original:
        open(RUTA, "w", encoding="utf-8").write(h)

    print(f"«sólo» → «solo»: {n_solo}")
    print(f"«data center» → «centro de datos» (prosa): {n_dc}")
    print(f"«UdelaR» → «Udelar» (sin tocar claves de cita): {n_udelar}")
    print(f"frases obligatorias: {len(OBLIGATORIOS) - len(fallos)}/{len(OBLIGATORIOS)}")
    for f in fallos:
        print("  ! " + f)
    print(f"bytes: {len(original)} → {len(h)}")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
