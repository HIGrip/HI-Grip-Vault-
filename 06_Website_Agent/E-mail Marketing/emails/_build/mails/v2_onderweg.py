# V2 onderweg (wordt vandaag bezorgd), 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbevolen in rapport.md): anticipatie, "vandaag" onmiskenbaar en meteen de uitweg als je niet thuis bent.
# Doel: de klant mist het pakket niet. Geen promo, geen foto. Geen bezorgtijd of datum: die geeft Shopify voor NL niet mee.
# Variabelen gelijk aan A/B/C (rapport.md). PRELUDE van V1 hergebruikt. knop-volgen = groepsbeeld verzendbevestiging.
# Bouwen: py -3.12 beelden_v2.py onderweg && py -3.12 bouw_v2.py onderweg && py -3.12 render_v2.py onderweg
import importlib

import basis_v2 as v2
import verzending_extra as x
import verzending_v2 as vz

V1 = importlib.import_module("onderweg")
NAAM = "onderweg"
PRELUDE = V1.PRELUDE

TITEL = (["VANDAAG", "BINNEN"], ".")
INTRO = ["Je pakket is vandaag onderweg naar je", "deur. Zorg dat iemand kan opendoen,", "dan mis je het niet."]
STATUS = (["Verzonden", "Vandaag", "Bezorgd"], 1, 1)
STATUS_ALT = "Verzonden. Nu: vandaag onderweg. Nog te gaan: bezorgd."
THUIS = ["Niet thuis? Bij de vervoerder zie je", "welke opties je hebt, zoals de buren", "of een afhaalpunt."]
NOTITIE = ["Is je pakket vandaag niet gekomen of", "heb je een vraag? Mail ons op", "info@higrip.nl, dan helpen we je verder."]
VOET = ["Je ontvangt deze e-mail omdat de vervoerder meldt", "dat je bestelling vandaag wordt bezorgd."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS)
    g.intro(THUIS, naam="thuis")
    g.notitie(NOTITIE)
    g.voet(VOET)


def versie_v2():
    wie = "{% if trk_bedrijf != '' %}{{ trk_bedrijf }}{% else %}de vervoerder{% endif %}"
    wie_hoofd = "{% if trk_bedrijf != '' %}{{ trk_bedrijf }}{% else %}De vervoerder{% endif %}"
    pakket = (v2.aanhef(wie + " brengt je pakket vandaag.", wie_hoofd + " brengt je pakket vandaag.")
              + vz.ruimte(16) + v2.label("Track &amp; trace") + vz.ruimte(6) + x.tracking_regels()
              + vz.ruimte(16, lijn=True)
              + vz.twee(vz.info("Naar", vz.ADRES_LIVE), vz.info("Bestelling", "{{ name }}<br>" + vz.PAKKET_AANTAL))
              + vz.deel_v2())
    rijen = [
        v2.logo_v2(),
        vz.kop_intro(NAAM, "Vandaag binnen.", " ".join(INTRO)),
        vz.status_eigen(NAAM, STATUS_ALT),
        vz.knop_tracking(pad="30px 40px 0"),
        "{%- comment -%} [CHECK] Opties bij niet thuis (buren, afhaalpunt) verschillen per vervoerder; de tekst noemt ze als voorbeeld. {%- endcomment -%}",
        vz.tekstbeeld(NAAM, "thuis", " ".join(THUIS), pad="20px 40px 36px"),
        v2.paneel(pakket),
        v2.paneel(vz.inhoud(thumb=48), pad_boven="16px"),
        vz.notitie(NAAM, NOTITIE),
        v2.usp_strip_v2(vz.USP_STANDAARD, pad="32px 24px 0"),
        vz.footer(NAAM, VOET),
    ]
    return dict(onderwerp="Vandaag binnen: bestelling {{ name }}",
                preheader=V1.versie_b()["preheader"],
                titel="Vandaag binnen | HÏ Grip", rijen=rijen)
