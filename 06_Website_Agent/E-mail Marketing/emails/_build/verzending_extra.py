# Extra componenten en test voor de groep verzending en levering (fase 2b, 24-11-2026):
# verzendbevestiging, verzendupdate, onderweg, bezorgd, bezorging-mislukt, afhaalklaar.
# Bouwt OP basis.py (wijzigt die niet). Stijl, kleuren, knop en footer komen uit basis.py.
# Variabelen: https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables
#   (Order, Fulfillment, Fulfillment_line_item, Prepared package, Delivery properties).
# Test: py -3.12 verzending_extra.py <mailnaam>   (na bouw.py en render.py)
import basis as b

# ---------- Liquid-prelude voor fulfillment-mails ----------
# Zelfde afleiding van is_pickup/is_local/is_shipping en voornaam als ORDER_PRELUDE, plus trackinggegevens.
# Geen orderbedragen nodig: deze mails tonen geen prijzen.
LEVER_PRELUDE = r"""{%- assign delivery_types = delivery_agreements | map: 'delivery_method_type' | uniq | join: ',' -%}
{%- assign is_pickup = false -%}{%- if delivery_types contains 'pick-up' -%}{%- assign is_pickup = true -%}{%- endif -%}
{%- assign is_local = false -%}{%- if delivery_types contains 'local' -%}{%- assign is_local = true -%}{%- endif -%}
{%- assign is_shipping = true -%}{%- if is_pickup or is_local -%}{%- assign is_shipping = false -%}{%- endif -%}
{%- assign voornaam = shipping_address.first_name | default: billing_address.first_name | default: customer.first_name | default: '' | strip -%}
"""
TRACK_PRELUDE = r"""{%- assign trk_bedrijf = fulfillment.tracking_company | default: '' | strip -%}
{%- assign trk_nummer = fulfillment.tracking_numbers | first | default: '' | strip -%}
{%- assign trk_url = fulfillment.tracking_urls | first | default: '' | strip -%}
{%- assign trk_aantal = fulfillment.tracking_numbers | size -%}
{%- assign heeft_tracking = false -%}{%- if trk_url != '' -%}{%- assign heeft_tracking = true -%}{%- endif -%}
{%- assign cta_url = order_status_url -%}{%- if heeft_tracking -%}{%- assign cta_url = trk_url -%}{%- endif -%}
{%- assign vervoerder = trk_bedrijf | default: 'de vervoerder' -%}
{%- assign deelzending = false -%}{%- if fulfillment.item_count < item_count -%}{%- assign deelzending = true -%}{%- endif -%}
"""
# Knoptekst volgt de tak: met tracking-URL naar de vervoerder, zonder naar de bestelstatuspagina.
CTA_LABEL = "{% if heeft_tracking %}Volg je pakket{% else %}Bekijk je bestelling{% endif %}"


def aanhef(klein, groot):
    """'Hoi Sanne, je pakket ...' of 'Je pakket ...' zonder naam. klein begint met kleine letter, groot met hoofdletter."""
    return b.voornaam_aanhef(na=", " + klein, zonder=groot)


def check_vlak(tekst):
    """Zichtbare open plek voor Team HÏ Grip: gestippeld kader met [CHECK: ...]. Blijft staan tot het feit bevestigd is."""
    return ('<div style="border:1px dashed ' + b.RING + ';border-radius:10px;padding:10px 12px;margin-top:10px;font-size:12px;line-height:18px;color:' + b.MUTED + ';">'
            '[CHECK: ' + tekst + ']</div>')


def regels(lus="fl in fulfillment.fulfillment_line_items", item="fl.line_item", aantal="fl.quantity", thumb=56):
    """Artikelen in deze zending of dit afhaalpakket, zonder prijzen. Werkt zonder afbeelding en zonder variant."""
    w = str(thumb)
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            '{%- for ' + lus + ' -%}'
            '<tr><td style="padding:12px 0;border-top:1px solid ' + b.LINE + ';">'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '{% if ' + item + '.image %}<td valign="middle" width="' + w + '" style="width:' + w + 'px;padding-right:14px;">'
            '<img class="thumb" src="{{ ' + item + '.image | img_url: \'160x160\' }}" width="' + w + '" height="' + w + '" alt="{{ ' + item + '.product.title | default: ' + item + '.title | escape }}" '
            'style="display:block;width:' + w + 'px;height:' + w + 'px;border-radius:12px;border:0;background-color:' + b.LINE + ';object-fit:cover;"></td>{% endif %}'
            '<td valign="middle" style="font-size:14px;line-height:21px;">'
            '<div class="keep-white" style="font-weight:600;color:' + b.WHITE + ';">{{ ' + item + '.product.title | default: ' + item + '.title }}</div>'
            '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';">'
            '{%- unless ' + item + '.variant.title == blank or ' + item + '.variant.title == \'Default Title\' -%}Maat {{ ' + item + '.variant.title }} &middot; {% endunless -%}'
            'Aantal {{ ' + aantal + ' }}'
            '{%- if ' + item + '.groups.size > 0 -%}<br>Onderdeel van {{ ' + item + '.groups.first.display_title }}{%- endif -%}'
            '</div></td></tr></table></td></tr>'
            '{%- endfor -%}</table>')


