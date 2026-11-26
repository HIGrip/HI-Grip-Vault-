# Bouwbasis V2 voor de HÏ Grip-klantmails (25-11-2026). Familie van de nieuwe gouden standaard
# 06_Website_Agent/E-mail Marketing/orderbevestiging/optie-d-statusbalk.html (bouwer: orderbevestiging/_build/bouw_d.py).
# Verschil met basis.py (V1): color-scheme light met een vaste donkere basis en achtergrondafbeelding, alles wat vast is
# als jpg (koppen, intro, statusbalk, knop, notitie, USP's, footerlinks, voet) met een volledige alt, en alleen
# dynamische gegevens (naam, bedragen, artikelen, adressen) als live tekst in de panelen. Panelen: alleen wit en grijs.
# Uitleg en regels: README.md, sectie V2. Tekstbeelden maak je met beelden_v2.py, nooit met de hand.
import re

import basis as b

OUTPUT = b.OUTPUT
SITE, VERZENDBELEID, RETOURBELEID, IG, CONTACT, FONT = b.SITE, b.VERZENDBELEID, b.RETOURBELEID, b.IG, b.CONTACT, b.FONT
BG, PANEL, LINE, MUTED, SOFT, WHITE, VOLT = b.BG, b.PANEL, b.LINE, b.MUTED, b.SOFT, b.WHITE, b.VOLT

# Zelfde map op de Shopify-CDN als de orderbevestiging (bron: bouw_d.py). Nieuwe beelden komen hier pas na upload door een mens.
CDN = "https://cdn.shopify.com/s/files/1/0935/0918/9959/files/"
GEDEELD_MAP = OUTPUT.parent / "orderbevestiging" / "assets"   # bronbestanden van de al geüploade higrip-orderbev-*.jpg

# Gedeelde beelden van de orderbevestiging (staan al in Shopify Bestanden, README orderbevestiging). Tekst in beeld,
# overgenomen uit orderbevestiging/_build/beelden_d.py. check.py vergelijkt de alt hiermee.
GEDEELD = {
    "higrip-orderbev-achtergrond.jpg": {"soort": "achtergrond", "tekst": ""},
    "higrip-orderbev-logo.jpg": {"soort": "logo", "tekst": "HÏ Grip"},
    "higrip-orderbev-usp-verzending.jpg": {"soort": "tekst", "tekst": "1 werkdag verzonden"},
    "higrip-orderbev-usp-retour.jpg": {"soort": "tekst", "tekst": "30 dagen retour"},
    "higrip-orderbev-usp-vragen.jpg": {"soort": "tekst", "tekst": "Vragen? info@higrip.nl"},
    "higrip-orderbev-link-verzending.jpg": {"soort": "tekst", "tekst": "Verzending"},
    "higrip-orderbev-link-retour.jpg": {"soort": "tekst", "tekst": "Retourneren"},
    "higrip-orderbev-link-bestelling.jpg": {"soort": "tekst", "tekst": "Mijn bestelling"},
    "higrip-orderbev-link-mail.jpg": {"soort": "tekst", "tekst": "info@higrip.nl"},
    "higrip-orderbev-link-instagram.jpg": {"soort": "tekst", "tekst": "Instagram"},
    "higrip-orderbev-link-site.jpg": {"soort": "tekst", "tekst": "higrip.nl"},
    "higrip-orderbev-knop-instagram.jpg": {"soort": "tekst", "tekst": "Volg ons op Instagram"},
    "higrip-orderbev-titel.jpg": {"soort": "tekst", "tekst": "JE BESTELLING IS BEVESTIGD."},
    "higrip-orderbev-intro-verzending.jpg": {"soort": "tekst", "tekst": "Je bestelling is rond. Binnen 1 werkdag gaat hij de deur uit."},
    "higrip-orderbev-intro-afhalen.jpg": {"soort": "tekst", "tekst": "Je bestelling is rond. Je koos voor afhalen."},
    "higrip-orderbev-intro-lokaal.jpg": {"soort": "tekst", "tekst": "Je bestelling is rond. Je koos voor lokale levering."},
    "higrip-orderbev-status-verzending.jpg": {"soort": "tekst", "tekst": "Bevestigd Verzonden Bezorgd"},
    "higrip-orderbev-status-afhalen.jpg": {"soort": "tekst", "tekst": "Bevestigd Klaar Opgehaald"},
    "higrip-orderbev-status-lokaal.jpg": {"soort": "tekst", "tekst": "Bevestigd Onderweg Bezorgd"},
    "higrip-orderbev-knop-bestelling.jpg": {"soort": "tekst", "tekst": "Bekijk je bestelling"},
    "higrip-orderbev-notitie.jpg": {"soort": "tekst", "tekst": "Fijn dat je voor HÏ Grip kiest. Vraag over je maat of je bestelling? Mail ons op info@higrip.nl, dan helpen we je verder. Vriendelijke groet, Lars Cretz Co-founder HÏ Grip"},
    "higrip-orderbev-voet.jpg": {"soort": "tekst", "tekst": "Ga door waar anderen stoppen. Je ontvangt deze e-mail omdat je een bestelling plaatste op higrip.nl. © HÏ Grip"},
}


