#!/usr/bin/env python3
"""Bygger webbplatsen från src/.

  Översiktssidorna (index.html, examensdelar.html, servicescheman.html)
  byggs från src/layout.html och src/site.toml.
  Maskinsidorna (<maskin>.html) byggs från src/maskin.html och en datafil
  per maskin i src/maskiner/<maskin>.toml.

    python3 build.py           skriver alla byggda sidor
    python3 build.py --print   bygger och skriver ut varje maskinsida till PDF
                               med chromium; felar om en sida inte blir exakt
                               tre A4-sidor med sidfot på varje (kräver
                               chromium och poppler-utils)
    python3 build.py --check   skriver inget; felar om sidorna inte är byggda,
                               om en intern länk är trasig eller om sidfotens
                               adress skiljer sig i någon HTML-fil

Bara Pythons standardbibliotek används. De byggda filerna committas, så
GitHub Pages serverar dem som de är. Redigera aldrig de byggda filerna för hand.
"""
import base64
import html.parser
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
CRUMB = '<a class="crumb" href="index.html">&larr; Startsida</a>'


def card(nr, k, knapp, todo_underrad, todo_text):
    num = f'<span class="k">{nr:02d}</span>'
    if k.get("fil"):
        return (f'<a class="card" href="{k["fil"]}">{num}<h3>{k["rubrik"]}</h3>'
                f'<p class="s">{k["underrad"]}</p><p>{k["text"]}</p>'
                f'<span class="go">{knapp} <i aria-hidden="true">→</i></span></a>')
    return (f'<div class="card todo">{num}<h3>{k["rubrik"]}</h3>'
            f'<p class="s">{k.get("underrad", todo_underrad)}</p>'
            f'<p>{k.get("text", todo_text)}</p></div>')


def grid(cards):
    return '<div class="grid">\n' + "\n".join(cards) + "\n</div>"


def page(layout, adress, p, body, crumb=True):
    main = (f'<main class="wrap">{CRUMB if crumb else ""}<h1>{p["rubrik"]}</h1>\n'
            f'<p class="lead">{p["ingress"]}</p>\n{body}')
    if p.get("notis"):
        main += f'\n<p class="note">{p["notis"]}</p>'
    main += "</main>"
    out = layout
    for key, val in {"title": p["title"], "ctx": p["ctx"], "footer": p["footer"],
                     "adress": adress, "main": main}.items():
        out = out.replace("{{" + key + "}}", val)
    return out


def sec(nr, namn):
    return f'<h2 class="sec"><span class="n">{nr:02d}</span>{namn}</h2>'


def grouped(p, start=1):
    """Grupper med rubrik '01 Namn' och kort numrerade löpande över sidan.
    En valfri [<sida>.info] med rubrik och punkter visas först som en punktlista."""
    parts, nr, gi0 = [], start, 1
    if p.get("info"):
        i = p["info"]
        punkter = "".join(f"<li>{x}</li>" for x in i["punkter"])
        parts.append(sec(1, i["rubrik"]) + f'\n<ul class="lista">{punkter}</ul>')
        gi0 = 2
    for gi, g in enumerate(p.get("grupper", []), gi0):
        cards = []
        for k in g["kort"]:
            cards.append(card(nr, k, p["knapp"], p["todo_underrad"], p["todo_text"]))
            nr += 1
        parts.append(sec(gi, g["namn"]) + "\n" + grid(cards))
    return parts


X = '<span class="x" role="img" aria-label="X"></span>'
CB = '<td class="c"><span class="cb"></span></td><td class="c"><span class="cb"></span></td><td></td></tr>'
MARK = {"x": X, "vb": "<small>v.b.</small>", "": ""}
FOOT_L = '<span class="l"><b>Optima</b> Service &amp; underhåll <b class="sl">//</b> Fastighetsskötsel</span>'


def checklist(rubrik, rader):
    return ('<table class="cl"><thead><tr><th>' + rubrik + '</th><th class="c">Utförd</th>'
            '<th class="c">Ej aktuell</th><th>Anmärkning</th></tr></thead><tbody>'
            + "".join(f"<tr><td>{r}</td>{CB}" for r in rader) + "</tbody></table>")


def machine(template, adress, m):
    """En maskinsida med tre A4-sidor: serviceschema, årsservice, servicedagbok."""
    body = ('<div class="toolbar"><a class="back" href="servicescheman.html">&larr; Alla scheman</a>'
            '<button onclick="window.print()">Skriv ut serviceschema</button></div>\n' + sheets(adress, m))
    return template.replace("{{title}}", f"{m['rubrik']} – {m['namn']}").replace("{{body}}", body)