def tracking_regels(groot=False):
    """Vervoerder en elk trackingnummer (meerdere nummers = meerdere pakketten). Nummer is een link als er een URL is.
    Zonder nummer: korte uitleg. Gebruikt trk_* uit TRACK_PRELUDE."""
    gr, lh = ("22px", "30px") if groot else ("16px", "24px")
    return ('{%- if trk_nummer != \'\' -%}'
            '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';">{% if trk_bedrijf != \'\' %}{{ trk_bedrijf }}{% else %}Vervoerder{% endif %}'
            '{% if trk_aantal > 1 %} &middot; {{ trk_aantal }} pakketten{% endif %}</div>'
            '{%- for nr in fulfillment.tracking_numbers -%}{%- assign turl = fulfillment.tracking_urls[forloop.index0] | default: \'\' -%}'
            '<div class="keep-white" style="font-size:' + gr + ';line-height:' + lh + ';font-weight:700;color:' + b.WHITE + ';letter-spacing:.02em;word-break:break-all;padding-top:4px;">'
            '{%- if turl != \'\' -%}<a href="{{ turl }}" style="color:' + b.WHITE + ';text-decoration:underline;">{{ nr }}</a>{%- else -%}{{ nr }}{%- endif -%}</div>'
            '{%- endfor -%}'
            '{%- else -%}'
            '<div style="font-size:14px;line-height:22px;color:' + b.SOFT + ';">Er is nog geen trackingnummer. Komt er een bij, dan mailen we je die.</div>'
            '{%- endif -%}')


def deel_melding(pad="16px 40px 0", align="center"):
    """Alleen bij een deelzending: welk deel er nu komt en dat de rest een eigen mail krijgt."""
    return ('{%- if deelzending -%}' + b.tekst_rij('<span class="keep-volt" style="color:' + b.VOLT + ';font-weight:600;">Deel van je bestelling.</span> '
                                                 'In dit pakket {% if fulfillment.item_count == 1 %}zit 1 artikel{% else %}zitten {{ fulfillment.item_count }} artikelen{% endif %} van de {{ item_count }}. '
                                                 'Voor de rest krijg je een eigen verzendmail.', pad=pad, grootte=14, align=align) + '{%- endif -%}')


def vragen(pad="28px 40px 0", align="center", tekst="Vragen?"):
    return b.tekst_rij(tekst + ' Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE) + ' of antwoord op deze mail.',
                       pad=pad, grootte=14, align=align)


ADRES_KORT = '{{ shipping_address.address1 }}{% if shipping_address.address2 != blank %} {{ shipping_address.address2 }}{% endif %}, {{ shipping_address.zip }} {{ shipping_address.city }}'


# ---------- test (variabelen, CTA HTML + VML, links, dark mode, 1280, overflow, overzichtsbladen) ----------
EIGEN = {"maanden", "m_idx", "besteldatum", "leverdatum", "delivery_types", "is_pickup", "is_local", "is_shipping", "voornaam",
         "trk_bedrijf", "trk_nummer", "trk_url", "trk_aantal", "heeft_tracking", "cta_url", "vervoerder", "deelzending",
         "klaar_aantal", "order_aantal", "deelpakket", "fl", "pl", "li", "nr", "turl", "blank", "true", "false", "now", "forloop", "nil", "empty"}
FILTERS = {"if", "elsif", "else", "endif", "unless", "endunless", "for", "endfor", "in", "assign", "capture", "endcapture", "and", "or",
           "contains", "comment", "endcomment", "split", "map", "uniq", "join", "default", "strip", "plus", "minus", "append", "date",
           "money", "escape", "img_url", "first", "size", "times", "upcase", "index0"}


