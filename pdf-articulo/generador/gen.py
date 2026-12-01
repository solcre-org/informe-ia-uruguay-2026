"""Convierte el index.html del informe en un HTML diagramado para PDF (A4, artículo)."""
import re, sys, html, json
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag

SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2])
MARK = len(sys.argv) > 3 and sys.argv[3] == "mark"   # pasada de medición
PAGES = json.loads(Path(sys.argv[4]).read_text()) if len(sys.argv) > 4 else {}

soup = BeautifulSoup(SRC.read_text(encoding="utf-8"), "lxml")
main = soup.find("main")
E = html.escape

ALLOWED = {"em", "strong", "b", "i", "br", "sup", "sub", "small", "cite", "time"}
BADGE = {"b-ok": "ok", "b-new": "new", "b-mix": "mix", "b-bad": "bad", "b-flat": "flat",
         "e-si": "ok", "e-no": "bad", "e-medias": "mix", "e-nd": "flat"}


def inner(el):
    """HTML interno saneado: conserva énfasis y enlaces, convierte etiquetas de estado."""
    out = []
    for c in el.children:
        if isinstance(c, NavigableString):
            out.append(E(str(c), quote=False))
        elif isinstance(c, Tag):
            cls = c.get("class", [])
            if c.name == "span" and ("badge" in cls or "ac-estado" in cls):
                k = next((BADGE[x] for x in cls if x in BADGE), "flat")
                out.append(f'<span class="tag {k}">{inner(c)}</span>')
            elif c.name == "a":
                h = c.get("href", "")
                out.append(f'<a href="{E(h)}">{inner(c)}</a>' if h.startswith("http") else inner(c))
            elif c.name in ALLOWED:
                out.append(f"<{c.name}>{inner(c)}</{c.name}>" if c.name != "br" else "<br>")
            elif c.name in ("svg", "button", "script", "style"):
                continue
            else:
                out.append(inner(c))
    return "".join(out)


def txt(el):
    return " ".join(el.get_text(" ", strip=True).split())


def pct(el):
    m = re.search(r"--w:\s*([\d.]+)%", el.get("style", "")) if el else None
    return float(m.group(1)) if m else 0.0


# ---------- mapa de secciones (id -> número y título) ----------
SEC = {}
for s in main.find_all("section", recursive=False):
    t = s.select_one("header.cap-tit")
    if t:
        SEC[s["id"]] = (txt(t.select_one(".num")) if t.select_one(".num") else "", txt(t.find("h2")))
    elif s.select_one("h2.pl-h .pl-tit"):
        SEC[s["id"]] = ("", txt(s.select_one("h2.pl-h .pl-tit")))


def cap_ref(href):
    n, t = SEC.get(href.lstrip("#"), ("", ""))
    return f"Capítulo {n}" if n else t


TOC = []  # (nivel, id, número, título)


def opener(sid, num, rot, title, level=1, banner=None, brk=True):
    TOC.append((level, sid, num, title))
    mark = f'<span class="mk">§§{sid}§§</span>' if MARK else ""
    b = f'<div class="banner" style="background-image:url({banner})"></div>' if banner else ""
    cls = "apertura n1" if level == 1 else "apertura n2"
    numcls = "num largo" if len(num) > 4 else "num"
    return (f'<section class="cuerpo{" salto" if brk else ""}" id="{sid}">{b}'
            f'<div class="{cls}"><div class="{numcls}">{E(num)}</div><div>'
            f'<div class="rot">{E(rot)}</div><h2>{E(title)}{mark}</h2></div></div>')


# ---------- componentes ----------
def table_html(t, cls=""):
    rows = []
    head = t.find("thead")
    if head:
        rows.append("<thead><tr>" + "".join(f"<th>{inner(th)}</th>" for th in head.find_all("th")) + "</tr></thead>")
    rows.append("<tbody>")
    for tr in t.find("tbody").find_all("tr"):
        rows.append("<tr>" + "".join(f"<td>{inner(td)}</td>" for td in tr.find_all(["td", "th"])) + "</tr>")
    rows.append("</tbody>")
    return f'<table class="{cls}">' + "".join(rows) + "</table>"


