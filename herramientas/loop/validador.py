"""Validador del loop: dos evaluadores independientes sobre el informe publicado.

Cada evaluador recibe el texto visible del informe y devuelve JSON con hallazgos. Un hallazgo
sólo se aplica automáticamente si trae el fragmento «antes» exacto y ese fragmento aparece una
sola vez en el HTML.

Uso:
    python3 validador.py                 # evalúa y guarda
    python3 validador.py --texto         # sólo imprime el texto que se envía
"""
import json
import os
import re
import sys
import time
import urllib.request

import rechazos
from html import unescape

BASE = os.path.dirname(os.path.abspath(__file__))
HTML = "/root/repo-informe-ia-2026/index.html"
API = "https://opencode.ai/zen/go/v1/chat/completions"
ENV = "/root/.hermes/.env"

EVALUADORES = ["deepseek-v4-pro", "gpt-5.6-luna"]

SISTEMA = """Sos el auditor final de un informe de investigación publicado. Tu trabajo NO es
reescribirlo: es encontrar lo que todavía lo hace indefendible.

Revisá, en este orden:
1. CONTRADICCIONES: dos partes del texto que dicen cosas distintas sobre lo mismo (una cifra,
   un total, un período, una atribución).
2. DATOS SIN FUENTE O MAL ATRIBUIDOS: cifras que se presentan como hechos y no tienen respaldo
   verificable en el propio texto, o cuyo período/población no coincide con lo que se afirma.
3. COHERENCIA NUMÉRICA: sumas que no cierran, porcentajes imposibles, totales que no coinciden
   con su desglose.
4. REDACCIÓN: frases rotas o sin verbo, duplicaciones literales, repeticiones de la misma idea en
   el mismo párrafo, negaciones retóricas del tipo «no es X: es Y» (máximo dos en todo el texto),
   meta-honestidad («conviene», «vale la pena», «cabe señalar»), y el informe hablando de sí mismo.
5. ETIQUETAS: todo lo que prometa más de lo que cumple (por ejemplo «Confirmado» sin dos fuentes,
   o «TEXTUAL» sobre una paráfrasis).

Devolvé SOLO un JSON con esta forma exacta:
{"veredicto": "OK" | "CORREGIR",
 "verificaciones_hechas": ["qué miraste y qué encontraste", ...],
 "hallazgos": [
   {"id": 1,
    "tipo": "contradiccion|sin_fuente|numerico|redaccion|etiqueta",
    "severidad": "alta|media|baja",
    "donde": "sección o frase de referencia",
    "problema": "qué está mal, en una frase",
    "antes": "el fragmento EXACTO del texto que hay que reemplazar (cópialo tal cual, sin comillas agregadas)",
    "despues": "el texto de reemplazo, con el mismo tono del informe"}
 ]}

Reglas duras:
- Si no podés citar el fragmento exacto que hay que cambiar, no lo incluyas como hallazgo.
- No inventes problemas para llenar la lista: si el texto está bien, devolvé "OK" con la lista de
  verificaciones hechas.
- No propongas reescrituras de estilo que no arreglen un problema concreto.
- Los números de tus reemplazos tienen que existir en el texto original o venir de una fuente que
  declares en «donde». Nunca introduzcas una cifra nueva."""


def clave():
    for linea in open(ENV, encoding="utf-8"):
        if linea.startswith("OPENCODE_GO_API_KEY="):
            return linea.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("falta OPENCODE_GO_API_KEY")


