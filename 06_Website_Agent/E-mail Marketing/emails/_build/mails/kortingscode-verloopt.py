# Kortingscode-verloopt (automatische herinnering dat een kortingscode nog geldig is tot de echte einddatum; platform SendWILL).
# Drie versies op de gedeelde basis. Bouwen: py -3.12 bouw.py kortingscode-verloopt
# Externe velden komen ALLEEN binnen via de hg_-namen in PRELUDE: placeholders, geen bevestigde SendWILL- of
# Shopify-variabelen. [CHECK] vervang ze door de echte merge-tags. Code, waarde en einddatum worden nooit hier gekozen.
# Eerlijkheidsregel: geen nepdeadline, geen "laatste kans", geen aftelklok. Alleen de echte einddatum van de code.
import importlib

import basis as b

nb = importlib.import_module("nieuwsbrief-bedankt")  # zelfde ticket-stub, zodat beide mails één familie zijn

NAAM = "kortingscode-verloopt"
SHOP = b.SITE + "/collections/all"
REDEN = "Je ontvangt deze e-mail omdat je een kortingscode van HÏ Grip hebt en je aangemeld bent voor onze mails."
FOOTER_LINKS = [("Shop", SHOP), ("Afmelden", "{{ afmeld_url }}")]

PRELUDE = r"""{%- comment -%} HÏ Grip kortingscode-verloopt, gebouwd met emails/_build. Feiten: 00_Brand_Core/Feiten & Actuele Staat.md.
[CHECK] SendWILL-merge-tags zijn niet bevestigd. Vervang in dit blok alleen de hg_-namen door de echte merge-tags.
hg_einddatum = de ECHTE einddatum van de code, als leesbare tekst (bv. "30 november 2026"). Geen datum bekend: leeg laten, de mail noemt dan geen datum.
[CHECK] Alleen versturen als de code nog niet gebruikt is en nog geldig is; anders klopt de mail niet.
[CHECK] code_url gebruikt de Shopify-kortingslink /discount/CODE (code wordt bij het afrekenen automatisch toegepast); test met een echte code. {%- endcomment -%}
{%- assign voornaam = hg_voornaam | default: '' | strip -%}
{%- assign kortingscode = hg_kortingscode | default: '' | strip -%}
{%- assign korting_waarde = hg_korting_waarde | default: '' | strip -%}
{%- assign einddatum = hg_einddatum | default: '' | strip -%}
{%- assign code_einddatum = einddatum -%}
{%- assign afmeld_url = hg_afmeld_url -%}
{%- capture code_url -%}https://www.higrip.nl/discount/{{ kortingscode | url_encode }}?redirect=/collections/all{%- endcapture -%}
"""

CSS = nb.CSS + """@media only screen and (max-width:620px){
.datum{font-size:24px!important;line-height:30px!important;}
}
"""

USP = [("1 werkdag", "verzonden", b.VERZENDBELEID), ("30 dagen", "retour", b.RETOURBELEID)]


def _usp(pad="28px"):
    return b.usp_strip(USP, pad_boven=pad).replace('width="33%"', 'width="50%"').replace("width:33%", "width:50%")


def versie_a():
    """A, veilig: herinnering met code, einddatum, één knop naar de shop en de vaste zekerheden."""
    rijen = [
        b.logo_rij(),
        b.kop("Je code is nog geldig",
              intro_html=b.voornaam_aanhef(na=", je hebt nog een kortingscode van HÏ Grip. ", zonder="Je hebt nog een kortingscode van HÏ Grip. ")
              + "{% if einddatum != '' %}Je kunt hem gebruiken tot {{ einddatum }}.{% else %}Je kunt hem nog gebruiken.{% endif %}",
              meta_html="Herinnering"),
        nb.ticket_rij(pad="32px 24px 0"),
        b.cta_rij("{{ code_url }}", "Naar de shop", breedte=220, pad="28px 40px 8px"),
        _usp(),
        b.footer(REDEN, links=FOOTER_LINKS),
    ]
    return dict(onderwerp="{% if einddatum != '' %}Je kortingscode is geldig tot {{ einddatum }}{% else %}Je kortingscode is nog geldig{% endif %}",
                preheader="Code {{ kortingscode }}{% if korting_waarde != '' %}, {{ korting_waarde }} korting{% endif %}. Vul hem in bij het afrekenen.",
                titel="Je kortingscode is nog geldig | HÏ Grip", rijen=rijen, css=CSS)