def gedeeld(naam):
    """URL van een gedeeld orderbevestigingsbeeld, bv. gedeeld('logo')."""
    return CDN + "higrip-orderbev-" + naam + ".jpg"


def eigen(mail, naam):
    """URL van een nieuw beeld van deze mail: higrip-<mail>-<naam>.jpg. [CHECK: uploaden naar Shopify Files] tot een mens het uploadt."""
    return CDN + "higrip-" + mail + "-" + naam + ".jpg"


ACHTERGROND = gedeeld("achtergrond")


# ---------- document ----------
CSS_V2 = """:root{color-scheme:light;supported-color-schemes:light;}
body{margin:0;padding:0;width:100%!important;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;background-color:#0A0A0A;}
table{border-collapse:collapse;mso-table-lspace:0;mso-table-rspace:0;}
img{border:0;outline:none;text-decoration:none;-ms-interpolation-mode:bicubic;}
a[x-apple-data-detectors]{color:inherit!important;text-decoration:none!important;}
.bg-ink, [data-ogsc] .bg-ink, [data-ogsb] .bg-ink{background-color:#0A0A0A!important;}
.bg-panel, [data-ogsc] .bg-panel, [data-ogsb] .bg-panel{background-color:#1A1A1A!important;}
.keep-white, [data-ogsc] .keep-white, [data-ogsb] .keep-white{color:#FFFFFF!important;}
.keep-volt, [data-ogsc] .keep-volt, [data-ogsb] .keep-volt{color:#CCFF00!important;}
@media only screen and (max-width:620px){
.wrap{width:100%!important;}
.px{padding-left:20px!important;padding-right:20px!important;}
.thumb{width:56px!important;height:56px!important;}
.ov td{font-size:13px!important;line-height:20px!important;}
}
"""


def head_v2(titel, extra_css=""):
    return ('<html lang="nl" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">\n'
            '<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<meta name="x-apple-disable-message-reformatting">\n'
            '<meta name="format-detection" content="telephone=no,address=no,email=no,date=no">\n'
            '<meta name="color-scheme" content="light">\n<meta name="supported-color-schemes" content="light">\n'
            '<title>' + titel + '</title>\n'
            '<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript>'
            '<style>body,table,td,a,div,span{font-family:Arial,Helvetica,sans-serif !important;}</style><![endif]-->\n'
            '<!--[if !mso]><!--><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;800&display=swap" rel="stylesheet"><!--<![endif]-->\n'
            '<style>\n' + CSS_V2 + extra_css + '\n</style>\n</head>\n')


