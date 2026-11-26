# V2 verlaten checkout ("winkelwagen vergeten"), 25-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbevolen in rapport.md). Doel: verleiden mag. Beeldtaal en energie uit Lars' voorbeeld
# HiGripMedia/Content - HÏ Grip/Emailmarketing/VERLATEN WINKELWAGEN #1.png ("KLAAR VOOR DE VOLGENDE MOVE?", sok op zwart),
# zonder korting: er staat geen kortingscode voor deze mail in Feiten & Actuele Staat ([CHECK] in de mail en rapport.md).
# Variabelen gelijk aan A/B/C (zie rapport.md): url, subtotal_line_items, subtotal_price, shipping_price, total_price,
# shipping_address/billing_address/customer.first_name, hg_afmeld_url (PLACEHOLDER).
# Bouwen: py -3.12 beelden_v2.py verlaten-checkout && py -3.12 bouw_v2.py verlaten-checkout && py -3.12 render_v2.py verlaten-checkout
import importlib

import basis_v2 as v2

V1 = importlib.import_module("verlaten-checkout")
NAAM = "verlaten-checkout"
PRELUDE = V1.PRELUDE          # voornaam, regels_totaal, orderkorting, verzendbedrag, tot_gratis, heeft_maat, afmeld_url
FOTO_BRON = "Productfoto's/PERFORMANCE GRIP SOCKS/IMG_1566.JPG"   # eigen productfoto, twee gripsokken op zwart
FOTO_ALT = "Twee witte HÏ Grip-gripsokken met het zwarte grippatroon op de zool, op een zwarte achtergrond"

# ---------- tekst in beeld (één plek: BEELDEN maakt de jpg, versie_v2 gebruikt dezelfde tekst als alt) ----------
TITEL = (["KLAAR VOOR DE", "VOLGENDE MOVE"], "?")
INTRO = ["Je selectie wacht nog op je.", "Rond af, dan gaat je bestelling", "binnen 1 werkdag de deur uit."]
STATUS = (["Gekozen", "Checkout", "Afrekenen"], 2, 2)
KNOP = "Ga verder met afrekenen"
NOTITIE = ["Twijfel je nog over je maat of heb je", "een andere vraag? Mail ons op", "info@higrip.nl, dan helpen we je verder."]
USP_GRATIS = ("Gratis", "vanaf €35")
VOET = ["Je ontvangt deze e-mail omdat je bij HÏ Grip een", "bestelling bent begonnen maar nog niet hebt afgerekend."]


def BEELDEN(g):
    g.foto(FOTO_BRON, "foto", 552, 300, FOTO_ALT, focus=(0.5, 0.5))
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS)
    g.knop(KNOP)
    g.notitie(NOTITIE)
    g.usp(*USP_GRATIS, naam="gratis")
    g.link("Afmelden", "afmelden")
    g.voet(VOET)


def _alt(regels):
    return " ".join(regels)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    titel_alt = "Klaar voor de volgende move?"
    status_alt = "Gekozen en checkout gedaan. Nog te doen: afrekenen."
    notitie_alt = _alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"
    voet_alt = "Ga door waar anderen stoppen. " + _alt(VOET) + " © HÏ Grip"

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
        v2.rij(v2.beeld(e("foto"), 552, 300, FOTO_ALT, "{{ url }}", extra="border-radius:18px;"), pad="32px 24px 0"),
        v2.rij('<div>' + v2.beeld(e("titel"), 520, 96, titel_alt) + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), 335, 78, _alt(INTRO)) + '</div>', pad="36px 40px 0"),
        v2.rij(v2.beeld(e("status"), 335, 60, status_alt), pad="30px 40px 0"),
        "{%- comment -%} [CHECK: korting] Er staat geen kortingscode voor de verlaten winkelwagen in Feiten & Actuele Staat. "
        "Geen korting tonen tot Team HÏ Grip er een vastlegt. {%- endcomment -%}",
        v2.knop_v2(e("knop"), 280, KNOP, "{{ url }}"),
        v2.paneel(mandje),
        v2.notitie_v2(e("notitie"), 178, notitie_alt),
        v2.usp_strip_v2([(e("usp-gratis"), "Gratis verzending vanaf €35", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID)], pad="32px 24px 0"),
        v2.footer_v2([v2.LINK_VERZENDING, v2.LINK_RETOUR, (e("link-afmelden"), v2.maat(NAAM, "link-afmelden")[0], "Afmelden", "{{ afmeld_url }}")],
                     e("voet"), 76, voet_alt),
    ]
    return dict(onderwerp="Klaar voor de volgende move?",
                preheader="Je selectie wacht nog op je. Rond af en we versturen binnen 1 werkdag.",
                titel="Je winkelwagen | HÏ Grip", rijen=rijen)
