# Rendert OUTPUT/<mailnaam>/{A,B,C}.html met de testcases uit testdata/<mailnaam>.py (python-liquid, Shopify-filters nagebootst),
# controleert rekenregels en tekst in de uitvoer, draait check.py op de gerenderde HTML en maakt screenshots (Playwright)
# op 390 px en 800 px in OUTPUT/<mailnaam>/screenshots/.  Gebruik: py -3.12 render.py orderbevestiging [--geen-shots]
import importlib
import re
import sys
from datetime import datetime
from pathlib import Path

from liquid import Environment

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "testdata"))
import basis  # noqa: E402
import check  # noqa: E402

env = Environment()


def money(c):
    try:
        c = int(c)
    except (TypeError, ValueError):
        return ""
    s = f"{abs(c) / 100:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("-" if c < 0 else "") + "€" + s


def date(v, fmt="%Y-%m-%d", **_):
    d = datetime.now() if v in ("now", "today") else datetime.fromisoformat(str(v))
    return (fmt.replace("%-d", str(d.day)).replace("%-m", str(d.month)).replace("%Y", str(d.year))
            .replace("%d", f"{d.day:02d}").replace("%m", f"{d.month:02d}"))


env.add_filter("money", money)
env.add_filter("money_with_currency", lambda c: money(c) + " EUR")
env.add_filter("date", date)
env.add_filter("img_url", lambda u, size="": f"{u}?width={str(size).split('x')[0]}" if u else "")
env.add_filter("image_url", lambda u, width=None, **_: f"{u}?width={width}" if u else "")


def render(mailnaam, shots=True):
    td = importlib.import_module(mailnaam)
    bron_dir = basis.OUTPUT / mailnaam
    uit = HIER / "render" / mailnaam
    uit.mkdir(parents=True, exist_ok=True)
    shotdir = bron_dir / "screenshots"
    shotdir.mkdir(exist_ok=True)
    logo_lokaal = (basis.LOGO_ASSETS / "higrip-orderbev-logo-wit.png").as_uri()
    gerenderd, problemen = [], []
    for letter in ("A", "B", "C"):
        src = (bron_dir / f"{letter}.html").read_text(encoding="utf-8")
        tpl = env.from_string(src)
        for case, data in td.CASES.items():
            html = tpl.render(**data)
            # rekenregel en zichtbare bedragen
            verw = getattr(td, "VERWACHT", {}).get(case)
            if verw:
                sub, korting, verz, tot = verw
                if sub - korting + verz != tot:
                    problemen.append(f"{letter}/{case}: testdata klopt niet: {sub}-{korting}+{verz} != {tot}")
                tekst = re.sub(r"<[^>]+>", " ", html)
                for bedrag in [sub, tot] + ([korting] if korting else []) + ([verz] if verz else []):
                    if money(bedrag) not in tekst:
                        problemen.append(f"{letter}/{case}: bedrag {money(bedrag)} niet zichtbaar")
                if verz == 0 and "Gratis" not in tekst:
                    problemen.append(f"{letter}/{case}: verzending 0 maar geen 'Gratis'")
            if re.search(r"\{\{|\{%|Liquid error|undefined", html):
                problemen.append(f"{letter}/{case}: Liquid-resten of fout in uitvoer")
            if re.search(r"Hoi\s*(<[^>]*>\s*)*,", html):
                problemen.append(f"{letter}/{case}: aanhef zonder naam ('Hoi ,')")
            p = uit / f"{letter}--{case}.html"
            p.write_text(html.replace(basis.LOGO, logo_lokaal), encoding="utf-8")
            gerenderd.append((letter, case, p))
    print("== rekenregels en uitvoer:", "OK" if not problemen else "")
    for x in problemen:
        print("   FOUT  ", x)
    # check.py op de gerenderde uitvoer (tags, tekens, u-vorm in echte tekst)
    rc = check.main([str(p) for _, _, p in gerenderd if "logo" not in p.name])
    if shots:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            for letter, case, p in gerenderd:
                if case not in getattr(td, "SCREENSHOTS", td.CASES.keys()):
                    continue
                for w in (390, 800):
                    pg = br.new_page(viewport={"width": w, "height": 900}, color_scheme="dark")
                    pg.goto(p.as_uri(), wait_until="load", timeout=60000)
                    pg.wait_for_timeout(800)
                    sw = pg.evaluate("document.documentElement.scrollWidth")
                    doel = shotdir / f"{letter}--{case}--{w}.png"
                    pg.screenshot(path=str(doel), full_page=True)
                    print(f"   shot {doel.name}  scrollWidth {sw} {'OK' if sw <= w else 'HORIZONTALE SCROLL'}")
                    if sw > w:
                        problemen.append(f"{letter}/{case}: horizontale scroll op {w}px")
                    pg.close()
            br.close()
    return 1 if (problemen or rc) else 0


if __name__ == "__main__":
    namen = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(max(render(n, shots="--geen-shots" not in sys.argv) for n in namen))
