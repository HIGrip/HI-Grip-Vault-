# V2 besteloverzicht (Shopify Draft order invoice), 25-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B ("Alleen nog afrekenen", aanbevolen in rapport.md). Doel: zakelijk en makkelijk afrekenen, geen foto, geen promo.
# Variabelen gelijk aan A/B/C (rapport.md): name, invoice_url, line_items (+ applied_discounts), subtotal_price, shipping_price,
# tax_price, total_price, amount_due_now, reserve_inventory_until, requires_shipping, shipping_address, billing_address, customer.
# Bouwen: py -3.12 beelden_v2.py besteloverzicht && py -3.12 bouw_v2.py besteloverzicht && py -3.12 render_v2.py besteloverzicht
import importlib

import basis_v2 as v2
import v2_extra_fase2a as x

V1 = importlib.import_module("besteloverzicht")
NAAM = "besteloverzicht"
PRELUDE = V1.PRELUDE   # voornaam, regels_totaal, orderkorting, verzendbedrag, btw_los, nu_betalen, heeft_reservering, reserveerdatum

# ---------- tekst in beeld ----------
TITEL = (["ALLEEN NOG", "AFREKENEN"], ".")
INTRO = ["We hebben je bestelling samengesteld.", "Artikelen, maten en prijzen zijn ingevuld.", "Jij hoeft alleen nog te betalen."]
STATUS_VERZ = (["Samengesteld", "Afrekenen", "Verzonden"], 1, 1)
STATUS_ZONDER = (["Samengesteld", "Afrekenen", "Bevestigd"], 1, 1)
KNOP = "Reken je bestelling af"
NOTITIE = ["Wil je iets aanpassen aan deze bestelling,", "zoals een maat of een aantal? Mail ons op", "info@higrip.nl, dan regelen we het."]
VOET = ["Je ontvangt deze e-mail omdat HÏ Grip een", "bestelling voor je heeft samengesteld."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS_VERZ, naam="status-verzending")
    g.status(*STATUS_ZONDER, naam="status-zonder")
    g.knop(KNOP)
    g.notitie(NOTITIE)
    g.voet(VOET)


def _alt(r):
    return " ".join(r)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    status = ("{% if requires_shipping %}" + v2.beeld(e("status-verzending"), 335, 60, "Samengesteld gedaan. Nu: afrekenen. Daarna: verzonden.")
              + "{% else %}" + v2.beeld(e("status-zonder"), 335, 60, "Samengesteld gedaan. Nu: afrekenen. Daarna: bevestigd.") + "{% endif %}")
    meta = x.tekst("Bestelling {{ name }}{% if heeft_reservering %} &middot; we houden de artikelen voor je vast tot "
                   "<strong " + x.WIT + '">{{ reserveerdatum }}</strong>{% endif %}', grootte=13)
    verzending = "{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}"
    onder = ("{% if btw_los <= 0 and tax_price > 0 %}incl. {{ tax_price | money }} btw{% endif %}"
             "{% if nu_betalen < total_price %}<br>Nu te betalen (aanbetaling): <strong " + x.WIT + '">{{ nu_betalen | money }}</strong>{% endif %}')
    overzicht = (v2.aanhef("dit is je besteloverzicht.", "Dit is je besteloverzicht.", "Bestelling {{ name }}")
                 + x.ruimte(18)
                 + x.regels_v2_korting()
                 + v2.totalen_v2([v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                                  "{% if orderkorting > 0 %}" + v2.totaalrij("Korting", "−{{ orderkorting | money }}") + "{% endif %}",
                                  "{% if requires_shipping %}" + v2.totaalrij("Verzending", verzending) + "{% endif %}",
                                  "{% if btw_los > 0 %}" + v2.totaalrij("Btw", "{{ btw_los | money }}") + "{% endif %}"],
                                 onder=onder))
    rijen = [
        v2.logo_v2(),
        v2.rij('<div>' + v2.beeld(e("titel"), 520, v2.maat(NAAM, "titel")[1], "Alleen nog afrekenen.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), 335, v2.maat(NAAM, "intro")[1], _alt(INTRO)) + '</div>', pad="36px 40px 0"),
        v2.rij(status, pad="30px 40px 0"),
        v2.knop_v2(e("knop"), 280, KNOP, "{{ invoice_url }}", pad="34px 40px 0"),
        v2.rij(meta, pad="14px 40px 36px"),
        v2.paneel(overzicht),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], _alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        v2.usp_strip_v2([(v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID),
                         (v2.gedeeld("usp-vragen"), "Vragen? info@higrip.nl", "mailto:" + v2.CONTACT)], pad="32px 24px 0"),
        v2.footer_v2([v2.LINK_VERZENDING, v2.LINK_RETOUR], e("voet"), v2.maat(NAAM, "voet")[1],
                     "Ga door waar anderen stoppen. " + _alt(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="Alleen nog afrekenen: bestelling {{ name }}",
                preheader="Artikelen en prijzen zijn ingevuld. Jij klikt op afrekenen, wij versturen.",
                titel="Bestelling {{ name }}: alleen nog afrekenen | HÏ Grip", rijen=rijen)
