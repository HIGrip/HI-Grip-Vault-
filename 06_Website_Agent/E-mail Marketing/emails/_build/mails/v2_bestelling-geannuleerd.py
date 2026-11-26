# V2 bestelling geannuleerd (Shopify Order canceled), 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: A (keuze Lars, _BRIEFING-V2.md). Doel: zakelijk en geruststellend. GEEN foto, GEEN promo, geen USP-strip met verkoopfeiten.
# Variabelen gelijk aan A/B/C (rapport.md): name, order_status_url, cancel_reason, cancelled_at, financial_status, transactions,
# subtotal_line_items, subtotal_price, total_price, tax_price, shipping_address/billing_address/customer.first_name (+ ORDER_PRELUDE).
# Bouwen: py -3.12 beelden_v2.py bestelling-geannuleerd && py -3.12 bouw_v2.py bestelling-geannuleerd && py -3.12 render_v2.py bestelling-geannuleerd
import importlib

import basis_v2 as v2
import v2_extra_fase2a as x

V1 = importlib.import_module("bestelling-geannuleerd")
NAAM = "bestelling-geannuleerd"
PRELUDE = V1.PRELUDE   # ORDER_PRELUDE + annuleerdatum, waarom (neutraal), geld (terug/niet/deels/open)

# ---------- tekst in beeld ----------
TITEL = (["BESTELLING", "GEANNULEERD"], ".")
INTRO = ["We versturen niets.", "Hieronder lees je wat er met je geld gebeurt."]
NOTITIE = ["Klopt dit niet of heb je een vraag?", "Mail ons op info@higrip.nl met je", "bestelnummer, dan zoeken we het uit."]
VOET = ["Je ontvangt deze e-mail omdat je bestelling", "op higrip.nl is geannuleerd."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.notitie(NOTITIE)
    g.voet(VOET)


def _alt(r):
    return " ".join(r)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    waarom = " is geannuleerd{% if waarom != '' %} {{ waarom }}{% endif %}."
    bedrag_label = "{% if geld == 'terug' %}Teruggestort{% elsif geld == 'niet' %}Afgeschreven{% elsif geld == 'deels' %}Bestelbedrag{% else %}Betaald bedrag{% endif %}"
    bedrag = "{% if geld == 'niet' %}{{ 0 | money }}{% else %}{{ total_price | money }}{% endif %}"
    geld = (v2.aanhef("je bestelling {{ name }}" + waarom, "Je bestelling {{ name }}" + waarom, "Geannuleerd op {{ annuleerdatum }}")
            + x.ruimte(18)
            + '<div style="border-top:1px solid ' + v2.LINE + ';padding-top:16px;">'
            + x.bedrag_blok(bedrag_label, bedrag, V1.GELD_TEXT_KORT) + '</div>')
    verzending = "{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}"
    overzicht = (v2.label("Geannuleerde bestelling") + x.ruimte(12)
                 + v2.regels_v2()
                 + v2.totalen_v2([v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                                  "{% if orderkorting > 0 %}" + v2.totaalrij("Korting", "−{{ orderkorting | money }}") + "{% endif %}",
                                  v2.totaalrij("Verzending", verzending)],
                                 onder="{% if tax_price > 0 %}incl. {{ tax_price | money }} btw{% endif %}"))
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + v2.beeld(e("titel"), 520, v2.maat(NAAM, "titel")[1], "Bestelling geannuleerd.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), 335, v2.maat(NAAM, "intro")[1], _alt(INTRO)) + '</div>', pad="36px 40px 32px"),
        v2.paneel(geld),
        v2.paneel(overzicht, pad_boven="16px"),
        v2.knop_v2(x.KNOP_BESTELLING, 280, "Bekijk je bestelling", "{{ order_status_url }}", pad="32px 40px 0"),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], _alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        v2.footer_v2([x.LINK_BESTELLING, v2.LINK_RETOUR], e("voet"), v2.maat(NAAM, "voet")[1],
                     "Ga door waar anderen stoppen. " + _alt(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="Bestelling {{ name }} is geannuleerd",
                preheader="{% if geld == 'terug' %}We hebben {{ total_price | money }} teruggestort.{% elsif geld == 'niet' %}Er is niets afgeschreven.{% else %}Zo zit het met je betaling.{% endif %} We versturen niets.",
                titel="Bestelling {{ name }} geannuleerd | HÏ Grip", rijen=rijen)