def versie_b():
    """B, psychologisch: frictie weghalen. Eén knop opent de shop met de code die bij het afrekenen automatisch
    wordt toegepast; overtypen hoeft niet. De druk komt niet uit schaarste maar uit gemak."""
    fallback = ('<tr><td class="px" style="padding:20px 40px 0;font-size:14px;line-height:22px;color:' + b.MUTED + ';text-align:center;" align="center">'
                'Werkt de knop niet? Vul <strong class="keep-white" style="color:' + b.WHITE + ';overflow-wrap:anywhere;word-break:break-word;">{{ kortingscode }}</strong> in bij het afrekenen.</td></tr>')
    eerlijk = b.tekst_rij("{% if einddatum != '' %}Gebruik je hem niet, dan vervalt hij na {{ einddatum }}. Meer is er niet.{% else %}"
                          "Gebruik je hem niet, dan vervalt hij vanzelf. Meer is er niet.{% endif %}",
                          pad="20px 40px 0", grootte=14, align="center")
    rijen = [
        b.logo_rij(),
        b.kop("{% if korting_waarde != '' %}{{ korting_waarde }} korting{% else %}Je korting{% endif %} in één klik",
              intro_html=b.voornaam_aanhef(na=", je code ", zonder="Je code ")
              + '<strong class="keep-white" style="color:' + b.WHITE + ';overflow-wrap:anywhere;word-break:break-word;">{{ kortingscode }}</strong> '
              + "{% if einddatum != '' %}is geldig tot {{ einddatum }}.{% else %}is nog geldig.{% endif %} "
              "Klik op de knop: bij het afrekenen wordt hij automatisch toegepast.",
              meta_html="Herinnering"),
        b.cta_rij("{{ code_url }}", "Gebruik je code", breedte=240, pad="30px 40px 0"),
        fallback,
        eerlijk,
        b.footer(REDEN, links=FOOTER_LINKS),
    ]
    return dict(onderwerp="{% if einddatum != '' %}Je code werkt nog tot {{ einddatum }}{% else %}Je code werkt nog{% endif %}",
                preheader="Eén klik: je code wordt bij het afrekenen automatisch toegepast.",
                titel="Je korting in één klik | HÏ Grip", rijen=rijen, css=CSS)


def versie_c():
    """C, gedurfd: de code is de held. Grote ticket-stub bovenaan, de einddatum groot ernaast als feit, korte tekst, knop links."""
    datum = ('{%- if einddatum != \'\' -%}<tr><td class="px" style="padding:24px 40px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
             'style="border-top:1px solid ' + b.LINE + ';border-bottom:1px solid ' + b.LINE + ';"><tr>'
             '<td valign="middle" style="padding:18px 0;">' + b.label("Geldig tot") + '</td>'
             '<td valign="middle" align="right" class="datum keep-white" style="padding:18px 0;font-size:28px;line-height:34px;font-weight:800;color:' + b.WHITE + ';">{{ einddatum }}</td>'
             '</tr></table></td></tr>{%- endif -%}')
    rijen = [
        b.topbalk("Herinnering"),
        b.kop("Je code", intro_html="", meta_html="", align="left", pad="36px 40px 0", klasse="h1xl", grootte=48),
        nb.ticket_rij(pad="20px 24px 0", groot=True, met_datum=False),
        datum,
        b.tekst_rij(b.voornaam_aanhef(met="", na=", deze code is nog van jou. ", zonder="Deze code is nog van jou. ")
                    + "Gebruik hem bij het afrekenen, of laat hem verlopen. Allebei prima.",
                    pad="24px 40px 0", grootte=16),
        b.cta_rij("{{ code_url }}", "Naar de shop", breedte=220, pad="28px 40px 8px", align="left"),
        b.footer(REDEN, links=FOOTER_LINKS),
    ]
    return dict(onderwerp="{% if einddatum != '' %}Herinnering: je code loopt tot {{ einddatum }}{% else %}Herinnering: je code loopt nog{% endif %}",
                preheader="Gebruik hem of laat hem verlopen. Geen nieuwe actie, gewoon een herinnering.",
                titel="Herinnering: je kortingscode | HÏ Grip", rijen=rijen, css=CSS)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
