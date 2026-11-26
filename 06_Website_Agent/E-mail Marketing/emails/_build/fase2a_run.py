# Draaiboek fase 2a: bouwen + check + render + extra tests + overzichtsbladen, per mail.
# Gebruikt bouw.py, check.py en render.py ongewijzigd; voegt alleen een uitgebreide date-filter toe (%s, %H, %M)
# en de tests uit test_links_darkmode.py in algemene vorm (CTA-variabele en toegestane variabelen per mail uit testdata).
# Gebruik: py -3.12 fase2a_run.py besteloverzicht [meer mails] [--geen-shots] [--geen-links]
import importlib
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HIER = Path(__file__).resolve().parent
for p in (HIER, HIER / "mails", HIER / "testdata"):
    sys.path.insert(0, str(p))
import basis  # noqa: E402
import bouw  # noqa: E402
import render  # noqa: E402

bouw.VERSIE = "fase2a-2026-11-24"


def date2(v, fmt="%Y-%m-%d", **_):
    if v in (None, ""):
        return ""
    d = datetime.now(timezone.utc).astimezone() if v in ("now", "today") else datetime.fromisoformat(str(v))
    return (fmt.replace("%s", str(int(d.timestamp()))).replace("%-d", str(d.day)).replace("%-m", str(d.month)).replace("%Y", str(d.year))
            .replace("%d", f"{d.day:02d}").replace("%m", f"{d.month:02d}").replace("%H", f"{d.hour:02d}").replace("%M", f"{d.minute:02d}"))


render.env.add_filter("date", date2)

SLEUTELWOORDEN = {"if", "elsif", "else", "endif", "unless", "endunless", "for", "endfor", "in", "assign", "capture", "endcapture", "and", "or",
                  "contains", "comment", "endcomment", "split", "map", "uniq", "join", "default", "strip", "plus", "minus", "append", "date",
                  "money", "escape", "img_url", "first", "size", "times", "case", "when", "endcase", "limit", "offset", "last", "abs",
                  "divided_by", "upcase", "downcase"}
EIGEN_BASIS = {"maanden", "m_idx", "besteldatum", "delivery_types", "is_pickup", "is_local", "is_shipping", "voornaam", "codes", "d", "line",
               "a", "regels_totaal", "orderkorting", "verzendbedrag", "betaling", "t", "blank", "true", "false", "now", "forloop", "nil", "empty"}


def test_variabelen(naam, td, fout):
    bron = basis.OUTPUT / naam
    for letter in "ABC":
        s = (bron / f"{letter}.html").read_text(encoding="utf-8")
        s = re.sub(r"\{%-?\s*comment.*?endcomment\s*-?%\}", "", s, flags=re.S)
        gebruikt = set()
        for blok in re.findall(r"\{\{(.*?)\}\}|\{%(.*?)%\}", s, flags=re.S):
            code = re.sub(r"'[^']*'|\"[^\"]*\"", "", blok[0] or blok[1])
            if blok[0]:
                delen = code.split("|")
                code = delen[0] + " " + " ".join(re.sub(r"^\s*[a-z_]+\s*:?", "", x) for x in delen[1:])
            for w in re.findall(r"(?<![\w.])([a-z_][a-z_0-9]*)", code):
                if w not in SLEUTELWOORDEN:
                    gebruikt.add(w)
        vreemd = gebruikt - set(td.TOEGESTAAN) - EIGEN_BASIS - set(getattr(td, "EIGEN", ()))
        print(f"   {letter}: Shopify-variabelen {sorted(gebruikt & set(td.TOEGESTAAN))}")
        if vreemd:
            fout.append(f"{letter}: niet-gedocumenteerde of onbekende namen {sorted(vreemd)}")


def test_renders(naam, td, fout, links=True):
    externe = set()
    renders = sorted(p for p in (HIER / "render" / naam).glob("*.html") if not p.name.startswith("_"))
    for p in renders:
        h = p.read_text(encoding="utf-8")
        letter, case = p.stem.split("--")[0], p.stem.split("--")[1]
        cta_sleutel = td.CTA.get(letter)
        cta = [x or y for x, y in re.findall(r'<a [^>]*class="btn"[^>]*href="([^"]*)"|<a [^>]*href="([^"]*)"[^>]*class="btn"', h)]
        vml = re.findall(r'<v:roundrect[^>]*href="([^"]*)"', h)
        if cta_sleutel is None:
            if cta or vml:
                fout.append(f"{p.name}: knop gevonden in een versie zonder knop")
            verwacht = None
        else:
            verwacht = td.CASES[case][cta_sleutel]
            if len(cta) != 1 or cta[0] != verwacht:
                fout.append(f"{p.name}: HTML-CTA {cta} != [{verwacht}]")
            if len(vml) != 1 or vml[0] != verwacht:
                fout.append(f"{p.name}: VML-CTA {vml} != [{verwacht}]")
        tekst = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>|<!--.*?-->", " ", h, flags=re.S)))
        import html as _h
        tekst = _h.unescape(tekst)
        for moet in getattr(td, "ZICHTBAAR", {}).get(case, []):
            if moet not in tekst:
                fout.append(f"{p.name}: verwacht '{moet}' niet zichtbaar")
        for niet in getattr(td, "NIET_ZICHTBAAR", {}).get(case, []) + list(getattr(td, "NOOIT", [])):
            if re.search(niet, tekst, flags=re.I):
                fout.append(f"{p.name}: '{niet}' staat in de tekst")
        if "[CHECK" in tekst:
            print(f"   LET OP {p.name}: zichtbare [CHECK] in de mail")
        for href in re.findall(r'href="([^"]*)"', h):
            if href.startswith("mailto:"):
                if href != "mailto:" + basis.CONTACT:
                    fout.append(f"{p.name}: mailto {href}")
            elif href.startswith("https://"):
                if href != verwacht and not href.startswith("https://fonts."):
                    externe.add(href)
            else:
                fout.append(f"{p.name}: vreemde href {href!r}")
    print(f"   CTA-controle op {len(renders)} renders: {'OK' if not [f for f in fout if 'CTA' in f or 'knop' in f] else 'FOUT'}")
    if links:
        for u in sorted(externe):
            try:
                req = urllib.request.Request(u, method="GET", headers={"User-Agent": "Mozilla/5.0"})
                code = urllib.request.urlopen(req, timeout=25).status
            except Exception as e:  # noqa: BLE001
                code = getattr(e, "code", type(e).__name__)
            print(f"   link {code}  {u}")
            if code != 200 and u != basis.LOGO:
                fout.append(f"link {u} gaf {code}")