def slope_html(sl):
    out = ['<div class="pares">']
    for r in sl.select(".sl-row"):
        a, b = [x.strip() for x in txt(r.find("span")).split("→")]
        fa, fb = float(a.replace(",", ".")), float(b.replace(",", "."))
        up = "up" in r.get("class", [])
        k = "sube" if up else "baja"
        out.append(f'<div class="e">{inner(r.find("b"))}</div>'
                   f'<div class="b"><div class="a24" style="width:{fa}%"><span>{a}</span></div>'
                   f'<div class="{k}" style="width:{fb}%"><span>{b}</span></div></div>'
                   f'<div class="d {k}-t">{inner(r.find("em"))}</div>')
    out.append("</div>")
    head = sl.select_one(".sl-head")
    out.append('<div class="ley"><span><i style="background:var(--linea-2)"></i>ILIA 2024</span>'
               '<span><i style="background:var(--naranja)"></i>ILIA 2025, sube</span>'
               '<span><i style="background:var(--bordo)"></i>ILIA 2025, baja</span></div>')
    return "".join(out)


def gap_html(g):
    out = ['<div class="barras">']
    for r in g.select(".gap-row"):
        name = r.select_one(".gap-name")
        small = name.find("small")
        sm = inner(small) if small else ""
        if small:
            small.extract()
        w = pct(r.select_one(".gap-fill"))
        val = inner(r.select_one(".gap-val"))
        ref = " g" if "ref" in r.get("class", []) else ""
        pos = f"left:calc({w}% + 2mm)" if w < 80 else "right:2mm;color:#fff"
        out.append(f'<div class="e">{inner(name)}<small>{sm}</small></div>'
                   f'<div class="p"><i class="{ref.strip()}" style="width:{w}%"></i><b style="{pos}">{val}</b></div>')
    out.append("</div>")
    return "".join(out)


def figure(label, body, cap=""):
    lab = ""
    if label:
        m = re.match(r"((?:Figura|Tabla)\s+[\w.]+[.·]?)\s*(.*)", label)
        lab = f'<div class="tit"><span>{E(m.group(1))}</span> {E(m.group(2))}</div>' if m else f'<div class="tit">{E(label)}</div>'
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f"<figure>{lab}{body}{c}</figure>"


def lista(el, cls=""):
    tag = el.name
    return f'<{tag} class="{cls}">' + "".join(f"<li>{inner(li)}</li>" for li in el.find_all("li", recursive=False)) + f"</{tag}>"


def matriz_html(m):
    rows = ['<table class="matriz"><thead><tr><th style="width:23mm">Estado</th><th>Afirmación</th><th style="width:38%">Fuente</th></tr></thead><tbody>']
    for a in m.select("article.evid"):
        b = a.select_one(".badge")
        k = next((BADGE[x] for x in b.get("class", []) if x in BADGE), "flat")
        f = a.select_one(".evid-fuente")
        f.find("span").extract()
        rows.append(f'<tr><td><span class="tag {k}">{inner(b)}</span></td><td>{inner(a.select_one(".evid-dato"))}</td><td class="fu">{inner(f)}</td></tr>')
    rows.append("</tbody></table>")
    return "".join(rows)


def nivel_items(div):
    """Parte un .nivel-txt en ítems (separados por <br>), cada uno con su etiqueta."""
    items, cur = [], []
    for c in list(div.children):
        if isinstance(c, Tag) and c.name == "br":
            items.append(cur); cur = []
        else:
            cur.append(c)
    items.append(cur)
    out = []
    for it in items:
        tag, parts = "", []
        for c in it:
            if isinstance(c, Tag) and "badge" in c.get("class", []):
                k = next((BADGE[x] for x in c.get("class", []) if x in BADGE), "flat")
                tag = f'<span class="tag {k}">{inner(c)}</span>'
            elif isinstance(c, NavigableString):
                parts.append(E(str(c), quote=False))
            else:
                w = soup.new_tag("span"); w.append(c.__copy__()); parts.append(inner(w))
        body = "".join(parts).strip()
        if body or tag:
            out.append(f'<div class="it"><div>{tag}</div><div>{body}</div></div>')
    return "".join(out)


