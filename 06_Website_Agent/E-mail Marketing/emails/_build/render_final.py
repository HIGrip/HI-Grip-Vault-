# Rendert OUTPUT/<mailnaam>/FINAL.html (V3) met alle testcases uit testdata/<mailnaam>.py, in dezelfde Liquid-omgeving als
# render.py en render_v2.py. Twee soorten controle:
#  1. regressie: dezelfde tests (bedragen, ZICHTBAAR, NIET_ZICHTBAAR, NIET_IN_BEELD, NOOIT, CTA, Liquid-resten, 'Hoi ,') draaien
#     op de basis (A.html of V2.html) en op FINAL. Elke fout die FINAL heeft en de basis niet, is FOUT.
#     NOOIT en NIET_ZICHTBAAR kijken naar de inhoud BUITEN de footer (de footer is voor alle mails gelijk, keuze Lars).
#  2. footer: de vijf regels uit de referentie staan zichtbaar in de uitvoer, de drie iconen laden, Ï in Volt.
#  Fase 2a (bouw_final_nieuw.py, inhoud bewust anders dan de basis): GEEN regressievergelijking; elke testmelding is FOUT. De tests komen
#  uit testdata/<mailnaam>.py, met de waarden uit het dict FINAL (indien aanwezig) in plaats van de V2/A-waarden.
# Screenshots: ../<mailnaam>/screenshots/FINAL--<case>--390.png en --800.png.  Gebruik: py -3.12 render_final.py [mail ...]
import importlib
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "testdata"))
import basis as b  # noqa: E402
import basis_v2 as v2  # noqa: E402
import check  # noqa: E402
import footer_v3  # noqa: E402
from bouw_final import BASIS  # noqa: E402
from bouw_final_nieuw import NIEUW  # noqa: E402
from render import env, money  # noqa: E402
from datetime import datetime, timezone  # noqa: E402


def _date(v, fmt="%Y-%m-%d", **_):
    """date-filter zoals fase2a_run.py: ook '%s' (seconden), nodig voor de te-laat-tak van betaling-vereist."""
    if v in (None, ""):
        return ""
    d = datetime.now(timezone.utc).astimezone() if v in ("now", "today") else datetime.fromisoformat(str(v))
    return (fmt.replace("%s", str(int(d.timestamp()))).replace("%-d", str(d.day)).replace("%-m", str(d.month)).replace("%Y", str(d.year))
            .replace("%d", f"{d.day:02d}").replace("%m", f"{d.month:02d}").replace("%H", f"{d.hour:02d}").replace("%M", f"{d.minute:02d}"))


env.add_filter("date", _date)

FOOTER_REGELS = ["Contact | info@higrip.nl", "IJsseldijk Noord 48 Ouderkerk aan den IJssel 2935 BH NL",
                 "Wil je deze e-mails niet langer ontvangen? Afmelden", "© 2026 HÏ Grip"]


def _timer_lokaal(html, mail):
    """kortingscode-verloopt: de timer-worker is niet gedeployd ([CHECK: timer-subdomein]). Alleen voor de screenshot maakt
    dezelfde renderfunctie als de worker (_timer-worker/src/timer.js) het beeld lokaal, met de ?tot= uit de mail."""
    import hashlib
    import html as _html
    import subprocess
    worker = b.OUTPUT / "_timer-worker" / "tools" / "maak_beeld.mjs"

    def vervang(m):
        tot = _html.unescape(m.group(1))
        doel = HIER / "render" / mail / f"timer-{hashlib.sha1(tot.encode()).hexdigest()[:10]}.gif"
        subprocess.run(["node", str(worker), tot, str(doel)], check=True, capture_output=True)
        return 'src="' + doel.as_uri() + '"'
    return re.sub(r'src="https://\[CHECK: timer-subdomein[^\]]*\]/\?tot=([^"]*)"', vervang, html)


def lokaal(html, mail):
    html = _timer_lokaal(html, mail)
    def jpg(m):
        naam = m.group(1)
        for map_ in [v2.OUTPUT / mail / "assets", v2.GEDEELD_MAP] + sorted(v2.OUTPUT.glob("*/assets")):
            if (map_ / naam).exists():
                return (map_ / naam).as_uri()
        return m.group(0)
    html = re.sub(re.escape(v2.CDN) + r"([\w.-]+\.jpg)", jpg, html)
    html = re.sub(re.escape(b.CDN) + r"(higrip-footer-[\w-]+\.png)", lambda m: (footer_v3.ASSETS / m.group(1)).as_uri(), html)
    # A-mails: higrip-orderbev-logo-wit.png geeft 404 op de CDN (26-11-2026) en de lokale kopie bestaat niet meer.
    # Alleen voor de screenshot staat hier het al geüploade higrip-orderbev-logo.jpg (zelfde witte logo). [CHECK] in rapport.md.
    return html.replace(b.LOGO, (v2.GEDEELD_MAP / "higrip-orderbev-logo.jpg").as_uri())


