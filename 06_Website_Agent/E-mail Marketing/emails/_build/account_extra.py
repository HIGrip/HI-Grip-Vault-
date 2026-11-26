# Extra componenten en tests voor de groep account en contact (fase 2d, 24-11-2026):
# accountuitnodiging, account-bevestigd, wachtwoord-resetten, contactformulier-bevestiging.
# De gedeelde basis (basis.py) is NIET gewijzigd; dit bestand bouwt er alleen op voort.
#
# Componenten:  PRELUDE_KLANT, vragen(), fallback_link(), licht_kaart(), keuze_kaart(), footer_statisch()
# Tests:        py -3.12 account_extra.py <mailnaam> [...]   (na render.py; vervangt test_links_darkmode.py voor deze groep,
#               die is op order_status_url en de case 'verzenden-korting' gebouwd)
import re
import sys
import urllib.request
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import basis as b  # noqa: E402

# voornaam is altijd een string (ook bij nil of spatie), zodat b.voornaam_aanhef() nooit "Hoi ," geeft.
# customer.first_name: https://shopify.dev/docs/api/liquid/objects/customer
PRELUDE_KLANT = "{%- assign voornaam = customer.first_name | default: '' | strip -%}\n"


def vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Vragen? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE) + '.', pad=pad, grootte=14, align=align)


def fallback_link(url_liquid, pad="20px 40px 0", align="center"):
    """Zelfde bestemming als de knop, voor als de knop niet werkt. Breekt lange URL's af (geen horizontale scroll op 375 px)."""
    return ('<tr><td class="px" align="' + align + '" style="padding:' + pad + ';font-size:12px;line-height:18px;color:' + b.MUTED + ';text-align:' + align + ';">'
            'Werkt de knop niet? Plak deze link in je browser:<br>'
            '<a href="' + url_liquid + '" style="color:' + b.MUTED + ';text-decoration:underline;word-break:break-all;overflow-wrap:anywhere;">' + url_liquid + '</a></td></tr>')


def licht_kaart(inhoud, pad_boven="28px", binnen="32px 28px"):
    """Eén wit lichtvlak op zwart (zoals het code-ticket in E5). Tekst in INK; een knop hierin is variant 'zwart'."""
    return ('<tr><td class="px" style="padding:' + pad_boven + ' 24px 0;">'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + b.WHITE + '" style="background-color:' + b.WHITE + ';border-radius:18px;border-collapse:separate;">'
            '<tr><td class="px" style="padding:' + binnen + ';color:' + b.INK + ';">' + inhoud + '</td></tr></table></td></tr>')


def keuze_kaart(titel, tekst, extra="", pad_boven="16px"):
    """Donkere kaart met witte titel en grijze tekst; extra = bv. een knop."""
    return b.kaart('<div class="keep-white" style="font-size:18px;line-height:26px;font-weight:700;color:' + b.WHITE + ';">' + titel + '</div>'
                   '<div style="font-size:15px;line-height:24px;color:' + b.MUTED + ';padding-top:6px;">' + tekst + '</div>' + extra, pad_boven=pad_boven)


def footer_statisch(reden, tagline=True):
    """Footer zonder Liquid, voor een mail waarvan het verzendsysteem onbekend is (contactformulier).
    Haalt jaartal-Liquid en de Liquid-commentaartag weg; de TikTok-[CHECK] wordt een HTML-commentaar."""
    f = b.footer(reden, tagline=tagline, jaar_liquid="")
    f = f.replace("&copy;  HÏ Grip", "&copy; HÏ Grip")
    f = re.sub(r"\{%-?\s*comment\s*-?%\}(.*?)\{%-?\s*endcomment\s*-?%\}", lambda m: "<!--" + m.group(1) + "-->", f, flags=re.S)
    return f


