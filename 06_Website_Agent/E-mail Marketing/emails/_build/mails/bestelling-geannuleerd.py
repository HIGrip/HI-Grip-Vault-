# Bestelling geannuleerd. Shopify-melding "Order canceled" (Bestelling geannuleerd). INVENTARIS #9. GEEN promo.
# Variabelen: cancel_reason, cancelled_at, financial_status, line items en totalen (Shopify email-variables, Order properties).
# Bouwen: py -3.12 bouw.py bestelling-geannuleerd
import basis as b

NAAM = "bestelling-geannuleerd"
REDEN = "Je ontvangt deze e-mail omdat je bestelling op higrip.nl is geannuleerd."

PRELUDE = ('{%- comment -%} HÏ Grip bestelling geannuleerd, gebouwd met emails/_build. Geen promo (briefing). '
           '[CHECK] termijn waarop geld op de rekening staat staat niet in Feiten; de mail noemt geen termijn. {%- endcomment -%}\n'
           + b.ORDER_PRELUDE
           + b.DATUM_NL.replace("BRON", "cancelled_at").replace("besteldatum", "annuleerdatum").replace("m_idx", "m_idx2") +
           # Waarom: neutraal, nooit beschuldigend (fraud/declined krijgen dezelfde algemene zin).
           "{%- case cancel_reason -%}"
           "{%- when 'customer' -%}{%- assign waarom = 'op jouw verzoek' -%}"
           "{%- when 'inventory' -%}{%- assign waarom = 'omdat we het product niet op voorraad hadden' -%}"
           "{%- when 'declined' -%}{%- assign waarom = 'omdat de betaling niet gelukt is' -%}"
           "{%- else -%}{%- assign waarom = '' -%}{%- endcase -%}\n"
           # Geld: wat er met de betaling gebeurt, per financial_status.
           "{%- assign geld = 'open' -%}"
           "{%- if financial_status == 'refunded' -%}{%- assign geld = 'terug' -%}"
           "{%- elsif financial_status == 'voided' or financial_status == 'pending' or financial_status == 'authorized' or financial_status == 'expired' -%}{%- assign geld = 'niet' -%}"
           "{%- elsif financial_status == 'partially_refunded' -%}{%- assign geld = 'deels' -%}{%- endif -%}\n")

GELD_KOP = ("{% if geld == 'terug' %}Je geld komt terug{% elsif geld == 'niet' %}Er is niets afgeschreven"
            "{% elsif geld == 'deels' %}Een deel komt terug{% else %}Over je betaling{% endif %}")
GELD_TEKST = ("{% if geld == 'terug' %}We hebben {{ total_price | money }} teruggestort via {% if betaling != '' %}{{ betaling }}{% else %}je betaalmethode{% endif %}. "
              "Hoe snel het op je rekening staat, hangt af van je bank."
              "{% elsif geld == 'niet' %}Je betaling is vervallen. Er gaat niets van je rekening af."
              "{% elsif geld == 'deels' %}Een deel van het bedrag is teruggestort. Op je bestelpagina zie je welk bedrag."
              "{% else %}We regelen de terugbetaling en sturen je een bevestiging zodra die verwerkt is.{% endif %}"
              "{%- comment -%} [CHECK] 'else'-tak: betaalde order zonder refund. Bevestig dat HÏ Grip dan altijd terugbetaalt en een terugbetalingsmail stuurt. {%- endcomment -%}")
JE = "{% if voornaam != '' %}je{% else %}Je{% endif %}"
WAAROM_ZIN = (JE + " bestelling {{ name }} is geannuleerd{% if waarom != '' %} {{ waarom }}{% endif %}.")


def _vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Klopt dit niet of heb je een vraag? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE)
                       + ' met je bestelnummer {{ name }}, of antwoord op deze mail.', pad=pad, grootte=14, align=align)


def _geld_kaart(pad_boven="16px"):
    return b.kaart(b.label(GELD_KOP) + '<div class="keep-white" style="font-size:15px;line-height:24px;color:' + b.SOFT + ';padding-top:8px;">' + GELD_TEKST + '</div>', pad_boven=pad_boven)


def _overzicht(pad_boven="16px", titel="Geannuleerde bestelling"):
    return b.kaart(b.label(titel) + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + b.orderregels(thumb=48) + b.totalen(), pad_boven=pad_boven)


