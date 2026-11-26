# Rendert nieuwsbrief-bedankt/FINAL.html lokaal (CDN-URL's -> lokale bestanden) en maakt screenshots FINAL--standaard--390.png en --800.png.
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
BUILD = HIER.parents[1] / "_build"
sys.path.insert(0, str(BUILD))
sys.path.insert(0, str(BUILD / "mails"))
import basis as b  # noqa: E402
import basis_v2 as v2  # noqa: E402
import footer_v3  # noqa: E402

MAIL = HIER.parent
html = (MAIL / "FINAL.html").read_text(encoding="utf-8")
html = re.sub(r"\{%-?\s*comment\s*-?%\}.*?\{%-?\s*endcomment\s*-?%\}", "", html, flags=re.S)
html = html.replace("{% comment %}", "").replace("{% endcomment %}", "")
html = html.replace('{{ "now" | date: "%Y" }}', "2026")


def jpg(m):
    for map_ in [MAIL / "assets", v2.GEDEELD_MAP] + sorted(v2.OUTPUT.glob("*/assets")):
        if (map_ / m.group(1)).exists():
            return (map_ / m.group(1)).as_uri()
    print("ONTBREEKT", m.group(1)); return m.group(0)


html = re.sub(re.escape(v2.CDN) + r"([\w.-]+\.jpg)", jpg, html)
html = re.sub(re.escape(b.CDN) + r"(higrip-footer-[\w-]+\.png)", lambda m: (footer_v3.ASSETS / m.group(1)).as_uri(), html)
rest = re.findall(r"\{[{%].*?[}%]\}", html)
print("Liquid-resten:", rest)
uit = HIER / "render"
uit.mkdir(exist_ok=True)
p = uit / "FINAL--standaard.html"
p.write_text(html, encoding="utf-8")
from playwright.sync_api import sync_playwright  # noqa: E402
shots = MAIL / "screenshots"
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for w in (390, 800):
        pg = br.new_page(viewport={"width": w, "height": 900}, color_scheme="dark")
        pg.goto(p.as_uri())
        pg.wait_for_timeout(600)
        doel = shots / f"FINAL--standaard--{w}.png"
        pg.screenshot(path=str(doel), full_page=True)
        over = pg.evaluate("document.documentElement.scrollWidth")
        print(doel.name, "scrollWidth", over, "viewport", w)
        pg.close()
    br.close()