def vergrendel(html):
    """Zelfde dark-mode-opzet als bouw_d.py: elke tabel/cel met bgcolor #0A0A0A of #1A1A1A krijgt klasse bg-ink of bg-panel."""
    for kleur, klas in (("#0A0A0A", "bg-ink"), ("#1A1A1A", "bg-panel")):
        html = re.sub(r'(<(?:table|td)[^>]*bgcolor="' + kleur + r'"[^>]*?)( class="([^"]*)")?(\s*style=)',
                      lambda m: m.group(1) + ' class="' + ((m.group(3) + " ") if m.group(3) else "") + klas + '"' + m.group(4), html)
    return html


def document_v2(onderwerp, preheader_tekst, titel, rijen, prelude="", extra_css="", versie=""):
    """Volledige V2-mail. Regel 2 = ONDERWERP (check.py), regel 3 = VERSIE. Achtergrondafbeelding op body en buitenste tabel."""
    html = ("<!DOCTYPE html>\n"
            "<!-- ONDERWERP: " + onderwerp + " -->\n"
            "<!-- VERSIE: " + versie + " | gebouwd met emails/_build (V2), niet met de hand wijzigen -->\n"
            + prelude
            + head_v2(titel, extra_css)
            + '<body style="margin:0;padding:0;background-color:' + BG + ';background-image:url(' + ACHTERGROND + ');" bgcolor="' + BG + '">\n'
            + b.preheader(preheader_tekst)
            + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" background="' + ACHTERGROND + '" bgcolor="' + BG + '" '
              'style="background-color:' + BG + ';background-image:url(' + ACHTERGROND + ');background-repeat:repeat;">\n'
            '<tr><td align="center">\n'
            '<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" class="wrap" style="width:600px;max-width:600px;font-family:' + FONT + ';">\n'
            + "\n".join(rijen) +
            '\n</table>\n</td></tr></table>\n</body>\n</html>\n')
    return vergrendel(html)


# ---------- beelden ----------
def beeld(src, w, h, alt, href=None, extra="", klasse=""):
    """Afbeelding met vaste breedte die op mobiel meeschaalt. alt = de VOLLEDIGE tekst in beeld (check.py vergelijkt)."""
    img = ('<img src="' + src + '" width="' + str(w) + '" height="' + str(h) + '" alt="' + alt + '"' + (' class="' + klasse + '"' if klasse else '')
           + ' style="display:block;width:' + str(w) + 'px;max-width:100%;height:auto;border:0;margin:0 auto;' + extra + '">')
    return ('<a href="' + href + '" style="text-decoration:none;">' + img + '</a>') if href else img


def rij(inhoud, pad="0 40px", align="center"):
    return '<tr><td align="' + align + '" class="px" style="padding:' + pad + ';">' + inhoud + '</td></tr>'


def logo_v2(pad="40px 40px 0"):
    return rij(beeld(gedeeld("logo"), 44, 36, "HÏ Grip", SITE), pad)


def knop_v2(src, w, alt, href, pad="34px 40px 44px", h=52):
    """De hoofd-CTA is een beeld (witte pill met chevron, nooit Volt-gevuld), zoals in optie D. Eén per mail."""
    return rij(beeld(src, w, h, alt, href), pad)


# ---------- panelen (live tekst, alleen wit en grijs, geen Volt) ----------
def paneel(inhoud, pad_boven="0", binnen="22px 28px 26px"):
    return ('<tr><td class="px" style="padding:' + pad_boven + ' 24px 0;">'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + PANEL + '" style="background-color:' + PANEL + ';border-radius:18px;border-collapse:separate;">'
            '<tr><td class="px" style="padding:' + binnen + ';">' + inhoud + '</td></tr></table></td></tr>')


def label(t, align="left"):
    return ('<div style="font-size:11px;line-height:16px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:' + MUTED + ';text-align:' + align + ';">' + t + '</div>')


