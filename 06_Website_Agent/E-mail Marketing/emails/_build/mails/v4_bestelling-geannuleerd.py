# V4 bestelling-geannuleerd (26-11-2026, fase 2b). Teksten = FINAL-v3 (V2 + footer V3 + onderwerp Lars). Bouw = mal
# orderbevestiging. GEEN promo. Geen statusbalk: een annulering heeft geen vervolgstappen om te tonen (zoals V3).
# Variabelen uit de prelude van FINAL-v3: voornaam, waarom, annuleerdatum, geld (terug/niet/deels/open), betaling,
# regels_totaal, orderkorting, verzendbedrag, total_price, tax_price. Geen termijn (staat niet in Feiten).
# De vaste uitleg per geldsituatie (V3: live in het paneel) is nu een beeld per tak onder de kaart; 'Via <betaalmethode>.' blijft live.
import basis_v4 as v4

MAIL = "bestelling-geannuleerd"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731
GELD = [("terug", "Hoe snel het op je rekening staat, hangt af van je bank."),
        ("niet", "Je betaling is vervallen. Je betaalt niets voor deze bestelling."),
        ("deels", "Een deel is teruggestort. Op je bestelpagina zie je welk bedrag."),
        ("open", "We regelen de terugbetaling en sturen je een bevestiging zodra die verwerkt is.")]


def BEELDEN(g):
    g.titel_auto("Bestelling geannuleerd")
    g.intro_auto("We versturen niets. Hieronder lees je wat er met je geld gebeurt.")
    for k, t in GELD:
        g.blok(None, t, "geld-" + k)
    g.notitie_auto("Klopt dit niet of heb je een vraag? Mail ons op info@higrip.nl met je bestelnummer, dan zoeken we het uit.")


def _geld_uitleg():
    t = ""
    for i, (k, _) in enumerate(GELD):
        if k == "open":
            t += "{%- else -%}"
        else:
            t += ("{%- if " if i == 0 else "{%- elsif ") + "geld == '" + k + "' -%}"
        t += v4.img(E("geld-" + k))
    return v4.v2.rij(t + "{%- endif -%}", "24px 48px 0")


def rijen():
    x = __import__("v2_extra_fase2a")
    waarom = " is geannuleerd{% if waarom != '' %} {{ waarom }}{% endif %}."
    bedrag_label = "{% if geld == 'terug' %}Teruggestort{% elsif geld == 'niet' %}Afgeschreven{% elsif geld == 'deels' %}Bestelbedrag{% else %}Betaald bedrag{% endif %}"
    bedrag = "{% if geld == 'niet' %}{{ 0 | money }}{% else %}{{ total_price | money }}{% endif %}"
    via = "{% if geld == 'terug' %}Via {% if betaling != '' %}{{ betaling }}{% else %}je betaalmethode{% endif %}.{% endif %}"
    geld = (v4.aanhef("je bestelling {{ name }}" + waarom, "Je bestelling {{ name }}" + waarom, "Geannuleerd op {{ annuleerdatum }}")
            + '<div style="height:18px;line-height:18px;font-size:0;">&nbsp;</div>'
            + '<div style="border-top:1px solid ' + v4.LINE + ';padding-top:16px;">'
            + x.bedrag_blok(bedrag_label, bedrag, via) + '</div>')
    verzending = "{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}"
    overzicht = (v4.v2.label("Geannuleerde bestelling") + '<div style="height:12px;line-height:12px;font-size:0;">&nbsp;</div>'
                 + v4.v2.regels_v2()
                 + v4.v2.totalen_v2([v4.v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                                     "{% if orderkorting > 0 %}" + v4.v2.totaalrij("Korting", "−{{ orderkorting | money }}") + "{% endif %}",
                                     v4.v2.totaalrij("Verzending", verzending)],
                                    onder="{% if tax_price > 0 %}incl. {{ tax_price | money }} btw{% endif %}"))
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v4.knop(v4.img(v4.orderbev("knop-bestelling"), "{{ order_status_url }}")),
        v4.kaart(geld),
        _geld_uitleg(),
        v4.kaart(overzicht, pad_boven="28px"),
        v4.notitie(E("notitie")),
        v4.usp_strip(["status", "retour", "vragen"]),
        v4.footer(),
    ]
