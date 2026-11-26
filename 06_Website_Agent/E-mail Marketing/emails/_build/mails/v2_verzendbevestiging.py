# V2 verzendbevestiging, 25-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbevolen in rapport.md): gevoel van controle, het pakketlabel staat bovenaan.
# Doel: "waar is mijn pakket nu?" beantwoorden. Geen promo, geen foto (de klant wil zijn code, geen sfeer).
# Variabelen gelijk aan A/B/C (rapport.md): name, order_status_url, fulfillment, item_count, shipping_address,
# billing_address, customer, delivery_agreements. PRELUDE van V1 hergebruikt.
# Maakt ook de groepsbeelden knop-volgen en status (verzending_v2.groepsbeelden).
# Bouwen: py -3.12 beelden_v2.py verzendbevestiging && py -3.12 bouw_v2.py verzendbevestiging && py -3.12 render_v2.py verzendbevestiging
import importlib

import basis_v2 as v2
import verzending_extra as x
import verzending_v2 as vz

V1 = importlib.import_module("verzendbevestiging")
NAAM = "verzendbevestiging"
PRELUDE = V1.PRELUDE

TITEL = (["JE PAKKET IS", "ONDERWEG"], ".")
INTRO = ["Je bestelling is de deur uit.", "Hieronder zie je wat erin zit, waar", "hij heen gaat en hoe je hem volgt."]
NOTITIE = ["Klopt je adres niet of heb je een vraag", "over je zending? Mail ons op", "info@higrip.nl, dan helpen we je verder."]
VOET = ["Je ontvangt deze e-mail omdat je bestelling", "op higrip.nl is verzonden."]


def BEELDEN(g):
    vz.groepsbeelden(g)
    g.titel(*TITEL)
    g.intro(INTRO)
    g.notitie(NOTITIE)
    g.voet(VOET)


def _alt(regels):
    return " ".join(regels)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    iw, ih = v2.maat(NAAM, "intro")
    tw_, th = v2.maat(NAAM, "titel")
    nw, nh = v2.maat(NAAM, "notitie")
    vw, vh = v2.maat(NAAM, "voet")
    label = (v2.aanhef("dit is je pakket.", "Dit is je pakket.")
             + vz.ruimte(16) + v2.label("Track &amp; trace") + vz.ruimte(6) + x.tracking_regels(groot=True)
             + vz.ruimte(16, lijn=True)
             + vz.twee(vz.info("Naar", vz.ADRES_LIVE), vz.info("Bestelling", "{{ name }}<br>" + vz.PAKKET_AANTAL))
             + vz.deel_v2())
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + v2.beeld(e("titel"), tw_, th, "Je pakket is onderweg.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), iw, ih, _alt(INTRO)) + '</div>', pad="36px 40px 0"),
        vz.status_verzonden(),
        vz.knop_tracking(),
        v2.paneel(label),
        v2.paneel(vz.inhoud(), pad_boven="16px"),
        v2.notitie_v2(e("notitie"), nh, _alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        v2.usp_strip_v2(vz.USP_STANDAARD, pad="32px 24px 0"),
        v2.footer_v2(vz.FOOTER_LINKS, e("voet"), vh, "Ga door waar anderen stoppen. " + _alt(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="Verzonden: zo volg je bestelling {{ name }}",
                preheader=V1.versie_b()["preheader"],
                titel="Bestelling {{ name }} verzonden | HÏ Grip", rijen=rijen)
