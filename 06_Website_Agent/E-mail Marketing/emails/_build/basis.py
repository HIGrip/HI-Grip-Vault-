# Gedeelde bouwbasis voor alle HÏ Grip-klantmails (fase 1, 24-11-2026).
# Afgeleid van de referentie 06_Website_Agent/E-mail Marketing/orderbevestiging/optie-d-statusbalk.html,
# ZONDER de kapotte bgcolor-attribuut uit de statusbalk van die referentie.
# Regel: een mail gebruikt alleen deze componenten en constanten. Geen eigen kleuren, knoppen of footers;
# zo blijven alle mails familie. Uitleg: README.md in deze map.
from pathlib import Path

BUILD = Path(__file__).resolve().parent
OUTPUT = BUILD.parent  # .../E-mail Marketing/emails
LOGO_ASSETS = OUTPUT.parent / "orderbevestiging" / "assets"  # lokale kopie van het logo (alleen voor renders)

# ---------- vaste waarden (bron: Feiten & Actuele Staat, Logo & Kleurenpalet, referentie) ----------
SITE = "https://www.higrip.nl"
VERZENDBELEID = SITE + "/pages/verzendbeleid"
RETOURBELEID = SITE + "/pages/retourbeleid"
IG = "https://www.instagram.com/higrip.nl/"
CONTACT = "info@higrip.nl"  # [CHECK] staat niet in Feiten & Actuele Staat; komt uit de referentie
CDN = "https://cdn.shopify.com/s/files/1/0935/0918/9959/files/"
LOGO = CDN + "higrip-orderbev-logo-wit.png"  # [CHECK] gaf 404 op 24-11-2026: eerst uploaden naar Shopify > Content > Bestanden
FONT = "'Poppins',Arial,Helvetica,sans-serif"

BG = "#0A0A0A"      # donkere basis
PANEL = "#1A1A1A"   # kaarten (Carbon Black)
LINE = "#2C2C2E"    # scheidingslijnen
MUTED = "#909194"   # Titanium, alleen op zwart
SOFT = "#D6D6D9"    # zachte witte tekst in kaarten
RING = "#55565A"    # open stap in statusbalk
WHITE = "#FFFFFF"
INK = "#0A0A0A"
VOLT = "#CCFF00"    # enige accent; NOOIT als knopvulling

BASE_CSS = """body{margin:0;padding:0;width:100%!important;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%;}
table{border-collapse:collapse;mso-table-lspace:0;mso-table-rspace:0;}
img{border:0;outline:none;text-decoration:none;-ms-interpolation-mode:bicubic;}
a[x-apple-data-detectors]{color:inherit!important;text-decoration:none!important;}
.keep-white, [data-ogsc] .keep-white, [data-ogsb] .keep-white{color:#FFFFFF!important;}
.keep-volt, [data-ogsc] .keep-volt, [data-ogsb] .keep-volt{color:#CCFF00!important;}
:root{color-scheme:dark;supported-color-schemes:dark;}
@media only screen and (max-width:620px){
.wrap{width:100%!important;}
.px{padding-left:20px!important;padding-right:20px!important;}
.stack{display:block!important;width:100%!important;}
.h1{font-size:32px!important;line-height:36px!important;}
.h1xl{font-size:40px!important;line-height:42px!important;}
.btn{display:block!important;text-align:center!important;}
.hide-m{display:none!important;}
.thumb{width:56px!important;height:56px!important;}
.usp td{padding:16px 8px!important;}
.usp .big{font-size:18px!important;white-space:nowrap;}
.small-m{font-size:13px!important;line-height:20px!important;}
}
"""


def head(titel, extra_css=""):
    return ('<html lang="nl" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">\n'
            '<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<meta name="x-apple-disable-message-reformatting">\n'
            '<meta name="format-detection" content="telephone=no,address=no,email=no,date=no">\n'
            '<meta name="color-scheme" content="dark">\n<meta name="supported-color-schemes" content="dark">\n'
            '<title>' + titel + '</title>\n'
            '<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript>'
            '<style>body,table,td,a,div,span{font-family:Arial,Helvetica,sans-serif !important;}</style><![endif]-->\n'
            '<!--[if !mso]><!--><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;800&display=swap" rel="stylesheet"><!--<![endif]-->\n'
            '<style>\n' + BASE_CSS + extra_css + '\n</style>\n</head>\n')