def capa_html(a):
    num = txt(a.select_one(".capa-num")); tit = txt(a.find("h3"))
    TOC.append((3, a["id"], num, tit))
    mark = f'<span class="mk">§§{a["id"]}§§</span>' if MARK else ""
    out = [f'<div class="capa"><h3 class="sub"><span>{E(num)}</span>{E(tit)}{mark}</h3>']
    out.append(f'<blockquote class="afirm">{inner(a.find("blockquote"))}</blockquote>')
    tabs = [inner(b) for b in a.select(".niveles-tabs button")]
    for i, n in enumerate(a.select(".niveles > .nivel")):
        lab = a.select(".niveles-tabs button")[i]
        code = txt(lab.find("b")); lab.find("b").extract()
        out.append(f'<div class="nivel"><div class="nh"><b>{E(code)}</b>{inner(lab)}</div>{nivel_items(n.select_one(".nivel-txt"))}')
        f = n.select_one(".nivel-fuente"); f.find("span").extract()
        out.append(f'<div class="nf"><b>Fuente</b> {inner(f)}</div></div>')
    s = a.select_one(".sintesis")
    out.append(f'<div class="sintesis"><b>{inner(s.find("b"))}</b>{"".join(f"<p>{inner(p)}</p>" for p in s.find_all("p"))}</div></div>')
    return "".join(out)


def iceberg_html(fig):
    texts = [" ".join(t.get_text(" ", strip=True).split()) for t in fig.find("svg").find_all("text")]
    texts = [t for t in texts if t]
    groups, cur = [], None
    for t in texts:
        if re.match(r"Nivel \d", t):
            cur = [t]; groups.append(cur)
        elif cur is not None:
            cur.append(t)
    out = ['<div class="iceberg">']
    for i, g in enumerate(groups):
        tit = g[0]; rest = g[1:]
        tipo = next((r for r in rest if re.match(r"(TEXTUAL|INFERIDO)", r)), "")
        desc = " ".join(r for r in rest if r != tipo)
        out.append(f'<div class="niv" style="margin-left:{i*7}mm"><b>{E(tit)}</b><span>{E(desc)}</span><em>{E(tipo)}</em></div>')
        if i == 0:
            out.append('<div class="sup">Superficie</div>')
    out.append("</div>")
    return "".join(out), texts


