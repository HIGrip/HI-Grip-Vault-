# V2 retour aangevraagd (Shopify-melding Return request received / Retourverzoek ontvangen), 25-11-2026.
# Familie van orderbevestiging/optie-d-statusbalk.html. Uitgangsversie: B (aanbevolen in rapport.md).
# Doel: geruststellen, zakelijk. De klant weet dat zijn aanvraag binnen is en dat hij nu NIETS hoeft te doen. Geen foto, geen promo.
# Variabelen gelijk aan A/B/C (rapport.md): return.line_items, return.requested_at, order.name, order.order_status_url,
# customer.first_name. Bouwen: py -3.12 beelden_v2.py retour-aangevraagd && py -3.12 bouw_v2.py retour-aangevraagd && py -3.12 render_v2.py retour-aangevraagd
import importlib

import basis_v2 as v2
import retour_v2 as r2

V1 = importlib.import_module("retour-aangevraagd")
NAAM = "retour-aangevraagd"
PRELUDE = V1.PRELUDE          # voornaam (altijd string), aanvraagdatum (NL, leeg als onbekend)
STATUS_URL = "{{ order.order_status_url }}"

# ---------- tekst in beeld (één plek: BEELDEN maakt de jpg, versie_v2 gebruikt dezelfde tekst als alt) ----------
TITEL = (["RETOUR", "AANGEVRAAGD"], ".")
INTRO = ["Je aanvraag is binnen. We bekijken hem", "en mailen je zodra hij is beoordeeld."]
STATUS = (["Aangevraagd", "Beoordeling", "Opsturen"], 1, 1)
MELDING = ("Je hoeft nu niets te doen", ["Pak nog niets in en stuur nog niets op.", "In onze volgende mail staat precies", "hoe je je retour verstuurt."])
NOTITIE = ["Vraag over je retour of twijfel je over", "je maat? Mail ons op info@higrip.nl,", "dan helpen we je verder."]
VOET = ["Je ontvangt deze e-mail omdat je een retour", "aanvroeg voor een bestelling op higrip.nl."]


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
    meta = "Bestelling {{ order.name }}{% if aanvraagdatum != '' %} &middot; aangevraagd op {{ aanvraagdatum }}{% endif %}"
    paneel = (v2.aanhef("dit stuur je terug.", "Dit stuur je terug.", meta)
              + '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>'
              + r2.regels_lijst("{%- for line_item in return.line_items -%}", "line_item.title_without_variant", "line_item.variant.title",
                                "line_item.quantity", "line_item.image", kop="Je retourneert"))
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + v2.beeld(e("titel"), *v2.maat(NAAM, "titel"), "Retour aangevraagd.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), *v2.maat(NAAM, "intro"), r2.alt(INTRO)) + '</div>', pad="40px 40px 0"),
        v2.rij(v2.beeld(e("status"), 335, 60, "Aangevraagd is gedaan. Nu: beoordeling. Daarna: opsturen."), pad="30px 40px 0"),
        r2.eigen_beeld(NAAM, "melding", MELDING[0] + ". " + r2.alt(MELDING[1]), pad="34px 40px 0"),
        v2.knop_v2(v2.gedeeld("knop-bestelling"), 280, "Bekijk je bestelling", STATUS_URL, pad="30px 40px 40px"),
        v2.paneel(paneel),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], r2.alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        r2.service_strip(NAAM, STATUS_URL),
        r2.footer_service(NAAM, VOET, STATUS_URL),
    ]
    return dict(onderwerp="Je retouraanvraag is binnen",
                preheader="Je hoeft nu niets te doen. Je krijgt een mail zodra we hem hebben beoordeeld.",
                titel="Retouraanvraag {{ order.name }} | HÏ Grip", rijen=rijen)
