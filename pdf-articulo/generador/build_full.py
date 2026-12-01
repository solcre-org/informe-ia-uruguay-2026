import asyncio, json, os, re, subprocess, sys
from pathlib import Path
from PIL import Image
from playwright.async_api import async_playwright
from pypdf import PdfReader, PdfWriter
from bs4 import BeautifulSoup

W = Path(__file__).parent
REPO = Path(sys.argv[1])
OUT = Path(sys.argv[2])
A = W / "assets"; A.mkdir(exist_ok=True)
logo = (W / "logo-src.svg").read_text().strip()


def logo_color(fill, h=None):
    s = logo.replace("<g><path", f'<g fill="{fill}"><path', 1).replace(' class="logo-solcre"', "")
    if h:
        s = s.replace('height="50"', f'height="{h}"', 1).replace('width="134"', f'width="{h*134/50:.2f}"', 1)
    return s


def crop(src, dst, ratio, ypos=0.5, width=1700):
    im = Image.open(REPO / src).convert("RGB")
    w, h = im.size; ch = int(w / ratio)
    top = int(max(0, min(h - ch, (h - ch) * ypos)))
    im = im.crop((0, top, w, top + ch)); im.thumbnail((width, width))
    im.save(A / dst, quality=82)


crop("img/introduccion.jpg", "b-introduccion.jpg", 170 / 44, 0.22)
crop("img/posicionamiento.jpg", "b-resultados.jpg", 170 / 44, 0.45)
crop("img/discusion.jpg", "b-discusion.jpg", 170 / 44, 0.55)
crop("img/futuro.jpg", "b-conclusion.jpg", 170 / 44, 0.5)
crop("img/evidencia.jpg", "b-anexo-a.jpg", 170 / 44, 0.6)
crop("img/cendia.jpg", "b-anexo-c.jpg", 170 / 44, 0.45)
crop("img/portada.jpg", "portada.jpg", 210 / 297, 0.5, width=1500) if False else None
im = Image.open(REPO / "img/portada.jpg").convert("RGB"); im.thumbnail((2000, 2000)); im.save(A / "portada.jpg", quality=80)
for f in (REPO / "img/equipo").glob("*.jpg"):
    im = Image.open(f).convert("RGB"); im.thumbnail((420, 560)); im.save(A / f.name, quality=82)