def walk(cuerpo):
    """Recorre el cuerpo de un capítulo y devuelve HTML de impresión."""
    out = []
    kids = [k for k in cuerpo.children if isinstance(k, Tag)]
    i = 0
    while i < len(kids):
        k = kids[i]; cls = k.get("class", []); i += 1
        if k.name in ("nav", "header") or "sr" in cls:
            continue
        if "fig-label" in cls:
            label = txt(k); body = ""; cap = ""
            while i < len(kids):
                n = kids[i]; nc = n.get("class", [])
                if "table-wrap" in nc and n.find("table"):
                    body += table_html(n.find("table")); i += 1
                elif "table-wrap" in nc and n.find("svg"):
                    i += 1                      # versión ancha del gráfico: se usa la lista
                elif "slope-list" in nc:
                    body += slope_html(n); i += 1
                elif "gap" in nc:
                    body += gap_html(n); i += 1
                elif n.name == "p" and "fig-cap" in nc:
                    cap = inner(n); i += 1; break
                else:
                    break
            out.append(figure(label, body, cap))
        elif k.name == "p":
            if "lead" in cls:
                out.append(f'<p class="entrada">{inner(k)}</p>')
            elif "fig-cap" in cls or "ac-nota" in cls:
                out.append(f'<p class="nota">{inner(k)}</p>')
            else:
                out.append(f"<p>{inner(k)}</p>")
        elif k.name == "h3":
            sp = k.find("span")
            if "ac-h" in cls and sp:
                n = txt(sp); sp.extract()
                out.append(f'<h3 class="sub"><span>{E(n)}</span>{inner(k)}</h3>')
            else:
                out.append(f'<h3 class="sub2">{inner(k)}</h3>')
        elif k.name == "h4":
            out.append(f"<h4>{inner(k)}</h4>")
        elif k.name in ("ul", "ol"):
            if "ac-crono" in cls:
                out.append('<div class="crono">' + "".join(
                    f'<div class="hito"><time>{inner(li.find("time"))}</time><div>{"".join(f"<p>{inner(p)}</p>" for p in li.find_all("p"))}</div></div>'
                    for li in k.find_all("li", recursive=False)) + "</div>")
            elif k.name == "ol":
                out.append(lista(k, "num"))
            else:
                out.append(lista(k, "glos" if "columns" in k.get("style", "") else "bul"))
        elif k.name == "blockquote":
            c = k.find("cite"); ct = ""
            if c:
                ct = f"<cite>{inner(c)}</cite>"; c.extract()
            out.append(f'<blockquote class="cita">{inner(k)}{ct}</blockquote>')
        elif "plain" in cls:
            out.append(walk(k))
        elif "table-wrap" in cls and k.find("table"):
            out.append(figure("", table_html(k.find("table"))))
        elif "ac-cifras" in cls:
            out.append('<div class="accifras">' + "".join(
                f'<div><b>{inner(c.find("b"))}</b><span>{inner(c.find("span"))}</span></div>' for c in k.select(".ac-cifra")) + "</div>")
        elif "ac-tensiones" in cls:
            out.append('<div class="preguntas">' + "".join(
                f'<div class="preg"><i>{txt(c.find("i"))}</i><div><h4>{inner(c.find("h4"))}</h4><p>{inner(c.find("p"))}</p></div></div>'
                for c in k.select(".ac-tension")) + "</div>")
        elif "matriz" in cls:
            out.append(matriz_html(k))
        elif k.name == "article" and "capa" in cls:
            out.append(capa_html(k))
        elif "fig" in cls and k.find("svg"):
            body, _ = iceberg_html(k)
            cap = k.select_one(".fig-cap")
            out.append(figure(txt(k.select_one(".fig-label")).replace(" · ", ". ", 1), body, inner(cap) if cap else ""))
        elif k.name == "div" and k.get("style") and k.find("strong"):
            st = k.find("strong"); t = inner(st); st.extract()
            out.append(f'<div class="cierre"><b class="ct">{t}</b>{inner(k).strip()}</div>')
        elif k.name == "div":
            out.append(walk(k))
        else:
            raise SystemExit(f"Elemento sin tratar: {k.name}.{cls} :: {txt(k)[:80]}")
    return "".join(out)


def dg_barras(dg):
    out = [f'<div class="dgb">']
    for g in dg.select(".dg-grupo"):
        out.append(f'<div class="dgg"><div class="dgs">{inner(g.select_one(".dg-sub"))}</div>')
        for f in g.select(".dg-fila"):
            yo = " yo" if "yo" in f.get("class", []) else ""
            out.append(f'<div class="dgf{yo}"><span>{inner(f.select_one(".dg-et"))}</span>'
                       f'<i><u style="width:{pct(f.select_one(".dg-pista i"))}%"></u></i><b>{inner(f.find("b"))}</b></div>')
        sm = g.find("small")
        if sm:
            out.append(f'<div class="dgn">{inner(sm)}</div>')
        out.append("</div>")
    out.append("</div>")
    return "".join(out)


# ============================ ARMADO ============================
P = []  # partes del cuerpo

# ---- Sobre este informe + equipo ----
ind = main.select_one("#indice")
sobre = ind.select_one(".sobre")
P.append('<section class="cuerpo" id="sobre">')
P.append('<div class="apertura n1"><div class="num">—</div><div><div class="rot">Presentación</div><h2>Sobre este informe</h2></div></div>')
ficha = "".join(f'<div class="nota-riel"><b>{inner(d.find("dt"))}</b>{inner(d.find("dd"))}</div>' for d in sobre.select("dl.sobre-datos > div"))
P.append(ficha)
for p in sobre.select(".sobre-texto p"):
    P.append(f'<p class="entrada">{inner(p)}</p>')
