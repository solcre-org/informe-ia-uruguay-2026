"""Arma la versión HTML editable del PDF: un solo documento que Chrome imprime tal cual."""
import re, shutil, sys
from pathlib import Path
from bs4 import BeautifulSoup

W = Path(__file__).parent
DEST = Path(sys.argv[1]); (DEST / "assets").mkdir(parents=True, exist_ok=True)

cuerpo = (W / "_cuerpo.html").read_text(encoding="utf-8")
body = cuerpo[cuerpo.index("<body>") + 6: cuerpo.rindex("</body>")]
port = (W / "_portada.html").read_text(encoding="utf-8")
tapa = port[port.index("<body>") + 6: port.rindex("</body>")]
tapa = tapa.replace('<div class="marco">', '<div class="marco">', 1)

logo = (W / "logo-src.svg").read_text().strip().replace(' class="logo-solcre"', "")
(DEST / "assets" / "logo-solcre-oscuro.svg").write_text(logo.replace("<g><path", '<g fill="#272525"><path', 1).replace('height="50"', 'height="11"', 1).replace('width="134"', 'width="29.5"', 1) + "\n")
(DEST / "assets" / "logo-solcre-blanco.svg").write_text(logo.replace("<g><path", '<g fill="#ffffff"><path', 1) + "\n")
for f in (W / "assets").glob("*.jpg"):
    if f.name != "portada.jpg":
        shutil.copy(f, DEST / "assets" / f.name)

css = (W / "print.css").read_text()
css = css.replace("@page{ size:A4; margin:21mm 20mm 23mm 20mm; }", """@page{
  size:A4; margin:21mm 20mm 23mm 20mm;
  /* Pie de página: logo, título y número. Lo dibuja el navegador al imprimir. */
  @bottom-left{ content:url(assets/logo-solcre-oscuro.svg); vertical-align:top; margin-top:7.4mm; padding-top:2.2mm; border-top:.6pt solid #ECE6E2; }
  @bottom-center{ content:"Inteligencia Artificial en Uruguay 2026"; font-family:'Open Sans',sans-serif; font-size:7pt; color:#8c8585; vertical-align:top; margin-top:7.4mm; padding-top:2.6mm; border-top:.6pt solid #ECE6E2; }
  @bottom-right{ content:counter(page); font-family:'Poppins',sans-serif; font-weight:600; font-size:7pt; color:#272525; vertical-align:top; margin-top:7.4mm; padding-top:2.6mm; border-top:.6pt solid #ECE6E2; }
}
@page tapa{ margin:0; @bottom-left{ content:none; border:0; } @bottom-center{ content:none; border:0; } @bottom-right{ content:none; border:0; } }""")
css = re.sub(r"\.mk\{[^}]*\}\n", "", css)
css = ("/* Inteligencia Artificial en Uruguay 2026 · versión artículo para PDF\n"
       "   Tipografías: Poppins (títulos) y Open Sans (texto), las mismas de la web.\n"
       "   Para generar el PDF: abrir informe-articulo.html en Chrome e imprimir (ver README.md). */\n"
       "@import url('https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,500;0,600;0,700;0,800;1,500&family=Open+Sans:ital,wght@0,400;0,600;0,700;1,400&display=swap');\n\n"
       + css + """
/* ---------- Tapa ---------- */
.tapa{ page:tapa; break-after:page; width:210mm; height:297mm; background:#272525; color:#fff; position:relative; overflow:hidden; }
.tapa .banda{ position:absolute; left:0; top:0; bottom:0; width:9mm; background:#CC4700; }
.tapa .marco{ position:absolute; left:28mm; right:22mm; top:26mm; bottom:24mm; display:flex; flex-direction:column; }
.tapa .rot{ font-family:'Poppins',sans-serif; font-weight:600; font-size:8.5pt; letter-spacing:.2em; text-transform:uppercase; color:#FFA44F; }
.tapa h1{ font-family:'Poppins',sans-serif; font-weight:800; font-size:58pt; line-height:.98; letter-spacing:-.035em; margin:58mm 0 0; color:#fff; }
.tapa .sub{ font-family:'Poppins',sans-serif; font-weight:500; font-size:17pt; line-height:1.3; color:#FFA44F; margin-top:9mm; }
.tapa .linea{ width:26mm; height:1.6pt; background:#FF6614; margin:11mm 0 6mm; }
.tapa .per{ font-size:10.5pt; color:#d9d2cd; }
.tapa .pie{ margin-top:auto; display:flex; justify-content:space-between; align-items:flex-end; border-top:.6pt solid rgba(255,255,255,.22); padding-top:7mm; }
.tapa .org{ font-size:8.6pt; line-height:1.55; color:#d9d2cd; }
.tapa .org b{ font-family:'Poppins',sans-serif; font-weight:600; color:#fff; display:block; }
.tapa .pie img{ height:15mm; width:auto; }

/* ---------- Vista en pantalla (no afecta al PDF) ---------- */
@media screen{
  html{ background:#8c8585; }
  body{ width:210mm; margin:8mm auto; background:#fff; box-shadow:0 2mm 8mm rgba(0,0,0,.25); }
  body > section.cuerpo{ padding:21mm 20mm 23mm; border-top:1px dashed #E2DAD4; }
}
""")
(DEST / "informe-articulo.css").write_text(css, encoding="utf-8")

