# V2 klaar voor afhalen, 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: A (keuze Lars, _BRIEFING-V2.md): standaardopbouw kop, status, knop, afhaalgegevens, artikelen.
# Doel: de klant weet waar hij heen moet en wat hij laat zien. Geen foto, geen promo, geen USP-strip (verzending speelt hier niet).
# [CHECK] Of HÏ Grip afhalen aanbiedt, het afhaalpunt, de openingstijden en de bewaartermijn staan niet in Feiten (prelude V1).
# Variabelen gelijk aan A/B/C (rapport.md): name, order_status_url, subtotal_line_items, shipping_method, customer, ... PRELUDE van V1.
# Bouwen: py -3.12 beelden_v2.py afhaalklaar && py -3.12 bouw_v2.py afhaalklaar && py -3.12 render_v2.py afhaalklaar
import importlib

import basis_v2 as v2
import verzending_v2 as vz

V1 = importlib.import_module("afhaalklaar")
NAAM = "afhaalklaar"
PRELUDE = V1.PRELUDE

TITEL = (["KLAAR OM", "AF TE HALEN"], ".")
INTRO = ["Je bestelling ligt voor je klaar. Je kunt", "hem ophalen bij het afhaalpunt."]
STATUS = (["Bevestigd", "Klaar", "Opgehaald"], 2, 2)
STATUS_ALT = "Bevestigd en klaar om af te halen. Nog te doen: opgehaald."
KNOP = "Bekijk afhaaldetails"
NOTITIE = ["Lukt ophalen niet of heb je een vraag?", "Mail ons op info@higrip.nl met je", "bestelnummer, dan helpen we je verder."]
VOET = ["Je ontvangt deze e-mail omdat je bestelling", "op higrip.nl klaarligt om af te halen."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS)
    g.knop(KNOP)
    g.notitie(NOTITIE)
    g.voet(VOET)


def versie_v2():
    bon = ('<div style="padding-top:16px;">' + v2.label("Laat dit zien bij het afhaalpunt") + '</div>'
           '<div class="keep-white" style="font-size:34px;line-height:40px;font-weight:800;color:#FFFFFF;letter-spacing:1px;padding-top:6px;">{{ name }}</div>')
    afhalen = (v2.aanhef("je bestelling ligt klaar.", "Je bestelling ligt klaar.")
               + bon + vz.ruimte(16, lijn=True)
               + vz.twee(vz.info("Afhaalpunt", V1.LOCATIE), vz.info("Neem mee", "Bestelnummer {{ name }}"))
               + '<div style="font-size:13px;line-height:20px;color:#909194;padding-top:14px;">' + V1.DETAILS + '</div>'
               "{%- comment -%} [CHECK] openingstijden, bewaartermijn en of een ID nodig is staan niet in Feiten {%- endcomment -%}")
    inhoud = vz.inhoud("Klaar voor je", thumb=48, lus="line in subtotal_line_items", item="line", aantal="line.quantity")
    kw, kh = v2.maat(NAAM, "knop")
    rijen = [
        v2.logo_v2(),
        vz.kop_intro(NAAM, "Klaar om af te halen.", " ".join(INTRO)),
        vz.status_eigen(NAAM, STATUS_ALT),
        v2.knop_v2(v2.eigen(NAAM, "knop"), kw, KNOP, "{{ order_status_url }}", h=kh),
        v2.paneel(afhalen),
        v2.paneel(inhoud, pad_boven="16px"),
        vz.notitie(NAAM, NOTITIE),
        vz.footer(NAAM, VOET),
    ]
    return dict(onderwerp="Je bestelling {{ name }} ligt klaar",
                preheader=V1.versie_a()["preheader"],
                titel="Bestelling {{ name }} ligt klaar | HÏ Grip", rijen=rijen)
