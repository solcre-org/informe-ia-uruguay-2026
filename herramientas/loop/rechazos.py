"""Filtro de falsos positivos ya evaluados por el equipo.

Lee falsos-positivos.json y decide si un hallazgo nuevo repite algo que el equipo ya rechazó.
Se usa en dos momentos:
  1. antes de llamar al evaluador: el texto de los rechazos entra en el prompt, para que no los
     vuelva a proponer;
  2. después de la respuesta: por si igual los propone, se marcan y no cuentan para el corte.
"""
import json
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
RUTA = os.path.join(BASE, "falsos-positivos.json")


def cargar():
    if not os.path.exists(RUTA):
        return {"rechazados": []}
    return json.load(open(RUTA, encoding="utf-8"))


def bloque_para_prompt():
    """Texto que se agrega al prompt de cada evaluador."""
    d = cargar()
    lineas = [
        "HALLAZGOS YA EVALUADOS Y RECHAZADOS POR EL EQUIPO.",
        "No los vuelvas a proponer: ya se discutieron y se decidió no cambiarlos. Si creés que",
        "alguno es un error, no lo incluyas como hallazgo; el equipo lo revisa aparte.",
        "",
    ]
    for r in d.get("rechazados", []):
        lineas.append(f"- [{r['id']}] {r['hallazgo']}")
        lineas.append(f"  Motivo del rechazo: {r['motivo']}")
    return "\n".join(lineas)


def _palabras(t):
    return set(w for w in re.findall(r"[a-záéíóúñ]{4,}", str(t).lower()))


def es_repetido(hallazgo):
    """True si el hallazgo coincide con uno ya rechazado."""
    d = cargar()
    hw = _palabras(str(hallazgo.get("problema", "")) + " " + str(hallazgo.get("antes", "")))
    if not hw:
        return None
    for r in d.get("rechazados", []):
        rw = _palabras(r["hallazgo"] + " " + r.get("motivo", ""))
        if not rw:
            continue
        # coincidencia si comparten al menos 60% de las palabras del hallazgo rechazado
        comunes = hw & rw
        if len(comunes) / max(1, len(rw)) >= 0.6:
            return r
    return None


def filtrar(hallazgos):
    """Separa los nuevos de los que repiten un rechazo."""
    nuevos, repetidos = [], []
    for h in hallazgos or []:
        r = es_repetido(h)
        if r:
            h = dict(h)
            h["_repetido_de"] = r["id"]
            repetidos.append(h)
        else:
            nuevos.append(h)
    return nuevos, repetidos


def agregar(hallazgo, motivo, quien):
    """Suma un rechazo nuevo a la lista (lo usa el árbitro del equipo)."""
    d = cargar()
    n = len(d.get("rechazados", [])) + 1
    d.setdefault("rechazados", []).append({
        "id": f"FP-{n:02d}",
        "hallazgo": hallazgo.get("problema") or hallazgo.get("antes"),
        "reportado_por": [quien],
        "motivo": motivo,
        "evidencia": hallazgo.get("donde", ""),
    })
    d["actualizado"] = "auto"
    json.dump(d, open(RUTA, "w"), ensure_ascii=False, indent=1)
    return n


if __name__ == "__main__":
    print(bloque_para_prompt())