def all_machines(template, a, machines):
    """En sida med alla färdiga scheman efter varandra, för utskrift i ett svep.
    Med #skriv-ut i adressen öppnas utskriftsdialogen direkt."""
    body = (f'<div class="toolbar"><a class="back" href="{a["tillbaka"]}">&larr; Tillbaka</a>'
            f'<button onclick="window.print()">{a["knapp"]}</button></div>\n'
            + "\n".join(machines)
            + '\n<script>if(location.hash=="#skriv-ut")addEventListener("load",()=>setTimeout(()=>print(),300))</script>')
    return template.replace("{{title}}", a["title"]).replace("{{body}}", body)


def sheets(adress, m):
    """Maskinens A4-sidor (3, eller 4 med smörjpunkter) som HTML."""
    namn, modell, rubrik = m["namn"], m.get("modell", ""), m["rubrik"]
    ctx = m.get("ctx", namn.upper())

    def top(sida):
        return ('<header class="top"><svg class="logo" viewBox="0 0 192.8 70.8" role="img" aria-label="Optima">'
                f'<use href="#optima-logo"/></svg><span class="ctx">{sida} <b>//</b> {ctx}</span></header>')

    aggregat = m.get("_aggregat", [])
    sidor = 3 + (1 if m.get("smorjpunkter") else 0) + len(aggregat)

    def end(nr):
        return ('<div class="deco"><svg aria-hidden="true"><use href="#optima-sil" width="100%" height="100%"/></svg></div>'
                f'<footer class="foot">{FOOT_L}<span class="pg">{nr} / {sidor}</span>'
                f'<span class="r"><b>Optima</b> {adress}</span></footer></section>')

    blank = "__________________"
    modell_p1 = f"{modell} &nbsp;" if modell else blank
    tech = ""
    if m.get("tekniska_data"):
        tech = '<div class="tech">' + "".join(f'<div><b>{t["rubrik"]}</b>{t["text"]}</div>'
                                              for t in m["tekniska_data"]) + "</div>\n"
    ths = "".join(f'<th class="c"{f" style=\"width:{k['bredd']}\"" if k.get("bredd") else ""}>{k["text"]}</th>'
                  for k in m["kolumner"])
    for r in m["rader"]:
        if len(r["kryss"]) != len(m["kolumner"]):
            raise SystemExit(f"{namn}: raden '{r['text'][:40]}' har fel antal kryss")
    trs = "".join("<tr><td>" + r["text"] + "</td>"
                  + "".join(f'<td class="c">{MARK.get(k, k)}</td>' for k in r["kryss"]) + "</tr>"
                  for r in m["rader"])
    s1 = (f'<section class="sheet">{top('SERVICESCHEMA')}<h1>{rubrik}</h1>\n'
          f'<p><strong>Märke och modell:</strong> {modell_p1} <strong>Serienummer:</strong> {blank}</p>\n'
          f'<p><strong>Maskinnummer:</strong> {blank} <strong>Ansvarig:</strong> {blank}</p>\n{tech}'
          '<h2><span class="n">01</span> Regelbundet underhåll</h2>\n'
          f'<table class="svc"><thead><tr><th>Serviceåtgärd</th>{ths}</tr></thead><tbody>{trs}</tbody></table>\n'
          '<h2><span class="n">02</span> Säkerhet</h2>\n'
          f'<p>{m["sakerhet"]}</p>\n<p class="note">{m["intervall"]}</p>\n{end(1)}')

    if m.get("verkstad"):
        p2 = ('<h2><span class="n">01</span> Egen service</h2>\n' + checklist("Serviceåtgärd", m["egen_service"])
              + f'\n<h2><span class="n">02</span> {m["verkstad_rubrik"]}</h2>\n'
              + checklist(m["verkstad_kolumn"], m["verkstad"]))
    else:
        p2 = checklist("Serviceåtgärd", m["egen_service"])
    if m.get("notis_sida2"):
        p2 += f'\n<p class="note">{m["notis_sida2"]}</p>'
    s2 = (f'<section class="sheet">{top('ÅRSSERVICE – CHECKLISTA')}<h1>{rubrik}</h1>\n'
          f'<p><strong>Datum:</strong> {blank} <strong>Drifttimmar:</strong> {blank}</p>\n'
          '<p><strong>Utförd av:</strong> _________________________________________________</p>\n'
          f'{p2}\n<p><strong>Utbytta delar / material:</strong></p>{"<hr />" * m.get("linjer_utbytta", 1)}\n'
          '<p><strong>Maskinens skick:</strong> ☐ Godkänd för användning &nbsp; ☐ Kräver reparation</p>\n'
          f'<p><strong>Signatur:</strong> {blank} <strong>Nästa service:</strong> {blank}</p>\n{end(2)}')

    jrow = "<tr><td> <br><br><br></td><td></td><td></td><td></td><td></td></tr>"
    s3 = (f'<section class="sheet journal">{top('SERVICEDAGBOK')}<h1>{rubrik}</h1>\n'
          f'<p><strong>Maskinnummer:</strong> {blank} <strong>Märke/modell:</strong> {modell or blank}</p>\n'
          f'<p>{m["dagbok_text"]}</p>\n'
          '<table><colgroup>' + '<col style="width:20%"/>' * 5 + '</colgroup><thead><tr><th>Datum / år</th>'
          '<th>Drifttimmar</th><th>Utförd service och utbytta delar</th><th>Anmärkningar / nästa service</th>'
          f'<th>Signatur</th></tr></thead><tbody>{jrow * 8}</tbody></table>\n'
          f'<p><strong>Övriga anteckningar:</strong></p><hr /><hr />\n{end(3)}')

    s4 = ""
    if m.get("smorjpunkter"):
        sp = m["smorjpunkter"]
        punkter = "".join(f"<li>{t}</li>" for t in sp["punkter"])
        s4 = (f'\n<section class="sheet">{top("SMÖRJPUNKTER")}<h1>{rubrik}</h1>\n'
              f'<p>{sp["text"]}</p>\n<div class="lube">{img(sp)}'
              f'<ol>{punkter}</ol></div>\n<p class="note">{sp["notis"]}</p>\n{end(4)}')

    nr = 4 if m.get("smorjpunkter") else 3
    for a in aggregat:
        nr += 1
        sp = a["smorjpunkter"]
        tech_a = ('<div class="tech">' + "".join(f'<div><b>{t["rubrik"]}</b>{t["text"]}</div>'
                                                 for t in a["tekniska_data"]) + "</div>\n")
        ths_a = "".join(f'<th class="c" style="width:{k.get("bredd", "19mm")}">{k["text"]}</th>' for k in a["kolumner"])
        for rad in a["rader"]:
            if len(rad["kryss"]) != len(a["kolumner"]):
                raise SystemExit(f"{a['namn']}: raden '{rad['text'][:40]}' har fel antal kryss")
        trs_a = "".join("<tr><td>" + rad["text"] + "</td>"
                        + "".join(f'<td class="c">{MARK.get(k, k)}</td>' for k in rad["kryss"]) + "</tr>"
                        for rad in a["rader"])
        punkter = "".join(f"<li>{t}</li>" for t in sp["punkter"])
        s4 += (f'\n<section class="sheet">{top("AGGREGAT")}<h1>{a["rubrik"]}</h1>\n'
               f'<p><strong>Aggregat:</strong> {a["modell"]} &nbsp; <strong>Till:</strong> {modell or namn}</p>\n'
               f'{tech_a}<h2><span class="n">01</span> Kontroller</h2>\n'
               f'<table class="svc"><thead><tr><th>Åtgärd</th>{ths_a}</tr></thead><tbody>{trs_a}</tbody></table>\n'
               f'<h2><span class="n">02</span> Smörjpunkter</h2>\n<p>{sp["text"]}</p>\n'
               f'<div class="lube sm">{img(sp)}<ol>{punkter}</ol></div>\n'
               f'<p class="note">{a["notis"]}</p>\n{end(nr)}')

    return s1 + "\n" + s2 + "\n" + s3 + s4


