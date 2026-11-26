# Retourlabel (Shopify > Instellingen > Meldingen > Klantmeldingen > Retouren > Retour goedgekeurd / Return approved).
# Drie versies op de gedeelde basis. Bouwen: py -3.12 bouw.py retourlabel
# Variabelen: help.shopify.com/en/manual/fulfillment/setup/notifications/exchange-notifications/return-approved
# (return.deliveries, return_delivery_first.return_label.public_file_url, carrier_name, tracking_number, order.order_status_url)
# en de standaard Shopify-template Return approved (return.line_items, line_item.title_without_variant, variant.title, quantity, image).
import basis as b

NAAM = "retourlabel"
REDEN = "Je ontvangt deze e-mail omdat je een retour hebt aangemeld voor bestelling {{ bestelling }} op higrip.nl."
PRELUDE = ('{%- comment -%} HÏ Grip retourlabel (Return approved), gebouwd met emails/_build. Feiten: 00_Brand_Core/Feiten & Actuele Staat.md. '
           '[CHECK] Shopify-retourlabels bestaan alleen in de VS en Canada: HÏ Grip moet bij het goedkeuren zelf een label uploaden (MyParcel of Sendcloud). '
           '[CHECK] Wie de retourkosten betaalt en hoe lang het label geldig is staat niet in Feiten; daarom niet genoemd. {%- endcomment -%}\n'
           "{%- assign return_delivery_first = return.deliveries | first -%}\n"
           "{%- assign labelurl = return_delivery_first.return_label.public_file_url | default: '' -%}\n"
           "{%- assign heeft_label = false -%}{%- if labelurl != '' -%}{%- assign heeft_label = true -%}{%- endif -%}\n"
           "{%- assign vervoerder = return_delivery_first.carrier_name | default: '' -%}\n"
           "{%- assign trackcode = return_delivery_first.tracking_number | default: '' -%}\n"
           "{%- assign voornaam = order.shipping_address.first_name | default: order.billing_address.first_name | default: customer.first_name | default: '' | strip -%}\n"
           "{%- assign bestelling = order.name -%}\n"
           "{%- if heeft_label -%}{%- assign cta_url = labelurl -%}{%- else -%}{%- assign cta_url = order.order_status_url -%}{%- endif -%}\n")

CTA_LABEL = "{% if heeft_label %}Download je retourlabel{% else %}Bekijk je bestelling{% endif %}"
BRENG = "{% if vervoerder != '' %}een afgiftepunt van {{ vervoerder }}{% else %}de vervoerder die op je label staat{% endif %}"
PRINT = "{% if heeft_label %}Print het retourlabel{% else %}Print het retourlabel uit de volgende mail{% endif %}"


def _retourregels(thumb=56):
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


def _stappen(items):
    """Genummerde stappen: Volt-cijfer (accent, geen knop) met titel en uitleg."""
    rijen = []
    for i, (titel, tekst) in enumerate(items, 1):
        rand = '' if i == 1 else 'border-top:1px solid ' + b.LINE + ';'
        nr = ('<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td width="28" height="28" align="center" valign="middle" bgcolor="' + b.VOLT + '" '
              'style="width:28px;height:28px;border-radius:14px;background-color:' + b.VOLT + ';font-size:14px;line-height:28px;font-weight:800;color:' + b.INK + ';">' + str(i) + '</td></tr></table>')
        rijen.append('<tr><td valign="top" width="44" style="width:44px;padding:16px 0;' + rand + '">' + nr + '</td>'
                     '<td valign="top" style="padding:16px 0 16px 4px;' + rand + '"><div class="keep-white" style="font-size:16px;line-height:24px;font-weight:600;color:' + b.WHITE + ';">'
                     + titel + '</div><div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';padding-top:2px;">' + tekst + '</div></td></tr>')
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + "".join(rijen) + '</table>'


def _vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Vragen over je retour? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE) + ' of antwoord op deze mail.',
                       pad=pad, grootte=14, align=align)


