# Bezorging mislukt. GEEN standaard Shopify-klantmelding voor pakketverzending (zie INVENTARIS #7).
# Gebouwd op gedocumenteerde Shopify-fulfillmentvariabelen, zodat hij werkt als maatwerkmelding of via de
# vervoerder-/Sendcloud-route; de Sendcloud-tegenhangers staan in ../bezorging-mislukt/rapport.md.
# Bouwen: py -3.12 bouw.py bezorging-mislukt
import basis as b

NAAM = "bezorging-mislukt"
REDEN = "Je ontvangt deze e-mail omdat de bezorging van je bestelling op higrip.nl niet lukte."

PRELUDE = ('{%- comment -%} HÏ Grip bezorging mislukt, gebouwd met emails/_build. [CHECK] Trigger: Shopify heeft geen klantmelding '
           'voor een mislukte bezorgpoging; bevestig of Sendcloud of de vervoerder deze mail verstuurt. {%- endcomment -%}\n'
           "{%- assign voornaam = shipping_address.first_name | default: customer.first_name | default: '' | strip -%}\n"
           "{%- assign track_url = fulfillment.tracking_urls.first | default: '' -%}\n"
           "{%- assign track_nr = fulfillment.tracking_numbers.first | default: '' -%}\n"
           "{%- assign vervoerder = fulfillment.tracking_company | default: '' | strip -%}"
           "{%- if vervoerder == '' -%}{%- assign vervoerder = 'de vervoerder' -%}{%- assign vervoerder_start = 'De vervoerder' -%}"
           "{%- else -%}{%- assign vervoerder_start = vervoerder -%}{%- endif -%}\n"
           "{%- if track_url != '' -%}{%- assign cta_url = track_url -%}{%- else -%}{%- assign cta_url = order_status_url -%}{%- endif -%}\n")

CTA_LABEL = "{% if track_url != '' %}Volg je pakket{% else %}Bekijk je bestelling{% endif %}"

ADRES_KORT = ('{{ shipping_address.address1 }}{% if shipping_address.address2 != blank %} {{ shipping_address.address2 }}{% endif %}<br>'
              '{{ shipping_address.zip }} {{ shipping_address.city }}{% if shipping_address.country != "Nederland" and shipping_address.country != "Netherlands" %}<br>{{ shipping_address.country }}{% endif %}')

# Wat de klant nu doet. [CHECK] De werkwijze van de vervoerder (nieuwe poging, afhaalpunt, termijn) staat niet in Feiten:
# daarom verwijst de mail naar de track & trace en belooft hij zelf geen termijn of tweede poging.
WAT_NU = ("In de track & trace zie je wat er nu met je pakket gebeurt, bijvoorbeeld een nieuwe poging of een afhaalpunt."
          "{%- comment -%} [CHECK] werkwijze vervoerder bij mislukte bezorging {%- endcomment -%}")
WAT_NU_ZONDER_TRACK = "Op je bestelpagina zie je de laatste status van je pakket."


def artikelregels():
    """Producten uit deze zending (fulfillment_line_items), zonder prijs. Werkt zonder afbeelding en zonder variant."""
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            '{%- for f in fulfillment.fulfillment_line_items -%}'
            '<tr><td style="padding:12px 0;border-top:1px solid ' + b.LINE + ';"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '{% if f.line_item.image %}<td valign="top" width="48" style="width:48px;padding-right:14px;"><img class="thumb" src="{{ f.line_item.image | img_url: \'160x160\' }}" width="48" height="48" '
            'alt="{{ f.line_item.product.title | default: f.line_item.title | escape }}" style="display:block;width:48px;height:48px;border-radius:10px;border:0;background-color:' + b.LINE + ';"></td>{% endif %}'
            '<td valign="middle" style="font-size:14px;line-height:21px;"><div class="keep-white" style="font-weight:600;color:' + b.WHITE + ';">{{ f.line_item.product.title | default: f.line_item.title }}</div>'
            '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';">{%- unless f.line_item.variant.title == blank or f.line_item.variant.title == \'Default Title\' -%}Maat {{ f.line_item.variant.title }} &middot; {% endunless -%}Aantal {{ f.quantity }}</div></td>'
            '</tr></table></td></tr>{%- endfor -%}</table>')


