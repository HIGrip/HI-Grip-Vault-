# V2 retour ontvangen (geen Shopify-standaardmelding: [CHECK] verzendtool, zie rapport.md), 26-11-2026.
# Familie van orderbevestiging/optie-d-statusbalk.html. Uitgangsversie: B (aanbevolen in rapport.md): "Binnen. Jij bent klaar".
# Doel: de open lus sluiten. De klant weet dat het pakket binnen is, dat hij niets meer hoeft te doen en dat de
# terugbetaling een eigen mail krijgt. Zakelijk, geen foto, geen promo, geen termijn (niet in Feiten).
# Variabelen gelijk aan A/B/C (rapport.md): return.line_items, order.name, order.order_status_url, adressen, customer.first_name.
# Bouwen: py -3.12 beelden_v2.py retour-ontvangen && py -3.12 bouw_v2.py retour-ontvangen && py -3.12 render_v2.py retour-ontvangen
import importlib

import basis_v2 as v2
import retour_v2 as r2

V1 = importlib.import_module("retour-ontvangen")
NAAM = "retour-ontvangen"
PRELUDE = V1.PRELUDE          # voornaam (altijd string), bestelling
STATUS_URL = "{{ order.order_status_url }}"

# ---------- tekst in beeld (één plek: BEELDEN maakt de jpg, versie_v2 gebruikt dezelfde tekst als alt) ----------
TITEL = (["BINNEN.", "JIJ BENT KLAAR"], ".")
INTRO = ["Je retour is bij ons binnen. Je hoeft", "niets meer te doen, de rest regelen wij."]
STATUS = (["Opgestuurd", "Ontvangen", "Terugbetaald"], 2, 2)
STAPPEN = [("Wij controleren je retour", ["Daar hoef jij niets voor te doen."]),
           ("Wij betalen je terug", ["Daarover krijg je een aparte mail."])]
NOTITIE = ["Vraag over je retour of over je", "terugbetaling? Mail ons op info@higrip.nl,", "dan helpen we je verder."]
VOET = ["Je ontvangt deze e-mail omdat we je retour", "voor een bestelling op higrip.nl ontvingen."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS)
    r2.stappen(g, STAPPEN)
    g.notitie(NOTITIE)
    g.usp(*r2.USP_STATUS, naam="status")
    g.voet(VOET)


def _stappen_alt(items):
    return " ".join(f"{i}. {t}. " + " ".join(u) for i, (t, u) in enumerate(items, 1))


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    b = lambda n, a, href=None: v2.beeld(e(n), *v2.maat(NAAM, n), a, href)
    paneel = (v2.aanhef("dit hebben we ontvangen.", "Dit hebben we ontvangen.", "Retour &middot; Bestelling {{ bestelling }}")
              + '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>'
              + r2.regels_lijst("{%- for line_item in return.line_items -%}", "line_item.title_without_variant | default: line_item.title",
                                "line_item.variant.title", "line_item.quantity", "line_item.image", kop="Wat we ontvingen"))
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + b("titel", "Binnen. Jij bent klaar.") + '</div>'
               '<div style="padding-top:14px;">' + b("intro", r2.alt(INTRO)) + '</div>', pad="40px 40px 0"),
        v2.rij(b("status", "Opgestuurd en ontvangen zijn gedaan. Daarna volgt: terugbetaald."), pad="30px 40px 0"),
        v2.rij(b("stappen", "Wat er nu gebeurt: " + _stappen_alt(STAPPEN)), pad="30px 40px 0"),
        v2.knop_v2(v2.gedeeld("knop-bestelling"), 280, "Bekijk je bestelling", STATUS_URL, pad="30px 40px 40px"),
        v2.paneel(paneel),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], r2.alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        r2.service_strip(NAAM, STATUS_URL),
        r2.footer_service(NAAM, VOET, STATUS_URL),
    ]
    return dict(onderwerp="Retour {{ order.name }} is binnen. Jij bent klaar",
                preheader="Je hoeft niets meer te doen. Wij controleren en betalen terug.",
                titel="Retour {{ bestelling }} binnen | HÏ Grip", rijen=rijen)
