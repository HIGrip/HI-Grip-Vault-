# V4 verlaten-checkout (26-11-2026). Teksten = FINAL-v3 (V2 + toon Lars "Hé, je bent iets vergeten", ik-vorm). Bouw = mal orderbevestiging.
# Keuzes uit V3 blijven: geen foto, geen statusbalk (voelde als een formulier), winkelwagen in de kaart en daarna één knop terug.
# Variabelen uit de prelude van FINAL-v3: voornaam, url, regels_totaal, orderkorting, verzendbedrag, tot_gratis, subtotal_price, total_price.
# Live in de kaart: alleen de winkelwagen (artikelen, bedragen) en de korte vaste woorden die bij een bedrag horen (Subtotaal, Verzending, Totaal).
import importlib

import basis_v2 as v2
import basis_v4 as v4

V2 = importlib.import_module("v2_verlaten-checkout")
MAIL = "verlaten-checkout"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel_auto("Hé, je bent iets vergeten")
    g.intro_auto("Maar geen zorgen, ik heb je winkelwagen voor je bewaard.")
    g.knop("Terug naar je winkelwagen", naam="knop")
    g.notitie(V2.NOTITIE, naam="notitie")


def rijen():
    drempel = ("{% if tot_gratis > 0 %}Nog <strong class=\"keep-white\" style=\"color:#FFFFFF;\">{{ tot_gratis | money }}</strong> tot gratis verzending."
               "{% else %}Je bestelling wordt gratis verzonden.{% endif %}")
    verzending = "{% if verzendbedrag > 0 %}{{ verzendbedrag | money }}{% elsif subtotal_price >= 3500 %}Gratis{% else %}Kies je in de checkout{% endif %}"
    mandje = (v4.aanhef("dit ligt nog in je winkelwagen.", "Dit ligt nog in je winkelwagen.")
              + '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>'
              + v2.regels_v2()
              + v2.totalen_v2([v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                               "{% if orderkorting > 0 %}" + v2.totaalrij("Korting", "&minus;{{ orderkorting | money }}") + "{% endif %}",
                               v2.totaalrij("Verzending", verzending)],
                              onder=drempel))
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        "{%- comment -%} [CHECK: korting] Er staat geen kortingscode voor de verlaten winkelwagen in Feiten & Actuele Staat. "
        "Geen korting tonen tot Team HÏ Grip er een vastlegt. {%- endcomment -%}",
        v4.kaart(mandje, pad_boven="32px"),
        v4.knop(v4.img(E("knop"), "{{ url }}")),
        v4.notitie(E("notitie")).replace("padding:40px 48px 8px", "padding:0 48px 8px"),
        v4.usp_strip(["gratis", "verzending", "retour"], pad="32px 24px 0"),
        v4.footer(),
    ]
