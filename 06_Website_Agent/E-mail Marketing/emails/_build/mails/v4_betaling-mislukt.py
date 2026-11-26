# V4 betaling-mislukt (26-11-2026). Teksten = FINAL-v3 ("Oeps", geen bedrag, één knop afronden). Bouw = mal orderbevestiging.
# Keuzes uit V3 blijven (Lars): GEEN bedrag, geen totalen, geen btw, geen statusbalk, geen servicebalk, geen 'niets afgeschreven'-claim.
# Variabelen uit de prelude van FINAL-v3: voornaam, name, order_status_url, subtotal_line_items.
import importlib

import basis_v4 as v4
import retour_v2 as r

V2 = importlib.import_module("v2_betaling-mislukt")
MAIL = "betaling-mislukt"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel_auto("Oeps, er is iets misgegaan")
    g.intro_auto("Je betaling is niet gelukt. Bekijk je bestelling en rond hem af, nu het nog kan.")
    g.knop("Rond je bestelling af", naam="knop")
    g.notitie(V2.NOTITIE, naam="notitie")


def rijen():
    bestelling = (v4.aanhef("dit zit in je bestelling.", "Dit zit in je bestelling.", "Bestelling {{ name }}")
                  + '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>'
                  + r.regels_lijst("{%- for line in subtotal_line_items -%}", "line.product.title | default: line.title", "line.variant.title",
                                   "line.quantity", "line.image"))
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v4.knop(v4.img(E("knop"), "{{ order_status_url }}")),
        v4.kaart(bestelling),
        v4.notitie(E("notitie")),
        v4.footer(),
    ]