# ---------------------------------------------------------------- tests ----------------------------------------------------------------
# Per mail: toegestane Shopify-namen (documentatie in rapport.md) en de verwachte bestemming van de hoofd-CTA per versie.
TOEGESTAAN = {
    "accountuitnodiging": {"customer"},
    "account-bevestigd": {"customer", "shop"},
    "wachtwoord-resetten": {"customer"},
    "contactformulier-bevestiging": set(),
}
EIGEN = {"voornaam", "blank", "true", "false", "now", "nil", "empty"}
LIQUID_WOORDEN = {"if", "elsif", "else", "endif", "unless", "endunless", "for", "endfor", "in", "assign", "capture", "endcapture", "and", "or",
                  "contains", "comment", "endcomment", "default", "strip", "append", "date", "escape", "first", "size"}
VELDEN = {"customer": {"first_name", "account_activation_url", "reset_password_url"}, "shop": {"url"}}


def cta_doel(mail, letter, data):
    c, s = data.get("customer", {}), data.get("shop", {})
    return {"accountuitnodiging": c.get("account_activation_url"),
            "account-bevestigd": (s.get("url", "") + "/account") if letter in "AB" else s.get("url"),
            "wachtwoord-resetten": c.get("reset_password_url"),
            "contactformulier-bevestiging": None}[mail]


PROMO = re.compile(r"/products/|/collections/|korting|aanbieding|actie|bestel nu|shop nu|naar de shop|3500\+", re.I)


