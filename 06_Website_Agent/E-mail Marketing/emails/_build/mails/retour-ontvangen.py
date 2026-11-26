# Retour ontvangen: het retourpakket is binnen bij HÏ Grip, de terugbetaling volgt.
# [CHECK] Shopify heeft hiervoor GEEN standaard klantmelding (Return approved, Return declined en Refund wel). Deze mail moet
# verstuurd worden door de tool die het retourpakket registreert (Sendcloud, MyParcel of Shopify Flow) [CHECK welke].
# Variabelen volgen het Shopify-retourmodel uit de retourmeldingen (order.name, order.order_status_url, return.line_items);
# bij een andere afzender moeten ze worden omgezet. Bouwen: py -3.12 bouw.py retour-ontvangen
import basis as b

NAAM = "retour-ontvangen"
REDEN = "Je ontvangt deze e-mail omdat we je retour voor bestelling {{ bestelling }} hebben ontvangen."
PRELUDE = ('{%- comment -%} HÏ Grip retour ontvangen, gebouwd met emails/_build. Feiten: 00_Brand_Core/Feiten & Actuele Staat.md. '
           '[CHECK] Afzender/trigger: geen standaard Shopify-melding. [CHECK] Termijn van de terugbetaling staat niet in Feiten: daarom geen termijn genoemd. '
           '[CHECK] Of HÏ Grip ook omruilen aanbiedt: niet in Feiten, daarom alleen terugbetaling. {%- endcomment -%}\n'
           "{%- assign voornaam = order.shipping_address.first_name | default: order.billing_address.first_name | default: customer.first_name | default: '' | strip -%}\n"
           "{%- assign bestelling = order.name -%}\n")

CTA_LABEL = "Bekijk je bestelling"


def _regels(thumb=48):
    w = str(thumb)
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            '{%- for line_item in return.line_items -%}'
            '<tr><td style="padding:12px 0;border-top:1px solid ' + b.LINE + ';"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '{% if line_item.image %}<td valign="top" width="' + w + '" style="width:' + w + 'px;padding-right:14px;">'
            '<img class="thumb" src="{{ line_item.image | img_url: \'160x160\' }}" width="' + w + '" height="' + w + '" alt="{{ line_item.title_without_variant | default: line_item.title | escape }}" '
            'style="display:block;width:' + w + 'px;height:' + w + 'px;border-radius:12px;border:0;background-color:' + b.LINE + ';"></td>{% endif %}'
            '<td valign="middle" style="font-size:14px;line-height:21px;">'
            '<div class="keep-white" style="font-weight:600;color:' + b.WHITE + ';">{{ line_item.title_without_variant | default: line_item.title }}</div>'
            '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';">'
            '{%- unless line_item.variant.title == blank or line_item.variant.title == \'Default Title\' -%}Maat {{ line_item.variant.title }} &middot; {% endunless -%}'
            'Aantal {{ line_item.quantity }}</div></td></tr></table></td></tr>'
            '{%- endfor -%}</table>')


def _vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Vragen over je retour? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE) + ' of antwoord op deze mail.',
                       pad=pad, grootte=14, align=align)