def preheader(tekst):
    """Verborgen inboxregel. Het checkscript telt alleen de tekst in div.preheader (max 90)."""
    stijl = "display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:transparent;opacity:0;"
    return ('<div class="preheader" style="' + stijl + '">' + tekst + '</div>\n'
            '<div style="' + stijl + '">' + "&#847;&zwnj;&nbsp;" * 24 + '</div>\n')


def document(onderwerp, preheader_tekst, titel, rijen, prelude="", extra_css="", versie=""):
    """Volledige mail. Regel 2 en 3 zijn commentaar met onderwerp en versie (checkscript leest ONDERWERP)."""
    return ("<!DOCTYPE html>\n"
            "<!-- ONDERWERP: " + onderwerp + " -->\n"
            "<!-- VERSIE: " + versie + " | gebouwd met emails/_build, niet met de hand wijzigen -->\n"
            + prelude
            + head(titel, extra_css)
            + '<body style="margin:0;padding:0;background-color:' + BG + ';" bgcolor="' + BG + '">\n'
            + preheader(preheader_tekst)
            + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + BG + '" style="background-color:' + BG + ';">\n'
            '<tr><td align="center">\n'
            '<table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" class="wrap" style="width:600px;max-width:600px;font-family:' + FONT + ';">\n'
            + "\n".join(rijen) +
            '\n</table>\n</td></tr></table>\n</body>\n</html>\n')


# ---------- kop ----------
def logo_rij(pad="40px 40px 0"):
    return ('<tr><td align="center" style="padding:' + pad + ';"><a href="' + SITE + '"><img src="' + LOGO + '" width="44" height="40" alt="HÏ Grip" '
            'style="display:block;width:44px;height:40px;border:0;"></a></td></tr>')


def topbalk(rechts_html):
    """Logo links, korte tekst rechts (bv. bestelnummer). Alternatieve kop voor een ander skelet."""
    return ('<tr><td class="px" style="padding:32px 40px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '<td valign="middle" width="44" style="width:44px;"><a href="' + SITE + '"><img src="' + LOGO + '" width="36" height="33" alt="HÏ Grip" style="display:block;width:36px;height:33px;border:0;"></a></td>'
            '<td valign="middle" align="right" style="font-size:13px;line-height:20px;color:' + MUTED + ';">' + rechts_html + '</td>'
            '</tr></table></td></tr>')


def kop(titel_html, intro_html="", meta_html="", align="center", pad="40px 48px 0", klasse="h1", grootte=40):
    """Hero-tekst: metaregel, kop in hoofdletters met Volt-punt, intro. titel_html zonder slotpunt."""
    lh = grootte + 4
    uit = '<tr><td align="' + align + '" class="px" style="padding:' + pad + ';text-align:' + align + ';">'
    if meta_html:
        uit += '<div style="font-size:13px;line-height:20px;color:' + MUTED + ';">' + meta_html + '</div>'
    uit += ('<div class="' + klasse + ' keep-white" style="font-size:' + str(grootte) + 'px;line-height:' + str(lh) + 'px;font-weight:800;letter-spacing:.01em;'
            'text-transform:uppercase;color:' + WHITE + ';padding-top:10px;">' + titel_html + '<span class="keep-volt" style="color:' + VOLT + ';">.</span></div>')
    if intro_html:
        uit += ('<div style="font-size:16px;line-height:26px;color:' + MUTED + ';padding-top:14px;' + ('max-width:440px;margin:0 auto;' if align == "center" else '') + '">'
                + intro_html + '</div>')
    return uit + '</td></tr>'


def naam(liquid_var):
    """Voornaam wit en vet binnen grijze lopende tekst."""
    return '<strong class="keep-white" style="color:' + WHITE + ';font-weight:700;">' + liquid_var + '</strong>'


