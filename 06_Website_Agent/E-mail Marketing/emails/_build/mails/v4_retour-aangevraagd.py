# V4 retour-aangevraagd (26-11-2026, fase 2b). Teksten = FINAL-v3 (aanvraag ontvangen + retourlabel in de hoofdrol, onderwerp Lars).
# Bouw = mal orderbevestiging: de downloadknop is nu de hoofdknop (beeld + link) in plaats van een knop in een gestippelde
# #0A0A0A-kaart (die kaart zou in Gmail-donker wit worden); bestelling, vervoerder en trackcode staan live in de bg-panel-kaart.
# Variabelen uit de prelude van FINAL-v3: heeft_label, labelurl, vervoerder, trackcode, voornaam, bestelling, return.line_items.
# [CHECK] Shopify-retourlabels alleen in VS/CA; wie de retourkosten betaalt en de geldigheid van het label staan niet in Feiten.
import basis_v4 as v4
import retour_v2 as r2

MAIL = "retour-aangevraagd"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731
STATUS_URL = "{{ order.order_status_url }}"
STAP_2 = ("Pak in en plak", ["Doe alles in een stevige verpakking.", "Plak het label erop en oude labels af."])
STAP_3 = ("Breng het weg", ["Naar een afgiftepunt van de vervoerder", "die op je label staat."])
STAPPEN = {"label": [("Print je label", ["Download het met de knop hierboven."]), STAP_2, STAP_3],
           "geen-label": [("Wacht op je retourlabel", ["Dat komt in een aparte mail."]), STAP_2, STAP_3]}


def _stappen_alt(items):
    return " ".join(f"{i}. {t}. " + " ".join(u) for i, (t, u) in enumerate(items, 1))


def BEELDEN(g):
    g.titel_auto("Je retourlabel", naam="titel-label")
    g.titel_auto("Aanvraag ontvangen", naam="titel-geen-label")
    g.intro_auto("We hebben je retouraanvraag ontvangen. Hierbij je retourlabel.", naam="intro-label")
    g.intro_auto("We hebben je retouraanvraag ontvangen. Je retourlabel volgt in een aparte mail.", naam="intro-geen-label")
    g.knop("Download je retourlabel", naam="knop-label")
    for k, items in STAPPEN.items():
        r2.stappen(g, items, naam="stappen-" + k)
        g.zet_tekst("stappen-" + k, _stappen_alt(items))
    g.notitie_auto("Vraag over je retour of twijfel je over je maat? Mail ons op info@higrip.nl, dan helpen we je verder.")


def keuze(ja, nee):
    return "{%- if heeft_label -%}" + ja + "{%- else -%}" + nee + "{%- endif -%}"


def rijen():
    titel_intro = ('<tr><td align="center" class="px" style="padding:40px 48px 0;">'
                   '<div style="padding-top:12px;">' + keuze(v4.img(E("titel-label")), v4.img(E("titel-geen-label"))) + '</div>'
                   '<div style="padding-top:14px;">' + keuze(v4.img(E("intro-label")), v4.img(E("intro-geen-label"))) + '</div></td></tr>')
    knop = keuze(v4.img(E("knop-label"), "{{ labelurl }}"), v4.img(v4.orderbev("knop-bestelling"), STATUS_URL))
    label = ("{%- if heeft_label -%}{%- if vervoerder != '' or trackcode != '' -%}"
             + v4.info_tabel([v4.info("Retourlabel", "{{ vervoerder }}{% if vervoerder != '' and trackcode != '' %} &middot; {% endif %}{{ trackcode }}")])
             + "{%- endif -%}{%- endif -%}")
    gegevens = (v4.aanhef("dit stuur je terug.", "Dit stuur je terug.", sub="Bestelling {{ bestelling }}")
                + label
                + '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>'
                + r2.regels_lijst("{%- for line_item in return.line_items -%}", "line_item.title_without_variant | default: line_item.title",
                                  "line_item.variant.title", "line_item.quantity", "line_item.image", kop="Je retourneert", thumb=56))
    return [
        v4.logo(),
        titel_intro,
        v4.knop(knop),
        v4.kaart(gegevens),
        v4.blok_keuze("heeft_label", E("stappen-label"), E("stappen-geen-label"), pad="32px 48px 0"),
        v4.notitie(E("notitie")),
        v4.usp_strip(["retour", "status", "vragen"], status_url=STATUS_URL),
        v4.footer(),
    ]
