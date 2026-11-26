# Extra componenten voor de groep retour + cadeaubon (fase 2c). De gedeelde basis (basis.py) blijft ongewijzigd;
# alles hier gebruikt de constanten en componenten van basis.py, zodat de mails familie blijven van de referentie.
#
# Ook een eigen testscript voor deze groep (test_links_darkmode.py is vast op orderbevestiging ingesteld):
#   py -3.12 retour_extra.py test <mailnaam>
# Controleert: gebruikte variabelen tegen TOEGESTAAN in mails/<mailnaam>.py, CTA (HTML + VML) tegen CTA_VERWACHT in
# testdata/<mailnaam>.py, alle links (GET, 200), dark-mode-klassen, screenshots 390 en 1280 px in licht systeemthema.
import re
import sys
from pathlib import Path

import basis as b

# ---------- bronnen van de variabelen (staan ook in rapport.md) ----------
BRON_RETOUR_AANGEMAAKT = "https://help.shopify.com/en/manual/fulfillment/setup/notifications/exchange-notifications/return-created"
BRON_RETOUR_GOEDGEKEURD = "https://help.shopify.com/en/manual/fulfillment/setup/notifications/exchange-notifications/return-approved"
BRON_REQUESTED_AT = "https://changelog.shopify.com/posts/new-liquid-variables-for-request-submission-times-in-notifications"
BRON_GIFT_CARD = "https://shopify.dev/docs/api/liquid/objects/gift_card"
BRON_RECIPIENT = "https://shopify.dev/docs/api/liquid/objects/recipient"
BRON_SENDCLOUD = "https://support.sendcloud.com/hc/en-gb/articles/360024841232-Send-automated-Tracking-emails-to-your-customers"


def datum_nl(bron, naam):
    """Nederlandse datum uit een Shopify-tijdstempel in een eigen variabele (DATUM_NL van basis, andere naam)."""
    return (b.DATUM_NL.replace("BRON", bron).replace("besteldatum", naam)
            .replace("maanden =", "maanden_" + naam + " =").replace("maanden[", "maanden_" + naam + "[")
            .replace("m_idx", "m_idx_" + naam))


# Voornaam in retourmeldingen. [CHECK] De returnmeldingen tonen `order.` voor orderdata (order.order_status_url in de
# Shopify-standaard); `customer.first_name` is een orderproperty volgens de variabelenlijst. Bevestigen in de editor.
VOORNAAM_RETOUR = "{%- assign voornaam = customer.first_name | default: '' | strip -%}\n"


def retourregels(lijst="return.line_items", thumb=64, toon_prijs=False):
    """Artikelen van een retour of ruil. Velden uit de Shopify-retourtemplates: title_without_variant, variant.title, quantity,
    image, final_line_price. Werkt zonder afbeelding en zonder maat ('Default Title')."""
    w = str(thumb)
    prijs = ('<td valign="top" align="right" style="font-size:14px;line-height:21px;white-space:nowrap;padding-left:12px;">'
             '<div class="keep-white" style="font-weight:600;color:' + b.WHITE + ';">{{ line_item.final_line_price | money }}</div></td>') if toon_prijs else ''
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            '{%- for line_item in ' + lijst + ' -%}'
            '<tr><td style="padding:14px 0;border-top:1px solid ' + b.LINE + ';">'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '{% if line_item.image %}<td valign="top" width="' + w + '" style="width:' + w + 'px;padding-right:14px;">'
            '<img class="thumb" src="{{ line_item.image | img_url: \'160x160\' }}" width="' + w + '" height="' + w + '" alt="{{ line_item.title_without_variant | escape }}" '
            'style="display:block;width:' + w + 'px;height:' + w + 'px;border-radius:12px;border:0;background-color:' + b.LINE + ';object-fit:cover;"></td>{% endif %}'
            '<td valign="top" style="font-size:14px;line-height:21px;">'
            '<div class="keep-white" style="font-weight:600;color:' + b.WHITE + ';">{{ line_item.title_without_variant }}</div>'
            '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';">'
            '{%- unless line_item.variant.title == blank or line_item.variant.title == \'Default Title\' -%}Maat {{ line_item.variant.title }}<br>{%- endunless -%}'
            'Aantal {{ line_item.quantity }}</div></td>' + prijs +
            '</tr></table></td></tr>'
            '{%- endfor -%}</table>')