# ---------- statusbalk (VERVANGT de foute versie uit de referentie) ----------
def _stip(klaar, huidig):
    if klaar:
        return ('<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td width="24" height="24" align="center" valign="middle" '
                'bgcolor="' + VOLT + '" style="width:24px;height:24px;border-radius:12px;background-color:' + VOLT + ';font-size:14px;line-height:24px;'
                'font-weight:800;color:' + INK + ';">&#10003;</td></tr></table>')
    rand = VOLT if huidig else RING
    return ('<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td width="24" height="24" style="width:24px;height:24px;font-size:0;line-height:0;">'
            '<div style="width:20px;height:20px;border:2px solid ' + rand + ';border-radius:50%;font-size:0;line-height:0;">&nbsp;</div></td></tr></table>')


def _lijn(kleur):
    if not kleur:
        return '<td style="font-size:0;line-height:0;">&nbsp;</td>'
    return ('<td valign="middle" style="font-size:0;line-height:0;"><div style="height:2px;line-height:2px;font-size:0;background-color:' + kleur + ';">&nbsp;</div></td>')


def statusbalk(stappen, gedaan, huidig=None, pad="34px 40px 0", max_breedte=480):
    """stappen: labels links naar rechts. gedaan: aantal afgeronde stappen (Volt-vinkje).
    huidig: index van de stap die nu loopt (Volt-ring). Stip en label staan in dezelfde kolom, dus altijd uitgelijnd."""
    n = len(stappen)
    w = str(round(100 / n, 2)) + "%"
    cellen = []
    for i, s in enumerate(stappen):
        klaar = i < gedaan
        links = None if i == 0 else (VOLT if klaar else LINE)
        rechts = None if i == n - 1 else (VOLT if i + 1 < gedaan else LINE)
        kleur_label = VOLT if (klaar or huidig == i) else MUTED
        gewicht = "600" if (klaar or huidig == i) else "400"
        klasse = ' class="keep-volt"' if (klaar or huidig == i) else ''
        cellen.append('<td width="' + w + '" valign="top" align="center" style="width:' + w + ';">'
                      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                      + _lijn(links) + '<td width="24" style="width:24px;">' + _stip(klaar, huidig == i) + '</td>' + _lijn(rechts) +
                      '</tr></table><div' + klasse + ' style="padding-top:10px;font-size:13px;line-height:18px;font-weight:' + gewicht + ';color:' + kleur_label + ';text-align:center;">'
                      + s + '</div></td>')
    return ('<tr><td align="center" class="px" style="padding:' + pad + ';"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            'style="max-width:' + str(max_breedte) + 'px;"><tr>' + "".join(cellen) + '</tr></table></td></tr>')


def tijdlijn(stappen):
    """Verticale stappen in een kaart. stappen: lijst van (klaar: bool, titel_html, tekst_html)."""
    rijen = []
    for i, (klaar, titel, tekst) in enumerate(stappen):
        rand = '' if i == 0 else 'border-top:1px solid ' + LINE + ';'
        rijen.append('<tr><td valign="top" width="40" style="width:40px;padding:16px 0;' + rand + '">' + _stip(klaar, False).replace(' align="center"', '') + '</td>'
                     '<td valign="top" style="padding:16px 0 16px 4px;' + rand + '"><div class="keep-white" style="font-size:16px;line-height:24px;font-weight:600;color:' + WHITE + ';">'
                     + titel + '</div><div style="font-size:14px;line-height:22px;color:' + MUTED + ';padding-top:2px;">' + tekst + '</div></td></tr>')
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + "".join(rijen) + '</table>'


# ---------- knop ----------
def cta(href, label, breedte=260, variant="wit"):
    """Pill-knop met chevron + VML voor Outlook. variant 'wit' (wit op zwart) of 'zwart' (zwart op wit vlak). Nooit Volt."""
    if variant == "wit":
        bg, fg, rand_vml, rand_css = WHITE, INK, 'stroke="f"', ''
    elif variant == "zwart":
        bg, fg, rand_vml, rand_css = INK, WHITE, 'stroke="f"', ''
    else:
        raise ValueError("Alleen variant 'wit' of 'zwart': een Volt-gevulde knop is verboden")
    return ('<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="' + href + '" '
            'style="height:52px;v-text-anchor:middle;width:' + str(breedte) + 'px;" arcsize="50%" ' + rand_vml + ' fillcolor="' + bg + '"><w:anchorlock/>'
            '<center style="color:' + fg + ';font-family:Arial,sans-serif;font-size:15px;font-weight:bold;">' + label + ' &rsaquo;</center></v:roundrect><![endif]-->'
            '<!--[if !mso]><!--><a href="' + href + '" class="btn" style="display:inline-block;background-color:' + bg + ';color:' + fg + ';font-family:' + FONT + ';'
            'font-size:15px;line-height:20px;font-weight:600;text-decoration:none;border-radius:999px;padding:16px 30px;mso-hide:all;' + rand_css + '">'
            + label + '&nbsp;&nbsp;<span style="font-size:18px;line-height:20px;">&rsaquo;</span></a><!--<![endif]-->')


def cta_rij(href, label, breedte=260, pad="34px 40px 44px", align="center", variant="wit"):
    return '<tr><td align="' + align + '" class="px" style="padding:' + pad + ';">' + cta(href, label, breedte, variant) + '</td></tr>'


def tekstlink(href, tekst, kleur=MUTED):
    return '<a href="' + href + '" style="color:' + kleur + ';text-decoration:underline;">' + tekst + '</a>'


# ---------- kaarten en inhoud ----------
def kaart(inhoud, pad_boven="16px", binnen="24px 28px", bg=PANEL):
    return ('<tr><td class="px" style="padding:' + pad_boven + ' 24px 0;">'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + bg + '" style="background-color:' + bg + ';border-radius:18px;border-collapse:separate;">'
            '<tr><td class="px" style="padding:' + binnen + ';">' + inhoud + '</td></tr></table></td></tr>')


def label(t, align="left"):
    return ('<div style="font-size:11px;line-height:16px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:' + MUTED + ';text-align:' + align + ';">' + t + '</div>')


def tekst_rij(html, pad="24px 40px 0", grootte=16, kleur=MUTED, align="left"):
    return ('<tr><td class="px" align="' + align + '" style="padding:' + pad + ';font-size:' + str(grootte) + 'px;line-height:' + str(grootte + 10) + 'px;color:' + kleur + ';text-align:' + align + ';">'
            + html + '</td></tr>')


def info_blok(titel, inhoud):
    """Klein label met waarde eronder (adres, methode)."""
    return ('<div style="font-size:10px;line-height:14px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:' + MUTED + ';">' + titel + '</div>'
            '<div class="keep-white" style="font-size:13px;line-height:20px;color:' + SOFT + ';padding-top:4px;">' + inhoud + '</div>')


def twee_kolommen(paren):
    """paren: lijst van (links_html, rechts_html) rijen. Stapelt op mobiel niet (smalle info past naast elkaar)."""
    rijen = ""
    for l, r in paren:
        rijen += ('<tr><td width="50%" valign="top" style="width:50%;padding:14px 12px 0 0;">' + l + '</td>'
                  '<td width="50%" valign="top" style="width:50%;padding:14px 0 0 12px;">' + r + '</td></tr>')
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + rijen + '</table>'


def usp_strip(items, pad_boven="16px"):
    """items: lijst van (groot, klein, href of None). Alleen feiten uit Feiten & Actuele Staat."""
    cellen = []
    for i, (groot, klein, href) in enumerate(items):
        rand = '' if i == 0 else 'border-left:1px solid ' + LINE + ';'
        k = ('<a href="' + href + '" style="color:' + MUTED + ';text-decoration:underline;">' + klein + '</a>') if href else klein
        cellen.append('<td width="33%" valign="top" align="center" style="width:33%;padding:20px 12px;' + rand + '">'
                      '<div class="big keep-volt" style="font-size:26px;line-height:30px;font-weight:800;color:' + VOLT + ';">' + groot + '</div>'
                      '<div style="font-size:12px;line-height:18px;color:' + MUTED + ';padding-top:4px;">' + k + '</div></td>')
    return ('<tr><td class="px" style="padding:' + pad_boven + ' 24px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" class="usp" '
            'style="border-top:1px solid ' + LINE + ';border-bottom:1px solid ' + LINE + ';"><tr>' + "".join(cellen) + '</tr></table></td></tr>')


# ---------- footer ----------
def footer(reden, links=None, tagline=True, jaar_liquid='{{ "now" | date: "%Y" }}'):
    """reden: waarom je deze mail krijgt (verplicht, past bij de trigger). links: lijst (label, href); standaard Verzending en Retourneren."""
    if links is None:
        links = [("Verzending", VERZENDBELEID), ("Retourneren", RETOURBELEID)]
    sep = '<span style="color:' + LINE + ';">&nbsp;&nbsp;|&nbsp;&nbsp;</span>'
    rij1 = sep.join('<a href="' + h + '" style="color:' + MUTED + ';text-decoration:none;">' + l + '</a>' for l, h in links)
    punt = '<span style="color:' + MUTED + ';">&nbsp;&nbsp;&middot;&nbsp;&nbsp;</span>'
    rij2 = ('<a href="mailto:' + CONTACT + '" style="color:' + MUTED + ';text-decoration:none;">' + CONTACT + '</a>' + punt
            + '<a href="' + IG + '" style="color:' + MUTED + ';text-decoration:none;">Instagram</a>' + punt
            + '<a href="' + SITE + '" style="color:' + MUTED + ';text-decoration:none;">higrip.nl</a>'
            + '{%- comment -%} [CHECK] TikTok-link toevoegen zodra de URL in het feitenbestand staat. {%- endcomment -%}')
    slot = ("Ga door waar anderen stoppen.<br>" if tagline else "") + reden + "<br>&copy; " + jaar_liquid + " HÏ Grip"
    return ('<tr><td class="px" style="padding:40px 24px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid ' + LINE + ';">'
            '<tr><td align="center" style="padding:32px 16px 40px;font-family:' + FONT + ';">'
            '<img src="' + LOGO + '" width="32" height="29" alt="HÏ Grip" style="display:block;width:32px;height:29px;border:0;margin:0 auto;">'
            '<div style="padding-top:20px;font-size:12px;line-height:20px;">' + rij1 + '</div>'
            '<div style="padding-top:8px;font-size:12px;line-height:20px;">' + rij2 + '</div>'
            '<div style="padding-top:20px;font-size:11px;line-height:18px;color:' + MUTED + ';">' + slot + '</div>'
            '</td></tr></table></td></tr>')


# Gedeelde Liquid: Nederlandse datum (Shopify %B geeft Engels). Gebruik: DATUM_NL.replace("BRON", "created_at")
DATUM_NL = r"""{%- assign maanden = "januari,februari,maart,april,mei,juni,juli,augustus,september,oktober,november,december" | split: "," -%}
{%- assign m_idx = BRON | date: "%-m" | minus: 1 -%}
{%- capture besteldatum -%}{{ BRON | date: "%-d" }} {{ maanden[m_idx] }} {{ BRON | date: "%Y" }}{%- endcapture -%}
"""


# ---------- gedeelde Liquid en blokken voor ordermails (orderbevestiging, verzending, annulering, terugbetaling) ----------
# Alle variabelen staan op https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables
# (order-, line item-, discount-, delivery-eigenschappen) en https://shopify.dev/docs/api/liquid/objects/transaction.
ORDER_PRELUDE = DATUM_NL.replace("BRON", "created_at") + r"""{%- assign delivery_types = delivery_agreements | map: 'delivery_method_type' | uniq | join: ',' -%}
{%- assign is_pickup = false -%}{%- if delivery_types contains 'pick-up' -%}{%- assign is_pickup = true -%}{%- endif -%}
{%- assign is_local = false -%}{%- if delivery_types contains 'local' -%}{%- assign is_local = true -%}{%- endif -%}
{%- assign is_shipping = true -%}{%- if is_pickup or is_local -%}{%- assign is_shipping = false -%}{%- endif -%}
{%- assign voornaam = shipping_address.first_name | default: billing_address.first_name | default: customer.first_name | default: '' | strip -%}
{%- assign codes = '' -%}{%- for d in discount_applications -%}{%- if d.type == 'discount_code' -%}{%- if codes != '' -%}{%- assign codes = codes | append: ', ' -%}{%- endif -%}{%- assign codes = codes | append: d.title -%}{%- endif -%}{%- endfor -%}
{%- assign regels_totaal = 0 -%}{%- for line in subtotal_line_items -%}{%- assign regels_totaal = regels_totaal | plus: line.final_line_price -%}{%- endfor -%}
{%- assign orderkorting = regels_totaal | minus: subtotal_price -%}
{%- assign verzendbedrag = total_price | minus: subtotal_price -%}
{%- assign betaling = '' -%}{%- for t in transactions -%}{%- if betaling == '' -%}{%- if t.status == 'success' or t.status == 'pending' -%}{%- if t.kind == 'sale' or t.kind == 'authorization' or t.kind == 'capture' -%}{%- capture betaling -%}{{ t.gateway_display_name }}{% if t.payment_details.credit_card_last_four_digits and t.payment_details.credit_card_last_four_digits != '' %} eindigend op {{ t.payment_details.credit_card_last_four_digits }}{% endif %}{%- endcapture -%}{%- endif -%}{%- endif -%}{%- endif -%}{%- endfor -%}
"""
# Rekenregel (gecontroleerd in render.py): Subtotaal (som final_line_price, dus na packkorting) min Korting (orderkorting)
# plus Verzending (total_price min subtotal_price) is precies Totaal. Aanname: prijzen incl. btw (Feiten: consumentenprijzen
# incl. btw), dus btw zit al in subtotaal en wordt alleen als "incl." getoond.


def voornaam_aanhef(met="Hoi ", zonder="", na=", "):
    """'Hoi Sanne, ' of de tekst zonder naam als er geen voornaam is (voornaam is altijd een string, zie ORDER_PRELUDE)."""
    return '{% if voornaam != \'\' %}' + met + naam('{{ voornaam }}') + na + '{% else %}' + zonder + '{% endif %}'


def orderregels(thumb=64, toon_prijs=True):
    """Productregels. Werkt zonder afbeelding, zonder variant, met packkorting (doorgestreepte prijs) en met bundelgroep."""
    w = str(thumb)
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            '{%- for line in subtotal_line_items -%}'
            '<tr><td style="padding:14px 0;border-top:1px solid ' + LINE + ';">'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '{% if line.image %}<td valign="top" width="' + w + '" style="width:' + w + 'px;padding-right:14px;">'
            '<img class="thumb" src="{{ line.image | img_url: \'160x160\' }}" width="' + w + '" height="' + w + '" alt="{{ line.product.title | default: line.title | escape }}" '
            'style="display:block;width:' + w + 'px;height:' + w + 'px;border-radius:12px;border:0;background-color:' + LINE + ';object-fit:cover;"></td>{% endif %}'
            '<td valign="top" style="font-size:14px;line-height:21px;">'
            '<div class="keep-white" style="font-weight:600;color:' + WHITE + ';">{{ line.product.title | default: line.title }}</div>'
            '<div style="font-size:13px;line-height:20px;color:' + MUTED + ';">'
            '{%- unless line.variant.title == blank or line.variant.title == \'Default Title\' -%}Maat {{ line.variant.title }}<br>{%- endunless -%}'
            'Aantal {{ line.quantity }}'
            '{%- if line.groups.size > 0 -%}<br>Onderdeel van {{ line.groups.first.display_title }}{%- endif -%}'
            '{%- for a in line.discount_allocations -%}{%- if a.discount_application.target_selection != \'all\' -%}<br><span class="keep-volt" style="color:' + VOLT + ';">{{ a.discount_application.title }} (&minus;{{ a.amount | money }})</span>{%- endif -%}{%- endfor -%}'
            '</div></td>'
            + ('<td valign="top" align="right" style="font-size:14px;line-height:21px;white-space:nowrap;padding-left:12px;">'
               '{%- if line.original_line_price != line.final_line_price -%}<div style="font-size:12px;color:' + MUTED + ';text-decoration:line-through;">{{ line.original_line_price | money }}</div>{%- endif -%}'
               '<div class="keep-white" style="font-weight:600;color:' + WHITE + ';">{{ line.final_line_price | money }}</div></td>' if toon_prijs else '') +
            '</tr></table></td></tr>'
            '{%- endfor -%}</table>')


