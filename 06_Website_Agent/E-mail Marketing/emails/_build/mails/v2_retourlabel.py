# V2 retourlabel (Shopify-melding Return approved / Retour goedgekeurd), 25-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbevolen in rapport.md): de taak opgeknipt in drie stappen met de knop er direct onder.
# Doel: de klant weet in één keer wat hij moet doen. Zakelijk, geen foto, geen promo. Twee takken: met label (knop naar het
# label) en zonder label (label volgt apart, knop naar de bestelling). Tak kiest het beeld; tekst in beeld = alt.
# Variabelen gelijk aan A/B/C (rapport.md): return.deliveries (return_label.public_file_url, carrier_name, tracking_number),
# return.line_items, order.name, order.order_status_url, order.shipping_address/billing_address.first_name, customer.first_name.
# Bouwen: py -3.12 beelden_v2.py retourlabel && py -3.12 bouw_v2.py retourlabel && py -3.12 render_v2.py retourlabel
import importlib

import basis_v2 as v2
import retour_v2 as r2

V1 = importlib.import_module("retourlabel")
NAAM = "retourlabel"
PRELUDE = V1.PRELUDE          # labelurl, heeft_label, vervoerder, trackcode, voornaam, bestelling, cta_url
STATUS_URL = "{{ order.order_status_url }}"

# ---------- tekst in beeld ----------
TITEL = (["RETOUR IN", "3 STAPPEN"], ".")
INTRO_LABEL = ["Je retour is goedgekeurd.", "Meer dan dit hoef je niet te doen."]
INTRO_GEEN = ["Je retour is goedgekeurd. Je retourlabel", "volgt in een aparte mail. Daarna is het dit:"]
STAP_2 = ("Pak in en plak", ["Doe alles in een stevige verpakking.", "Plak het label erop en oude labels af."])
STAP_3 = ("Breng het weg", ["Naar een afgiftepunt van de vervoerder", "die op je label staat."])
STAPPEN_LABEL = [("Download je retourlabel", ["Met de knop hieronder. Print het uit."]), STAP_2, STAP_3]
STAPPEN_GEEN = [("Wacht op je retourlabel", ["Dat komt in een aparte mail."]), STAP_2, STAP_3]
KNOP_LABEL = "Download je retourlabel"
NOTITIE = ["Lukt het printen niet of heb je een", "vraag over je retour? Mail ons op", "info@higrip.nl, dan helpen we je verder."]
VOET = ["Je ontvangt deze e-mail omdat je een retour", "hebt aangemeld voor een bestelling op higrip.nl."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO_LABEL, naam="intro-label")
    g.intro(INTRO_GEEN, naam="intro-geen-label")
    r2.stappen(g, STAPPEN_LABEL, naam="stappen-label")
    r2.stappen(g, STAPPEN_GEEN, naam="stappen-geen-label")
    g.knop(KNOP_LABEL, naam="knop-label")
    g.notitie(NOTITIE)
    g.usp(*r2.USP_STATUS, naam="status")
    g.voet(VOET)


def _stappen_alt(items):
    return " ".join(f"{i}. {t}. " + " ".join(u) for i, (t, u) in enumerate(items, 1))


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    b = lambda n, a, href=None: v2.beeld(e(n), *v2.maat(NAAM, n), a, href)

    kop = v2.rij('<div>' + b("titel", "Retour in 3 stappen.") + '</div>'
                 '<div style="padding-top:14px;">{% if heeft_label %}' + b("intro-label", r2.alt(INTRO_LABEL))
                 + '{% else %}' + b("intro-geen-label", r2.alt(INTRO_GEEN)) + '{% endif %}</div>', pad="40px 40px 0")
    stappen = v2.rij("{% if heeft_label %}" + b("stappen-label", _stappen_alt(STAPPEN_LABEL))
                     + "{% else %}" + b("stappen-geen-label", _stappen_alt(STAPPEN_GEEN)) + "{% endif %}", pad="30px 40px 0")
    knop = v2.rij("{% if heeft_label %}" + v2.beeld(e("knop-label"), 280, 52, KNOP_LABEL, "{{ labelurl }}")
                  + "{% else %}" + v2.beeld(v2.gedeeld("knop-bestelling"), 280, 52, "Bekijk je bestelling", STATUS_URL) + "{% endif %}",
                  pad="30px 40px 40px")
    gegevens = r2.info_rijen([("Bestelling", "{{ bestelling }}"),
                              ("Vervoerder", "{{ vervoerder }}", "{% if vervoerder != '' %}", "{% endif %}"),
                              ("Trackcode retour", "{{ trackcode }}", "{% if trackcode != '' %}", "{% endif %}"),
                              ("Retourlabel", "Volgt in een aparte mail", "{% unless heeft_label %}", "{% endunless %}")])
    paneel = (v2.aanhef("dit stuur je terug.", "Dit stuur je terug.")
              + '<div style="height:14px;font-size:0;line-height:0;">&nbsp;</div>' + gegevens
              + '<div style="height:22px;font-size:0;line-height:0;">&nbsp;</div>'
              + r2.regels_lijst("{%- for line_item in return.line_items -%}", "line_item.title_without_variant | default: line_item.title",
                                "line_item.variant.title", "line_item.quantity", "line_item.image", kop="Wat je terugstuurt"))
    rijen = [
        v2.logo_v2(),
        kop,
        stappen,
        knop,
        v2.paneel(paneel),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], r2.alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        r2.service_strip(NAAM, STATUS_URL),
        r2.footer_service(NAAM, VOET, STATUS_URL),
    ]
    return dict(onderwerp="{% if return.deliveries.first.return_label.public_file_url != blank %}Je retourlabel voor {{ order.name }}{% else %}Retour {{ order.name }} is goedgekeurd{% endif %}",
                preheader="{% if heeft_label %}Label downloaden, inpakken, wegbrengen. Meer is het niet.{% else %}Goedgekeurd. Je label volgt in een aparte mail.{% endif %}",
                titel="Retour {{ bestelling }} in 3 stappen | HÏ Grip", rijen=rijen)