def test(mail):
    td = __import__(mail)
    bron = b.OUTPUT / mail
    rdir = HIER / "render" / mail
    fout = []
    # 1. variabelen en velden
    for letter in "ABC":
        s = (bron / f"{letter}.html").read_text(encoding="utf-8")
        s = re.sub(r"\{%-?\s*comment.*?endcomment\s*-?%\}", "", s, flags=re.S)
        gebruikt, velden = set(), set()
        for blok in re.findall(r"\{\{(.*?)\}\}|\{%(.*?)%\}", s, flags=re.S):
            code = re.sub(r"'[^']*'|\"[^\"]*\"", "", blok[0] or blok[1])
            for obj, veld in re.findall(r"(?<![\w.])([a-z_]+)\.([a-z_]+)", code):
                velden.add(f"{obj}.{veld}")
            code = code.split("|")[0] if blok[0] else code
            for w in re.findall(r"(?<![\w.])([a-z_][a-z_0-9]*)", code):
                if w not in LIQUID_WOORDEN:
                    gebruikt.add(w)
        vreemd = gebruikt - TOEGESTAAN[mail] - EIGEN
        vreemde_velden = {v for v in velden if v.split(".")[1] not in VELDEN.get(v.split(".")[0], set())}
        print(f"{letter}: Shopify-namen {sorted(gebruikt & TOEGESTAAN[mail])}, velden {sorted(velden)}")
        if vreemd:
            fout.append(f"{letter}: onbekende namen {sorted(vreemd)}")
        if vreemde_velden:
            fout.append(f"{letter}: ongedocumenteerde velden {sorted(vreemde_velden)}")
        if mail == "contactformulier-bevestiging" and re.search(r"\{\{|\{%", s):
            fout.append(f"{letter}: Liquid in een mail zonder bekend systeem")
        for nodig in ('name="color-scheme" content="dark"', "[data-ogsc] .keep-white", "keep-white", "<!--[if mso]>", 'bgcolor="#0A0A0A"'):
            if nodig not in s:
                fout.append(f"{letter}: mist {nodig}")
    # 2. gerenderde uitvoer: precies één hoofd-CTA (HTML + VML) naar de juiste URL, overige links geldig, geen promo in wachtwoordmail
    extern = set()
    renders = sorted(rdir.glob("*.html"))
    for p in renders:
        letter, case = p.stem.split("--")[:2]
        if case not in td.CASES:
            continue
        h = p.read_text(encoding="utf-8")
        doel = cta_doel(mail, letter, td.CASES[case])
        cta = [x or y for x, y in re.findall(r'<a [^>]*class="btn"[^>]*href="([^"]*)"|<a [^>]*href="([^"]*)"[^>]*class="btn"', h)]
        vml = re.findall(r'<v:roundrect[^>]*href="([^"]*)"', h)
        if doel is None:
            if cta or vml:
                fout.append(f"{p.name}: knop gevonden in een mail zonder actie")
        else:
            if cta != [doel]:
                fout.append(f"{p.name}: HTML-CTA {cta} != [{doel}]")
            if vml != [doel]:
                fout.append(f"{p.name}: VML-CTA {vml} != [{doel}]")
        for href in re.findall(r'href="([^"]*)"', h):
            if href.startswith("mailto:"):
                if href != "mailto:" + b.CONTACT:
                    fout.append(f"{p.name}: mailto {href}")
            elif href.startswith("https://"):
                if href != doel and not href.startswith("https://fonts."):
                    extern.add(href)
            else:
                fout.append(f"{p.name}: vreemde href {href!r}")
        if mail == "wachtwoord-resetten":
            zicht = re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", "", h, flags=re.S))
            if PROMO.search(zicht) or "/products/" in h or "/collections/" in h:
                fout.append(f"{p.name}: promo of productlink in wachtwoordmail")
    print(f"CTA-controle in {len(renders)} renders:", "OK" if not [f for f in fout if 'CTA' in f or 'knop' in f] else "FOUT")
    for u in sorted(extern):
        try:
            code = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).status
        except Exception as e:  # noqa: BLE001
            code = getattr(e, "code", type(e).__name__)
        print(f"   link {code}  {u}")
        if code != 200:
            fout.append(f"link {u} gaf {code}")
    # 3. contactformulier: ook de RUWE bron (zonder Liquid-render) moet schoon tonen, want het systeem is onbekend
    from playwright.sync_api import sync_playwright
    shot = bron / "screenshots"
    eerste = next(iter(td.CASES))
    logo_lokaal = (b.LOGO_ASSETS / "higrip-orderbev-logo-wit.png").as_uri()
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for letter in "ABC":
            if mail == "contactformulier-bevestiging":
                ruw = rdir / f"{letter}--ruw-zonder-render.html"
                ruw.write_text((bron / f"{letter}.html").read_text(encoding="utf-8").replace(b.LOGO, logo_lokaal), encoding="utf-8")
                pg = br.new_page(viewport={"width": 390, "height": 900}, color_scheme="dark")
                pg.goto(ruw.as_uri(), wait_until="load")
                pg.wait_for_timeout(500)
                zichtbaar = pg.evaluate("document.body.innerText")
                if re.search(r"\{\{|\{%|%\}", zichtbaar):
                    fout.append(f"{letter}: Liquid zichtbaar in ruwe bron")
                pg.screenshot(path=str(shot / f"{letter}--ruw-zonder-render--390.png"), full_page=True)
                pg.close()
            p = rdir / f"{letter}--{eerste}.html"
            for schema, w in (("light", 390), ("light", 1280)):
                pg = br.new_page(viewport={"width": w, "height": 900}, color_scheme=schema)
                pg.goto(p.as_uri(), wait_until="load")
                pg.wait_for_timeout(500)
                bg = pg.evaluate("getComputedStyle(document.querySelector('table')).backgroundColor")
                sw = pg.evaluate("document.documentElement.scrollWidth")
                # elementen zonder kinderen die rechts buiten 375 px vallen
                if w == 390:
                    pg.set_viewport_size({"width": 375, "height": 900})
                    over = pg.evaluate("[...document.querySelectorAll('body *')].filter(e=>!e.children.length && e.getBoundingClientRect().width>0 && e.getBoundingClientRect().right>377).length")
                    if over:
                        fout.append(f"{letter} 375px: {over} elementen buiten beeld")
                    pg.set_viewport_size({"width": w, "height": 900})
                pg.screenshot(path=str(shot / f"{letter}--{eerste}--{w}-{schema}.png"), full_page=True)
                print(f"   {letter} {schema} {w}px: achtergrond {bg}, scrollWidth {sw}")
                if sw > w:
                    fout.append(f"{letter} {w}px horizontale scroll")
                pg.close()
        br.close()
    print(f"== {mail}:", "OK" if not fout else f"FOUT ({len(fout)})")
    for f in fout:
        print("   FOUT", f)
    return 1 if fout else 0


if __name__ == "__main__":
    sys.path.insert(0, str(HIER / "testdata"))
    sys.exit(max(test(m) for m in sys.argv[1:]))
