# FINAL besteloverzicht (Shopify Draft order invoice), V3 26-11-2026 (_BRIEFING-V3.md): "bijna hetzelfde als de orderbevestiging,
# alleen aanpassen wat het doel anders maakt". Opbouw 1-op-1 van 06_Website_Agent/E-mail Marketing/orderbevestiging/optie-d-statusbalk.html
# (bouwer orderbevestiging/_build/bouw_d.py): logo, titel, intro, statusbalk, knop, paneel artikelen + totalen, paneel overzicht + adressen,
# notitie Lars, servicebalk, footer. De fouten uit de referentie (bgcolor= + VOLT + r, extra </td></tr></table>) zitten hier niet in.
# Wat anders is omdat het doel anders is (betalen in plaats van bevestigen):
#   titel/intro/status/knop uit V2 (ALLEEN NOG AFREKENEN, Samengesteld > Afrekenen > Verzonden/Bevestigd, knop naar invoice_url),
#   overzicht zonder besteldatum, verzend- en betaalmethode (staan niet in de Draft order-variabelen), wel reservering en aanbetaling,
#   notitie over aanpassen (uit V2), geen Instagram-knop (één doel: afrekenen; Instagram staat in de footer).
# Variabelen gelijk aan V2 (rapport.md): name, invoice_url, line_items (+ applied_discounts), subtotal_price, shipping_price, tax_price,
# total_price, amount_due_now, reserve_inventory_until, requires_shipping, shipping_address, billing_address, customer.
# Bouwen: py -3.12 bouw_final_nieuw.py besteloverzicht   (geen nieuwe beelden: alles bestaat al in V2 of in de orderbevestiging)
import importlib

import basis_v2 as v2
import footer_v3
import v2_extra_fase2a as x

V2 = importlib.import_module("v2_besteloverzicht")
NAAM = "besteloverzicht"
PRELUDE = V2.PRELUDE
MUTED, LINE = v2.MUTED, v2.LINE


def BEELDEN(g):
    pass   # hergebruik: titel, intro, status-verzending, status-zonder, knop en notitie uit V2


def kv(k, v):
    """Regel in het overzichtspaneel, zoals kv() in bouw_d.py."""
    return ('<tr><td style="padding:3px 12px 3px 0;font-size:14px;line-height:22px;color:' + MUTED + ';white-space:nowrap;">' + k +
            '</td><td style="padding:3px 0;font-size:14px;line-height:22px;color:#FFFFFF;" class="keep-white">' + v + '</td></tr>')


def _kolom(kop, inhoud):
    return ('<td width="50%" valign="top" style="width:50%;padding:14px 12px 0 0;">'
            '<div style="font-size:10px;line-height:14px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:' + MUTED + ';">' + kop + '</div>'
            '<div class="keep-white" style="font-size:12px;line-height:18px;color:#D6D6D9;padding-top:4px;">' + inhoud + '</div></td>')


def _adres(a):
    return ('{{ ' + a + '.name }}<br><span style="color:#909194;">{{ ' + a + '.address1 }}{% if ' + a + '.address2 != blank %} {{ ' + a + '.address2 }}{% endif %}, '
            '{{ ' + a + '.zip }} {{ ' + a + '.city }}{% if ' + a + '.country != "Nederland" and ' + a + '.country != "Netherlands" %}, {{ ' + a + '.country }}{% endif %}</span>')


BEZORG = "{% if requires_shipping and shipping_address.address1 != blank %}" + _adres("shipping_address") + "{% else %}-{% endif %}"
FACTUUR = ("{%- if billing_address.address1 == blank or billing_address.address1 == shipping_address.address1 and billing_address.zip == shipping_address.zip -%}"
           "{% if requires_shipping %}Gelijk aan bezorgadres{% else %}-{% endif %}{%- else -%}" + _adres("billing_address") + "{%- endif -%}")


def versie_final():
    e = lambda n: v2.eigen(NAAM, n)
    m = lambda n: v2.maat(NAAM, n)
    status = ("{% if requires_shipping %}" + v2.beeld(e("status-verzending"), 335, 60, "Samengesteld gedaan. Nu: afrekenen. Daarna: verzonden.")
              + "{% else %}" + v2.beeld(e("status-zonder"), 335, 60, "Samengesteld gedaan. Nu: afrekenen. Daarna: bevestigd.") + "{% endif %}")
    verzending = "{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}"
    onder = "{% if btw_los <= 0 and tax_price > 0 %}incl. {{ tax_price | money }} btw{% endif %}"
    artikelen = (v2.aanhef("hier is je besteloverzicht.", "Hier is je besteloverzicht.", "Bestelling {{ name }}")
                 + x.ruimte(18)
                 + x.regels_v2_korting()
                 + v2.totalen_v2([v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                                  "{% if orderkorting > 0 %}" + v2.totaalrij("Korting", "&minus;{{ orderkorting | money }}") + "{% endif %}",
                                  "{% if requires_shipping %}" + v2.totaalrij("Verzending", verzending) + "{% endif %}",
                                  "{% if btw_los > 0 %}" + v2.totaalrij("Btw", "{{ btw_los | money }}") + "{% endif %}"],
                                 onder=onder))
    overzicht = (v2.label("Overzicht")
                 + '<table role="presentation" class="ov" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;">'
                 + kv("Bestelling", "{{ name }}") + kv("Totaal", "{{ total_price | money }}")
                 + "{% if nu_betalen < total_price %}" + kv("Nu te betalen", "{{ nu_betalen | money }} (aanbetaling)") + "{% endif %}"
                 + "{% if heeft_reservering %}" + kv("Vastgehouden tot", "{{ reserveerdatum }}") + "{% endif %}"
                 + '</table>'
                 '<div style="border-top:1px solid ' + LINE + ';margin-top:16px;font-size:0;line-height:0;">&nbsp;</div>'
                 '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                 + _kolom("Bezorgadres", BEZORG) + _kolom("Factuuradres", FACTUUR) + '</tr></table>')
    rijen = [
        v2.logo_v2(),
        v2.rij('<div style="padding-top:12px;">' + v2.beeld(e("titel"), 520, m("titel")[1], "Alleen nog afrekenen.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), 335, m("intro")[1], " ".join(V2.INTRO)) + '</div>', pad="40px 48px 0"),
        v2.rij(status, pad="30px 40px 0"),
        v2.knop_v2(e("knop"), 280, V2.KNOP, "{{ invoice_url }}", pad="34px 40px 44px"),
        v2.paneel(artikelen),
        v2.paneel(overzicht, pad_boven="16px", binnen="24px 28px"),
        v2.notitie_v2(e("notitie"), m("notitie")[1], " ".join(V2.NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip", pad="40px 48px 8px"),
        v2.usp_strip_v2([(v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID),
                         (v2.gedeeld("usp-vragen"), "Vragen? info@higrip.nl", "mailto:" + v2.CONTACT)], pad="16px 24px 0"),
        footer_v3.footer_v3(),
    ]
    return dict(familie="V2", onderwerp="Alleen nog afrekenen: bestelling {{ name }}",
                preheader="Artikelen en prijzen zijn ingevuld. Jij klikt op afrekenen, wij versturen.",
                titel="Besteloverzicht {{ name }} | HÏ Grip", rijen=rijen)