def versie_a():
    """A, veilig: volgorde van de Shopify-standaard (kop, knop, artikelen, instructies) in HÏ Grip-stijl."""
    instructies = ('<div style="font-size:14px;line-height:24px;color:' + b.SOFT + ';padding-top:10px;">'
                   '1. Pak alles wat je terugstuurt goed in.<br>'
                   '2. ' + PRINT + ' en plak het op het pakket. Plak oude verzendlabels af.<br>'
                   '3. Breng het pakket naar ' + BRENG + '.</div>'
                   "{% if trackcode != '' %}<div style=\"font-size:13px;line-height:20px;color:" + b.MUTED + ";padding-top:12px;\">Trackcode retour: "
                   '<span class="keep-white" style="color:' + b.WHITE + ';">{{ trackcode }}</span></div>{% endif %}')
    rijen = [
        b.logo_rij(),
        b.kop("Je retour is goedgekeurd",
              intro_html=b.voornaam_aanhef(na=", je retour voor bestelling {{ bestelling }} is goedgekeurd. ", zonder="Je retour voor bestelling {{ bestelling }} is goedgekeurd. ")
              + "{% if heeft_label %}Download je retourlabel en stuur je pakket terug.{% else %}Je retourlabel volgt in een aparte mail.{% endif %}",
              meta_html="Retour &middot; Bestelling {{ bestelling }}"),
        b.cta_rij("{{ cta_url }}", CTA_LABEL, breedte=290),
        b.kaart(b.label("Wat je terugstuurt") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + _retourregels(), pad_boven="8px"),
        b.kaart(b.label("Zo stuur je het terug") + instructies),
        _vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Je retour voor {{ order.name }} is goedgekeurd",
                preheader="{% if heeft_label %}Download je label, plak het op het pakket en breng het weg.{% else %}Je retourlabel volgt in een aparte mail.{% endif %}",
                titel="Retour {{ bestelling }} goedgekeurd | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: taak opknippen. Drie kleine stappen met elk één handeling, de knop direct onder stap 1 tot 3."""
    stappen = _stappen([
        ("{% if heeft_label %}Download je label{% else %}Wacht op je label{% endif %}",
         "{% if heeft_label %}Met de knop hieronder. Print het daarna uit.{% else %}Die komt in een aparte mail.{% endif %}"),
        ("Pak in en plak", "Doe alles in een stevige verpakking en plak het retourlabel erop. Plak oude verzendlabels af."),
        ("Breng het weg", "Lever het pakket in bij " + BRENG + ".{% if trackcode != '' %} Trackcode: {{ trackcode }}.{% endif %}"),
    ])
    rijen = [
        b.logo_rij(),
        b.kop("Retour in 3 stappen",
              intro_html=b.voornaam_aanhef(na=", je retour voor bestelling {{ bestelling }} is goedgekeurd. ", zonder="Je retour voor bestelling {{ bestelling }} is goedgekeurd. ")
              + "{% if heeft_label %}Meer dan dit hoef je niet te doen.{% else %}Je label volgt in een aparte mail. Daarna is het dit:{% endif %}",
              meta_html="Retour goedgekeurd &middot; Bestelling {{ bestelling }}"),
        b.kaart(stappen, pad_boven="32px", binnen="12px 24px"),
        b.cta_rij("{{ cta_url }}", CTA_LABEL, breedte=290, pad="28px 40px 8px"),
        b.kaart(b.label("Wat je terugstuurt") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + _retourregels(thumb=48), pad_boven="24px"),
        b.tekst_rij("Zodra we je retour hebben verwerkt, krijg je een mail.", pad="24px 40px 0", grootte=14, align="center"),
        _vragen(pad="12px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Retour {{ order.name }}: 3 stappen en klaar",
                preheader="{% if heeft_label %}Label downloaden, inpakken, wegbrengen. Meer is het niet.{% else %}Goedgekeurd. Je label volgt in een aparte mail.{% endif %}",
                titel="Retour {{ bestelling }} in 3 stappen | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: het label als ticket. Links uitgelijnd, gegevens + knop in één gestippeld kader, stappen als drie cijfers."""
    ticket = ('<tr><td class="px" style="padding:28px 24px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + b.PANEL + '" '
              'style="background-color:' + b.PANEL + ';border:2px dashed ' + b.RING + ';border-radius:18px;border-collapse:separate;"><tr><td class="px" style="padding:24px 28px 28px;">'
              + b.label("{% if heeft_label %}Retourlabel{% else %}Je retour{% endif %}")
              + "{% if heeft_label %}"
              + b.twee_kolommen([(b.info_blok("Bestelling", "{{ bestelling }}"),
                                  b.info_blok("Vervoerder", "{% if vervoerder != '' %}{{ vervoerder }}{% else %}Staat op je label{% endif %}")),
                                 (b.info_blok("Trackcode", "{% if trackcode != '' %}{{ trackcode }}{% else %}Staat op je label{% endif %}"),
                                  b.info_blok("Status", "Klaar om te printen"))])
              + "{% else %}"
              + b.twee_kolommen([(b.info_blok("Bestelling", "{{ bestelling }}"), b.info_blok("Status", "Goedgekeurd, label volgt per mail"))])
              + "{% endif %}"
              + '<div style="padding-top:24px;">' + b.cta("{{ cta_url }}", CTA_LABEL, breedte=290) + '</div>'
              '</td></tr></table></td></tr>')
    regels = ('<tr><td class="px" style="padding:24px 40px 0;font-size:14px;line-height:22px;color:' + b.MUTED + ';">'
              + b.label("Je stuurt terug")
              + '{%- for line_item in return.line_items -%}<div style="padding-top:6px;"><span class="keep-white" style="color:' + b.WHITE + ';font-weight:600;">{{ line_item.quantity }}x</span> '
              '{{ line_item.title_without_variant | default: line_item.title }}'
              '{%- unless line_item.variant.title == blank or line_item.variant.title == \'Default Title\' -%}, maat {{ line_item.variant.title }}{%- endunless -%}</div>{%- endfor -%}'
              '</td></tr>')
    rijen = [
        b.topbalk("Retour"),
        b.kop("{% if heeft_label %}Je retourlabel{% else %}Retour goedgekeurd{% endif %}",
              intro_html=b.voornaam_aanhef(na=", je retour is goedgekeurd. ", zonder="Je retour is goedgekeurd. ")
              + "{% if heeft_label %}Print het label, plak het op je pakket en breng het weg.{% else %}Je label volgt in een aparte mail.{% endif %}",
              meta_html="Bestelling {{ bestelling }}", align="left", pad="44px 40px 0", klasse="h1xl", grootte=48),
        ticket,
        b.usp_strip([("1", "Inpakken", None), ("2", "Label erop", None), ("3", "Wegbrengen", None)], pad_boven="28px"),
        regels,
        _vragen(pad="24px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="{% if return.deliveries.first.return_label.public_file_url != blank %}Je retourlabel voor {{ order.name }}{% else %}Retour {{ order.name }} is goedgekeurd{% endif %}",
                preheader="{% if heeft_label %}Je label staat klaar. Printen, plakken, wegbrengen.{% else %}Goedgekeurd. Je label volgt in een aparte mail.{% endif %}",
                titel="Retourlabel {{ bestelling }} | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