def aanhef(met_naam, zonder_naam, sub=""):
    """Kop van een paneel: 'Hoi <b>naam</b>, ...' of de tekst zonder naam; sub = grijze regel eronder. voornaam is altijd een string."""
    return ('<div class="keep-white" style="font-size:16px;line-height:24px;color:#FFFFFF;">{% if voornaam != \'\' %}Hoi <strong style="font-weight:700;">{{ voornaam }}</strong>, '
            + met_naam + '{% else %}' + zonder_naam + '{% endif %}</div>'
            + ('<div style="font-size:13px;line-height:20px;color:' + MUTED + ';">' + sub + '</div>' if sub else ''))


def regels_v2(lus="{%- for line in subtotal_line_items -%}", thumb=72):
    """Artikelen zoals optie D: foto 72 px (56 op mobiel), titel wit, maat en aantal grijs, prijs rechts met doorgestreepte prijs.
    Werkt zonder foto en zonder maat (Default Title). Kortingsregels per artikel staan NIET in Volt (paneel = wit en grijs)."""
    w = str(thumb)
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            '<tr><td style="padding-bottom:12px;">' + label("Artikelen") + '</td><td width="90" style="width:90px;padding-bottom:12px;">' + label("Prijs", "right") + '</td></tr>'
            + lus +
            '<tr><td valign="middle" style="padding:16px 0;border-top:1px solid ' + LINE + ';">'
            '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            '{% if line.image %}<td valign="middle" width="' + w + '" style="width:' + w + 'px;padding-right:16px;"><img class="thumb" src="{{ line.image | img_url: \'160x160\' }}" width="' + w + '" height="' + w + '" '
            'alt="{{ line.product.title | default: line.title | escape }}" style="display:block;width:' + w + 'px;height:' + w + 'px;border-radius:12px;border:0;object-fit:cover;"></td>{% endif %}'
            '<td valign="middle"><div class="keep-white" style="font-size:15px;line-height:22px;font-weight:600;color:#FFFFFF;">{{ line.product.title | default: line.title }}</div>'
            '<div style="font-size:13px;line-height:20px;color:' + MUTED + ';">'
            '{%- unless line.variant.title == blank or line.variant.title == \'Default Title\' -%}Maat {{ line.variant.title }} &middot; {% endunless -%}Aantal {{ line.quantity }}'
            '{%- if line.groups.size > 0 -%}<br>Onderdeel van {{ line.groups.first.display_title }}{%- endif -%}</div></td>'
            '</tr></table></td>'
            '<td valign="middle" align="right" width="90" style="width:90px;padding:16px 0;border-top:1px solid ' + LINE + ';">'
            '{%- if line.original_line_price != line.final_line_price -%}<div style="font-size:13px;line-height:20px;color:' + MUTED + ';text-decoration:line-through;">{{ line.original_line_price | money }}</div>{%- endif -%}'
            '<div class="keep-white" style="font-size:15px;line-height:22px;font-weight:600;color:#FFFFFF;white-space:nowrap;">{{ line.final_line_price | money }}</div></td></tr>'
            '{%- endfor -%}</table>')


def totaalrij(k, v):
    return ('<tr><td align="right" style="padding:4px 16px 4px 0;font-size:14px;line-height:22px;color:' + MUTED + ';">' + k +
            '</td><td align="right" width="110" style="width:110px;padding:4px 0;font-size:14px;line-height:22px;color:#FFFFFF;white-space:nowrap;" class="keep-white">' + v + '</td></tr>')


def totalen_v2(rijen, totaal_liquid="{{ total_price | money }}", onder=""):
    """rijen: lijst van totaalrij(...) (Liquid-if eromheen mag). Daarna de lijn, 'Totaal' groot en wit, en optioneel een grijze regel."""
    return ('<div style="border-top:1px solid ' + LINE + ';padding-top:14px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            + "".join(rijen)
            + '<tr><td colspan="2" style="padding-top:10px;border-bottom:1px solid ' + LINE + ';font-size:0;line-height:0;">&nbsp;</td></tr>'
            '<tr><td align="right" style="padding:14px 16px 0 0;font-size:16px;line-height:24px;font-weight:600;color:#FFFFFF;" class="keep-white">Totaal</td>'
            '<td align="right" style="padding:14px 0 0;font-size:28px;line-height:32px;font-weight:800;color:#FFFFFF;white-space:nowrap;" class="keep-white">' + totaal_liquid + '</td></tr>'
            + ('<tr><td colspan="2" align="right" style="padding:8px 0 0;font-size:13px;line-height:20px;color:' + MUTED + ';">' + onder + '</td></tr>' if onder else '')
            + '</table></div>')