def _totaalregel(links, rechts, sterk=False):
    kl = WHITE if sterk else MUTED
    gr = "18px" if sterk else "14px"
    gw = "800" if sterk else "400"
    return ('<tr><td style="padding:5px 0;font-size:' + gr + ';line-height:24px;font-weight:' + gw + ';color:' + kl + ';"' + (' class="keep-white"' if sterk else '') + '>' + links + '</td>'
            '<td align="right" style="padding:5px 0;font-size:' + gr + ';line-height:24px;font-weight:' + gw + ';color:' + kl + ';white-space:nowrap;"' + (' class="keep-white"' if sterk else '') + '>' + rechts + '</td></tr>')


def totalen():
    """Subtotaal, korting (alleen bij orderkorting), verzending of afhalen (Gratis bij 0), totaal, btw-regel."""
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid ' + LINE + ';margin-top:4px;">'
            '<tr><td colspan="2" style="height:10px;font-size:0;line-height:0;">&nbsp;</td></tr>'
            + _totaalregel('Subtotaal', '{{ regels_totaal | money }}')
            + '{% if orderkorting > 0 %}' + _totaalregel('Korting{% if codes != \'\' %} ({{ codes }}){% endif %}', '&minus;{{ orderkorting | money }}') + '{% endif %}'
            + _totaalregel('{% if is_pickup %}Afhalen{% elsif is_local %}Lokale levering{% else %}Verzending{% endif %}',
                           '{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}')
            + '<tr><td colspan="2" style="height:6px;font-size:0;line-height:0;border-bottom:1px solid ' + LINE + ';">&nbsp;</td></tr>'
            '<tr><td colspan="2" style="height:6px;font-size:0;line-height:0;">&nbsp;</td></tr>'
            + _totaalregel('Totaal', '{{ total_price | money }}', sterk=True)
            + '{% if tax_price > 0 %}<tr><td colspan="2" align="right" style="font-size:12px;line-height:18px;color:' + MUTED + ';">incl. {{ tax_price | money }} btw</td></tr>{% endif %}'
            '</table>')