src = BeautifulSoup((REPO / "index.html").read_text(encoding="utf-8"), "lxml")
pt = src.select_one(".portada-texto")
h1 = "<br>".join(" ".join(s.get_text(" ", strip=True).split()) for s in pt.select("h1 > .l"))
autor = pt.select_one(".autor")
portada = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
@page{{size:A4;margin:0}} *{{box-sizing:border-box}} html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;width:210mm;height:297mm;background:#272525;color:#fff;font-family:'Open Sans',sans-serif;position:relative;overflow:hidden}}
.foto{{position:absolute;inset:0;background:url(assets/portada.jpg) center/cover}}
.velo{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(39,37,37,.50) 0%,rgba(39,37,37,.72) 45%,rgba(39,37,37,.96) 100%)}}
.banda{{position:absolute;left:0;top:0;bottom:0;width:9mm;background:#CC4700}}
.marco{{position:absolute;left:28mm;right:22mm;top:26mm;bottom:24mm;display:flex;flex-direction:column}}
.rot{{font-family:'Poppins',sans-serif;font-weight:600;font-size:8.5pt;letter-spacing:.2em;text-transform:uppercase;color:#FFA44F}}
h1{{font-family:'Poppins',sans-serif;font-weight:800;font-size:58pt;line-height:.98;letter-spacing:-.035em;margin:58mm 0 0}}
.sub{{font-family:'Poppins',sans-serif;font-weight:500;font-size:17pt;line-height:1.3;color:#FFA44F;margin-top:9mm}}
.linea{{width:26mm;height:1.6pt;background:#FF6614;margin:11mm 0 6mm}} .per{{font-size:10.5pt;color:#d9d2cd}}
.pie{{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;border-top:.6pt solid rgba(255,255,255,.22);padding-top:7mm}}
.org{{font-size:8.6pt;line-height:1.55;color:#d9d2cd}} .org b{{font-family:'Poppins',sans-serif;font-weight:600;color:#fff;display:block}}
.pie svg{{height:15mm;width:auto}}
</style></head><body><div class="banda"></div><div class="marco">
<div class="rot">{pt.select_one('.etiqueta').get_text(strip=True)}</div><h1>{h1}</h1>
<div class="sub">{pt.select_one('.sub').get_text(strip=True)}</div><div class="linea"></div><div class="per">{pt.select_one('.ed').get_text(strip=True)}</div>
<div class="pie"><div class="org"><b>{autor.find('b').get_text(strip=True)}</b>{' '.join(autor.get_text(' ', strip=True).replace(autor.find('b').get_text(strip=True), '').split())}</div>{logo_color('#ffffff')}</div>
</div></body></html>"""
(W / "_portada.html").write_text(portada, encoding="utf-8")


def gen(*extra):
    r = subprocess.run([sys.executable, str(W / "gen.py"), str(REPO / "index.html"), str(W / "_cuerpo.html"), *extra], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stdout + r.stderr)
    print(r.stdout.strip())


# Cada peso de Poppins declarado por su nombre instalado: en Linux, Chrome no distingue los pesos
# de una familia local y dibuja 500, 600 y 800 con la Bold. En Windows resuelve a las mismas fuentes.
PESOS = [(500, "normal", "Medium"), (600, "normal", "SemiBold"), (700, "normal", "Bold"),
         (800, "normal", "ExtraBold"), (500, "italic", "Medium Italic")]
FUENTES = "".join(
    f"@font-face{{font-family:'Poppins';font-weight:{w};font-style:{st};"
    f"src:local('Poppins {n}'),local('Poppins-{n.replace(' ', '')}')}}" for w, st, n in PESOS)


async def pdf(pg, html, out, **kw):
    await pg.goto((W / html).as_uri())
    await pg.add_style_tag(content=FUENTES)
    await pg.evaluate("document.fonts.ready")
    await pg.pdf(path=str(W / out), prefer_css_page_size=True, print_background=True, **kw)


def page_texts(path):
    n = len(PdfReader(str(path)).pages)
    return [subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), str(path), "-"], capture_output=True, text=True).stdout for i in range(1, n + 1)]


async def main():
    async with async_playwright() as p:
        # detrás de un proxy (HTTPS_PROXY), Chrome lo necesita explícito para bajar Poppins y Open Sans de Google Fonts
        proxy = {"server": os.environ["HTTPS_PROXY"]} if os.environ.get("HTTPS_PROXY") else None
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"], proxy=proxy)
        pg = await b.new_page()
        await pdf(pg, "_portada.html", "_portada.pdf")
        # pasada 1: medir en qué página cae cada sección
        gen("mark"); await pdf(pg, "_cuerpo.html", "_m.pdf")
        pages = {}
        for i, t in enumerate(page_texts(W / "_m.pdf")):
            for sid in re.findall(r"§§(.+?)§§", t):
                pages[sid] = i + 2                      # +1 por la portada
        (W / "_pages.json").write_text(json.dumps(pages))
        # pasada 2: con los números de página en el índice
        gen("final", str(W / "_pages.json")); await pdf(pg, "_cuerpo.html", "_cuerpo.pdf")
        n = len(PdfReader(str(W / "_cuerpo.pdf")).pages)
        assert n == len(PdfReader(str(W / "_m.pdf")).pages), "la paginación cambió entre pasadas"
        pie = "".join(
            f'<div class="pg"><div class="pie"><span>{logo_color("#272525", 11)}</span><span>Inteligencia Artificial en Uruguay 2026</span><b>{i + 2}</b></div></div>'
            for i in range(n))
        (W / "_pie.html").write_text(
            "<!DOCTYPE html><html><head><meta charset='utf-8'><style>@page{size:A4;margin:0}body{margin:0}"
            ".pg{width:210mm;height:297mm;position:relative;break-after:page;overflow:hidden}"
            ".pie{position:absolute;left:20mm;right:20mm;bottom:10mm;display:flex;justify-content:space-between;align-items:center;"
            "font-family:'Open Sans',sans-serif;font-size:7pt;color:#8c8585;border-top:.6pt solid #ECE6E2;padding-top:2.4mm}"
            ".pie b{font-family:'Poppins',sans-serif;font-weight:600;color:#272525}</style></head><body>" + pie + "</body></html>")
        await pdf(pg, "_pie.html", "_pie.pdf")
        await b.close()
    w = PdfWriter()
    w.append(str(W / "_portada.pdf"))
    body = PdfReader(str(W / "_cuerpo.pdf")); over = PdfReader(str(W / "_pie.pdf"))
    for i, page in enumerate(body.pages):
        page.merge_page(over.pages[i]); w.add_page(page)
    toc = json.loads((W / "_toc.json").read_text()); pages = json.loads((W / "_pages.json").read_text())
    parents = {}
    for level, sid, num, title in toc:
        if sid not in pages:
            continue
        label = f"{num} {title}".strip() if num not in ("—", "") and sid != "cifras" else title
        if sid.startswith("anexo-"):
            label = f"Anexo {num}. {title}"
        par = parents.get(level - 1) if level > 1 else None
        if level == 2 and not num.startswith("2."):
            par = None
        parents[level] = w.add_outline_item(label, pages[sid] - 1, parent=par)
    w.add_metadata({"/Title": "Inteligencia Artificial en Uruguay 2026: un ecosistema en tensión", "/Author": "Solcre Technology Solutions",
                    "/Subject": "Informe · Segunda edición · Datos de julio de 2025 a noviembre de 2026"})
    w.compress_identical_objects()
    with open(OUT, "wb") as fh:
        w.write(fh)
    print("páginas", len(w.pages), "secciones con página", len(pages))


asyncio.run(main())