def versie_a():
    """A, veilig: bevestiging + statusbalk (aangemeld, ontvangen, terugbetaald) + artikelen + knop."""
    rijen = [
        b.logo_rij(),
        b.kop("Je retour is binnen",
              intro_html=b.voornaam_aanhef(na=", we hebben je retour voor bestelling {{ bestelling }} ontvangen. ",
                                           zonder="We hebben je retour voor bestelling {{ bestelling }} ontvangen. ")
              + "We controleren het pakket en zetten daarna je terugbetaling in gang.",
              meta_html="Retour &middot; Bestelling {{ bestelling }}"),
        b.statusbalk(["Aangemeld", "Ontvangen", "Terugbetaald"], gedaan=2, huidig=2),
        b.kaart(b.label("Ontvangen") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + _regels(56), pad_boven="32px"),
        b.tekst_rij("Is je terugbetaling gedaan? Dan krijg je daar een aparte mail van.", pad="24px 40px 0", grootte=14, align="center"),
        b.cta_rij("{{ order.order_status_url }}", CTA_LABEL, pad="28px 40px 8px"),
        _vragen(pad="16px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="We hebben je retour voor {{ order.name }} ontvangen",
                preheader="We controleren het pakket. Daarna zetten we je terugbetaling in gang.",
                titel="Retour {{ bestelling }} ontvangen | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: open lus sluiten (Zeigarnik). Eerst wat de klant niet meer hoeft te doen, dan wie wat doet."""
    lijn = b.tijdlijn([
        (True, "Pakket ontvangen", "Je retour voor bestelling {{ bestelling }} is bij ons binnen."),
        (False, "Wij controleren", "We kijken je retour na. Hier hoef je niets voor te doen."),
        (False, "Geld terug", "We betalen terug en sturen je daar een mail over."),
    ])
    rijen = [
        b.logo_rij(),
        b.kop("Binnen.<br>Jij bent klaar",
              intro_html=b.voornaam_aanhef(na=", je retour is bij ons binnen. ", zonder="Je retour is bij ons binnen. ")
              + "Je hoeft niets meer te doen: de rest regelen wij.",
              meta_html="Retour ontvangen &middot; Bestelling {{ bestelling }}"),
        b.kaart(lijn, pad_boven="32px", binnen="12px 24px"),
        b.kaart(b.label("Wat we ontvingen") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + _regels(48)),
        b.cta_rij("{{ order.order_status_url }}", CTA_LABEL, pad="32px 40px 8px"),
        _vragen(pad="16px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Retour {{ order.name }} is binnen. Jij bent klaar",
                preheader="Je hoeft niets meer te doen. Wij controleren en betalen terug.",
                titel="Retour {{ bestelling }} binnen | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: ontvangstbewijs. Links uitgelijnd, topbalk, één bon met artikelen en status, knop als laatste."""
    bon = ('<tr><td class="px" style="padding:28px 24px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + b.PANEL + '" '
           'style="background-color:' + b.PANEL + ';border-radius:18px;border-collapse:separate;border-top:4px solid ' + b.VOLT + ';"><tr><td class="px" style="padding:24px 28px 24px;">'
           + b.label("Ontvangstbewijs")
           + b.twee_kolommen([(b.info_blok("Bestelling", "{{ bestelling }}"), b.info_blok("Status", "Ontvangen, wordt gecontroleerd"))])
           + '<div style="height:18px;line-height:18px;font-size:0;">&nbsp;</div>'
           + '{%- for line_item in return.line_items -%}<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
           '<td style="padding:10px 0;border-top:1px solid ' + b.LINE + ';font-size:14px;line-height:21px;color:' + b.SOFT + ';">'
           '{{ line_item.title_without_variant | default: line_item.title }}'
           '{%- unless line_item.variant.title == blank or line_item.variant.title == \'Default Title\' -%}<span style="color:' + b.MUTED + ';">, maat {{ line_item.variant.title }}</span>{%- endunless -%}</td>'
           '<td align="right" class="keep-white" style="padding:10px 0 10px 12px;border-top:1px solid ' + b.LINE + ';font-size:14px;line-height:21px;font-weight:600;color:' + b.WHITE + ';white-space:nowrap;">{{ line_item.quantity }}x</td>'
           '</tr></table>{%- endfor -%}'
           '</td></tr></table></td></tr>')
    rijen = [
        b.topbalk("Bestelling {{ bestelling }}"),
        b.kop("Retour binnen",
              intro_html=b.voornaam_aanhef(na=", dit hebben we van je ontvangen. ", zonder="Dit hebben we van je ontvangen. ")
              + "Na de controle betalen we terug. Daarover krijg je een aparte mail.",
              align="left", pad="44px 40px 0", klasse="h1xl", grootte=48),
        bon,
        b.cta_rij("{{ order.order_status_url }}", CTA_LABEL, pad="28px 40px 8px", align="left"),
        _vragen(pad="16px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Ontvangen: je retour voor {{ order.name }}",
                preheader="Na de controle betalen we terug. Daarover krijg je een aparte mail.",
                titel="Ontvangstbewijs retour {{ bestelling }} | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