def versie_a():
    """A, veilig: Shopify-volgorde. Kop met reden, wat er met je geld gebeurt, overzicht, contact. Knop naar de bestelpagina."""
    rijen = [
        b.logo_rij(),
        b.kop("Bestelling geannuleerd", intro_html=b.voornaam_aanhef(na=", ", zonder="") + WAAROM_ZIN + " We versturen niets.",
              meta_html="Geannuleerd op {{ annuleerdatum }}"),
        _geld_kaart(pad_boven="32px"),
        _overzicht(),
        b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=240, pad="28px 40px 8px"),
        _vragen(pad="16px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Bestelling {{ name }} is geannuleerd",
                preheader="{% if geld == 'terug' %}We hebben {{ total_price | money }} teruggestort.{% elsif geld == 'niet' %}Er is niets afgeschreven.{% else %}Zo zit het met je betaling.{% endif %} We versturen niets.",
                titel="Bestelling {{ name }} geannuleerd | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: zekerheid over geld eerst (verliesaversie). De vraag 'ben ik mijn geld kwijt' wordt in de kop beantwoord."""
    kop = ("{% if geld == 'terug' %}Je geld komt terug{% elsif geld == 'niet' %}Je betaalt niets{% else %}Bestelling geannuleerd{% endif %}")
    rijen = [
        b.logo_rij(),
        b.kop(kop, intro_html=b.voornaam_aanhef(na=", ", zonder="") + WAAROM_ZIN, meta_html="Bestelling {{ name }}"),
        b.kaart(b.label("Wat er gebeurt") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>'
                + b.tijdlijn([(True, "Bestelling geannuleerd", "Op {{ annuleerdatum }}. We versturen niets."),
                              (True, GELD_KOP, GELD_TEKST)]), pad_boven="32px"),
        _overzicht(pad_boven="24px", titel="Wat je had besteld"),
        b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=240, pad="28px 40px 8px"),
        _vragen(pad="16px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="{% if geld == 'terug' %}Geannuleerd: je geld komt terug{% elsif geld == 'niet' %}Geannuleerd: je betaalt niets{% else %}Bestelling {{ name }} is geannuleerd{% endif %}",
                preheader="Je bestelling {{ name }} is geannuleerd. {% if geld == 'terug' %}{{ total_price | money }} komt terug op je rekening.{% elsif geld == 'niet' %}Er is niets afgeschreven.{% else %}Zo zit het met je betaling.{% endif %}",
                titel="Bestelling {{ name }} geannuleerd | HÏ Grip", rijen=rijen)


def _bedrag_blok():
    return ('<tr><td class="px" style="padding:32px 40px 0;">' + b.label("{% if geld == 'terug' %}Teruggestort{% elsif geld == 'niet' %}Afgeschreven{% else %}Bestelbedrag{% endif %}") +
            '<div class="keep-white h1xl" style="font-size:44px;line-height:50px;font-weight:800;color:' + b.WHITE + ';padding-top:6px;">'
            "{% if geld == 'niet' %}{{ 0 | money }}{% else %}{{ total_price | money }}{% endif %}</div>"
            '<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';padding-top:6px;">' + GELD_TEXT_KORT + '</div></td></tr>')


GELD_TEXT_KORT = ("{% if geld == 'terug' %}Via {% if betaling != '' %}{{ betaling }}{% else %}je betaalmethode{% endif %}. Hoe snel het op je rekening staat, hangt af van je bank."
                  "{% elsif geld == 'niet' %}Je betaling is vervallen. Je betaalt niets voor deze bestelling."
                  "{% elsif geld == 'deels' %}Een deel is teruggestort. Op je bestelpagina zie je welk bedrag."
                  "{% else %}We regelen de terugbetaling en sturen je een bevestiging zodra die verwerkt is.{% endif %}")


def versie_c():
    """C, andere structuur: bedrag als held. Links uitgelijnd: groot bedrag, dan pas waarom en wat er geannuleerd is."""
    rijen = [
        b.topbalk("Bestelling {{ name }}"),
        b.kop("Geannuleerd", intro_html=b.voornaam_aanhef(na=", ", zonder="") + WAAROM_ZIN + " We versturen niets.",
              align="left", pad="44px 40px 0", klasse="h1", grootte=44),
        _bedrag_blok(),
        '<tr><td class="px" style="padding:28px 40px 0;">' + b.label("Geannuleerd op {{ annuleerdatum }}") + b.orderregels(thumb=48) + b.totalen() + '</td></tr>',
        b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=240, align="left", pad="24px 40px 8px"),
        _vragen(pad="16px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Geannuleerd: bestelling {{ name }}",
                preheader="{% if geld == 'terug' %}{{ total_price | money }} komt terug op je rekening.{% elsif geld == 'niet' %}Er is niets afgeschreven.{% else %}Zo zit het met je betaling.{% endif %} We versturen niets.",
                titel="Geannuleerd {{ name }} | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
