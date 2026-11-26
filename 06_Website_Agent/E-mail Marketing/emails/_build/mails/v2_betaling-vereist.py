# V2 betaling vereist (Shopify Payment reminder, betaaltermijnen), 25-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (wat, wanneer, hoe; aanbevolen in rapport.md). Doel: zakelijk en vriendelijk, geen foto, geen promo.
# Variabelen gelijk aan A/B/C (rapport.md): name, order_status_url, payment_schedule.amount_due, payment_schedule.due_at,
# subtotal_line_items, subtotal_price, total_price, tax_price, shipping_address/billing_address/customer.first_name (+ ORDER_PRELUDE).
# Bouwen: py -3.12 beelden_v2.py betaling-vereist && py -3.12 bouw_v2.py betaling-vereist && py -3.12 render_v2.py betaling-vereist
import importlib

import basis_v2 as v2
import v2_extra_fase2a as x

V1 = importlib.import_module("betaling-vereist")
NAAM = "betaling-vereist"
PRELUDE = V1.PRELUDE   # ORDER_PRELUDE + vervaldatum + te_laat

# ---------- tekst in beeld ----------
TITEL_OP_TIJD = (["NOG ÉÉN", "STAP"], ".")
TITEL_TE_LAAT = (["EVEN EEN", "HERINNERING"], ".")
INTRO = ["Je bestelling is rond, alleen de betaling", "staat nog open. Met de knop hieronder", "regel je het in een minuut."]
STATUS = (["Besteld", "Betalen", "Verzenden"], 1, 1)
KNOP = "Betaal je bestelling"
AL_BETAALD = ["Al betaald? Dan kruisen onze berichten", "elkaar en hoef je niets te doen."]
NOTITIE = ["Lukt betalen niet, of klopt er iets niet", "aan je bestelling? Mail ons op", "info@higrip.nl, dan zoeken we het samen uit."]
VOET = ["Je ontvangt deze e-mail omdat er voor je bestelling", "bij HÏ Grip nog een betaling openstaat."]


def BEELDEN(g):
    g.titel(*TITEL_OP_TIJD, naam="titel")
    g.titel(*TITEL_TE_LAAT, naam="titel-te-laat")
    g.intro(INTRO)
    g.status(*STATUS)
    g.knop(KNOP)
    g.intro(AL_BETAALD, naam="al-betaald")
    g.notitie(NOTITIE)
    g.voet(VOET)


def _alt(r):
    return " ".join(r)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    titel = ("{% if te_laat %}" + v2.beeld(e("titel-te-laat"), 520, v2.maat(NAAM, "titel-te-laat")[1], "Even een herinnering.")
             + "{% else %}" + v2.beeld(e("titel"), 520, v2.maat(NAAM, "titel")[1], "Nog één stap.") + "{% endif %}")
    wanneer = ("{% if te_laat %}De termijn is op <strong " + x.WIT + '">{{ vervaldatum }}</strong> verlopen. Betaal zo snel als het je lukt.'
               "{% else %}Graag betalen vóór <strong " + x.WIT + '">{{ vervaldatum }}</strong>.{% endif %}')
    bedrag = (v2.aanhef("voor bestelling {{ name }} staat nog een bedrag open.", "Voor bestelling {{ name }} staat nog een bedrag open.")
              + x.ruimte(18)
              + '<div style="border-top:1px solid ' + v2.LINE + ';padding-top:16px;">'
              + x.bedrag_blok("Openstaand bedrag", "{{ payment_schedule.amount_due | money }}", wanneer) + '</div>')
    verzending = "{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}"
    bestelling = (v2.label("Je bestelling") + x.ruimte(12)
                  + v2.regels_v2()
                  + v2.totalen_v2([v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                                   "{% if orderkorting > 0 %}" + v2.totaalrij("Korting", "−{{ orderkorting | money }}") + "{% endif %}",
                                   v2.totaalrij("Verzending", verzending)],
                                  onder="{% if tax_price > 0 %}incl. {{ tax_price | money }} btw{% endif %}"))
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + titel + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), 335, v2.maat(NAAM, "intro")[1], _alt(INTRO)) + '</div>', pad="36px 40px 0"),
        v2.rij(v2.beeld(e("status"), 335, 60, "Besteld gedaan. Nu: betalen. Daarna: verzenden."), pad="30px 40px 32px"),
        v2.paneel(bedrag),
        v2.knop_v2(e("knop"), 280, KNOP, "{{ order_status_url }}", pad="32px 40px 0"),
        v2.rij(v2.beeld(e("al-betaald"), 335, v2.maat(NAAM, "al-betaald")[1], _alt(AL_BETAALD)), pad="16px 40px 36px"),
        v2.paneel(bestelling),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], _alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        v2.usp_strip_v2([(v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID),
                         (v2.gedeeld("usp-vragen"), "Vragen? info@higrip.nl", "mailto:" + v2.CONTACT)], pad="32px 24px 0"),
        v2.footer_v2([x.LINK_BESTELLING, v2.LINK_VERZENDING, v2.LINK_RETOUR], e("voet"), v2.maat(NAAM, "voet")[1],
                     "Ga door waar anderen stoppen. " + _alt(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="Zo betaal je bestelling {{ name }}",
                preheader="{{ payment_schedule.amount_due | money }} openstaand. Wat, wanneer en hoe, in één overzicht.",
                titel="Betaling bestelling {{ name }} | HÏ Grip", rijen=rijen)