def _test(naam):
    import importlib
    import re
    import sys
    import urllib.request
    import importlib.util

    def laad(pad, alias):
        spec = importlib.util.spec_from_file_location(alias, pad)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    sys.path.insert(0, str(b.BUILD / "testdata"))
    td = laad(b.BUILD / "testdata" / f"{naam}.py", "td_" + naam.replace("-", "_"))
    mail = laad(b.BUILD / "mails" / f"{naam}.py", "mail_" + naam.replace("-", "_"))
    bron = b.OUTPUT / naam
    fout = []
    toegestaan = mail.TOEGESTAAN
    for letter in "ABC":
        s = (bron / f"{letter}.html").read_text(encoding="utf-8")
        s = re.sub(r"\{%-?\s*comment.*?endcomment\s*-?%\}", "", s, flags=re.S)
        gebruikt = set()
        for blok in re.findall(r"\{\{(.*?)\}\}|\{%(.*?)%\}", s, flags=re.S):
            code = re.sub(r"'[^']*'|\"[^\"]*\"", "", blok[0] or blok[1])
            code = code.split("|")[0] if blok[0] else code
            for w in re.findall(r"(?<![\w.])([a-z_][a-z_0-9]*)", code):
                if w not in FILTERS:
                    gebruikt.add(w)
        vreemd = gebruikt - toegestaan - EIGEN
        print(f"{letter}: Shopify-variabelen {sorted(gebruikt & toegestaan)}")
        if vreemd:
            fout.append(f"{letter}: niet-gedocumenteerde of onbekende namen {sorted(vreemd)}")
        for nodig in ('name="color-scheme" content="dark"', "[data-ogsc] .keep-white", "<!--[if mso]>", 'bgcolor="#0A0A0A"'):
            if nodig not in s:
                fout.append(f"{letter}: mist {nodig}")
    # CTA per case: verwachte URL (tracking of bestelstatus) of None (bewust geen knop)
    casus_urls = set()
    for d in td.CASES.values():
        casus_urls |= set(re.findall(r"https?://[^\s'\"]+", repr(d)))
    statisch = set()
    renders = sorted((b.BUILD / "render" / naam).glob("*.html"))
    for p in renders:
        h = p.read_text(encoding="utf-8")
        letter, case = p.stem.split("--")[:2]
        verwacht = td.CTA.get((letter, case), td.CTA.get(case))
        cta = [x or y for x, y in re.findall(r'<a [^>]*class="btn"[^>]*href="([^"]*)"|<a [^>]*href="([^"]*)"[^>]*class="btn"', h)]
        vml = re.findall(r'<v:roundrect[^>]*href="([^"]*)"', h)
        if verwacht is None:
            if cta or vml:
                fout.append(f"{p.name}: knop gevonden waar geen knop hoort")
        else:
            if len(cta) != 1 or cta[0] != verwacht:
                fout.append(f"{p.name}: HTML-CTA {cta} != {verwacht}")
            if len(vml) != 1 or vml[0] != verwacht:
                fout.append(f"{p.name}: VML-CTA {vml} != {verwacht}")
        for href in re.findall(r'href="([^"]*)"', h):
            if href.startswith("mailto:"):
                if href != "mailto:" + b.CONTACT:
                    fout.append(f"{p.name}: mailto {href}")
            elif href.startswith("https://"):
                if href not in casus_urls and not href.startswith("https://fonts."):
                    statisch.add(href)
            else:
                fout.append(f"{p.name}: vreemde href {href!r}")
    print(f"CTA HTML + VML gecontroleerd in {len(renders)} renders:", "OK" if not [f for f in fout if "CTA" in f or "knop" in f] else "FOUT")
    for u in sorted(statisch):
        try:
            code = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).status
        except Exception as e:  # noqa: BLE001
            code = getattr(e, "code", type(e).__name__)
        print(f"   link {code}  {u}")
        if code != 200:
            fout.append(f"link {u} gaf {code}")
    # visueel: licht systeemthema 390 + 1280 (eerste screenshotcase), overflow-meting op 390, overzichtsbladen
    from playwright.sync_api import sync_playwright
    from PIL import Image
    shot = bron / "screenshots"
    eerste = td.SCREENSHOTS[0]
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for p in renders:
            letter, case = p.stem.split("--")[:2]
            pg = br.new_page(viewport={"width": 390, "height": 900}, color_scheme="dark")
            pg.goto(p.as_uri(), wait_until="load")
            te_breed = pg.evaluate("[...document.querySelectorAll('body *')].filter(e=>!e.children.length && e.getBoundingClientRect().right>392 && e.offsetParent!==null).length")
            if te_breed:
                fout.append(f"{p.name}: {te_breed} element(en) breder dan 390 px")
            pg.close()
            if case != eerste:
                continue
            for w in (390, 1280):
                pg = br.new_page(viewport={"width": w, "height": 900}, color_scheme="light")
                pg.goto(p.as_uri(), wait_until="load")
                pg.wait_for_timeout(600)
                bg = pg.evaluate("getComputedStyle(document.querySelector('table')).backgroundColor")
                pg.screenshot(path=str(shot / f"{letter}--{case}--{w}-light.png"), full_page=True)
                print(f"   {letter} light {w}px: achtergrond {bg}")
                if bg != "rgb(10, 10, 10)":
                    fout.append(f"{letter} light {w}px: achtergrond {bg}")
                pg.close()
        br.close()
    for case in td.SCREENSHOTS:
        for w in (390, 800):
            beelden = [Image.open(shot / f"{l}--{case}--{w}.png") for l in "ABC"]
            schaal = 1 if w == 390 else 0.6
            beelden = [im.resize((int(im.width * schaal), int(im.height * schaal))) for im in beelden]
            H = max(im.height for im in beelden)
            blad = Image.new("RGB", (sum(im.width for im in beelden) + 40, H), (60, 60, 60))
            x = 0
            for im in beelden:
                blad.paste(im, (x, 0))
                x += im.width + 20
            blad.save(shot / f"_overzicht--{case}--{w}.png")
    print("== RESULTAAT:", "OK" if not fout else f"FOUT ({len(fout)})")
    for f in fout:
        print("   FOUT", f)
    return 1 if fout else 0


if __name__ == "__main__":
    import sys
    sys.exit(max(_test(n) for n in sys.argv[1:]))
