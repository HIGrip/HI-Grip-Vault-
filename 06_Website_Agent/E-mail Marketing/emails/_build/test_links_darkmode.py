# Extra tests orderbevestiging (Lars 24-11: CTA-links, variabelen, dark mode, desktop 1280).
# Gebruik: py -3.12 test_links_darkmode.py orderbevestiging
import re
import sys
import urllib.request
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "testdata"))
import basis  # noqa: E402

naam = sys.argv[1]
td = __import__(naam)
bron = basis.OUTPUT / naam
fout = []

# 1. variabelen: elke {{ x }} / {% ... x %} in de bron moet op de toegestane lijst staan
TOEGESTAAN = {"name", "created_at", "order_status_url", "subtotal_line_items", "discount_applications", "subtotal_price", "total_price",
              "tax_price", "shipping_method", "shipping_address", "billing_address", "customer", "delivery_agreements", "item_count",
              "transactions", "delivery_instructions"}
EIGEN = {"maanden", "m_idx", "besteldatum", "delivery_types", "is_pickup", "is_local", "is_shipping", "voornaam", "codes", "d", "line", "a",
         "regels_totaal", "orderkorting", "verzendbedrag", "betaling", "t", "blank", "true", "false", "now", "forloop", "nil", "empty"}
# Fase 2 (achterwaarts compatibel): testdata/<mail>.py mag optioneel TOEGESTAAN_EXTRA (gedocumenteerde variabelen van die mail),
# EIGEN_EXTRA (eigen assigns/loopnamen/filters), CTA_VERWACHT {case: url}, NIET_OPHALEN {verzonnen url} en DARK_CASE geven.
TOEGESTAAN = TOEGESTAAN | set(getattr(td, "TOEGESTAAN_EXTRA", ()))
EIGEN = EIGEN | set(getattr(td, "EIGEN_EXTRA", ()))
CTA_VERWACHT = getattr(td, "CTA_VERWACHT", {})
NIET_OPHALEN = set(getattr(td, "NIET_OPHALEN", ()))
DARK_CASE = getattr(td, "DARK_CASE", "verzenden-korting")
for letter in "ABC":
    s = (bron / f"{letter}.html").read_text(encoding="utf-8")
    s = re.sub(r"\{%-?\s*comment.*?endcomment\s*-?%\}", "", s, flags=re.S)
    gebruikt = set()
    for blok in re.findall(r"\{\{(.*?)\}\}|\{%(.*?)%\}", s, flags=re.S):
        code = re.sub(r"'[^']*'|\"[^\"]*\"", "", blok[0] or blok[1])
        code = code.split("|")[0] if blok[0] else code
        for w in re.findall(r"(?<![\w.])([a-z_][a-z_0-9]*)", code):
            if w in {"if", "elsif", "else", "endif", "unless", "endunless", "for", "endfor", "in", "assign", "capture", "endcapture",
                     "and", "or", "contains", "comment", "endcomment", "split", "map", "uniq", "join", "default", "strip", "plus",
                     "minus", "append", "date", "money", "escape", "img_url", "first", "size", "minus", "times"}:
                continue
            gebruikt.add(w)
    vreemd = gebruikt - TOEGESTAAN - EIGEN
    print(f"{letter}: Shopify-variabelen {sorted(gebruikt & TOEGESTAAN)}")
    if vreemd:
        fout.append(f"{letter}: niet-gedocumenteerde of onbekende namen {sorted(vreemd)}")

# 2. CTA-links in gerenderde uitvoer: HTML-knop en VML-knop wijzen naar order_status_url; alle hrefs geldig
links_extern = set()
for p in sorted((HIER / "render" / naam).glob("*.html")):
    h = p.read_text(encoding="utf-8")
    case = p.stem.split("--")[1]
    verwacht = CTA_VERWACHT.get(case) or td.CASES[case]["order_status_url"]
    cta = re.findall(r'<a [^>]*class="btn"[^>]*href="([^"]*)"|<a [^>]*href="([^"]*)"[^>]*class="btn"', h)
    cta = [x or y for x, y in cta]
    vml = re.findall(r'<v:roundrect[^>]*href="([^"]*)"', h)
    if not cta or any(c != verwacht for c in cta):
        fout.append(f"{p.name}: HTML-CTA {cta} != {verwacht}")
    if not vml or any(v != verwacht for v in vml):
        fout.append(f"{p.name}: VML-CTA {vml} != {verwacht}")
    for href in re.findall(r'href="([^"]*)"', h):
        if href.startswith("mailto:"):
            if href != "mailto:" + basis.CONTACT:
                fout.append(f"{p.name}: mailto {href}")
        elif href.startswith("https://"):
            if href != verwacht and not href.startswith("https://fonts."):
                links_extern.add(href)
        else:
            fout.append(f"{p.name}: vreemde href {href!r}")
print("CTA HTML + VML wijzen in alle", len(list((HIER / 'render' / naam).glob('*.html'))), "renders naar order_status_url" if not [f for f in fout if 'CTA' in f] else "FOUT")
for u in sorted(links_extern):
    if u in NIET_OPHALEN:
        print(f"   link (verzonnen testdata, niet opgehaald)  {u}")
        continue
    try:
        req = urllib.request.Request(u, method="GET", headers={"User-Agent": "Mozilla/5.0"})
        code = urllib.request.urlopen(req, timeout=20).status
    except Exception as e:  # noqa: BLE001
        code = getattr(e, "code", type(e).__name__)
    print(f"   link {code}  {u}")
    if code != 200:
        fout.append(f"link {u} gaf {code}")

# 3. dark mode: meta color-scheme, klassen, en screenshot met licht EN donker systeemthema + desktop 1280
for letter in "ABC":
    s = (bron / f"{letter}.html").read_text(encoding="utf-8")
    for nodig in ('name="color-scheme" content="dark"', "[data-ogsc] .keep-white", "keep-white", "<!--[if mso]>", 'bgcolor="#0A0A0A"'):
        if nodig not in s:
            fout.append(f"{letter}: mist {nodig}")
from playwright.sync_api import sync_playwright  # noqa: E402
shot = bron / "screenshots"
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for letter in "ABC":
        p = HIER / "render" / naam / f"{letter}--{DARK_CASE}.html"
        for schema, w in (("light", 390), ("light", 1280)):
            pg = br.new_page(viewport={"width": w, "height": 900}, color_scheme=schema)
            pg.goto(p.as_uri(), wait_until="load")
            pg.wait_for_timeout(600)
            bg = pg.evaluate("getComputedStyle(document.querySelector('table')).backgroundColor")
            sw = pg.evaluate("document.documentElement.scrollWidth")
            pg.screenshot(path=str(shot / f"{letter}--{DARK_CASE}--{w}-{schema}.png"), full_page=True)
            print(f"   {letter} {schema} {w}px: achtergrond buitenste tabel {bg}, scrollWidth {sw}")
            if sw > w:
                fout.append(f"{letter} {w}px horizontale scroll")
            pg.close()
    br.close()

print("== RESULTAAT:", "OK" if not fout else f"FOUT ({len(fout)})")
for f in fout:
    print("   FOUT", f)
sys.exit(1 if fout else 0)
