#!/bin/bash
# Verifica que lo publicado en CASE sea exactamente lo de este repo, y que las
# correcciones del 18-nov-2026 estén presentes en el HTML servido.
set -uo pipefail
URL=https://tarsterminal.duckdns.org/informe-ia-2026/
AQUI=$(cd "$(dirname "$0")/.." && pwd)
fallas=0
L=$(md5sum "$AQUI/index.html" | cut -d' ' -f1)
curl -s "$URL" -o /tmp/verif-index.html
R=$(md5sum /tmp/verif-index.html | cut -d' ' -f1)
echo "md5 local=$L servido=$R"
[ "$L" = "$R" ] || { echo "FALLA: el servido no coincide con el repo"; fallas=1; }
curl -s -o /dev/null -w "HTTP %{http_code} %{size_download}b\n" "$URL" | tee /tmp/verif-http.txt
grep -q "HTTP 200" /tmp/verif-http.txt || fallas=1
# centinelas: cada uno debe estar en el servido
declare -A MUST=(
 ["Antel US\$ 70M"]=1 ["Chile 66,75"]=1 ["siete análisis"]=1
 ["Sin proyecto ingresado"]=1 ["red de telemedicina con 156"]=1
 ["obligación jurídica nace con la ratificación"]=1
)
for s in "${!MUST[@]}"; do
  n=$(grep -c "$s" /tmp/verif-index.html)
  [ "$n" -ge "${MUST[$s]}" ] || { echo "FALLA: falta el centinela '$s'"; fallas=1; }
done
# restos que no deben quedar
for s in "Antel US\$ 78M" "compromiso vinculante" "Brasil 66,75" "multiplica por seis"; do
  n=$(grep -c "$s" /tmp/verif-index.html); [ "$n" -eq 0 ] || { echo "FALLA: quedó '$s'"; fallas=1; }
done
# tarjeta al compartir: og:image debe ser absoluta y la imagen debe existir
OG=$(grep -o 'property="og:image" content="[^"]*"' "$AQUI/index.html" | sed 's/.*content="//;s/"//')
case "$OG" in
  https://*) code=$(curl -s -o /dev/null -w '%{http_code}' "$OG"); echo "og:image $OG -> HTTP $code"
             [ "$code" = "200" ] || { echo "FALLA: la imagen de la tarjeta no responde"; fallas=1; } ;;
  *) echo "FALLA: og:image no es absoluta ($OG)"; fallas=1 ;;
esac
# la imagen también tiene que estar versionada en el repo
[ -f "$AQUI/$(basename "$OG")" ] || { echo "FALLA: $(basename "$OG") no está en el repo"; fallas=1; }

# assets referenciados por la página
for a in $(grep -o 'img/[a-z0-9-]*\.\(mp4\|jpg\|svg\|png\)' "$AQUI/index.html" | sort -u); do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$URL/$a")
  [ "$code" = "200" ] || { echo "FALLA: $a -> HTTP $code"; fallas=1; }
done
[ "$fallas" = "0" ] && echo "OK: repo = publicado y centinelas en su lugar" || echo "HAY FALLAS"
exit $fallas
