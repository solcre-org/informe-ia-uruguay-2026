#!/usr/bin/env bash
# Evaluador Claude independiente — versión desacoplada.
#
# Corre el Claude Code OFICIAL de la Mac de Antonio, con su sesión y su cuota. No pasa por
# Hermes, no usa ANTHROPIC_BASE_URL y no toca el gateway: el proceso vive en la Mac y sólo se le
# entrega el texto a auditar. La salida se escribe EN LA MAC y después se copia, para que un
# corte de la conexión no pierda el resultado.
#
# Uso:
#   ./validador-claude.sh lanzar    arranca en la Mac y vuelve enseguida
#   ./validador-claude.sh estado    ¿terminó?
#   ./validador-claude.sh recoger   trae el JSON a claude-eval.json
set -uo pipefail

MAC="Tonic@100.89.228.27"
CLAUDE="/Users/Tonic/.local/bin/claude"
BASE="/root/loop-informe"
R="/tmp/eval"

TOKEN="$(python3 /root/.hermes/secretos/secreto.py get claude-mac)"
[[ -n "$TOKEN" ]] || { echo "sin token claude-mac en el buzón"; exit 1; }

case "${1:-}" in
  lanzar)
    scp -q "$BASE/texto-auditar.txt" "$MAC:$R-texto.txt"
    scp -q "$BASE/prompt-claude.txt" "$MAC:$R-prompt.txt"
    timeout 40 ssh -o ConnectTimeout=15 "$MAC" \
      "rm -f $R-out.json $R-ok; nohup bash -c 'CLAUDE_CODE_OAUTH_TOKEN=\"$TOKEN\" $CLAUDE -p \"\$(cat $R-prompt.txt; echo; echo \"<texto>\"; cat $R-texto.txt; echo \"</texto>\")\" --model sonnet --effort medium --output-format json > $R-out.json 2> $R-err.txt; touch $R-ok' > /dev/null 2>&1 & echo lanzado"
    ;;
  estado)
    timeout 25 ssh -o ConnectTimeout=10 "$MAC" \
      "if test -f $R-ok; then echo TERMINADO; else echo CORRIENDO; fi; ls -l $R-out.json 2>/dev/null | awk '{print \$5\" bytes\"}'"
    ;;
  recoger)
    scp -q "$MAC:$R-out.json" "$BASE/claude-raw.json" || { echo "no se pudo copiar"; exit 1; }
    python3 - <<'PY'
import json, re
raw = open("/root/loop-informe/claude-raw.json", encoding="utf-8").read()
try:
    sobre = json.loads(raw)
    txt = sobre.get("result") or sobre.get("text") or raw
except Exception:
    txt = raw
txt = txt.strip()
m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", txt, re.S)
if m:
    txt = m.group(1)
else:
    i, j = txt.find("{"), txt.rfind("}")
    if i >= 0 and j > i:
        txt = txt[i:j+1]
try:
    d = json.loads(txt)
except Exception as e:
    d = {"veredicto": "ERROR", "error": f"{e} :: {txt[:300]}", "hallazgos": []}
d["evaluador"] = "claude-sonnet (Mac, CLI oficial)"
json.dump(d, open("/root/loop-informe/claude-eval.json", "w"), ensure_ascii=False, indent=1)
print(f"veredicto={d.get('veredicto')} hallazgos={len(d.get('hallazgos') or [])}")
for h in (d.get("hallazgos") or [])[:20]:
    print(f"  [{h.get('id')}] {h.get('tipo')}·{h.get('severidad')}: {str(h.get('problema'))[:110]}")
PY
    ;;
  *)
    echo "uso: $0 {lanzar|estado|recoger}"; exit 1;;
esac
