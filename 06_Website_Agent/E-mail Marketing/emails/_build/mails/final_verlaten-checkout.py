# FINAL verlaten checkout (V3, _BRIEFING-V3.md, 26-11-2026). Basis: V2 (mails/v2_verlaten-checkout.py), op verzoek van Lars "veel beter":
# toon "Hé, je bent iets vergeten. Maar geen zorgen...", luchtig en persoonlijk, daarna de winkelwagen en één knop terug.
# Weg tegenover V2: de grote foto bovenaan en de statusbalk (Gekozen/Checkout/Afrekenen voelde als een formulier), de oude footer.
# Variabelen gelijk aan V2 (rapport.md): url, subtotal_line_items, subtotal_price, shipping_price, total_price, customer/shipping_address/billing_address.
# Bouwen: py -3.12 bouw_final_nieuw.py verlaten-checkout
import importlib

import basis_v2 as v2
import footer_v3

V2 = importlib.import_module("v2_verlaten-checkout")
NAAM = "verlaten-checkout"
_AFMELD = "{%- assign afmeld_url = hg_afmeld_url -%}\n"
assert _AFMELD in V2.PRELUDE
# afmeld_url is niet meer nodig: footer V3 heeft geen afmeldvariabele (Shopify-melding, [CHECK: afmeldlink] in de footer).
PRELUDE = V2.PRELUDE.replace(_AFMELD, "")

# ---------- tekst in beeld (één plek: BEELDEN maakt de jpg, versie_final gebruikt dezelfde tekst als alt) ----------
TITEL = (["HÉ, JE BENT IETS", "VERGETEN"], ".")
INTRO = ["Maar geen zorgen, ik heb je", "winkelwagen voor je bewaard."]   # ik-vorm van Lars (onderwerpen.py, 26-11-2026)
KNOP = "Terug naar je winkelwagen"


def BEELDEN(g):
    g.titel(*TITEL, naam="final-titel")
    g.intro(INTRO, naam="final-intro")
    g.knop(KNOP, naam="final-knop")


def versie_final():
    e = lambda n: v2.eigen(NAAM, n)
    m = lambda n: v2.maat(NAAM, n)
    drempel = ("{% if tot_gratis > 0 %}Nog <strong class=\"keep-white\" style=\"color:#FFFFFF;\">{{ tot_gratis | money }}</strong> tot gratis verzending."
               "{% else %}Je bestelling wordt gratis verzonden.{% endif %}")
    verzending = "{% if verzendbedrag > 0 %}{{ verzendbedrag | money }}{% elsif subtotal_price >= 3500 %}Gratis{% else %}Kies je in de checkout{% endif %}"
    mandje = (v2.aanhef("dit ligt nog in je winkelwagen.", "Dit ligt nog in je winkelwagen.")
              + '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>'
              + v2.regels_v2()
              + v2.totalen_v2([v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                               "{% if orderkorting > 0 %}" + v2.totaalrij("Korting", "&minus;{{ orderkorting | money }}") + "{% endif %}",
                               v2.totaalrij("Verzending", verzending)],
                              onder=drempel))
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + v2.beeld(e("final-titel"), 520, m("final-titel")[1], "Hé, je bent iets vergeten.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("final-intro"), 335, m("final-intro")[1], " ".join(INTRO)) + '</div>', pad="40px 40px 32px"),
        "{%- comment -%} [CHECK: korting] Er staat geen kortingscode voor de verlaten winkelwagen in Feiten & Actuele Staat. "
        "Geen korting tonen tot Team HÏ Grip er een vastlegt. {%- endcomment -%}",
        v2.paneel(mandje),
        v2.knop_v2(e("final-knop"), 280, KNOP, "{{ url }}", pad="32px 40px 0"),
        v2.notitie_v2(e("notitie"), m("notitie")[1], " ".join(V2.NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip", pad="40px 48px 8px"),
        v2.usp_strip_v2([(e("usp-gratis"), "Gratis verzending vanaf €35", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID)], pad="32px 24px 0"),
        footer_v3.footer_v3(),
    ]
    return dict(familie="V2", onderwerp="Hé, je bent iets vergeten",
                preheader="Maar geen zorgen, we hebben je winkelwagen voor je bewaard.",
                titel="Je winkelwagen | HÏ Grip", rijen=rijen)
