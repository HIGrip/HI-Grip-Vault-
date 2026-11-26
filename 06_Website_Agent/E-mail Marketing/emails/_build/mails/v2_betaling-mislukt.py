# V2 betaling mislukt (Shopify Payment error), 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B ("Geen zorgen, er is niets afgeschreven", aanbevolen in rapport.md). Doel: geruststellen, één stap. Geen foto, geen promo.
# Variabelen gelijk aan A/B/C (rapport.md): name, order_status_url, transactions (status, gateway_display_name), subtotal_line_items,
# subtotal_price, total_price, tax_price, shipping_address/billing_address/customer.first_name (+ ORDER_PRELUDE, MISLUKT_PRELUDE).
# Bouwen: py -3.12 beelden_v2.py betaling-mislukt && py -3.12 bouw_v2.py betaling-mislukt && py -3.12 render_v2.py betaling-mislukt
import importlib

import basis_v2 as v2
import v2_extra_fase2a as x

V1 = importlib.import_module("betaling-mislukt")
NAAM = "betaling-mislukt"
PRELUDE = V1.PRELUDE   # ORDER_PRELUDE + mislukt_via, met de [CHECK] over 'niets afgeschreven'

# ---------- tekst in beeld ----------
TITEL = (["NIETS", "AFGESCHREVEN"], ".")
INTRO = ["Je betaling kwam niet door, dus er is", "niets van je rekening gegaan.", "Met één klik probeer je het opnieuw."]
STATUS = (["Besteld", "Betalen", "Verzenden"], 1, 1)
KNOP = "Probeer opnieuw te betalen"
LIJST_LABEL = "Zo los je het op"
LIJST = [("Klik op de knop hierboven", ["Je komt op de pagina van je bestelling."]),
         ("Kies je betaalmethode", ["Lukt het weer niet? Kies een andere,", "of mail ons."]),
         ("Klaar", ["Na je betaling gaat je bestelling", "binnen 1 werkdag de deur uit."])]
NOTITIE = ["Lukt betalen ook de tweede keer niet?", "Mail ons op info@higrip.nl met je", "bestelnummer, dan zoeken we het uit."]
VOET = ["Je ontvangt deze e-mail omdat de betaling van je", "bestelling bij HÏ Grip niet is gelukt."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS)
    g.knop(KNOP)
    x.lijst(g, LIJST_LABEL, LIJST)
    g.notitie(NOTITIE)
    g.voet(VOET)


def _alt(r):
    return " ".join(r)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    via = "{% if mislukt_via != '' %} via {{ mislukt_via }}{% endif %}"
    zin = " de betaling" + via + " voor bestelling {{ name }} is niet doorgekomen."
    bedrag = (v2.aanhef(zin.strip(), "De betaling" + via + " voor bestelling {{ name }} is niet doorgekomen.")
              + x.ruimte(18)
              + '<div style="border-top:1px solid ' + v2.LINE + ';padding-top:16px;">'
              + x.bedrag_blok("Nog te betalen", "{{ total_price | money }}", "Er is niets afgeschreven. Je bestelling blijft staan.") + '</div>')
    verzending = "{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}"
    bestelling = (v2.label("Je bestelling") + x.ruimte(12)
                  + v2.regels_v2()
                  + v2.totalen_v2([v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                                   "{% if orderkorting > 0 %}" + v2.totaalrij("Korting", "−{{ orderkorting | money }}") + "{% endif %}",
                                   v2.totaalrij("Verzending", verzending)],
                                  onder="{% if tax_price > 0 %}incl. {{ tax_price | money }} btw{% endif %}"))
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + v2.beeld(e("titel"), 520, v2.maat(NAAM, "titel")[1], "Niets afgeschreven.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), 335, v2.maat(NAAM, "intro")[1], _alt(INTRO)) + '</div>', pad="36px 40px 0"),
        v2.rij(v2.beeld(e("status"), 335, 60, "Besteld gedaan. Nu: betalen. Daarna: verzenden."), pad="30px 40px 32px"),
        v2.paneel(bedrag),
        v2.knop_v2(e("knop"), 280, KNOP, "{{ order_status_url }}", pad="32px 40px 0"),
        v2.rij(v2.beeld(e("lijst"), 335, v2.maat(NAAM, "lijst")[1], x.lijst_alt(LIJST_LABEL, LIJST)), pad="28px 40px 36px"),
        v2.paneel(bestelling),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], _alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        v2.usp_strip_v2([(v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID),
                         (v2.gedeeld("usp-vragen"), "Vragen? info@higrip.nl", "mailto:" + v2.CONTACT)], pad="32px 24px 0"),
        v2.footer_v2([x.LINK_BESTELLING, v2.LINK_VERZENDING, v2.LINK_RETOUR], e("voet"), v2.maat(NAAM, "voet")[1],
                     "Ga door waar anderen stoppen. " + _alt(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="Geen zorgen: er is niets afgeschreven ({{ name }})",
                preheader="Je betaling kwam niet door. Probeer het opnieuw, ook met een andere betaalmethode.",
                titel="Betaling niet doorgekomen {{ name }} | HÏ Grip", rijen=rijen)