ADRES = ('{{ shipping_address.name }}<br>{{ shipping_address.address1 }}{% if shipping_address.address2 != blank %} {{ shipping_address.address2 }}{% endif %}<br>'
         '{{ shipping_address.zip }} {{ shipping_address.city }}{% if shipping_address.country != "Nederland" and shipping_address.country != "Netherlands" %}<br>{{ shipping_address.country }}{% endif %}')
FACTUURADRES = ('{%- if billing_address == blank or billing_address.address1 == shipping_address.address1 and billing_address.zip == shipping_address.zip -%}Gelijk aan bezorgadres{%- else -%}'
                '{{ billing_address.name }}<br>{{ billing_address.address1 }}<br>{{ billing_address.zip }} {{ billing_address.city }}{%- endif -%}')
BEZORGING_LABEL = '{% if is_pickup %}Afhalen{% elsif is_local %}Lokale levering{% else %}Bezorgadres{% endif %}'
BEZORGING_WAARDE = ('{%- if is_pickup -%}{{ shipping_method.title }}{%- else -%}' + ADRES + '{%- endif -%}'
                    '{%- if is_local and delivery_instructions != blank -%}<br>{{ delivery_instructions }}{%- endif -%}')
BETAALMETHODE = '{%- if betaling != "" -%}{{ betaling }}{%- else -%}Zie je bestelling{%- endif -%}'