def genummerd(stappen, start=1):
    """Genummerde stappen (Volt-cijfer als accent, geen vlak). stappen: lijst van (titel_html, tekst_html).
    Een stap mag in Liquid-tags staan: geef dan (titel, tekst, open_tag, sluit_tag)."""
    # nummer telt in Liquid mee, zodat een overgeslagen voorwaardelijke stap geen gat (1, 3) geeft
    uit = '{%- assign stapnr = ' + str(start - 1) + ' -%}'
    for i, st in enumerate(stappen):
        titel, tekst = st[0], st[1]
        open_, sluit = (st[2], st[3]) if len(st) == 4 else ("", "")
        rand = '{% if stapnr > ' + str(start - 1) + ' %}border-top:1px solid ' + b.LINE + ';{% endif %}'
        uit += (open_ + '<tr><td valign="top" width="40" class="keep-volt" style="width:40px;padding:16px 0;' + rand + 'font-size:20px;line-height:24px;font-weight:800;color:' + b.VOLT + ';">'
                '{%- assign stapnr = stapnr | plus: 1 -%}{{ stapnr }}</td>'
                '<td valign="top" style="padding:16px 0 16px 4px;' + rand + '"><div class="keep-white" style="font-size:16px;line-height:24px;font-weight:600;color:' + b.WHITE + ';">'
                + titel + '</div>' + ('<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';padding-top:2px;">' + tekst + '</div>' if tekst else '') + '</td></tr>' + sluit)
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + uit + '</table>'


def code_blok(code_liquid, label_tekst="Je code", grootte=26):
    """Cadeauboncode groot en kopieerbaar in een kaartvlak met stippelrand. Geen Volt-vlak."""
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border:2px dashed ' + b.RING + ';border-radius:14px;border-collapse:separate;">'
            '<tr><td align="center" style="padding:20px 16px;">' + b.label(label_tekst, "center") +
            '<div class="keep-white" style="padding-top:8px;font-family:\'Courier New\',Courier,monospace;font-size:' + str(grootte) + 'px;line-height:' + str(grootte + 8) + 'px;'
            'font-weight:700;letter-spacing:.08em;color:' + b.WHITE + ';word-break:break-all;">' + code_liquid + '</div></td></tr></table>')


def groot_bedrag(bedrag_liquid, onder_html="", align="center", grootte=56):
    return ('<div class="keep-white h1xl" style="font-size:' + str(grootte) + 'px;line-height:' + str(grootte + 4) + 'px;font-weight:800;color:' + b.WHITE + ';text-align:' + align + ';">'
            + bedrag_liquid + '</div>' + ('<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';padding-top:6px;text-align:' + align + ';">' + onder_html + '</div>' if onder_html else ''))


def vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Vragen? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE) + '. Je kunt ook gewoon op deze mail antwoorden.',
                       pad=pad, grootte=14, align=align)


def zonder_liquid_commentaar(html):
    """Sendcloud kent geen Liquid-logica: haal Liquid-commentaar (bv. de TikTok-notitie in de footer) weg."""
    return re.sub(r"\{%-?\s*comment\s*-?%\}.*?\{%-?\s*endcomment\s*-?%\}", "", html, flags=re.S)


# ---------------------------------------------------------------- testscript
def _test(naam):
    import importlib
    import importlib.util
    import urllib.request
    hier = Path(__file__).resolve().parent
    sys.path.insert(0, str(hier / "mails"))
    sys.path.insert(0, str(hier / "testdata"))
    def laad(map_, prefix):
        spec = importlib.util.spec_from_file_location(prefix + naam.replace("-", "_"), hier / map_ / f"{naam}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    mail = laad("mails", "mail_")
    td = laad("testdata", "td_")
    bron = b.OUTPUT / naam
    fout = []
    sleutelwoorden = {"if", "elsif", "else", "endif", "unless", "endunless", "for", "endfor", "in", "assign", "capture", "endcapture", "and", "or",
                      "contains", "comment", "endcomment", "split", "map", "uniq", "join", "default", "strip", "plus", "minus", "append", "date",
                      "money", "money_with_currency", "escape", "img_url", "first", "size", "times", "abs", "blank", "true", "false", "now", "nil",
                      "empty", "forloop", "upcase"}
    for letter in "ABC":
        s = (bron / f"{letter}.html").read_text(encoding="utf-8")
        s = re.sub(r"\{%-?\s*comment.*?endcomment\s*-?%\}", "", s, flags=re.S)
        gebruikt = set()
        for blok in re.findall(r"\{\{(.*?)\}\}|\{%(.*?)%\}", s, flags=re.S):
            code = re.sub(r"'[^']*'|\"[^\"]*\"", "", blok[0] or blok[1])
            # volledige paden (return.line_items) tellen, filters na | alleen bij {{ }} weglaten
            for w in re.findall(r"(?<![\w.])([a-z_][a-z_0-9]*(?:\.[a-z_][a-z_0-9?]*)*)", code):
                kop = w.split(".")[0]
                if kop in sleutelwoorden or kop in mail.EIGEN:
                    continue
                gebruikt.add(w)
        vreemd = {w for w in gebruikt if not any(w == t or w.startswith(t + ".") for t in mail.TOEGESTAAN)}
        print(f"{letter}: variabelen {sorted(gebruikt)}")
        if vreemd:
            fout.append(f"{letter}: niet op de lijst {sorted(vreemd)}")
    renders = sorted((hier / "render" / naam).glob("*.html"))
    links = set()
    for p in renders:
        h = p.read_text(encoding="utf-8")
        case = p.stem.split("--")[1]
        verwacht = td.CTA_VERWACHT[case]
        cta = [x or y for x, y in re.findall(r'<a [^>]*class="btn"[^>]*href="([^"]*)"|<a [^>]*href="([^"]*)"[^>]*class="btn"', h)]
        vml = re.findall(r'<v:roundrect[^>]*href="([^"]*)"', h)
        if len(cta) != 1 or cta[0] != verwacht:
            fout.append(f"{p.name}: HTML-CTA {cta} != [{verwacht}]")
        if len(vml) != 1 or vml[0] != verwacht:
            fout.append(f"{p.name}: VML-CTA {vml} != [{verwacht}]")
        for href in re.findall(r'href="([^"]*)"', h):
            if href.startswith("mailto:"):
                if href != "mailto:" + b.CONTACT:
                    fout.append(f"{p.name}: mailto {href}")
            elif href.startswith("https://"):
                if not href.startswith("https://fonts.") and href not in getattr(td, "DUMMY_URLS", set()):
                    links.add(href)
            else:
                fout.append(f"{p.name}: vreemde href {href!r}")
    print(f"CTA: {len(renders)} renders gecontroleerd (precies 1 HTML- en 1 VML-knop, juiste URL)")
    for u in sorted(links):
        try:
            code = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).status
        except Exception as e:  # noqa: BLE001
            code = getattr(e, "code", type(e).__name__)
        print(f"   link {code}  {u}")
        if code != 200:
            fout.append(f"link {u} gaf {code}")
    for letter in "ABC":
        s = (bron / f"{letter}.html").read_text(encoding="utf-8")
        for nodig in ('name="color-scheme" content="dark"', "[data-ogsc] .keep-white", "keep-white", "<!--[if mso]>", 'bgcolor="#0A0A0A"'):
            if nodig not in s:
                fout.append(f"{letter}: mist {nodig}")
    from playwright.sync_api import sync_playwright
    case = td.SCREENSHOTS[0]
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for letter in "ABC":
            p = hier / "render" / naam / f"{letter}--{case}.html"
            for w in (390, 1280):
                pg = br.new_page(viewport={"width": w, "height": 900}, color_scheme="light")
                pg.goto(p.as_uri(), wait_until="load")
                pg.wait_for_timeout(600)
                bg = pg.evaluate("getComputedStyle(document.querySelector('table')).backgroundColor")
                sw = pg.evaluate("document.documentElement.scrollWidth")
                pg.screenshot(path=str(bron / "screenshots" / f"{letter}--{case}--{w}-light.png"), full_page=True)
                print(f"   {letter} light {w}px: achtergrond {bg}, scrollWidth {sw}")
                if sw > w or bg != "rgb(10, 10, 10)":
                    fout.append(f"{letter} {w}px: scroll {sw} of achtergrond {bg}")
                pg.close()
        br.close()
    print("== RESULTAAT:", "OK" if not fout else f"FOUT ({len(fout)})")
    for f in fout:
        print("   FOUT", f)
    return 1 if fout else 0


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "test":
        sys.exit(max(_test(n) for n in sys.argv[2:]))
    print(__doc__ or "gebruik: py -3.12 retour_extra.py test <mailnaam>")
