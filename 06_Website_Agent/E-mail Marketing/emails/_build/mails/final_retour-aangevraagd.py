# FINAL retour-aangevraagd (V3, _BRIEFING-V3.md, 26-11-2026): "We hebben je retouraanvraag ontvangen, hierbij je retourlabel".
# Nieuwe opbouw: het retourlabel en de downloadknop hebben de hoofdrol. De losse retourlabel-mail vervalt (Lars 25-11).
# Trigger: het label bestaat pas als de retour is goedgekeurd en er een label is geüpload. Daarom draait deze mail op de
# variabelen van Shopify > Meldingen > Retouren > Retour goedgekeurd (Return approved), dezelfde als retourlabel:
# return.deliveries[].return_label.public_file_url, carrier_name, tracking_number, return.line_items, order.name,
# order.order_status_url, order.shipping_address/billing_address.first_name, customer.first_name
# (help.shopify.com/en/manual/fulfillment/setup/notifications/exchange-notifications/return-approved).
# Welke melding hij vervangt is [BESLISSING LARS] (rapport.md). Zonder label: tak 'aanvraag ontvangen, label volgt'.
# Familie V2 (basis_v2, retour_v2), geen foto, geen promo. Bouwen: py -3.12 final_fase2b.py retour-aangevraagd
import importlib

import basis_v2 as v2
import footer_v3
import retour_v2 as r2

LABEL_V1 = importlib.import_module("retourlabel")          # PRELUDE: labelurl, heeft_label, vervoerder, trackcode, voornaam, bestelling
V2M = importlib.import_module("v2_retour-aangevraagd")    # notitie en usp-status van V2 (al gemaakt, zelfde tekst)
NAAM = "retour-aangevraagd"
BASIS = "nieuw"
STATUS_URL = "{{ order.order_status_url }}"
PRELUDE = ("{%- comment -%} HÏ Grip retouraanvraag ontvangen + retourlabel (FINAL V3). Variabelen van Return approved, zie rapport.md. "
           "[BESLISSING LARS] welke Shopify-melding deze template krijgt. {%- endcomment -%}\n" + LABEL_V1.PRELUDE)

# ---------- tekst in beeld (één plek: BEELDEN maakt de jpg, de alt gebruikt dezelfde tekst) ----------
TITEL_LABEL = (["JE", "RETOURLABEL"], ".")
TITEL_GEEN = (["AANVRAAG", "ONTVANGEN"], ".")
INTRO_LABEL = ["We hebben je retouraanvraag ontvangen.", "Hierbij je retourlabel."]
INTRO_GEEN = ["We hebben je retouraanvraag ontvangen.", "Je retourlabel volgt in een aparte mail."]
KNOP_LABEL = "Download je retourlabel"
STAP_2 = ("Pak in en plak", ["Doe alles in een stevige verpakking.", "Plak het label erop en oude labels af."])
STAP_3 = ("Breng het weg", ["Naar een afgiftepunt van de vervoerder", "die op je label staat."])
STAPPEN_LABEL = [("Print je label", ["Download het met de knop hierboven."]), STAP_2, STAP_3]
STAPPEN_GEEN = [("Wacht op je retourlabel", ["Dat komt in een aparte mail."]), STAP_2, STAP_3]


def BEELDEN(g):
    g.titel(*TITEL_LABEL, naam="final-titel-label")
    g.titel(*TITEL_GEEN, naam="final-titel-geen-label")
    g.intro(INTRO_LABEL, naam="final-intro-label")
    g.intro(INTRO_GEEN, naam="final-intro-geen-label")
    g.knop(KNOP_LABEL, naam="final-knop-label")
    r2.stappen(g, STAPPEN_LABEL, naam="final-stappen-label")
    r2.stappen(g, STAPPEN_GEEN, naam="final-stappen-geen-label")


def _b(n, a, href=None):
    return v2.beeld(v2.eigen(NAAM, n), *v2.maat(NAAM, n), a, href)