def img(sp):
    """Bilden som data-URI, så att HTML-filen förblir fristående. PNG eller SVG."""
    f = SRC / sp["bild"]
    typ = "image/svg+xml" if f.suffix == ".svg" else "image/png"
    return f'<img src="data:{typ};base64,{base64.b64encode(f.read_bytes()).decode()}" alt="{sp["alt"]}"/>'


def build():
    site = tomllib.loads((SRC / "site.toml").read_text(encoding="utf-8"))
    layout = (SRC / "layout.html").read_text(encoding="utf-8")
    adress = site["adress"]
    pages = {}

    s = site["startsida"]
    pages[s["fil"]] = page(layout, adress, s,
                           grid(card(i, k, "Öppna", "", "") for i, k in enumerate(s["kort"], 1))
                           + (f'\n<p class="printall"><a class="knapp" href="{s["utskrift"]["fil"]}#skriv-ut">'
                              f'{s["utskrift"]["text"]}</a> {s["utskrift"].get("hjalp", "")}</p>'
                              if s.get("utskrift") else ""),
                           crumb=False)

    e = site["examensdelar"]
    parts = grouped(e)
    if not e.get("grupper"):
        parts = [grid([card(1, {"rubrik": e["tom_rubrik"], "text": e["tom_text"]},
                            "", e["todo_underrad"], "")])]
    pages[e["fil"]] = page(layout, adress, e, "\n".join(parts))

    m = site["servicescheman"]
    pages[m["fil"]] = page(layout, adress, m, "\n".join(grouped(m)))

    template = (SRC / "maskin.html").read_text(encoding="utf-8")
    rubriker, datafiler = {}, {}
    aggregat = {}
    for f in sorted((SRC / "aggregat").glob("*.toml")):
        a = tomllib.loads(f.read_text(encoding="utf-8"))
        aggregat.setdefault(a["maskin"], []).append(a)
    for lst in aggregat.values():
        lst.sort(key=lambda a: a["ordning"])
    for f in sorted((SRC / "maskiner").glob("*.toml")):
        data = tomllib.loads(f.read_text(encoding="utf-8"))
        if data["rubrik"].lower() in rubriker:
            raise SystemExit(f"{f.name}: rubriken '{data['rubrik']}' finns redan i {rubriker[data['rubrik'].lower()]}")
        rubriker[data["rubrik"].lower()] = f.name
        data["_aggregat"] = aggregat.pop(f.stem, [])
        pages[f.stem + ".html"] = machine(template, adress, data)
        datafiler[f.stem + ".html"] = data
    for maskin in aggregat:
        raise SystemExit(f"src/aggregat: maskinen '{maskin}' finns inte i src/maskiner/")

    if s.get("utskrift"):
        filer = []
        for g in site["servicescheman"]["grupper"]:
            for k in g["kort"]:
                if k.get("fil") in datafiler and k["fil"] not in filer:
                    filer.append(k["fil"])
        pages[s["utskrift"]["fil"]] = all_machines(template, s["utskrift"],
                                                   [sheets(adress, datafiler[f]) for f in filer])
    return site, pages


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        for name, val in attrs:
            if name == "href" and val and not re.match(r"^(https?:|mailto:|#)", val):
                self.hrefs.append(val.split("#")[0])