GMAIL_DONKER_JS = """() => {
  const om = (c) => {
    const m = c && c.match(/rgba?\\(([^)]+)\\)/); if (!m) return null;
    let [r, g, b, a] = m[1].split(',').map(s => parseFloat(s)); if (a === 0) return null;
    r /= 255; g /= 255; b /= 255;
    const mx = Math.max(r, g, b), mn = Math.min(r, g, b); let h = 0, s = 0, l = (mx + mn) / 2;
    if (mx !== mn) { const d = mx - mn; s = l > .5 ? d / (2 - mx - mn) : d / (mx + mn);
      h = mx === r ? (g - b) / d + (g < b ? 6 : 0) : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h /= 6; }
    l = 1 - l;
    const f = (p, q, t) => { if (t < 0) t += 1; if (t > 1) t -= 1; if (t < 1/6) return p + (q - p) * 6 * t;
      if (t < 1/2) return q; if (t < 2/3) return p + (q - p) * (2/3 - t) * 6; return p; };
    let R = l, G = l, B = l;
    if (s) { const q = l < .5 ? l * (1 + s) : l + s - l * s, p = 2 * l - q; R = f(p, q, h + 1/3); G = f(p, q, h); B = f(p, q, h - 1/3); }
    return `rgba(${Math.round(R*255)},${Math.round(G*255)},${Math.round(B*255)},${a === undefined ? 1 : a})`;
  };
  const els = [document.documentElement, ...document.querySelectorAll('*')];
  const nieuw = els.map(e => { const cs = getComputedStyle(e);
    return [e, om(cs.color), om(cs.backgroundColor), om(cs.borderTopColor), om(cs.borderBottomColor)]; });
  for (const [e, c, bg, bt, bb] of nieuw) {
    if (e.tagName === 'IMG') continue;
    if (c) e.style.setProperty('color', c, 'important');
    if (bg) e.style.setProperty('background-color', bg, 'important');
    if (bt) e.style.setProperty('border-top-color', bt, 'important');
    if (bb) e.style.setProperty('border-bottom-color', bb, 'important');
  }
}"""


def tekst_van(html, zonder_footer=False):
    body = html.split("<body", 1)[-1]
    if zonder_footer:
        body = re.sub(r"<!-- FOOTER V3 -->.*?<!-- /FOOTER V3 -->", " ", body, flags=re.S)
    body = re.sub(r"</?span[^>]*>", "", body)   # inline span (bv. de Volt-Ï in 'HÏ') breekt geen woord
    live = re.sub(r"<[^>]+>", " ", body)
    alles = re.sub(r"<[^>]+>", " ", re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r" \1 ", body))
    norm = lambda s: re.sub(r"\s+", " ", s.replace("&nbsp;", " ").replace("&middot;", "·").replace("&copy;", "©").replace("&Iuml;", "Ï").replace("&amp;", "&"))
    return norm(alles), norm(live)


def tests(td, case, html):
    p = []
    tekst, _ = tekst_van(html)
    tekst_inhoud, live_inhoud = tekst_van(html, zonder_footer=True)
    for z in getattr(td, "ZICHTBAAR", {}).get(case, []):
        if not re.search(re.escape(z).replace(r"\$", "$"), tekst):
            p.append(f"verwacht '{z}' niet zichtbaar")
    for z in getattr(td, "NIET_ZICHTBAAR", {}).get(case, []):
        if re.search(z if "\\" in z or "$" in z else re.escape(z), live_inhoud.strip(), re.M):
            p.append(f"'{z}' mag niet zichtbaar zijn")
    for z in getattr(td, "NIET_IN_BEELD", {}).get(case, []):
        if re.search(re.escape(z), tekst_inhoud):
            p.append(f"'{z}' mag niet in deze tak staan")
    for z in getattr(td, "NOOIT", []):
        if re.search(z, tekst_inhoud, re.I):
            p.append(f"verboden '{z}' in de inhoud")
    verw = getattr(td, "VERWACHT", {}).get(case)
    if verw:
        sub, korting, verz, tot = verw
        for bedrag in [sub, tot] + ([korting] if korting else []) + ([verz] if verz else []):
            if money(bedrag) not in tekst:
                p.append(f"bedrag {money(bedrag)} niet zichtbaar")
    if re.search(r"\{\{|\{%|Liquid error|undefined", html):
        p.append("Liquid-resten of fout in uitvoer")
    if re.search(r"Hoi\s*(<[^>]*>\s*)*,", html):
        p.append("aanhef zonder naam ('Hoi ,')")
    cta = getattr(td, "CTA_VERWACHT", {}).get(case)
    if cta and html.count('href="' + cta + '"') < 1:
        p.append(f"CTA-link {cta} ontbreekt")
    return p


class _TD:
    """testdata met de FINAL-overrides erboven (fase 2a)."""
    def __init__(self, mod):
        self.mod, self.over = mod, getattr(mod, "FINAL", {})

    def __getattr__(self, k):
        return self.over[k] if k in self.over else getattr(self.mod, k)


