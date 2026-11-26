# FINAL betaling mislukt (Shopify Payment error), V3 26-11-2026 (_BRIEFING-V3.md, "nieuw"). Familie V2 (optie D).
# Lars: opening "Oeps, er is iets misgegaan. Je betaling is niet gelukt." GEEN bedrag. Eén knop: bekijk je bestelling en rond hem af nu het nog kan.
# Daarom: geen prijzen, geen totalen, geen btw (artikelen zonder prijs, zodat de klant ziet welke bestelling het is), geen statusbalk,
# geen servicebalk, geen 'niets afgeschreven'-claim (die stond in V2 met [CHECK]; niet nodig nu).
# Variabelen: name, order_status_url, subtotal_line_items (+ line.*), shipping_address/billing_address/customer.first_name (via ORDER_PRELUDE).
# Bouwen: py -3.12 bouw_final_nieuw.py betaling-mislukt
import basis as b
import basis_v2 as v2
import footer_v3
import retour_v2 as r
import v2_extra_fase2a as x
import importlib

V2 = importlib.import_module("v2_betaling-mislukt")
NAAM = "betaling-mislukt"
PRELUDE = ("{%- comment -%} HÏ Grip betaling mislukt (FINAL V3), gebouwd met emails/_build/bouw_final_nieuw.py. Geen bedrag, geen promo, één knop. {%- endcomment -%}\n"
           + b.ORDER_PRELUDE)

# ---------- tekst in beeld ----------
TITEL = (["OEPS, ER IS IETS", "MISGEGAAN"], ".")
INTRO = ["Je betaling is niet gelukt. Bekijk je", "bestelling en rond hem af, nu het nog kan."]
KNOP = "Rond je bestelling af"


def BEELDEN(g):
    g.titel(*TITEL, naam="final-titel")
    g.intro(INTRO, naam="final-intro")
    g.knop(KNOP, naam="final-knop")


def versie_final():
    e = lambda n: v2.eigen(NAAM, n)
    m = lambda n: v2.maat(NAAM, n)
    bestelling = (v2.aanhef("dit zit in je bestelling.", "Dit zit in je bestelling.", "Bestelling {{ name }}")
                  + x.ruimte(18)
                  + r.regels_lijst("{%- for line in subtotal_line_items -%}", "line.product.title | default: line.title", "line.variant.title",
                                   "line.quantity", "line.image"))
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + v2.beeld(e("final-titel"), 520, m("final-titel")[1], "Oeps, er is iets misgegaan.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("final-intro"), 335, m("final-intro")[1], " ".join(INTRO)) + '</div>', pad="40px 40px 0"),
        v2.knop_v2(e("final-knop"), 280, KNOP, "{{ order_status_url }}", pad="34px 40px 44px"),
        v2.paneel(bestelling),
        v2.notitie_v2(e("notitie"), m("notitie")[1], " ".join(V2.NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip", pad="40px 48px 8px"),
        footer_v3.footer_v3(),
    ]
    return dict(familie="V2", onderwerp="Oeps, je betaling is niet gelukt",
                preheader="Bekijk je bestelling en rond hem af, nu het nog kan.",
                titel="Betaling niet gelukt {{ name }} | HÏ Grip", rijen=rijen)