def check(site, pages):
    errors = []
    for name, content in pages.items():
        f = ROOT / name
        if not f.exists() or f.read_text(encoding="utf-8") != content:
            errors.append(f"{name} är inte byggd från src/ eller har ändrats för hand (kör python3 build.py)")
    for f in sorted(ROOT.glob("*.html")):
        if f.name not in pages:
            errors.append(f"{f.name} byggs inte från src/ (lägg till en datafil i src/maskiner/)")
        text = f.read_text(encoding="utf-8")
        if site["adress"] not in text:
            errors.append(f"{f.name}: sidfotens adress saknas eller skiljer sig")
        parser = Links()
        parser.feed(text)
        for href in parser.hrefs:
            if href and not (f.parent / href).exists():
                errors.append(f"{f.name}: trasig länk till {href}")
    return errors


def print_check(site, pages):
    """Skriver ut varje maskinsida till PDF och kontrollerar sidantal och sidfot."""
    tools = {t: shutil.which(t) for t in ("chromium", "pdfinfo", "pdftotext")}
    if not all(tools.values()):
        return ["--print kräver chromium och poppler-utils (sudo apt install chromium poppler-utils)"]
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        for name in sorted(n for n in pages if (SRC / "maskiner" / (n[:-5] + ".toml")).exists()):
            pdf = pathlib.Path(tmp) / (name + ".pdf")
            subprocess.run([tools["chromium"], "--headless", "--no-sandbox", "--disable-gpu",
                            "--no-pdf-header-footer", f"--print-to-pdf={pdf}", (ROOT / name).as_uri()],
                           capture_output=True, timeout=120)
            info = subprocess.run([tools["pdfinfo"], str(pdf)], capture_output=True, text=True).stdout
            n = int(re.search(r"Pages:\s+(\d+)", info).group(1)) if "Pages:" in info else 0
            want = pages[name].count('<section class="sheet')
            if n != want:
                errors.append(f"{name}: utskriften blev {n} sidor, ska vara {want}")
            for p in range(1, n + 1):
                text = subprocess.run([tools["pdftotext"], "-f", str(p), "-l", str(p), str(pdf), "-"],
                                      capture_output=True, text=True).stdout
                if site["adress"].split(" ·")[0] not in text:
                    errors.append(f"{name}: sidfoten syns inte på sida {p} (sidan är för full)")
            print("utskrift:", name, f"{n} sidor")
    return errors


def main():
    site, pages = build()
    if "--check" not in sys.argv:
        for name, content in pages.items():
            (ROOT / name).write_text(content, encoding="utf-8")
            print("byggd:", name)
    errors = check(site, pages)
    if "--print" in sys.argv:
        errors += print_check(site, pages)
    for e in errors:
        print("FEL:", e)
    print("OK" if not errors else f"{len(errors)} fel")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
