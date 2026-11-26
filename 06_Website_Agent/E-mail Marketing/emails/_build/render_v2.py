# Rendert OUTPUT/<mailnaam>/V2.html met alle testcases uit testdata/<mailnaam>.py (zelfde Liquid-omgeving als render.py),
# zet de CDN-beelden om naar de lokale bronbestanden (nog niet geüpload), controleert bedragen, Liquid-resten, 'Hoi ,',
# de CTA-link (CTA_VERWACHT) en draait check.py op de uitvoer. Screenshots op 390 en 800 px in OUTPUT/<mailnaam>/screenshots/V2--*.png.
# Gebruik: py -3.12 render_v2.py verlaten-checkout [--geen-shots]
import importlib
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "testdata"))
import basis_v2 as v2  # noqa: E402
import check  # noqa: E402
from render import env, money  # noqa: E402


def lokaal(html, mail):
    def vervang(m):
        naam = m.group(1)
        # eigen map, gedeelde orderbevestiging, daarna andere mails (een groep deelt bv. higrip-verzendbevestiging-knop-volgen.jpg)
        for map_ in [v2.OUTPUT / mail / "assets", v2.GEDEELD_MAP] + sorted(v2.OUTPUT.glob("*/assets")):
            if (map_ / naam).exists():
                return (map_ / naam).as_uri()
        return m.group(0)
    return re.sub(re.escape(v2.CDN) + r"([\w.-]+\.jpg)", vervang, html)


def render(mail, shots=True):
    td = importlib.import_module(mail)
    bron = (v2.OUTPUT / mail / "V2.html").read_text(encoding="utf-8")
    tpl = env.from_string(bron)
    uit = HIER / "render" / mail
    uit.mkdir(parents=True, exist_ok=True)
    shotdir = v2.OUTPUT / mail / "screenshots"
    shotdir.mkdir(exist_ok=True)
    problemen, gerenderd = [], []
    for case, data in td.CASES.items():
        html = tpl.render(**data)
        # zichtbare tekst = live tekst + alt van de beelden (in V2 staat veel tekst in beeld)
        body = html.split("<body", 1)[-1]
        tekst = re.sub(r"<[^>]+>", " ", re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r" \1 ", body))
        tekst = re.sub(r"\s+", " ", tekst.replace("&nbsp;", " ").replace("&middot;", "·"))
        for z in getattr(td, "ZICHTBAAR", {}).get(case, []):
            if not re.search(re.escape(z).replace(r"\$", "$"), tekst):
                problemen.append(f"{case}: verwacht '{z}' niet zichtbaar")
        live = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body).replace("&nbsp;", " "))
        for z in getattr(td, "NIET_ZICHTBAAR", {}).get(case, []):   # alleen live tekst: de vaste beelden noemen bv. 'maat' in de notitie
            if re.search(z if "\\" in z or "$" in z else re.escape(z), live.strip(), re.M):
                problemen.append(f"{case}: '{z}' mag niet zichtbaar zijn")
        for z in getattr(td, "NIET_IN_BEELD", {}).get(case, []):   # live tekst + alt, bv. de verkeerde knop van een Liquid-tak
            if re.search(re.escape(z), tekst):
                problemen.append(f"{case}: '{z}' (tekst of beeld) mag niet in deze tak staan")
        for z in getattr(td, "NOOIT", []):
            if re.search(z, tekst, re.I):
                problemen.append(f"{case}: verboden claim '{z}' in tekst")
        verw = getattr(td, "VERWACHT", {}).get(case)
        if verw:
            sub, korting, verz, tot = verw
            for bedrag in [sub, tot] + ([korting] if korting else []) + ([verz] if verz else []):
                if money(bedrag) not in tekst:
                    problemen.append(f"{case}: bedrag {money(bedrag)} niet zichtbaar")
        if re.search(r"\{\{|\{%|Liquid error|undefined", html):
            problemen.append(f"{case}: Liquid-resten of fout in uitvoer")
        if re.search(r"Hoi\s*(<[^>]*>\s*)*,", html):
            problemen.append(f"{case}: aanhef zonder naam ('Hoi ,')")
        cta = getattr(td, "CTA_VERWACHT", {}).get(case)
        if cta:
            n = html.count('href="' + cta + '"')
            if n < 1:
                problemen.append(f"{case}: CTA-link {cta} ontbreekt")
            print(f"   {case}: CTA {cta} {n}x als href")
        p = uit / f"V2--{case}.html"
        p.write_text(lokaal(html, mail), encoding="utf-8")
        gerenderd.append((case, p))
    print("== uitvoer:", "OK" if not problemen else "")
    for x in problemen:
        print("   FOUT  ", x)
    rc = check.main([str(p) for _, p in gerenderd])
    if shots:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            for case, p in gerenderd:
                if case not in getattr(td, "SCREENSHOTS", td.CASES.keys()):
                    continue
                for w in (390, 800):
                    pg = br.new_page(viewport={"width": w, "height": 900}, color_scheme="dark")
                    pg.goto(p.as_uri(), wait_until="load", timeout=60000)
                    pg.wait_for_timeout(800)
                    sw = pg.evaluate("document.documentElement.scrollWidth")
                    kapot = pg.evaluate("[...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src.split('/').pop())")
                    doel = shotdir / f"V2--{case}--{w}.png"
                    pg.screenshot(path=str(doel), full_page=True)
                    print(f"   shot {doel.name}  scrollWidth {sw} {'OK' if sw <= w else 'HORIZONTALE SCROLL'}"
                          + (f"  niet geladen: {kapot}" if kapot else ""))
                    if sw > w:
                        problemen.append(f"{case}: horizontale scroll op {w}px")
                    if [k for k in kapot if "img_url" not in k and "width=" not in k]:
                        problemen.append(f"{case}: beeld niet geladen op {w}px: {kapot}")
                    pg.close()
            br.close()
    return 1 if (problemen or rc) else 0


if __name__ == "__main__":
    namen = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(max(render(n, shots="--geen-shots" not in sys.argv) for n in namen))
