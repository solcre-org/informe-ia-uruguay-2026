#!/usr/bin/env python3
"""Panel de cinco lectores detallistas.

Cada lector recibe el texto del informe y devuelve sólo errores que pueda sostener con una
publicación o un dato verificable. La regla es dura: un hallazgo sin evidencia se descarta antes
de salir del script, no se le pasa al que decide.

Los cinco lectores son modelos de cinco linajes distintos a propósito: el mismo modelo cinco veces
encuentra lo mismo cinco veces.

Uso:
    python3 panel.py                 # los cuatro por API
    python3 panel.py --modelo luna   # uno solo
"""
import json
import os
import re
import sys
import time
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
TEXTO = os.path.join(BASE, "texto-auditar.txt")
SALIDA = os.path.join(BASE, "panel.json")
ENV = "/root/.hermes/.env"

LECTORES = {
    "pro": "deepseek-v4-pro",
    "luna": "gpt-5.6-luna",
    "argon": "gemini-4-argon",
    "flash": "deepseek-v4.1-flash",
}

SISTEMA = """Sos un lector detallista de un informe de investigación publicado. Tu trabajo es encontrar
ERRORES, no opinar sobre el estilo.

Un error es una de estas cuatro cosas:
  A. Un dato falso: la cifra, la fecha, el nombre o la atribución no coinciden con la fuente.
  B. Una contradicción: dos partes del informe dicen cosas distintas sobre lo mismo.
  C. Una afirmación sin respaldo: se presenta como hecho algo que el propio informe no sostiene.
  D. Un error de forma que cambia el sentido: una cifra mal sumada, un porcentaje imposible, una
     frase que dice lo contrario de lo que quiere decir.

REGLA DURA: cada hallazgo tiene que venir con la publicación que lo demuestra o con el dato
verificable que lo contradice. Si no podés aportar una de las dos cosas, NO lo reportes.
No se aceptan impresiones, ni «suena mal», ni «podría ser». Sin evidencia, el hallazgo no existe.

Devolvé SOLO un JSON:
{"lector": "tu nombre de modelo",
 "errores": [
   {"id": 1,
    "tipo": "dato_falso|contradiccion|sin_respaldo|forma",
    "severidad": "alta|media|baja",
    "donde": "sección y frase",
    "texto_del_informe": "el fragmento exacto, copiado tal cual aparece",
    "que_esta_mal": "en una frase",
    "evidencia": "la publicación que lo demuestra: autor, medio, fecha, y la URL si la tenés; o el dato verificable que lo contradice",
    "correccion": "el texto de reemplazo, con la misma cifra que da la fuente"}
 ],
 "sin_evidencia": 0}

Si el informe no tiene errores que puedas demostrar, devolvé {"lector": "...", "errores": []}.
No inventes para llenar la lista."""


def clave():
    for l in open(ENV, encoding="utf-8"):
        if l.startswith("OPENCODE_GO_API_KEY="):
            return l.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("sin clave de OpenCode Go")