def render(mail, shots=True):
    nieuw_mail = mail in NIEUW
    td = _TD(importlib.import_module(mail)) if nieuw_mail else importlib.import_module(mail)
    basis = NIEUW[mail][0] if nieuw_mail else BASIS[mail]
    final_tpl = env.from_string((b.OUTPUT / mail / "FINAL.html").read_text(encoding="utf-8"))
    basis_tpl = None if nieuw_mail else env.from_string((b.OUTPUT / mail / (basis + ".html")).read_text(encoding="utf-8"))
    uit = HIER / "render" / mail
    uit.mkdir(parents=True, exist_ok=True)
    shotdir = b.OUTPUT / mail / "screenshots"
    shotdir.mkdir(exist_ok=True)
    fouten, gerenderd = [], []
    print(f"== {mail} (basis {basis})")
    for case, data in td.CASES.items():
        html = final_tpl.render(**data)
        voor = set() if basis_tpl is None else set(tests(td, case, basis_tpl.render(**data)))
        na = set(tests(td, case, html))
        nieuw = sorted(na - voor)
        for x in nieuw:
            fouten.append(f"{case}: NIEUW in FINAL: {x}")
        if voor & na:
            print(f"   {case}: ook in basis {basis} (geen regressie): {sorted(voor & na)}")
        tekst, _ = tekst_van(html)
        for r in FOOTER_REGELS:
            if r not in tekst:
                fouten.append(f"{case}: footerregel ontbreekt: '{r}'")
        if check.is_v4(html):
            if 'alt="© 2026 HÏ Grip"' not in html:   # V4: footer is beeld, de Volt-Ï staat in higrip-mail-footer-copyright.jpg
                fouten.append(f"{case}: copyrightbeeld footer ontbreekt")
        elif 'class="keep-volt" style="color:#CCFF00;">&Iuml;</span>' not in html:
            fouten.append(f"{case}: Ï niet in Volt")
        cta = getattr(td, "CTA_VERWACHT", {}).get(case)
        print(f"   {case}: {len(na)} testmeldingen (basis {len(voor)}), nieuw {len(nieuw)}" + (f", CTA {cta} {html.count(chr(34).join(['href=', cta, '']))}x" if cta else ""))
        p = uit / f"FINAL--{case}.html"
        p.write_text(lokaal(html, mail), encoding="utf-8")
        gerenderd.append((case, p))
    for x in fouten:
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
                    doel = shotdir / f"FINAL--{case}--{w}.png"
                    pg.screenshot(path=str(doel), full_page=True)
                    print(f"   shot {doel.name}  scrollWidth {sw} {'OK' if sw <= w else 'HORIZONTALE SCROLL'}" + (f"  niet geladen: {kapot}" if kapot else ""))
                    if sw > w:
                        fouten.append(f"{case}: horizontale scroll op {w}px")
                    if [k for k in kapot if "img_url" not in k and "width=" not in k]:
                        fouten.append(f"{case}: beeld niet geladen op {w}px: {kapot}")
                    if w == 390 and case == list(td.CASES)[0]:
                        # footer los vastleggen voor de vergelijking met de referentie
                        el = pg.locator('img[alt^="Wil je deze e-mails"]' if check.is_v4(p.read_text(encoding="utf-8")) else "text=Wil je deze e-mails").first
                        box = el.evaluate("e => { const t = e.closest('td').getBoundingClientRect(); return [t.x, t.y + window.scrollY, t.width, t.height]; }")
                        pg.screenshot(path=str(HIER / "render" / mail / "FINAL--footer--390.png"), full_page=True,
                                      clip={"x": box[0], "y": box[1], "width": box[2], "height": box[3]})
                    if "--gmail-donker" in sys.argv and case in getattr(td, "SCREENSHOTS", td.CASES.keys()):
                        # Gesimuleerde Gmail-donkere modus (briefing V4): live tekst-, achtergrond- en randkleuren omgedraaid
                        # (lichtheid L -> 1-L, tint blijft), afbeeldingen en achtergrondbeelden ongemoeid. Slechtste geval:
                        # de [data-ogsc]-hooks van de mal tellen hier NIET mee (de Gmail-app op iPhone negeert ze ook).
                        pg.evaluate(GMAIL_DONKER_JS)
                        pg.wait_for_timeout(200)
                        doel = shotdir / f"FINAL--{case}--{w}--gmail-donker.png"
                        pg.screenshot(path=str(doel), full_page=True)
                        print(f"   shot {doel.name}")
                    pg.close()
            br.close()
    print("   uitslag:", "OK" if not (fouten or rc) else "FOUT")
    return 1 if (fouten or rc) else 0


if __name__ == "__main__":
    namen = [a for a in sys.argv[1:] if not a.startswith("--")] or list(BASIS) + list(NIEUW)
    sys.exit(max(render(n, shots="--geen-shots" not in sys.argv) for n in namen))