ct = sobre.select_one(".sobre-contacto")
mail = txt(ct.find("button")).replace("⧉", "").strip()
P.append(f'<p class="nota" style="margin-left:var(--riel)">{inner(ct.find("span"))}: {E(mail)}</p>')
eq = main.select_one("#equipo")
intro = eq.select_one(".hs-intro")
P.append(f'<h3 class="sub2" style="margin-top:9mm">{inner(intro.find(["h2","h3"]))}</h3>')
ip = intro.find("p")
if ip:
    P.append(f"<p>{inner(ip)}</p>")
P.append('<div class="equipo">')
for m in eq.select("figure.miembro"):
    img = m.find("img"); cap = m.find("figcaption")
    rol = cap.select_one(".m-rol"); nom = [x for x in cap.find_all(True) if x is not rol and x.name in ("b", "strong", "span", "h3", "p")]
    nombre = txt(nom[0]) if nom else txt(cap).replace(txt(rol), "").strip()
    P.append(f'<div class="mb"><div class="ft" style="background-image:url(assets/{Path(img["src"].split("?")[0]).name})"></div>'
             f'<div class="rol">{inner(rol)}</div><div class="nm">{E(nombre)}</div></div>')
P.append("</div>")
P.append("<!--TOC-->")
P.append("</section>")

# ---- En pocas palabras ----
pan = main.select_one("#panorama")
P.append(opener("panorama", "—", "Resumen", txt(pan.select_one("h2.titulo"))))
res = pan.select_one(".resumen")
ks = [k for k in res.children if isinstance(k, Tag)]
P.append(f'<p class="entrada">{inner(ks[0])}</p>')
for k in ks[1:-1]:
    P.append(lista(k, "hallazgos") if k.name == "ul" else f"<p>{inner(k)}</p>")
P.append(f'<div class="cierre">{inner(ks[-1])}</div></section>')

# ---- En cifras ----
ci = pan.select_one(".hs--cifras")
hi = ci.select_one(".hs-intro")
P.append(opener("cifras", str(len(ci.select("article.cifra"))), txt(hi.find(class_="hs-eti") or hi.find("span")), txt(hi.find(["h2", "h3"]))))
hp = hi.find("p")
if hp:
    P.append(f'<p class="nota" style="margin:-2mm 0 4mm var(--riel)">{inner(hp).split(". Desde")[0]}.</p>')
P.append('<div class="cifras">')
for a in ci.select("article.cifra"):
    bars = ""
    if a.select_one(".barras"):
        bars = '<div class="mini">' + "".join(
            f'<span>{inner(f.select_one(".b-nom"))}</span><i class="{"u" if "yo" in f.get("class", []) else ""}" style="width:{pct(f.select_one(".b-pista i"))}%"></i><b>{inner(f.select_one(".b-val"))}</b>'
            for f in a.select(".b-fila")) + "</div>"
    pie = a.select_one(".c-pie"); base = pie.select_one(".c-base")
    P.append(f'<div class="cifra"><div><div class="rot">{inner(a.select_one(".c-eti"))}</div><div class="n">{inner(a.select_one(".c-vivo"))}</div></div>'
             f'<div><div class="t">{inner(pie.find("strong"))}</div><p>{inner(pie.find("p"))}</p>'
             f'<div class="f">{inner(base.find("small"))} · {E(cap_ref(base.find("a")["href"]))}</div></div>{bars or "<div></div>"}</div>')
P.append("</div></section>")

BANNER = {"introduccion": "assets/b-introduccion.jpg", "resultados": "assets/b-resultados.jpg", "discusion": "assets/b-discusion.jpg",
          "conclusion": "assets/b-conclusion.jpg", "anexo-a": "assets/b-anexo-a.jpg", "anexo-c": "assets/b-anexo-c.jpg"}
PRIMER_SUB = True

