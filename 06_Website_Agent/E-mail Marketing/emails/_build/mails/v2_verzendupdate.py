# V2 verzendupdate, 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html en verzendbevestiging/V2.html.
# Uitgangsversie: B (aanbevolen in rapport.md): eerst geruststellen, dan de nieuwe code groot.
# Doel: nieuwe trackinggegevens doorgeven zonder dat het voelt als een tweede zending. Geen promo, geen foto.
# Variabelen gelijk aan A/B/C (rapport.md): name, order_status_url, fulfillment, item_count, shipping_address,
# billing_address, customer, delivery_agreements. PRELUDE van V1 hergebruikt. Status en knop-volgen = groepsbeelden.
# Bouwen: py -3.12 beelden_v2.py verzendupdate && py -3.12 bouw_v2.py verzendupdate && py -3.12 render_v2.py verzendupdate
import importlib

import basis_v2 as v2
import verzending_extra as x
import verzending_v2 as vz

V1 = importlib.import_module("verzendupdate")
NAAM = "verzendupdate"
PRELUDE = V1.PRELUDE

TITEL = (["ZELFDE PAKKET,", "NIEUWE CODE"], ".")
INTRO = ["Niets aan de hand. Je pakket is gewoon", "onderweg. Alleen de code waarmee je", "het volgt is veranderd."]
NOTITIE = ["Zie je ineens twee codes of klopt er", "iets niet? Mail ons op", "info@higrip.nl, dan zoeken we het uit."]
VOET = ["Je ontvangt deze e-mail omdat de trackinggegevens", "van je bestelling op higrip.nl zijn gewijzigd."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.notitie(NOTITIE)
    g.voet(VOET)


def versie_v2():
    code = (v2.aanhef("hier is je nieuwe code.", "Hier is je nieuwe code.")
            + vz.ruimte(16) + v2.label("Nieuwe trackingcode") + vz.ruimte(6) + x.tracking_regels(groot=True)
            + vz.ruimte(16, lijn=True)
            + vz.twee(vz.info("Naar", vz.ADRES_LIVE), vz.info("Bestelling", "{{ name }}<br>" + vz.PAKKET_AANTAL))
            + vz.deel_v2())
    rijen = [
        v2.logo_v2(),
        vz.kop_intro(NAAM, "Zelfde pakket, nieuwe code.", " ".join(INTRO)),
        vz.status_verzonden(),
        vz.knop_tracking(),
        v2.paneel(code),
        v2.paneel(vz.inhoud(thumb=48), pad_boven="16px"),
        vz.notitie(NAAM, NOTITIE),
        v2.usp_strip_v2(vz.USP_STANDAARD, pad="32px 24px 0"),
        vz.footer(NAAM, VOET),
    ]
    return dict(onderwerp="Je pakket heeft een nieuwe trackingcode",
                preheader=V1.versie_b()["preheader"],
                titel="Nieuwe trackingcode {{ name }} | HÏ Grip", rijen=rijen)