def _vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Klopt je adres niet of kom je er niet uit? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE)
                       + ' met je bestelnummer {{ name }}. Je kunt ook op deze mail antwoorden.', pad=pad, grootte=14, align=align)


def _track_info():
    return ('{% if track_nr != \'\' %}' + b.info_blok("Track &amp; trace", '{{ vervoerder_start }} &middot; {{ track_nr }}') + '{% else %}'
            + b.info_blok("Track &amp; trace", "Nog geen trackingnummer bekend") + '{% endif %}')


def versie_a():
    """A, veilig: standaard volgorde van een Shopify-verzendmelding (kop, status, knop, gegevens, artikelen)."""
    rijen = [
        b.logo_rij(),
        b.kop("Bezorging niet gelukt",
              intro_html=b.voornaam_aanhef(na=", ", zonder="") + "{% if voornaam != '' %}{{ vervoerder }}{% else %}{{ vervoerder_start }}{% endif %} kon je pakket niet afleveren. "
              "{% if track_url != '' %}" + WAT_NU + "{% else %}" + WAT_NU_ZONDER_TRACK + "{% endif %}",
              meta_html="Bestelling {{ name }}"),
        b.statusbalk(["Verzonden", "Bezorgpoging", "Bij jou"], gedaan=1, huidig=1),
        b.cta_rij("{{ cta_url }}", CTA_LABEL, breedte=240),
        b.kaart(b.label("Bezorggegevens") + b.twee_kolommen([(b.info_blok("Bezorgadres", ADRES_KORT), _track_info())]), pad_boven="8px"),
        b.kaart(b.label("In dit pakket") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + artikelregels()),
        _vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Bezorging van {{ name }} is niet gelukt",
                preheader="{{ vervoerder_start }} kon je pakket niet afleveren. {% if track_url != '' %}In de track &amp; trace zie je wat er nu gebeurt.{% else %}Bekijk de status online.{% endif %}",
                titel="Bezorging {{ name }} niet gelukt | HÏ Grip", rijen=rijen)


def tijdlijn_status(stappen):
    """Zoals b.tijdlijn, maar met drie standen: 'klaar' (Volt-vinkje), 'nu' (Volt-ring) en 'open' (grijze ring).
    Nodig omdat een vinkje bij een mislukte poging tegenstrijdig leest (gevonden in screenshot-ronde 1)."""
    html = b.tijdlijn([(s == "klaar", t, x) for s, t, x in stappen])
    for s, t, x in stappen:
        if s == "nu":
            oud = b._stip(False, False).replace(' align="center"', '')
            html = html.replace(oud + '</td><td valign="top" style="padding:16px 0 16px 4px;border-top:1px solid ' + b.LINE + ';"><div class="keep-white" style="font-size:16px;line-height:24px;font-weight:600;color:' + b.WHITE + ';">' + t,
                                b._stip(False, True).replace(' align="center"', '') + '</td><td valign="top" style="padding:16px 0 16px 4px;border-top:1px solid ' + b.LINE + ';"><div class="keep-white" style="font-size:16px;line-height:24px;font-weight:600;color:' + b.WHITE + ';">' + t, 1)
    return html