def test_darkmode_en_shots(naam, td, fout, shots=True):
    bron = basis.OUTPUT / naam
    for letter in "ABC":
        s = (bron / f"{letter}.html").read_text(encoding="utf-8")
        for nodig in ('name="color-scheme" content="dark"', "[data-ogsc] .keep-white", "keep-white", "<!--[if mso]>", 'bgcolor="#0A0A0A"'):
            if nodig not in s:
                fout.append(f"{letter}: mist {nodig}")
    if not shots:
        return
    from playwright.sync_api import sync_playwright
    shotdir = bron / "screenshots"
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for letter in "ABC":
            p = HIER / "render" / naam / f"{letter}--{td.LICHT_CASE}.html"
            for schema, w in (("light", 390), ("light", 1280)):
                pg = br.new_page(viewport={"width": w, "height": 900}, color_scheme=schema)
                pg.goto(p.as_uri(), wait_until="load")
                pg.wait_for_timeout(500)
                sw = pg.evaluate("document.documentElement.scrollWidth")
                # elementen die op 390 px buiten beeld lopen (skill: getBoundingClientRect().right > 392)
                over = pg.evaluate("Array.from(document.querySelectorAll('body *')).filter(e=>e.children.length==0 && e.getBoundingClientRect().right>innerWidth+2 && getComputedStyle(e).display!='none').length")
                pg.screenshot(path=str(shotdir / f"{letter}--{td.LICHT_CASE}--{w}-{schema}.png"), full_page=True)
                print(f"   {letter} {schema} {w}px: scrollWidth {sw}, elementen buiten beeld {over}")
                if sw > w or over:
                    fout.append(f"{letter} {w}px overflow (scrollWidth {sw}, {over} elementen)")
                pg.close()
        # overzichtsbladen: per case de drie versies naast elkaar (390 px), en op 800 px voor de eerste case
        for case in td.SCREENSHOTS:
            for w in (390, 800):
                if w == 800 and case != td.SCREENSHOTS[0]:
                    continue
                imgs = "".join(f'<td valign="top" style="padding:0 10px;"><div style="font:600 20px Arial;color:#fff;padding:8px 0;">{L}</div>'
                               f'<img src="{(shotdir / f"{L}--{case}--{w}.png").as_uri()}" style="width:{w}px;display:block;"></td>' for L in "ABC")
                blad = HIER / "render" / naam / f"_overzicht--{case}--{w}.html"
                blad.write_text(f'<html><body style="margin:0;background:#333;"><table><tr>{imgs}</tr></table></body></html>', encoding="utf-8")
                pg = br.new_page(viewport={"width": 3 * (w + 20) + 20, "height": 900})
                pg.goto(blad.as_uri(), wait_until="load")
                pg.wait_for_timeout(300)
                pg.screenshot(path=str(HIER / "render" / naam / f"_overzicht--{case}--{w}.png"), full_page=True)
                pg.close()
        br.close()


def draai(naam, shots=True, links=True):
    print(f"\n######## {naam}")
    # mails/<naam>.py en testdata/<naam>.py hebben dezelfde modulenaam: per stap de juiste map vooraan zetten
    sys.path.insert(0, str(HIER / "mails"))
    sys.modules.pop(naam, None)
    rc_bouw = bouw.bouw(naam)
    sys.modules.pop(naam, None)
    sys.path.insert(0, str(HIER / "testdata"))
    td = importlib.import_module(naam)
    assert hasattr(td, "CASES"), "testdata niet geladen"
    rc_render = render.render(naam, shots=shots)
    fout = []
    test_variabelen(naam, td, fout)
    test_renders(naam, td, fout, links=links)
    test_darkmode_en_shots(naam, td, fout, shots=shots)
    print(f"== {naam}: bouw/check {'OK' if not rc_bouw else 'FOUT'}, render {'OK' if not rc_render else 'FOUT'}, extra {'OK' if not fout else f'FOUT ({len(fout)})'}")
    for f in fout:
        print("   FOUT", f)
    return 1 if (rc_bouw or rc_render or fout) else 0


if __name__ == "__main__":
    namen = [a for a in sys.argv[1:] if not a.startswith("--")]
    rcs = [draai(n, shots="--geen-shots" not in sys.argv, links="--geen-links" not in sys.argv) for n in namen]
    sys.exit(max(rcs))