def llamar(modelo, texto, k, intentos=2):
    cuerpo = {"model": modelo,
              "messages": [{"role": "system", "content": SISTEMA},
                           {"role": "user", "content": "<informe>\n" + texto + "\n</informe>"}],
              "max_tokens": 4000, "temperature": 0.2}
    ultimo = None
    for i in range(intentos):
        req = urllib.request.Request(
            "https://opencode.ai/zen/go/v1/chat/completions",
            data=json.dumps(cuerpo).encode(),
            headers={"Authorization": "Bearer " + k, "x-opencode-session": "tars-panel",
                     "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
        try:
            d = json.loads(urllib.request.urlopen(req, timeout=300).read().decode())
            return (d["choices"][0]["message"].get("content") or "").strip()
        except Exception as e:
            ultimo = e
            time.sleep(4)
    raise ultimo


def extraer(raw):
    t = raw.strip()
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", t, re.S)
    if m:
        t = m.group(1)
    else:
        i, j = t.find("{"), t.rfind("}")
        if i >= 0 and j > i:
            t = t[i:j + 1]
    try:
        return json.loads(t)
    except Exception:
        return {"errores": [], "_crudo": t[:400]}


def tiene_evidencia(e):
    """Sin una publicación o un dato concreto, el hallazgo no pasa."""
    ev = str(e.get("evidencia") or "").strip()
    if len(ev) < 25:
        return False
    # tiene que nombrar un medio, un organismo o traer una URL
    return bool(re.search(r"https?://|www\.|\b(19|20)\d\d\b|\b[A-Z][a-z]+\b", ev))


def claude_cli(texto):
    """Quinto lector: el Claude Code oficial de la Mac, con su propia sesión."""
    import subprocess
    tok = subprocess.run(["python3", "/root/.hermes/secretos/secreto.py", "get", "claude-mac"],
                         capture_output=True, text=True).stdout.strip()
    open("/tmp/panel-prompt.txt", "w").write(SISTEMA)
    open("/tmp/panel-texto.txt", "w").write(texto)
    subprocess.run(["scp", "-q", "/tmp/panel-prompt.txt", "/tmp/panel-texto.txt",
                    "Tonic@100.89.228.27:/tmp/"], check=True)
    cmd = ("rm -f /tmp/panel-ok; nohup bash -c 'CLAUDE_CODE_OAUTH_TOKEN=\"%s\" "
           "/Users/Tonic/.local/bin/claude -p \"$(cat /tmp/panel-prompt.txt; echo; echo \"<informe>\"; "
           "cat /tmp/panel-texto.txt; echo \"</informe>\")\" --model sonnet --effort medium "
           "--output-format json > /tmp/panel-out.json 2>/tmp/panel-err.txt; touch /tmp/panel-ok' "
           "> /dev/null 2>&1 & echo lanzado") % tok
    subprocess.run(["ssh", "-o", "ConnectTimeout=15", "Tonic@100.89.228.27", cmd], timeout=60)
    print("  claude   lanzado en la Mac (recoger con --claude-recoger)")


def claude_recoger():
    import subprocess
    subprocess.run(["scp", "-q", "Tonic@100.89.228.27:/tmp/panel-out.json", "/tmp/panel-raw.json"])
    raw = json.loads(open("/tmp/panel-raw.json", encoding="utf-8").read())
    txt = raw.get("result") or ""
    return extraer(txt)


def main():
    solo = None
    if "--modelo" in sys.argv:
        solo = sys.argv[sys.argv.index("--modelo") + 1]
    texto = open(TEXTO, encoding="utf-8").read()
    k = clave()
    salida = {"fecha": time.strftime("%Y-%m-%dT%H:%M:%S"), "largo": len(texto), "lectores": {}}

    if "--claude-lanzar" in sys.argv:
        claude_cli(texto)
        return 0
    if "--claude-recoger" in sys.argv:
        d = claude_recoger()
        errs = d.get("errores") or []
        con = [e for e in errs if tiene_evidencia(e)]
        print(json.dumps({"con_evidencia": len(con), "descartados": len(errs)-len(con)}, ensure_ascii=False))
        json.dump({"modelo": "claude-sonnet (Mac)", "errores": con,
                   "descartados_sin_evidencia": len(errs)-len(con)},
                  open(os.path.join(BASE, "panel-claude.json"), "w"), ensure_ascii=False, indent=1)
        for e in con:
            print(f"  [{e.get('tipo')}·{e.get('severidad')}] {str(e.get('que_esta_mal'))[:110]}")
        return 0

    for nombre, modelo in LECTORES.items():
        if solo and solo not in nombre:
            continue
        t0 = time.time()
        print(f"  {nombre:8} ({modelo}) …", flush=True)
        try:
            raw = llamar(modelo, texto, k)
            d = extraer(raw)
            errs = d.get("errores") or []
            con = [e for e in errs if tiene_evidencia(e)]
            desc = [e for e in errs if not tiene_evidencia(e)]
            salida["lectores"][nombre] = {
                "modelo": modelo, "segundos": round(time.time() - t0, 1),
                "errores": con, "descartados_sin_evidencia": len(desc),
                "descartados": [{"donde": e.get("donde"), "que": str(e.get("que_esta_mal"))[:120]}
                                for e in desc],
            }
            print(f"           {len(con)} con evidencia · {len(desc)} descartados · {time.time()-t0:.0f}s")
        except Exception as e:
            salida["lectores"][nombre] = {"modelo": modelo, "error": str(e)[:200]}
            print(f"           FALLÓ: {str(e)[:90]}")

    json.dump(salida, open(SALIDA, "w"), ensure_ascii=False, indent=1)
    total = sum(len(v.get("errores") or []) for v in salida["lectores"].values())
    print(f"\n{total} hallazgos con evidencia · guardado en {SALIDA}")


if __name__ == "__main__":
    main()
