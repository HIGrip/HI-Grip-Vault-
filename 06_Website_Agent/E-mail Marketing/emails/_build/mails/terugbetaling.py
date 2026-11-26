# Terugbetaling. Shopify-melding "Order refund" (Terugbetaling). INVENTARIS #10. GEEN promo.
# Bedrag: som van geslaagde refund-transacties (transaction object, shopify.dev). Producten: refund_line_items (Refunds properties).
# Bouwen: py -3.12 bouw.py terugbetaling
import basis as b

NAAM = "terugbetaling"
REDEN = "Je ontvangt deze e-mail omdat we een terugbetaling voor je bestelling op higrip.nl hebben verwerkt."

PRELUDE = ('{%- comment -%} HÏ Grip terugbetaling, gebouwd met emails/_build. Geen promo (briefing). '
           '[CHECK] termijn waarop het geld op de rekening staat staat niet in Feiten; de mail noemt geen termijn. '
           '[CHECK] bevestig in de editor van Order refund dat transactions alleen de refund van deze melding bevat, of gebruik daar amount. {%- endcomment -%}\n'
           "{%- assign voornaam = billing_address.first_name | default: shipping_address.first_name | default: customer.first_name | default: '' | strip -%}\n"
           "{%- assign terug = 0 -%}{%- assign terug_via = '' -%}"
           "{%- for t in transactions -%}{%- if t.kind == 'refund' and t.status == 'success' -%}"
           "{%- assign terug = terug | plus: t.amount -%}{%- if terug_via == '' -%}{%- assign terug_via = t.gateway_display_name | default: '' -%}{%- endif -%}"
           "{%- endif -%}{%- endfor -%}\n"
           "{%- assign volledig = false -%}{%- if terug >= total_price -%}{%- assign volledig = true -%}{%- endif -%}\n")

VIA = "{% if terug_via != '' %}{{ terug_via }}{% else %}je betaalmethode{% endif %}"
VIA_KORT = "{% if terug_via != '' %}{{ terug_via }}{% else %}Je betaalmethode{% endif %}"
BANK = "Hoe snel het op je rekening staat, hangt af van je bank."
GEEN_REGELS = "{% if refund_line_items.size > 0 %}"


def regels():
    """Teruggestorte producten (refund_line_items), zonder losse prijs: het bedrag staat bovenaan. Werkt zonder foto en variant."""
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            '{%- for r in refund_line_items -%}'
            '<tr><td style="padding:12px 0;border-top:1px solid ' + b.LINE + ';"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '{% if r.line_item.image %}<td valign="top" width="48" style="width:48px;padding-right:14px;"><img class="thumb" src="{{ r.line_item.image | img_url: \'160x160\' }}" width="48" height="48" '
            'alt="{{ r.line_item.product.title | default: r.line_item.title | escape }}" style="display:block;width:48px;height:48px;border-radius:10px;border:0;background-color:' + b.LINE + ';"></td>{% endif %}'
            '<td valign="middle" style="font-size:14px;line-height:21px;"><div class="keep-white" style="font-weight:600;color:' + b.WHITE + ';">{{ r.line_item.product.title | default: r.line_item.title }}</div>'
            '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';">{%- unless r.line_item.variant.title == blank or r.line_item.variant.title == \'Default Title\' -%}Maat {{ r.line_item.variant.title }} &middot; {% endunless -%}Aantal {{ r.quantity }}</div></td>'
            '</tr></table></td></tr>{%- endfor -%}</table>')


def _regels_kaart(titel="Waarvoor je geld terugkrijgt", pad_boven="16px"):
    return GEEN_REGELS + b.kaart(b.label(titel) + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + regels(), pad_boven=pad_boven) + "{% endif %}"


def _vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Klopt het bedrag niet of heb je een vraag? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE)
                       + ' met je bestelnummer {{ name }}, of antwoord op deze mail.', pad=pad, grootte=14, align=align)


def _bedrag_tabel():
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            + b._totaalregel("Teruggestort", "{{ terug | money }}", sterk=True)
            + b._totaalregel("Via", VIA_KORT)
            + b._totaalregel("Bestelling", "{{ name }}{% unless volledig %} (deels){% endunless %}")
            + '</table>')


def versie_a():
    """A, veilig: Shopify-volgorde. Kop, bedrag en methode in een kaart, producten, knop."""
    rijen = [
        b.logo_rij(),
        b.kop("Terugbetaling verwerkt", intro_html=b.voornaam_aanhef(na=", we ", zonder="We ") + "hebben {{ terug | money }} teruggestort via " + VIA + ". " + BANK,
              meta_html="Bestelling {{ name }}"),
        b.kaart(b.label("Je terugbetaling") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + _bedrag_tabel(), pad_boven="32px"),
        _regels_kaart(),
        b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=240, pad="28px 40px 8px"),
        _vragen(pad="16px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Terugbetaling {{ name }}: {{ terug | money }}",
                preheader="We hebben {{ terug | money }} teruggestort via " + VIA + ".",
                titel="Terugbetaling {{ name }} | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: afsluiting (closure). Het bedrag is de kop; daarna een tijdlijn die eindigt bij 'op je rekening', zodat de klant weet dat er niets meer hoeft."""
    tijd = b.tijdlijn([(True, "Terugbetaling verwerkt", "{{ terug | money }} via " + VIA + "."),
                       (False, "Op je rekening", BANK + " Je hoeft zelf niets meer te doen.")])
    rijen = [
        b.logo_rij(),
        b.kop("{{ terug | money }} komt terug", intro_html=b.voornaam_aanhef(na=", de ", zonder="De ") + "terugbetaling voor bestelling {{ name }} is verwerkt.",
              meta_html="Bestelling {{ name }}"),
        b.kaart(b.label("Waar staat je geld") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + tijd, pad_boven="32px"),
        _regels_kaart(pad_boven="24px"),
        b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=240, pad="28px 40px 8px"),
        _vragen(pad="16px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="{{ terug | money }} komt terug op je rekening",
                preheader="De terugbetaling voor bestelling {{ name }} is verwerkt. Je hoeft zelf niets meer te doen.",
                titel="{{ terug | money }} komt terug | HÏ Grip", rijen=rijen)


def versie_c():
    """C, andere structuur: kwitantie. Links uitgelijnd, groot bedrag als held, daaronder een bonregel per gegeven."""
    rijen = [
        b.topbalk("Bestelling {{ name }}"),
        '<tr><td class="px" style="padding:44px 40px 0;">' + b.label("Teruggestort") +
        '<div class="keep-white h1xl" style="font-size:52px;line-height:56px;font-weight:800;color:' + b.WHITE + ';padding-top:6px;">{{ terug | money }}<span class="keep-volt" style="color:' + b.VOLT + ';">.</span></div>'
        '<div style="font-size:16px;line-height:25px;color:' + b.MUTED + ';padding-top:12px;">' + b.voornaam_aanhef(na=", de ", zonder="De ") + "terugbetaling is verwerkt. " + BANK + '</div></td></tr>',
        '<tr><td class="px" style="padding:28px 40px 0;">' + _bedrag_tabel() + '</td></tr>',
        GEEN_REGELS + '<tr><td class="px" style="padding:28px 40px 0;">' + b.label("Waarvoor je geld terugkrijgt") + regels() + '</td></tr>{% endif %}',
        b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=240, align="left", pad="24px 40px 8px"),
        _vragen(pad="16px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Teruggestort: {{ terug | money }}",
                preheader="Terugbetaling voor bestelling {{ name }} is verwerkt via " + VIA + ".",
                titel="Teruggestort | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
