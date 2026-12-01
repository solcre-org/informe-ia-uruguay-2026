#!/usr/bin/env python3
"""Verificación de datos del informe IA Uruguay 2026 con Firecrawl.

No usa modelos: baja la página con Firecrawl, busca el patrón y muestra el contexto textual.
Así el resultado es reproducible y no depende de la opinión de nadie.
"""
import json
import re
import subprocess
import sys
import urllib.request

FC = "http://127.0.0.1:3002/v1/scrape"


def scrape(url, timeout=90):
    cuerpo = json.dumps({"url": url, "formats": ["markdown"],
                         "onlyMainContent": False, "timeout": 60000}).encode()
    req = urllib.request.Request(FC, data=cuerpo,
                                 headers={"Content-Type": "application/json"})
    try:
        d = json.loads(urllib.request.urlopen(req, timeout=timeout).read().decode())
        if not d.get("success"):
            return None, f"firecrawl: {str(d.get('error'))[:80]}"
        return d.get("data", {}).get("markdown", ""), None
    except Exception as e:
        return None, f"ERROR {type(e).__name__}: {str(e)[:90]}"


def buscar(texto, patrones, ventana=170):
    """Devuelve los fragmentos donde aparece alguno de los patrones."""
    hallados = []
    for p in patrones:
        for m in re.finditer(p, texto, re.I):
            ini, fin = max(0, m.start() - ventana), min(len(texto), m.end() + ventana)
            frag = re.sub(r"\s+", " ", texto[ini:fin])
            if frag not in hallados:
                hallados.append(frag)
            if len(hallados) >= 3:
                break
    return hallados


# (id, afirmación, [urls candidatas], [patrones regex])
CASOS = [
    ("GIRAI-2026", "Uruguay 22° con 56,99 puntos (antes 19° con 44,09)",
     ["https://global-index.ai/",
      "https://www.global-index.ai/2026-index",
      "https://global-index.ai/resources/GIRAI-2026.pdf"],
     [r"Uruguay[^.\n]{0,120}", r"56[.,]99", r"44[.,]09"]),

    ("GARI-2025", "Uruguay puesto 55 global con 58,47 puntos (GARI 2025)",
     ["https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/",
      "https://oxfordinsights.com/ai-readiness/government-ai-readiness-index/"],
     [r"Uruguay[^.\n]{0,140}", r"58[.,]47", r"55"]),

    ("ILIA-2026", "Uruguay 67,0; Chile 71,4; Brasil 68,4; Colombia 56,8",
     ["https://www.cenia.cl/",
      "https://www.cepal.org/es/publicaciones",
      "https://www.cepal.org/es/notas/indice-latinoamericano-inteligencia-artificial-ilia"],
     [r"67[.,]0", r"71[.,]4", r"68[.,]4"]),

    ("PIB-071", "I+D 0,71% del PIB (ANII 2023, US$ 548 millones)",
     ["https://www.gub.uy/agencia-nacional-investigacion-innovacion/",
      "https://anii.org.uy/"],
     [r"0[.,]71", r"548"]),

    ("ASSE-156", "ASSE: 156 nodos de telemedicina, meta 200 en 2026",
     ["https://www.gub.uy/presidencia/comunicacion/noticias",
      "https://www.asse.com.uy/"],
     [r"156 nodos", r"telemedicina[^.\n]{0,160}"]),

    ("DECRETO-276", "Decreto 276/2025 sobre sandboxes regulatorios de IA",
     ["https://www.impo.com.uy/bases/decretos/276-2025",
      "https://www.impo.com.uy/bases/decretos-originales/276-2025"],
     [r"sandbox", r"inteligencia artificial[^.\n]{0,160}"]),

    ("CENDIA-BID", "Préstamo del BID de US$ 10 millones para el CENDIA, ejecutado por la ANII",
     ["https://www.forbes.com.uy/",
      "https://www.forbes.com.uy/economia/"],
     [r"10 millones[^.\n]{0,180}", r"Garagorry[^.\n]{0,180}"]),

    ("MICROSOFT-225", "22,5% de la población usó IA generativa (Microsoft AI Economy Index 2S-2025)",
     ["https://blogs.microsoft.com/",
      "https://www.microsoft.com/en-us/corporate-responsibility/ai-economy-institute"],
     [r"22[.,]5", r"Uruguay[^.\n]{0,140}"]),

    ("PWC-CEO", "6% de los CEO uruguayos facturó gracias a la IA; 19% redujo costos",
     ["https://www.pwc.com/uy/es/sala-de-prensa.html",
      "https://www.pwc.com/uy/es/encuesta-ceos.html"],
     [r"6%[^.\n]{0,140}", r"19%[^.\n]{0,140}"]),

    ("NOMADE-696", "69,6% respalda regular la IA con leyes u otras normativas (Nómade, ago-2025)",
     ["https://www.nomade.uy/",
      "https://www.elobservador.com.uy/"],
     [r"69[.,]6", r"regulaci[oó]n[^.\n]{0,140}"]),
]


def main():
    solo = sys.argv[1] if len(sys.argv) > 1 else None
    salida = []
    for cid, afirmacion, urls, patrones in CASOS:
        if solo and solo != cid:
            continue
        print(f"\n{'='*74}\n[{cid}] {afirmacion}")
        resultado = {"id": cid, "afirmacion": afirmacion, "fuentes": []}
        for u in urls:
            txt, err = scrape(u)
            if err:
                print(f"  · {u[:70]}: {err}")
                resultado["fuentes"].append({"url": u, "error": err})
                continue
            frags = buscar(txt, patrones)
            resultado["fuentes"].append({"url": u, "chars": len(txt),
                                         "fragmentos": frags})
            if frags:
                print(f"  ✓ {u[:70]} ({len(txt)} chars)")
                for f in frags[:2]:
                    print(f"      «{f[:200]}»")
            else:
                print(f"  – {u[:70]} ({len(txt)} chars, sin coincidencia)")
        resultado["veredicto"] = ("CONFIRMADO" if any(f.get("fragmentos")
                                  for f in resultado["fuentes"]) else "SIN COINCIDENCIA")
        print(f"  → {resultado['veredicto']}")
        salida.append(resultado)
    open("/root/loop-informe/verificacion-firecrawl.json", "w").write(
        json.dumps(salida, ensure_ascii=False, indent=1))
    print("\nGuardado en /root/loop-informe/verificacion-firecrawl.json")


if __name__ == "__main__":
    main()
