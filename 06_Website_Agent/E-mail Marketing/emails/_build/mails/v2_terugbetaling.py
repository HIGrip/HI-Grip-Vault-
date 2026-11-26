# V2 terugbetaling (Shopify-melding Order refund / Terugbetaling), 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbevolen in rapport.md): afsluiting, het bedrag voorop. GEEN promo, geen foto, geen termijn (niet in Feiten).
# Bedrag = som van geslaagde refund-transacties (PRELUDE van V1, transaction object). Producten: refund_line_items.
# Bouwen: py -3.12 beelden_v2.py terugbetaling && py -3.12 bouw_v2.py terugbetaling && py -3.12 render_v2.py terugbetaling
import importlib

import basis_v2 as v2
import retour_v2 as r2

V1 = importlib.import_module("terugbetaling")
NAAM = "terugbetaling"
PRELUDE = V1.PRELUDE          # voornaam, terug (centen), terug_via, volledig
STATUS_URL = "{{ order_status_url }}"

# ---------- tekst in beeld ----------
TITEL = (["JE GELD", "KOMT TERUG"], ".")
INTRO = ["We hebben je terugbetaling verwerkt.", "Je hoeft zelf niets meer te doen."]
STATUS = (["Gestart", "Verwerkt", "Op je rekening"], 2, 2)
MELDING = ("Nu is je bank aan zet", ["Hoe snel het bedrag op je rekening staat,", "hangt af van je bank."])
NOTITIE = ["Klopt er iets niet aan je terugbetaling?", "Mail ons op info@higrip.nl, dan zoeken", "we het voor je uit."]
VOET = ["Je ontvangt deze e-mail omdat we een terugbetaling", "voor je bestelling op higrip.nl verwerkten."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS)
    r2.melding(g, *MELDING)
    g.notitie(NOTITIE)
    g.usp(*r2.USP_STATUS, naam="status")
    g.voet(VOET)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    b = lambda n, a, href=None: v2.beeld(e(n), *v2.maat(NAAM, n), a, href)
    bedrag = v2.rij(r2.groot_bedrag("{{ terug | money }}", "{% if volledig %}Volledig{% else %}Deels{% endif %} terugbetaald via " + V1.VIA), pad="28px 40px 0")
    gegevens = r2.info_rijen([("Bestelling", "{{ name }}"),
                              ("Terugbetaald", "{{ terug | money }}"),
                              ("Via", V1.VIA_KORT),
                              ("Soort", "{% if volledig %}Volledig{% else %}Deels{% endif %}")])
    paneel = (v2.aanhef("de terugbetaling voor bestelling {{ name }} is verwerkt.", "De terugbetaling voor bestelling {{ name }} is verwerkt.")
              + '<div style="height:14px;font-size:0;line-height:0;">&nbsp;</div>' + gegevens
              + V1.GEEN_REGELS + '<div style="height:22px;font-size:0;line-height:0;">&nbsp;</div>'
              + r2.regels_lijst("{%- for r in refund_line_items -%}", "r.line_item.product.title | default: r.line_item.title",
                                "r.line_item.variant.title", "r.quantity", "r.line_item.image", kop="Waarvoor je geld terugkrijgt")
              + "{% endif %}")
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + b("titel", "Je geld komt terug.") + '</div>'
               '<div style="padding-top:14px;">' + b("intro", r2.alt(INTRO)) + '</div>', pad="40px 40px 0"),
        bedrag,
        v2.rij(b("status", "Gestart en verwerkt zijn gedaan. Daarna volgt: op je rekening."), pad="30px 40px 0"),
        r2.eigen_beeld(NAAM, "melding", MELDING[0] + ". " + r2.alt(MELDING[1]), pad="30px 40px 0"),
        v2.knop_v2(v2.gedeeld("knop-bestelling"), 280, "Bekijk je bestelling", STATUS_URL, pad="30px 40px 40px"),
        v2.paneel(paneel),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], r2.alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        r2.service_strip(NAAM, STATUS_URL),
        r2.footer_service(NAAM, VOET, STATUS_URL),
    ]
    return dict(onderwerp="{{ terug | money }} komt terug op je rekening",
                preheader="De terugbetaling voor bestelling {{ name }} is verwerkt. Je hoeft zelf niets meer te doen.",
                titel="{{ terug | money }} komt terug | HÏ Grip", rijen=rijen)