for s in main.find_all("section", recursive=False):
    sid = s.get("id"); cls = s.get("class", [])
    if "cap" not in cls:
        continue
    if "cap--plegable" in cls:   # anexos, glosario, referencias
        num = txt(s.select_one(".pl-num")) if s.select_one(".pl-num") else ""
        tit = txt(s.select_one(".pl-tit")); desc = s.select_one(".pl-desc")
        rot = "Anexo" if sid.startswith("anexo") else "Consulta"
        shortnum = num.replace("Anexo ", "") if num else "—"
        P.append(opener(sid, shortnum, rot if not num else num, tit, banner=BANNER.get(sid)))
        if desc:
            P.append(f'<p class="nota" style="margin:-2mm 0 4mm var(--riel)">{inner(desc)}</p>')
        cuerpo = s.select_one(".cap-cuerpo")
        lado = s.select_one("aside.cap-lado .dg")
        if sid == "anexo-a" and lado:
            ley = "".join(f'<span><i class="pt {next((BADGE[x] for x in li.find("i")["class"] if x in BADGE), "flat")}"></i>{inner(li)}</span>' for li in lado.select(".dg-leyenda li"))
            seg = "".join(f'<i class="pt {next((BADGE[x] for x in i_["class"] if x in BADGE), "flat")}" style="flex:{re.search(r"flex:(\d+)", i_["style"]).group(1)}"></i>' for i_ in lado.select(".dg-apilada i"))
            P.append(f'<div class="leyenda"><div class="lt">{inner(lado.select_one(".dg-tit"))}</div><div class="apilada">{seg}</div><div class="ls">{ley}</div></div>')
        if sid == "referencias":
            P.append(f'<div class="refs">{"".join(f"<p>{inner(p)}</p>" for p in cuerpo.select(".refs > p"))}</div>')
        else:
            P.append(walk(cuerpo))
        P.append("</section>")
        continue

    tit = s.select_one("header.cap-tit")
    num = txt(tit.select_one(".num")); title = txt(tit.find("h2"))
    level = 2 if "." in num else 1
    rot = "Resultados" if level == 2 else "Capítulo"
    P.append(opener(sid, num, rot, title, level=level, banner=BANNER.get(sid), brk=(level == 1)))
    lado = s.select_one("aside.cap-lado .dg")

    if sid == "resultados":
        toc = lado.select(".dg-toc a") if lado else []
        P.append(walk(s.select_one(".cap-cuerpo")))
    elif sid == "discusion":
        for c in s.select(".cap-grid:not(.cap-grid--pie) > .cap-cuerpo"):
            P.append(walk(c))
        P.append(figure("", f'<div class="tit">{inner(lado.select_one(".dg-tit"))}</div>' + dg_barras(lado)))
        ti = s.select_one(".hs--tensiones .hs-intro")
        P.append(f'<h3 class="sub2" style="break-before:page;margin-top:0">{inner(ti.find("h3"))}</h3><p class="nota" style="margin-left:var(--riel)">{inner(ti.find("p"))}</p>')
        for a in s.select("article.tension"):
            cab = a.select_one(".t-cab"); d = cab.select_one(".t-dato")
            pares = d.find_all("div", recursive=False)
            P.append(f'<h3 class="sub tens"><span>{E(txt(cab.select_one(".t-num")))}</span><small>{inner(cab.select_one(".t-eti"))}</small>{inner(cab.find("h3"))}</h3>')
            P.append('<div class="vs">' + f'<div><b>{inner(pares[0].find("b"))}</b><span>{inner(pares[0].find("span"))}</span></div><i>vs.</i>'
                     f'<div class="c"><b>{inner(pares[1].find("b"))}</b><span>{inner(pares[1].find("span"))}</span></div></div>')
            cr = cab.select_one(".crono")
            if cr:
                hitos = "".join(f'<span><b>{E(h.find("b").find(string=True, recursive=False).strip())}</b>{inner(h.find("em"))}</span>' for h in cr.select(".crono-hito"))
                P.append(f'<div class="hitos"><div class="hl">{hitos}</div><div class="hn"><b>{inner(cr.select_one(".crono-tit"))}</b>{inner(cr.select_one(".crono-cero"))}</div></div>')
            for p in a.select(".t-texto > p"):
                P.append(f"<p>{inner(p)}</p>")
    elif sid == "que-observar-en-los-proximos-doce-meses":
        sem = "".join(f'<div><i class="pt {next((BADGE[x] for x in li.find("i")["class"] if x in BADGE), "flat")}"></i><span>{inner(li.find("span"))}</span><b>{inner(li.find("b"))}</b></div>' for li in lado.select(".dg-semaforo li"))
        for c in s.select(".cap-grid:not(.cap-grid--pie) > .cap-cuerpo"):
            P.append(walk(c))
        P.append(figure("", f'<div class="tit">{inner(lado.select_one(".dg-tit"))}</div><div class="semaforo">{sem}</div>'))
        hs = s.select_one(".hs--indicadores"); hi = hs.select_one(".hs-intro")
        eti = txt(hi.find(class_="hs-eti") or hi.find("span")); h = txt(hi.find(["h2", "h3"]))
        m = re.match(r"(Tabla \d+)\s*·\s*(.*)", eti)
        lab = f'{m.group(1)}. {h} ({m.group(2)})' if m else f"{eti}. {h}"
        rows = ['<table class="senales"><thead><tr><th style="width:7mm">N.º</th><th style="width:27%">Señal y estado</th><th>La tensión cede si…</th><th>Se consolida si…</th></tr></thead><tbody>']
        for a in hs.select("article.indicador"):
            est = a.select_one(".i-estado"); k = next((BADGE[x] for x in est.find("i")["class"] if x in BADGE), "flat")
            se = a.select(".i-senal")
            rows.append(f'<tr><td>{E(txt(a.select_one(".i-num")))}</td><td><b class="sn">{inner(a.find("h3"))}</b><span class="tag {k}">{E(txt(est))}</span><small>{inner(a.find("small"))}</small></td>'
                        f'<td>{inner(se[0].find("p"))}</td><td>{inner(se[1].find("p"))}</td></tr>')
        rows.append("</tbody></table>")
        hp = hi.find("p")
        P.append(figure(lab, "".join(rows), inner(hp) if hp else ""))
    elif sid == "conclusion":
        vias = lado.select(".dg-via"); cab = lado.select(".dg-vias-cab span")
        body = (f'<div class="tit">{inner(lado.select_one(".dg-tit"))}</div><div class="vias"><div class="vc"><span>{inner(cab[0])}</span><span></span><span>{inner(cab[1])}</span></div>' +
                "".join(f'<div class="v"><span>{inner(v.find_all("span")[0])}</span><i>→</i><span>{inner(v.find_all("span")[1])}</span></div>' for v in vias) + "</div>")
        P.append(walk(s.select_one(".cap-grid > .cap-cuerpo")))
        P.append(figure("", body))
    else:
        P.append(walk(s.select_one(".cap-cuerpo")))
    P.append("</section>")

body = "".join(P)

# ---- Índice ----
def toc_html():
    rows = []
    for level, sid, num, title in TOC:
        if level == 3:
            continue
        pg = PAGES.get(sid, "")
        n = "" if num in ("—",) or sid == "cifras" else num
        rows.append(f'<div class="tr l{level}"><span class="tn">{E(n)}</span><span class="tt">{E(title)}</span><span class="tp">{pg}</span></div>')
    return f'<h3 class="sub2" style="margin:9mm 0 2.6mm 0">{E(txt(ind.select_one("h2.titulo")))}</h3><div class="toc">' + "".join(rows) + "</div>"

body = body.replace("<!--TOC-->", toc_html())

css = (Path(__file__).parent / "print.css").read_text()
OUT.write_text(f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Inteligencia Artificial en Uruguay 2026</title><style>{css}</style></head><body>{body}</body></html>', encoding="utf-8")
(OUT.parent / "_toc.json").write_text(json.dumps(TOC, ensure_ascii=False))
print("secciones", len(TOC), "bytes", OUT.stat().st_size)
