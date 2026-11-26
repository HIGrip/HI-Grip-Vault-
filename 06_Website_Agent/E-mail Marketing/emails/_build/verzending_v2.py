# Gedeelde V2-onderdelen voor de groep verzending en levering (fase 2b V2, 25-11-2026):
# verzendbevestiging, verzendupdate, onderweg, bezorgd, bezorging-mislukt, afhaalklaar.
# Bouwt op basis_v2.py en verzending_extra.py (wijzigt die niet). Live tekst in de panelen is alleen wit en grijs.
# Gedeelde nieuwe beelden van de groep worden gemaakt door mails/v2_verzendbevestiging.py (knop-volgen, status);
# de andere mails verwijzen ernaar met v2.eigen("verzendbevestiging", ...). render_v2.py vindt ze in die assets-map.
import basis as b
import basis_v2 as v2
import verzending_extra as x

GROEP = "verzendbevestiging"           # mail die de gedeelde groepsbeelden maakt
KNOP_VOLGEN = "Volg je pakket"
KNOP_BESTELLING = "Bekijk je bestelling"   # gedeeld beeld higrip-orderbev-knop-bestelling.jpg (al in Shopify Bestanden)
STATUS_VERZONDEN = (["Bevestigd", "Verzonden", "Bezorgd"], 2, 2)   # labels, gedaan, huidig
STATUS_VERZONDEN_ALT = "Bevestigd en verzonden. Nog te gaan: bezorgd."
LINK_BESTELLING = (v2.gedeeld("link-bestelling"), 86, "Mijn bestelling", "{{ order_status_url }}")
FOOTER_LINKS = [v2.LINK_VERZENDING, v2.LINK_RETOUR, LINK_BESTELLING]
USP_STANDAARD = [(v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                 (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID),
                 (v2.gedeeld("usp-vragen"), "Vragen? info@higrip.nl", "mailto:" + v2.CONTACT)]


def groepsbeelden(g):
    """Alleen aanroepen vanuit v2_verzendbevestiging.BEELDEN: knop 'Volg je pakket' en de statusbalk 'verzonden'."""
    g.knop(KNOP_VOLGEN, naam="knop-volgen")
    g.status(*STATUS_VERZONDEN, naam="status")


def knop_tracking(conditie="heeft_tracking", href="{{ cta_url }}", pad="30px 40px 36px"):
    """Hoofd-CTA met twee takken: met tracking-URL 'Volg je pakket' (naar de vervoerder), zonder 'Bekijk je bestelling'
    (naar de bestelpagina). cta_url volgt dezelfde tak in de prelude. Eén knop per render."""
    volg = v2.beeld(v2.eigen(GROEP, "knop-volgen"), 280, 52, KNOP_VOLGEN, href)
    best = v2.beeld(v2.gedeeld("knop-bestelling"), 280, 52, KNOP_BESTELLING, href)
    return v2.rij("{% if " + conditie + " %}" + volg + "{% else %}" + best + "{% endif %}", pad)


def status_verzonden(pad="30px 40px 0"):
    return v2.rij(v2.beeld(v2.eigen(GROEP, "status"), 335, 60, STATUS_VERZONDEN_ALT), pad)


def ruimte(h=18, lijn=False):
    rand = "border-bottom:1px solid " + b.LINE + ";" if lijn else ""
    return '<div style="height:' + str(h) + 'px;line-height:' + str(h) + 'px;font-size:0;' + rand + '">&nbsp;</div>'


def info(kop, waarde):
    """Klein grijs label met witte live waarde (adres, bestelnummer, afhaalpunt)."""
    return (v2.label(kop) + '<div class="keep-white" style="font-size:15px;line-height:23px;color:#FFFFFF;padding-top:4px;">' + waarde + '</div>')


def twee(links, rechts):
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '<td valign="top" width="58%" style="width:58%;padding:16px 12px 0 0;">' + links + '</td>'
            '<td valign="top" width="42%" style="width:42%;padding:16px 0 0;">' + rechts + '</td></tr></table>')


def deel_v2():
    """Alleen bij een deelzending. Wit en grijs (geen Volt in een paneel)."""
    return ('{%- if deelzending -%}<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';padding-top:14px;">'
            '<strong class="keep-white" style="color:#FFFFFF;font-weight:600;">Deel van je bestelling.</strong> '
            'In dit pakket {% if fulfillment.item_count == 1 %}zit 1 artikel{% else %}zitten {{ fulfillment.item_count }} artikelen{% endif %} van de {{ item_count }}. '
            'Voor de rest krijg je een eigen mail.</div>{%- endif -%}')


ADRES_LIVE = ('{{ shipping_address.address1 }}{% if shipping_address.address2 != blank %} {{ shipping_address.address2 }}{% endif %}<br>'
              '{{ shipping_address.zip }} {{ shipping_address.city }}')
PAKKET_AANTAL = "{{ fulfillment.item_count }} {% if fulfillment.item_count == 1 %}artikel{% else %}artikelen{% endif %}"


def tekstbeeld(mail, naam, alt, href=None, pad="22px 40px 0"):
    """Los tekstbeeld (gemaakt met g.intro(regels, naam=...)) op de donkere basis, maat uit het manifest."""
    w, h = v2.maat(mail, naam)
    return v2.rij(v2.beeld(v2.eigen(mail, naam), w, h, alt, href), pad)


def kop_intro(mail, titel_alt, intro_alt, pad="36px 40px 0"):
    """Titel- en introbeeld onder elkaar, zoals in de verzendbevestiging. Maten uit het manifest."""
    tw_, th = v2.maat(mail, "titel")
    iw, ih = v2.maat(mail, "intro")
    return v2.rij('<div>' + v2.beeld(v2.eigen(mail, "titel"), tw_, th, titel_alt) + '</div>'
                  '<div style="padding-top:14px;">' + v2.beeld(v2.eigen(mail, "intro"), iw, ih, intro_alt) + '</div>', pad)


def status_eigen(mail, alt, pad="30px 40px 0"):
    return v2.rij(v2.beeld(v2.eigen(mail, "status"), 335, 60, alt), pad)


def notitie(mail, regels):
    _, h = v2.maat(mail, "notitie")
    return v2.notitie_v2(v2.eigen(mail, "notitie"), h, " ".join(regels) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip")


def footer(mail, voet_regels, links=None):
    _, h = v2.maat(mail, "voet")
    return v2.footer_v2(links or FOOTER_LINKS, v2.eigen(mail, "voet"), h,
                        "Ga door waar anderen stoppen. " + " ".join(voet_regels) + " © HÏ Grip")


def inhoud(label="In dit pakket", thumb=56, **kw):
    """Artikelen zonder prijs (verzending_extra.regels: werkt zonder foto en zonder maat)."""
    return v2.label(label) + ruimte(8) + x.regels(thumb=thumb, **kw)