# ---------- vaste onderdelen (beelden) ----------
def notitie_v2(src, h, alt, pad="40px 48px 8px"):
    """Persoonlijke notitie van Lars Cretz (co-founder) als beeld, aanklikbaar naar info@. Tekst per mail in beelden_v2.notitie()."""
    return rij(beeld(src, 335, h, alt, "mailto:" + CONTACT), pad)


def usp_strip_v2(items, pad="16px 24px 0"):
    """items: drie (src, alt, href). Volt zit in het beeld; alleen feiten uit Feiten & Actuele Staat."""
    cellen = ""
    for i, (src, alt, href) in enumerate(items):
        rand = "" if i == 0 else "border-left:1px solid " + LINE + ";"
        bw = "34%" if i == 1 else "33%"
        cellen += '<td width="' + bw + '" align="center" style="width:' + bw + ';' + rand + '">' + beeld(src, 110, 84, alt, href) + '</td>'
    return ('<tr><td class="px" style="padding:' + pad + ';"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            'style="border-top:1px solid ' + LINE + ';border-bottom:1px solid ' + LINE + ';"><tr>' + cellen + '</tr></table></td></tr>')


def _linkrij(links, marge):
    cellen = "".join('<td style="padding:0 7px;">' + beeld(src, w, 20, alt, href) + '</td>' for src, w, alt, href in links)
    return '<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:' + marge + ';"><tr>' + cellen + '</tr></table>'


# Tweede footerrij is in elke mail gelijk (gedeelde beelden, breedtes uit bouw_d.py).
LINKS_CONTACT = [(gedeeld("link-mail"), 84, "info@higrip.nl", "mailto:" + CONTACT),
                 (gedeeld("link-instagram"), 65, "Instagram", IG),
                 (gedeeld("link-site"), 49, "higrip.nl", SITE)]
LINK_VERZENDING = (gedeeld("link-verzending"), 69, "Verzending", VERZENDBELEID)
LINK_RETOUR = (gedeeld("link-retour"), 77, "Retourneren", RETOURBELEID)


def footer_v2(links_boven, voet_src, voet_h, voet_alt):
    """links_boven: lijst (src, breedte, alt, href), bv. [LINK_VERZENDING, LINK_RETOUR, (eigen(mail,'link-afmelden'), 66, 'Afmelden', '{{ afmeld_url }}')].
    Voet = beeld met 'Ga door waar anderen stoppen.', de reden van de mail en '© HÏ Grip' (beelden_v2.voet)."""
    return ('<tr><td class="px" style="padding:40px 24px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid ' + LINE + ';">'
            '<tr><td align="center" style="padding:32px 16px 40px;font-family:' + FONT + ';">'
            + _linkrij(links_boven, "0 auto") + _linkrij(LINKS_CONTACT, "8px auto 0")
            + '{%- comment -%} [CHECK] TikTok-link toevoegen zodra de URL in het feitenbestand staat. {%- endcomment -%}'
            '<div style="padding-top:20px;">' + beeld(voet_src, 335, voet_h, voet_alt) + '</div>'
            '</td></tr></table></td></tr>')


def maat(mail, naam):
    """(breedte, hoogte) van higrip-<mail>-<naam>.jpg uit het manifest van beelden_v2.py. Nooit maten met de hand overtypen."""
    import json
    m = json.loads((OUTPUT / mail / "assets" / "_teksten.json").read_text(encoding="utf-8"))
    r = m["higrip-" + mail + "-" + naam + ".jpg"]
    return r["w"], r["h"]
