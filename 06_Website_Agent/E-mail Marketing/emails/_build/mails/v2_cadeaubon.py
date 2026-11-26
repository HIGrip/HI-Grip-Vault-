# V2 cadeaubon (Shopify-melding Gift card created / Cadeaubon aangemaakt), 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbevolen in rapport.md): gebruiksplan (implementatie-intentie). Doel: de bon wordt gebruikt.
# Een cadeau mag energie hebben: eigen productfoto (geen persoon), geen korting, geen promo buiten de bon zelf.
# Variabelen gelijk aan A/B/C (rapport.md): gift_card.balance, code, expires_on, message, url, pass_url, customer, recipient; shop.url.
# Bouwen: py -3.12 beelden_v2.py cadeaubon && py -3.12 bouw_v2.py cadeaubon && py -3.12 render_v2.py cadeaubon
import importlib

import basis_v2 as v2
import retour_v2 as r2

V1 = importlib.import_module("cadeaubon")
NAAM = "cadeaubon"
PRELUDE = V1.PRELUDE          # voornaam, afzender, is_cadeau, vervaldatum
BON_URL = "{{ gift_card.url }}"

FOTO_BRON = "Productfoto's/PERFORMANCE GRIP SOCKS/IMG_1566.JPG"   # eigen productfoto, twee gripsokken op zwart (ook in verlaten-checkout V2)
FOTO_ALT = "Twee witte HÏ Grip-gripsokken met het zwarte grippatroon op de zool, op een zwarte achtergrond"

# ---------- tekst in beeld ----------
TITEL_CADEAU = (["EEN CADEAU", "VOOR JOU"], ".")
TITEL_ZELF = (["JE CADEAUBON", "STAAT KLAAR"], ".")
INTRO = ["Je code staat hieronder. Kies je", "gripsokken en reken af met je tegoed."]
STAPPEN = [("Kies je gripsokken", ["Op higrip.nl, in jouw maat."]),
           ("Vul je code in bij het afrekenen", ["Het bedrag gaat van je totaal af."]),
           ("Klaar voor de volgende move", ["Je saldo zie je altijd via de knop hieronder."])]
KNOP = "Bekijk je cadeaubon"
NOTITIE = ["Vraag over je cadeaubon of twijfel je", "over je maat? Mail ons op info@higrip.nl,", "dan helpen we je verder."]
VOET = ["Je ontvangt deze e-mail omdat er een", "HÏ Grip-cadeaubon voor je is aangemaakt."]


def BEELDEN(g):
    g.foto(FOTO_BRON, "foto", 552, 260, FOTO_ALT, focus=(0.5, 0.5))
    g.titel(*TITEL_CADEAU, naam="titel-cadeau")
    g.titel(*TITEL_ZELF, naam="titel")
    g.intro(INTRO)
    r2.stappen(g, STAPPEN)
    g.knop(KNOP)
    g.notitie(NOTITIE)
    g.voet(VOET)


def _stappen_alt(items):
    return " ".join(f"{i}. {t}. " + " ".join(u) for i, (t, u) in enumerate(items, 1))


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    b = lambda n, a, href=None: v2.beeld(e(n), *v2.maat(NAAM, n), a, href)
    bericht = ("{% if is_cadeau and gift_card.message != blank %}"
               '<div style="padding-top:18px;">' + v2.label("Bericht{% if afzender != '' %} van {{ afzender }}{% endif %}") +
               '<div class="keep-white" style="font-size:17px;line-height:26px;font-weight:600;color:#FFFFFF;padding-top:8px;">&ldquo;{{ gift_card.message }}&rdquo;</div></div>'
               "{% endif %}")
    paneel = ('<div class="keep-white" style="font-size:16px;line-height:24px;color:#FFFFFF;">' + V1.INTRO + '</div>'
              + bericht
              + '<div style="height:22px;font-size:0;line-height:0;">&nbsp;</div>'
              + v2.label("Saldo", "center") + '<div style="padding-top:6px;">'
              + r2.groot_bedrag("{{ gift_card.balance | money }}", V1.GELDIG) + '</div>'
              + '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>' + r2.code_vak()
              + "{%- comment -%} [CHECK] exacte naam van het cadeaubonveld in de Nederlandse checkout niet gecontroleerd. {%- endcomment -%}")
    wallet = ("{% if gift_card.pass_url %}" + v2.rij('<div style="font-size:14px;line-height:22px;color:' + v2.MUTED + ';">'
              '<a href="{{ gift_card.pass_url }}" style="color:#FFFFFF;text-decoration:underline;">Zet hem in Apple Wallet</a></div>', pad="0 40px 8px")
              + "{% endif %}")
    rijen = [
        v2.logo_v2(),
        v2.rij(v2.beeld(e("foto"), *v2.maat(NAAM, "foto"), FOTO_ALT, BON_URL, extra="border-radius:18px;"), pad="32px 24px 0"),
        v2.rij('<div>{% if is_cadeau %}' + b("titel-cadeau", "Een cadeau voor jou.") + '{% else %}' + b("titel", "Je cadeaubon staat klaar.") + '{% endif %}</div>'
               '<div style="padding-top:14px;">' + b("intro", r2.alt(INTRO)) + '</div>', pad="36px 40px 0"),
        v2.paneel(paneel, pad_boven="30px"),
        v2.rij(b("stappen", "Zo gebruik je hem: " + _stappen_alt(STAPPEN)), pad="32px 40px 0"),
        v2.knop_v2(e("knop"), 280, KNOP, BON_URL, pad="30px 40px 24px"),
        wallet,
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], r2.alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        v2.usp_strip_v2([(v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID),
                         (v2.gedeeld("usp-vragen"), "Vragen? info@higrip.nl", "mailto:" + v2.CONTACT)], pad="32px 24px 0"),
        r2.footer_service(NAAM, VOET),
    ]
    return dict(onderwerp="{{ gift_card.balance | money }} tegoed bij HÏ Grip: zo werkt het",
                preheader="Kies je gripsokken en vul je code in bij het afrekenen. " + V1.GELDIG + ".",
                titel="Je HÏ Grip-cadeaubon", rijen=rijen, extra_css=V1.CODE_CSS)
