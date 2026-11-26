# Bouwbasis V4 voor de HÏ Grip-klantmails (26-11-2026, briefing ../_BRIEFING-V4.md).
# Mal: 06_Website_Agent/E-mail Marketing/orderbevestiging/optie-d-statusbalk.html, 1-op-1 dezelfde opbouw:
#   head met color-scheme light + bg-ink/bg-panel/keep-white/keep-volt ([data-ogsc]/[data-ogsb]) en dezelfde media queries,
#   body + buitentabel met background= + background-image (higrip-orderbev-achtergrond.jpg) en bgcolor #0A0A0A (bg-ink),
#   logo, titel (beeld), intro (beeld), statusbalk (beeld), hoofdknop (beeld + link),
#   bg-panel-kaarten met ALLEEN de dynamische gegevens als live tekst (keep-white),
#   notitie van Lars (beeld), USP-strip (3 beelden), footer V3 als beelden.
# Regel: alle VASTE tekst is een beeld; alleen tekst met Liquid blijft live (README, sectie V4).
# V1/V2/V3 (basis.py, basis_v2.py, footer_v3.py) blijven ongewijzigd; V4 gebruikt hun kleuren, URL's en componenten.
import json
from pathlib import Path

import basis as b
import basis_v2 as v2

OUTPUT = b.OUTPUT
CDN = v2.CDN
SITE, VERZENDBELEID, RETOURBELEID, IG, CONTACT = b.SITE, b.VERZENDBELEID, b.RETOURBELEID, b.IG, b.CONTACT
PANEL, LINE, MUTED, WHITE = b.PANEL, b.LINE, b.MUTED, b.WHITE

# Gedeelde V4-beelden (één keer gemaakt met gedeeld_v4.py): emails/_gedeeld/assets/higrip-mail-*.jpg + _teksten.json.
GEDEELD_V4 = OUTPUT / "_gedeeld" / "assets"
UPLOAD = OUTPUT / "_upload"
FOOTER_ICONEN = Path(__file__).resolve().parent / "footer_v3_assets"   # higrip-footer-*.png (V3, nog niet geüpload)

# Maten van de al geüploade orderbevestigingsbeelden (bron: optie-d-statusbalk.html). Nooit wijzigen of opnieuw maken.
ORDERBEV_MAAT = {"logo": (44, 36), "knop-bestelling": (280, 52), "usp-verzending": (110, 84), "usp-retour": (110, 84),
                 "usp-vragen": (110, 84)}


def _manifest(pad):
    return json.loads(pad.read_text(encoding="utf-8")) if pad.exists() else {}


def maat(bestand):
    """(w, h) van een V4-beeld uit het manifest van de eigen mail of van _gedeeld. Nooit maten met de hand."""
    if bestand.startswith("higrip-orderbev-"):
        return ORDERBEV_MAAT[bestand[len("higrip-orderbev-"):-4]]
    if bestand.startswith("higrip-mail-") or bestand.startswith("higrip-footer-"):
        m = _manifest(GEDEELD_V4 / "_teksten.json")
    else:
        mail = bestand[len("higrip-"):].split("-v4-")[0]
        m = _manifest(OUTPUT / mail / "assets" / "_teksten.json")
    r = m[bestand]
    return r["w"], r["h"]


def tekst(bestand):
    """Tekst in beeld (= alt) uit het manifest. Gedeelde orderbevestigingsbeelden: basis_v2.GEDEELD."""
    if bestand.startswith("higrip-orderbev-"):
        return v2.GEDEELD[bestand]["tekst"]
    if bestand.startswith("higrip-mail-") or bestand.startswith("higrip-footer-"):
        return _manifest(GEDEELD_V4 / "_teksten.json")[bestand]["tekst"]
    mail = bestand[len("higrip-"):].split("-v4-")[0]
    return _manifest(OUTPUT / mail / "assets" / "_teksten.json")[bestand]["tekst"]


def img(bestand, href=None, alt=None):
    """Beeld met breedte en hoogte uit het manifest en de alt = de tekst in beeld."""
    w, h = maat(bestand)
    return v2.beeld(CDN + bestand, w, h, alt if alt is not None else tekst(bestand), href)


def eigen(mail, naam):
    return "higrip-" + mail + "-v4-" + naam + ".jpg"


def gedeeld(naam):
    return "higrip-mail-" + naam + ".jpg"


def orderbev(naam):
    return "higrip-orderbev-" + naam + ".jpg"