def _stappen_alt(items):
    return " ".join(f"{i}. {t}. " + " ".join(u) for i, (t, u) in enumerate(items, 1))


def label_kaart():
    """De held: het retourlabel als kaart met gestippelde rand (zoals code_vak, wit en grijs, geen Volt), met bestelling,
    vervoerder en trackcode als live tekst en de downloadknop erin. Kaart in #0A0A0A, zodat de knop-jpg naadloos staat."""
    vt = ("{%- if vervoerder != '' or trackcode != '' -%}<div style=\"font-size:14px;line-height:22px;color:" + v2.MUTED + ";padding-top:4px;word-break:break-all;\">"
          "{{ vervoerder }}{% if vervoerder != '' and trackcode != '' %} &middot; {% endif %}{{ trackcode }}</div>{%- endif -%}")
    return ('<tr><td class="px" style="padding:30px 24px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#0A0A0A" '
            'style="background-color:#0A0A0A;border:2px dashed #909194;border-radius:18px;border-collapse:separate;"><tr><td align="center" style="padding:30px 20px 32px;">'
            + v2.label("Retourlabel", "center")
            + '<div class="keep-white" style="font-size:24px;line-height:32px;font-weight:700;color:#FFFFFF;padding-top:8px;">Bestelling {{ bestelling }}</div>'
            + vt
            + '<div style="padding-top:22px;">' + v2.beeld(v2.eigen(NAAM, "final-knop-label"), 280, 52, KNOP_LABEL, "{{ labelurl }}") + '</div>'
            '</td></tr></table></td></tr>')


def versie_final():
    kop = v2.rij('<div>{% if heeft_label %}' + _b("final-titel-label", "Je retourlabel.") + '{% else %}' + _b("final-titel-geen-label", "Aanvraag ontvangen.")
                 + '{% endif %}</div><div style="padding-top:14px;">{% if heeft_label %}' + _b("final-intro-label", r2.alt(INTRO_LABEL))
                 + '{% else %}' + _b("final-intro-geen-label", r2.alt(INTRO_GEEN)) + '{% endif %}</div>', pad="40px 40px 0")
    held = ("{%- if heeft_label -%}" + label_kaart() + "{%- else -%}"
            + v2.knop_v2(v2.gedeeld("knop-bestelling"), 280, "Bekijk je bestelling", STATUS_URL, pad="30px 40px 0") + "{%- endif -%}")
    stappen = v2.rij("{% if heeft_label %}" + _b("final-stappen-label", _stappen_alt(STAPPEN_LABEL))
                     + "{% else %}" + _b("final-stappen-geen-label", _stappen_alt(STAPPEN_GEEN)) + "{% endif %}", pad="34px 40px 36px")
    paneel = (v2.aanhef("dit stuur je terug.", "Dit stuur je terug.")
              + '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>'
              + r2.regels_lijst("{%- for line_item in return.line_items -%}", "line_item.title_without_variant | default: line_item.title",
                                "line_item.variant.title", "line_item.quantity", "line_item.image", kop="Je retourneert"))
    rijen = [
        v2.logo_v2(),
        kop,
        held,
        stappen,
        v2.paneel(paneel),
        v2.notitie_v2(v2.eigen(NAAM, "notitie"), v2.maat(NAAM, "notitie")[1], r2.alt(V2M.NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        r2.service_strip(NAAM, STATUS_URL),
        footer_v3.footer_v3(),
    ]
    return dict(familie="V2",
                onderwerp="{% if return.deliveries.first.return_label.public_file_url != blank %}Je retourlabel voor {{ order.name }}{% else %}Je retouraanvraag is binnen{% endif %}",
                preheader="{% if heeft_label %}We hebben je retouraanvraag ontvangen. Hierbij je retourlabel.{% else %}We hebben je retouraanvraag ontvangen. Je label volgt apart.{% endif %}",
                titel="Retourlabel {{ order.name }} | HÏ Grip", rijen=rijen)