def texto_visible():
    """Texto para los evaluadores, sin los espacios fantasma que inventa un strip ingenuo.

    Reemplazar TODA etiqueta por un espacio hace que `productividad</em>.` llegue como
    `productividad .` y los evaluadores reporten una puntuación rota que no existe. Las etiquetas
    de formato inline (em, strong, span, a, b, i, small, sup, sub, abbr) se quitan sin dejar
    espacio; las de bloque dejan un salto.
    """
    h = open(HTML, encoding="utf-8").read()
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r"<br\s*/?>", "\n", h)
    t = re.sub(r"<[^>]+>", " ", h)
    t = unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    # la etiqueta quitada deja un espacio que la puntuación no lleva en español:
    # «productividad</em>.» llegaba como «productividad .» y los evaluadores lo reportaban roto
    t = re.sub(r" +([.,;:!?%)])", r"\1", t)
    t = re.sub(r"([(¿¡«]) +", r"\1", t)
    t = re.sub(r" +([»])", r"\1", t)
    t = re.sub(r" *\n *", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def llamar(modelo, texto, k):
    cuerpo = {
        "model": modelo,
        "messages": [
            {"role": "system", "content": SISTEMA + "\n\n" + rechazos.bloque_para_prompt()},
            {"role": "user", "content": "Informe a auditar:\n\n" + texto},
        ],
        "max_tokens": 20000,
        "reasoning_effort": "low",
        "temperature": 0.1,
    }
    req = urllib.request.Request(
        API,
        data=json.dumps(cuerpo).encode(),
        headers={
            "Authorization": "Bearer " + k,
            "x-opencode-session": "tars-loop-informe",
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0",
        },
    )
    with urllib.request.urlopen(req, timeout=240) as r:
        d = json.loads(r.read().decode())
    return d["choices"][0]["message"].get("content") or ""


def extraer_json(txt):
    """Los modelos a veces envuelven el JSON en prosa o en ```."""
    txt = txt.strip()
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", txt, re.S)
    if m:
        txt = m.group(1)
    else:
        i, j = txt.find("{"), txt.rfind("}")
        if i >= 0 and j > i:
            txt = txt[i:j + 1]
    try:
        return json.loads(txt)
    except Exception as e:
        return {"veredicto": "ERROR", "error": f"{e} :: {txt[:300]}", "hallazgos": []}



def partir(texto, n=3):
    """Divide el texto en n bloques por párrafo, sin cortar palabras."""
    parrafos = texto.split("\n\n")
    objetivo = max(1, len(texto) // n)
    bloques, actual = [], []
    largo = 0
    for p in parrafos:
        actual.append(p); largo += len(p)
        if largo >= objetivo and len(bloques) < n - 1:
            bloques.append("\n\n".join(actual)); actual, largo = [], 0
    if actual:
        bloques.append("\n\n".join(actual))
    return bloques


def main():
    texto = texto_visible()
    if "--texto" in sys.argv:
        print(texto)
        return 0
    k = clave()
    salida = {"fecha": time.strftime("%Y-%m-%dT%H:%M:%S"),
              "largo_texto": len(texto), "evaluadores": {}}
    solo = sys.argv[sys.argv.index('--solo') + 1] if '--solo' in sys.argv else None
    for modelo in EVALUADORES:
        if solo and solo not in modelo:
            continue
        t0 = time.time()
        try:
            raw = llamar(modelo, texto, k)
            r = extraer_json(raw)
            if (not (r.get("hallazgos") or []) and r.get("veredicto") in ("ERROR", None)) or (r.get("veredicto") == "ERROR"):
                # el modelo no devolvió JSON (contexto demasiado largo): evaluar por partes
                print(f"    {modelo}: reintento por bloques", flush=True)
                todos, verif, vistos = [], [], set()
                for bi, bloque in enumerate(partir(texto, 3), 1):
                    try:
                        rr = extraer_json(llamar(modelo, bloque, k))
                    except Exception as e:
                        print(f"      bloque {bi}: fallo {e}"); continue
                    verif += (rr.get("verificaciones_hechas") or [])
                    for hh in (rr.get("hallazgos") or []):
                        firma = str(hh.get("antes"))[:80]
                        if firma not in vistos:
                            vistos.add(firma); hh["bloque"] = bi; todos.append(hh)
                    print(f"      bloque {bi}: {len(rr.get('hallazgos') or [])} hallazgos", flush=True)
                r = {"veredicto": "CORREGIR" if todos else "OK",
                     "verificaciones_hechas": verif, "hallazgos": todos, "por_bloques": True}
        except Exception as e:
            r = {"veredicto": "ERROR", "error": str(e), "hallazgos": []}
        r["segundos"] = round(time.time() - t0, 1)
        nuevos, repetidos = rechazos.filtrar(r.get("hallazgos"))
        if repetidos:
            r["repetidos_ya_rechazados"] = [x.get("_repetido_de") for x in repetidos]
        r["hallazgos"] = nuevos
        if not nuevos and r.get("veredicto") == "CORREGIR":
            r["veredicto"] = "OK"
        salida["evaluadores"][modelo] = r
        print(f"  {modelo:20} veredicto={r.get('veredicto')} "
              f"hallazgos={len(r.get('hallazgos') or [])} ({r['segundos']}s)")
        if r.get("error"):
            print("    error:", str(r["error"])[:200])
    json.dump(salida, open(os.path.join(BASE, "evaluacion.json"), "w"),
              ensure_ascii=False, indent=1)
    print("guardado evaluacion.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
