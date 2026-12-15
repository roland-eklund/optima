#!/usr/bin/env python3
"""Bygger översiktssidorna från src/layout.html och src/site.toml.

    python3 build.py           skriver index.html, examensdelar.html, servicescheman.html
    python3 build.py --check   skriver inget; felar om sidorna inte är byggda,
                               om en intern länk är trasig eller om sidfotens
                               adress skiljer sig i någon HTML-fil

Bara Pythons standardbibliotek används. De byggda filerna committas, så
GitHub Pages serverar dem som de är. Redigera aldrig de byggda filerna för hand.
"""
import html.parser
import pathlib
import re
import sys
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


def build():
    site = tomllib.loads((SRC / "site.toml").read_text(encoding="utf-8"))
    layout = (SRC / "layout.html").read_text(encoding="utf-8")
    adress = site["adress"]
    pages = {}

    s = site["startsida"]
    pages[s["fil"]] = page(layout, adress, s,
                           grid(card(i, k, "Öppna", "", "") for i, k in enumerate(s["kort"], 1)),
                           crumb=False)

    e = site["examensdelar"]
    parts = grouped(e)
    if not e.get("grupper"):
        parts = [grid([card(1, {"rubrik": e["tom_rubrik"], "text": e["tom_text"]},
                            "", e["todo_underrad"], "")])]
    pages[e["fil"]] = page(layout, adress, e, "\n".join(parts))

    m = site["servicescheman"]
    pages[m["fil"]] = page(layout, adress, m, "\n".join(grouped(m)))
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
            errors.append(f"{name} är inte byggd från src/ (kör python3 build.py)")
    for f in sorted(ROOT.glob("*.html")):
        text = f.read_text(encoding="utf-8")
        if site["adress"] not in text:
            errors.append(f"{f.name}: sidfotens adress saknas eller skiljer sig")
        parser = Links()
        parser.feed(text)
        for href in parser.hrefs:
            if href and not (f.parent / href).exists():
                errors.append(f"{f.name}: trasig länk till {href}")
    return errors


def main():
    site, pages = build()
    if "--check" not in sys.argv:
        for name, content in pages.items():
            (ROOT / name).write_text(content, encoding="utf-8")
            print("byggd:", name)
    errors = check(site, pages)
    for e in errors:
        print("FEL:", e)
    print("OK" if not errors else f"{len(errors)} fel")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