tapa = re.sub(r"<svg.*?</svg>", '<img src="assets/logo-solcre-blanco.svg" alt="Solcre">', tapa, flags=re.S)

# Saltos de línea entre bloques, sin tocar el texto corrido.
def fmt(h):
    h = re.sub(r"(</(?:p|li|tr|section|figure|table|h2|h3|h4|ul|ol|blockquote|thead|tbody|figcaption)>)", r"\1\n", h)
    h = re.sub(r"(<(?:section|figure|table|thead|tbody|ul|ol)\b[^>]*>)", r"\n\1\n", h)
    h = re.sub(r'(<div class="(?:apertura|cifras|cifra|capa|nivel|sintesis|cierre|crono|hito|preguntas|preg|equipo|mb|toc|tr|leyenda|vs|hitos|dgb|dgg|semaforo|vias|iceberg|niv|accifras|pares|barras|banner|nota-riel|it|refs)\b)', r"\n\1", h)
    return re.sub(r"\n{2,}", "\n", h).strip()


SECC = {"sobre": "PRESENTACIÓN E ÍNDICE", "panorama": "EN POCAS PALABRAS", "cifras": "EN CIFRAS", "introduccion": "1 · INTRODUCCIÓN",
        "resultados": "2 · RESULTADOS", "discusion": "3 · DISCUSIÓN", "que-observar-en-los-proximos-doce-meses": "4 · QUÉ OBSERVAR",
        "conclusion": "5 · CONCLUSIÓN", "anexo-a": "ANEXO A", "anexo-b": "ANEXO B", "anexo-c": "ANEXO C",
        "glosario-de-siglas": "GLOSARIO", "referencias": "REFERENCIAS"}
out = fmt(body)
def rot(m):
    sid = m.group(2)
    lab = SECC.get(sid) or (sid.replace("-", " ").upper())
    return f"\n\n<!-- ===================== {lab} ===================== -->\n{m.group(1)}"
out = re.sub(r'(<section class="cuerpo[^"]*" id="([^"]+)">)', rot, out)

doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Inteligencia Artificial en Uruguay 2026: un ecosistema en tensión</title>
<meta name="author" content="Solcre Technology Solutions">
<link rel="stylesheet" href="informe-articulo.css">
</head>
<body>

<!-- ===================== TAPA ===================== -->
<div class="tapa">
{fmt(tapa)}
</div>
{out}

</body>
</html>
"""
(DEST / "informe-articulo.html").write_text(doc, encoding="utf-8")
print("html", len(doc), "css", len(css))