# ---------- document (head = basis_v2.head_v2: zelfde CSS en media queries als de mal) ----------
CSS_V4 = ".h1{font-size:32px!important;line-height:36px!important;}"   # niet gebruikt in V4 (titel is beeld); staat in de mal


def document_v4(onderwerp, preheader_html, titel, rijen, prelude="", versie="", extra_css=""):
    """Zelfde opbouw als de mal. preheader_html = de VOLLEDIGE preheaderblokken uit FINAL-v3 (tekst ongewijzigd).
    extra_css: alleen voor mail-eigen media queries (bv. .codem bij kortingscode-verloopt), via CSS in mails/v4_<mail>.py."""
    html = v2.document_v2(onderwerp, "@@PRE@@", titel, rijen, prelude=prelude, versie=versie, extra_css=extra_css)
    html = html.replace("(V2), niet met de hand", "(V4), niet met de hand", 1)
    start = html.index('<div class="preheader"')
    eind = html.index("</div>\n", html.index("</div>\n", start) + 7) + 7
    return html[:start] + preheader_html + html[eind:]


# ---------- vaste delen ----------
def logo():
    return v2.rij(img(orderbev("logo"), SITE), "40px 40px 0")


def kop(titel_bestand, intro_html):
    """Titel en intro als beeld, zoals de mal (td padding 40px 48px 0, titel padding-top 12, intro padding-top 14).
    intro_html: img(...) of Liquid-keuze tussen beelden."""
    return ('<tr><td align="center" class="px" style="padding:40px 48px 0;">'
            '<div style="padding-top:12px;">' + img(titel_bestand) + '</div>'
            '<div style="padding-top:14px;">' + intro_html + '</div></td></tr>')


def status(bestand):
    return '<tr><td align="center" style="padding:30px 40px 0;" class="px">' + img(bestand) + '</td></tr>'


def knop(knop_html):
    """Hoofdknop als beeld met link (witte pill, nooit Volt). knop_html: img(..., href) of Liquid-keuze."""
    return '<tr><td align="center" style="padding:34px 40px 44px;">' + knop_html + '</td></tr>'


def kaart(inhoud, pad_boven="0", binnen="22px 28px 26px"):
    """bg-panel-kaart (vergrendel() zet bg-panel). Alleen dynamische gegevens, live en keep-white."""
    return v2.paneel(inhoud, pad_boven, binnen)


def blok(bestand, href=None, pad="28px 48px 0"):
    """Vaste uitleg (bv. 'Niet gevonden?') als beeld, 335 breed, gecentreerd zoals de notitie."""
    return v2.rij(img(bestand, href), pad)


def blok_keuze(liquid_if, bestand_ja, bestand_nee, href=None, pad="28px 48px 0"):
    return v2.rij("{%- if " + liquid_if + " -%}" + img(bestand_ja, href) + "{%- else -%}" + img(bestand_nee, href) + "{%- endif -%}", pad)


def notitie(bestand):
    """Persoonlijke notitie van Lars, aanklikbaar naar info@ (mal: padding 40px 48px 8px)."""
    return '<tr><td class="px" align="center" style="padding:40px 48px 8px;">' + img(bestand, "mailto:" + CONTACT) + '</td></tr>'


USP = {   # (bestand, link)
    "verzending": (orderbev("usp-verzending"), VERZENDBELEID),
    "retour": (orderbev("usp-retour"), RETOURBELEID),
    "vragen": (orderbev("usp-vragen"), "mailto:" + CONTACT),
    "status": (gedeeld("usp-status"), "{{ order_status_url }}"),
    "gratis": (gedeeld("usp-gratis"), VERZENDBELEID),
}


def usp_strip(keys, status_url="{{ order_status_url }}", pad="16px 24px 0"):
    """2 of 3 USP-beelden (110x84). Bij 2 krijgt elke cel 50% (zoals de A-strip van kortingscode-verloopt)."""
    items = []
    for k in keys:
        bestand, href = USP[k]
        if k == "status":
            href = status_url
        items.append((CDN + bestand, tekst(bestand), href))
    html = v2.usp_strip_v2(items, pad=pad)
    if len(items) == 2:
        html = html.replace('width="33%"', 'width="50%"').replace("width:33%", "width:50%").replace('width="34%"', 'width="50%"').replace("width:34%", "width:50%")
    return html


# ---------- footer V3 als beelden ----------
def _icoon(naam, alt, href):
    bestand = gedeeld("icoon-" + naam)
    im = img(bestand, alt=alt)
    if href:
        return '<a href="' + href + '" style="text-decoration:none;">' + im + '</a>'
    return '{%- comment -%} [CHECK: URL ' + alt + '] staat niet in de vault; link toevoegen zodra bekend. {%- endcomment -%}' + im


