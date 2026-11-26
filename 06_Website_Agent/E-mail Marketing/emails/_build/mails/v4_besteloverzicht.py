# V4 besteloverzicht (Shopify Draft order invoice, 26-11-2026). Teksten = FINAL-v3 (= V2-teksten in de opbouw van de orderbevestiging).
# Bouw = mal orderbevestiging: logo, titel, intro, statusbalk (met of zonder verzending), knop, kaart artikelen + totalen,
# kaart overzicht + adressen, notitie Lars, USP-strip, footer V3 als beelden.
# Variabelen en Liquid (kv, adressen) ongewijzigd uit mails/final_besteloverzicht.py (FINAL V3).
import importlib

import basis_v2 as v2
import basis_v4 as v4
import v2_extra_fase2a as x

V2 = importlib.import_module("v2_besteloverzicht")
F = importlib.import_module("final_besteloverzicht")
MAIL = "besteloverzicht"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel(*V2.TITEL, naam="titel")
    g.zet_tekst("titel", "Alleen nog afrekenen.")
    g.intro(V2.INTRO, naam="intro")
    g.status(*V2.STATUS_VERZ, naam="status-verzending")
    g.zet_tekst("status-verzending", "Samengesteld gedaan. Nu: afrekenen. Daarna: verzonden.")
    g.status(*V2.STATUS_ZONDER, naam="status-zonder")
    g.zet_tekst("status-zonder", "Samengesteld gedaan. Nu: afrekenen. Daarna: bevestigd.")
    g.knop(V2.KNOP, naam="knop")
    g.notitie(V2.NOTITIE, naam="notitie")


def rijen():
    status = ("{% if requires_shipping %}" + v4.img(E("status-verzending")) + "{% else %}" + v4.img(E("status-zonder")) + "{% endif %}")
    verzending = "{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}"
    onder = "{% if btw_los <= 0 and tax_price > 0 %}incl. {{ tax_price | money }} btw{% endif %}"
    artikelen = (v4.aanhef("hier is je besteloverzicht.", "Hier is je besteloverzicht.", "Bestelling {{ name }}")
                 + x.ruimte(18)
                 + x.regels_v2_korting()
                 + v2.totalen_v2([v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                                  "{% if orderkorting > 0 %}" + v2.totaalrij("Korting", "&minus;{{ orderkorting | money }}") + "{% endif %}",
                                  "{% if requires_shipping %}" + v2.totaalrij("Verzending", verzending) + "{% endif %}",
                                  "{% if btw_los > 0 %}" + v2.totaalrij("Btw", "{{ btw_los | money }}") + "{% endif %}"],
                                 onder=onder))
    overzicht = (v2.label("Overzicht")
                 + '<table role="presentation" class="ov" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;">'
                 + F.kv("Bestelling", "{{ name }}") + F.kv("Totaal", "{{ total_price | money }}")
                 + "{% if nu_betalen < total_price %}" + F.kv("Nu te betalen", "{{ nu_betalen | money }} (aanbetaling)") + "{% endif %}"
                 + "{% if heeft_reservering %}" + F.kv("Vastgehouden tot", "{{ reserveerdatum }}") + "{% endif %}"
                 + '</table>'
                 '<div style="border-top:1px solid ' + v2.LINE + ';margin-top:16px;font-size:0;line-height:0;">&nbsp;</div>'
                 '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                 + F._kolom("Bezorgadres", F.BEZORG) + F._kolom("Factuuradres", F.FACTUUR) + '</tr></table>')
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v2.rij(status, "30px 40px 0"),
        v4.knop(v4.img(E("knop"), "{{ invoice_url }}")),
        v4.kaart(artikelen),
        v4.kaart(overzicht, pad_boven="16px", binnen="24px 28px"),
        v4.notitie(E("notitie")),
        v4.usp_strip(["verzending", "retour", "vragen"]),
        v4.footer(),
    ]