def versie_b():
    """B, psychologisch: geruststelling. Eerst dat het pakket niet verloren is, dan wat er nu gebeurt, dan één ding om te checken."""
    stap3 = ("Volgende stap",
             "{% if track_url != '' %}" + WAT_NU + "{% else %}" + WAT_NU_ZONDER_TRACK + "{% endif %}")
    tijd = tijdlijn_status([("klaar", "Verzonden", "{% if track_nr != '' %}{{ vervoerder_start }}, trackingnummer {{ track_nr }}{% else %}Bestelling {{ name }}{% endif %}"),
                            ("nu", "Bezorgpoging niet gelukt", "{{ vervoerder_start }} kon je pakket deze keer niet afgeven."
                             "{%- comment -%} [CHECK] reden van de mislukte poging komt niet mee in Shopify-variabelen; tekst houdt het algemeen {%- endcomment -%}"),
                            ("open",) + stap3])
    rijen = [
        b.logo_rij(),
        b.kop("Je pakket wacht op je",
              intro_html=b.voornaam_aanhef(na=", geen zorgen. ", zonder="Geen zorgen. ") + "De bezorging lukte deze keer niet. Hieronder zie je waar je pakket staat en hoe je hem alsnog krijgt.",
              meta_html="Bestelling {{ name }}"),
        b.kaart(b.label("Waar staat je pakket") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + tijd, pad_boven="32px"),
        b.cta_rij("{{ cta_url }}", CTA_LABEL, breedte=240, pad="28px 40px 8px"),
        b.kaart(b.label("Check even je adres") + '<div class="keep-white" style="font-size:15px;line-height:24px;color:' + b.SOFT + ';padding-top:8px;">'
                '{{ shipping_address.name }}<br>' + ADRES_KORT + '</div>', pad_boven="24px"),
        _vragen(pad="20px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Je pakket {{ name }} wacht op je",
                preheader="De bezorging lukte niet. {% if track_url != '' %}Zo krijg je je pakket alsnog: volg hem in de track &amp; trace.{% else %}Zo krijg je je pakket alsnog.{% endif %}",
                titel="Je pakket {{ name }} wacht op je | HÏ Grip", rijen=rijen)


def _stap(nr, titel, tekst, extra=""):
    return ('<tr><td class="px" style="padding:24px 40px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '<td valign="top" width="52" style="width:52px;"><div class="keep-volt" style="font-size:34px;line-height:36px;font-weight:800;color:' + b.VOLT + ';">' + nr + '</div></td>'
            '<td valign="top" style="border-top:1px solid ' + b.LINE + ';padding-top:10px;"><div class="keep-white" style="font-size:17px;line-height:24px;font-weight:600;color:' + b.WHITE + ';">' + titel + '</div>'
            '<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';padding-top:4px;">' + tekst + '</div>' + extra + '</td></tr></table></td></tr>')


def versie_c():
    """C, gedurfd: links uitgelijnde checklist. Drie genummerde stappen; de knop staat in stap 1, de rest zijn tekstlinks."""
    knop = '<div style="padding-top:16px;">' + b.cta("{{ cta_url }}", CTA_LABEL, breedte=240) + '</div>'
    rijen = [
        b.topbalk("Bestelling {{ name }}"),
        b.kop("Gemist", intro_html=b.voornaam_aanhef(na=", ", zonder="") + "{% if voornaam != '' %}{{ vervoerder }}{% else %}{{ vervoerder_start }}{% endif %} kon je pakket niet afleveren. In drie stappen heb je hem alsnog.",
              align="left", pad="44px 40px 0", klasse="h1xl", grootte=48),
        _stap("1", "{% if track_url != '' %}Kijk wat er nu gebeurt{% else %}Bekijk de status{% endif %}",
              "{% if track_url != '' %}" + WAT_NU + "{% else %}" + WAT_NU_ZONDER_TRACK + "{% endif %}", extra=knop),
        _stap("2", "Check je adres", '{{ shipping_address.name }}, ' + ADRES_KORT.replace("<br>", ", ")),
        _stap("3", "Hulp nodig", "Mail naar " + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE) + " met je bestelnummer {{ name }}, of antwoord op deze mail."),
        '<tr><td class="px" style="padding:28px 40px 0;">' + b.label("In dit pakket") + artikelregels() + '</td></tr>',
        b.footer(REDEN),
    ]
    return dict(onderwerp="Gemist: je pakket {{ name }}",
                preheader="{{ vervoerder_start }} kon je pakket niet afleveren. In drie stappen heb je hem alsnog.",
                titel="Pakket {{ name }} gemist | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