def footer(afmeld_url=None):
    """Footer V3 van Lars (../_referentie/footer-lars-2026-11-25.png) als beelden: iconen, contact, adres, afmelden, copyright.
    Zelfde maten als footer_v3.py (regel 29 px, icoon 14 px, boven 36, onder 40). afmeld_url: alleen een gedocumenteerde
    variabele; Shopify-transactiemails hebben die niet, dan is het beeld zonder link + [CHECK: afmeldlink]."""
    import footer_v3 as f3
    cellen = "".join('<td align="center" valign="middle" style="padding:0 0 0 ' + ("0" if i == 0 else "21px") + ';">' + _icoon(*ic) + '</td>'
                     for i, ic in enumerate(f3.ICONEN))
    afm = img(gedeeld("footer-afmelden"), afmeld_url) if afmeld_url else (
        '{% comment %} [CHECK: afmeldlink] Shopify-transactiemails hebben geen gedocumenteerde afmeldvariabele. {% endcomment %}'
        + img(gedeeld("footer-afmelden")))
    return ('<!-- FOOTER V3 -->\n<tr><td align="center" class="px" style="padding:36px 24px 40px;">'
            '<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr>' + cellen + '</tr></table>'
            '<div style="padding-top:11px;">' + img(gedeeld("footer-contact"), "mailto:" + CONTACT) + img(gedeeld("footer-adres"))
            + afm + img(gedeeld("footer-copyright")) + '</div>'
            '{%- comment -%} [CHECK: jaartal] footer-copyright is een beeld met 2026; in januari een nieuw beeld maken (gedeeld_v4.py). {%- endcomment -%}'
            '</td></tr>\n<!-- /FOOTER V3 -->')


# ---------- live gegevens in de kaart ----------
def aanhef(met_naam, zonder_naam, sub=""):
    return v2.aanhef(met_naam, zonder_naam, sub)


def artikelen(lus, item, aantal, kop="In dit pakket", thumb=56, groepen=True):
    """Artikelen zonder prijs (zending, retour, terugbetaling). Werkt zonder foto en zonder maat (Default Title)."""
    w = str(thumb)
    return ('<div style="padding-top:18px;">' + v2.label(kop) + '</div>'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;">'
            '{%- for ' + lus + ' -%}'
            '<tr><td style="padding:12px 0;border-top:1px solid ' + LINE + ';"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '{% if ' + item + '.image %}<td valign="middle" width="' + w + '" style="width:' + w + 'px;padding-right:14px;">'
            '<img class="thumb" src="{{ ' + item + '.image | img_url: \'160x160\' }}" width="' + w + '" height="' + w + '" alt="{{ ' + item + '.product.title | default: ' + item + '.title | escape }}" '
            'style="display:block;width:' + w + 'px;height:' + w + 'px;border-radius:12px;border:0;object-fit:cover;"></td>{% endif %}'
            '<td valign="middle"><div class="keep-white" style="font-size:15px;line-height:22px;font-weight:600;color:#FFFFFF;">{{ ' + item + '.product.title | default: ' + item + '.title }}</div>'
            '<div style="font-size:13px;line-height:20px;color:' + MUTED + ';">'
            '{%- unless ' + item + '.variant.title == blank or ' + item + '.variant.title == \'Default Title\' -%}Maat {{ ' + item + '.variant.title }} &middot; {% endunless -%}'
            'Aantal {{ ' + aantal + ' }}'
            + ('{%- if ' + item + '.groups.size > 0 -%}<br>Onderdeel van {{ ' + item + '.groups.first.display_title }}{%- endif -%}' if groepen else '')
            + '</div></td></tr></table></td></tr>{%- endfor -%}</table>')


def info(k, v):
    """Gegevensregel zoals 'Overzicht' in de mal: grijs label links, waarde wit."""
    return ('<tr><td valign="top" style="padding:3px 12px 3px 0;font-size:14px;line-height:22px;color:' + MUTED + ';white-space:nowrap;">' + k + '</td>'
            '<td style="padding:3px 0;font-size:14px;line-height:22px;color:#FFFFFF;" class="keep-white">' + v + '</td></tr>')


def info_tabel(rijen):
    return '<table role="presentation" class="ov" cellpadding="0" cellspacing="0" border="0" style="margin-top:14px;">' + "".join(rijen) + '</table>'
