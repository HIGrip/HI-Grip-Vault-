# Nieuwsbrief-bedankt (automatisering na aanmelding voor de nieuwsbrief; platform SendWILL, zie rapport.md).
# Drie versies op de gedeelde basis. Bouwen: py -3.12 bouw.py nieuwsbrief-bedankt
# Externe velden komen ALLEEN binnen via de hg_-namen in PRELUDE: dat zijn placeholders, geen bevestigde
# SendWILL- of Shopify-variabelen. [CHECK] vervang ze door de echte merge-tags vóór gebruik.
import basis as b

NAAM = "nieuwsbrief-bedankt"
SHOP = b.SITE + "/collections/all"
FOTO = b.SITE + "/cdn/shop/files/Tennis_gripsokken_wit.jpg?width=1104"  # productbeeld op higrip.nl (Shopify-CDN via eigen domein; cdn.shopify.com was vanaf de testmachine onbereikbaar)
REDEN = "Je ontvangt deze e-mail omdat je je aanmeldde voor de nieuwsbrief van HÏ Grip."
FOOTER_LINKS = [("Shop", SHOP), ("Afmelden", "{{ afmeld_url }}")]

PRELUDE = r"""{%- comment -%} HÏ Grip nieuwsbrief-bedankt, gebouwd met emails/_build. Feiten: 00_Brand_Core/Feiten & Actuele Staat.md.
[CHECK] SendWILL-merge-tags zijn niet bevestigd. Vervang in dit blok alleen de hg_-namen door de echte merge-tags.
Kent SendWILL geen Liquid (if/assign), kies dan vooraf de versie met of zonder code en zet de waarden direct in de tekst.
[CHECK] Of er bij aanmelding een kortingscode hoort (en welke waarde en einddatum) staat niet in Feiten: leeg laten = blok verdwijnt. {%- endcomment -%}
{%- assign voornaam = hg_voornaam | default: '' | strip -%}
{%- assign kortingscode = hg_kortingscode | default: '' | strip -%}
{%- assign korting_waarde = hg_korting_waarde | default: '' | strip -%}
{%- assign code_einddatum = hg_code_einddatum | default: '' | strip -%}
{%- assign afmeld_url = hg_afmeld_url -%}
"""

CSS = """@media only screen and (max-width:620px){
.codem{font-size:22px!important;line-height:28px!important;letter-spacing:.03em!important;}
.tabm{width:56px!important;font-size:24px!important;}
.foto{width:100%!important;height:auto!important;}
}
"""

# Ticket-stub coupon-card (Stijlgids: effen accent-tab met glyph, gestippelde scheiding, code op donkere kaart).
TAB = "{% if korting_waarde contains '%' %}%{% elsif korting_waarde contains '€' %}€{% else %}HÏ{% endif %}"
CODE_SUB = ("{%- if korting_waarde != '' -%}{{ korting_waarde }} korting{%- endif -%}"
            "{%- if korting_waarde != '' and code_einddatum != '' -%} &middot; {% endif -%}"
            "{%- if code_einddatum != '' -%}geldig tot {{ code_einddatum }}{%- endif -%}")


def ticket(groot=False, met_datum=True):
    fs, lh, tabw = (30, 36, 84) if groot else (26, 32, 72)
    if met_datum:
        sub_liquid = '{%- if korting_waarde != \'\' or code_einddatum != \'\' -%}' + CODE_SUB + '. {% endif -%}'
    else:
        sub_liquid = "{%- if korting_waarde != '' -%}{{ korting_waarde }} korting. {% endif -%}"
    sub = ('<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';padding-top:6px;">'
           + sub_liquid + 'Vul hem in bij het afrekenen.</div>')
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + b.PANEL + '" '
            'style="background-color:' + b.PANEL + ';border-radius:18px;border-collapse:separate;"><tr>'
            '<td width="' + str(tabw) + '" class="tabm" align="center" valign="middle" bgcolor="' + b.VOLT + '" '
            'style="width:' + str(tabw) + 'px;background-color:' + b.VOLT + ';border-radius:18px 0 0 18px;font-size:28px;line-height:32px;font-weight:800;color:' + b.INK + ';">'
            + TAB + '</td>'
            '<td width="2" style="width:2px;border-left:2px dashed ' + b.BG + ';font-size:0;line-height:0;">&nbsp;</td>'
            '<td valign="middle" style="padding:20px 22px;">' + b.label("Jouw code")
            + '<div class="codem keep-white" style="font-size:' + str(fs) + 'px;line-height:' + str(lh) + 'px;font-weight:800;letter-spacing:.06em;'
            'color:' + b.WHITE + ';padding-top:6px;overflow-wrap:anywhere;word-break:break-word;">{{ kortingscode }}</div>' + sub + '</td>'
            '</tr></table>')


def ticket_rij(pad="28px 24px 0", groot=False, met_datum=True):
    return ("{%- if kortingscode != '' -%}<tr><td class=\"px\" style=\"padding:" + pad + ";\">" + ticket(groot, met_datum) + "</td></tr>{%- endif -%}")


def _punten(items):
    """Korte rijen met een Volt-stip (geen opsommingstekens of emoji)."""
    rijen = ""
    for i, t in enumerate(items):
        rand = '' if i == 0 else 'border-top:1px solid ' + b.LINE + ';'
        rijen += ('<tr><td valign="top" width="22" style="width:22px;padding:14px 0;' + rand + '">'
                  '<div style="width:8px;height:8px;border-radius:4px;background-color:' + b.VOLT + ';font-size:0;line-height:0;margin-top:8px;">&nbsp;</div></td>'
                  '<td valign="top" style="padding:14px 0;font-size:15px;line-height:24px;color:' + b.SOFT + ';' + rand + '">' + t + '</td></tr>')
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + rijen + '</table>'


VERWACHTING = [
    '<strong class="keep-white" style="color:' + b.WHITE + ';">Elke drie weken één mail.</strong> Met inhoud waar je in je sport wat aan hebt.',
    '<strong class="keep-white" style="color:' + b.WHITE + ';">Jij bepaalt.</strong> Afmelden kan altijd, via de link onderaan elke mail.',
    '<strong class="keep-white" style="color:' + b.WHITE + ';">De keuze van 3500+ sporters.</strong> Wij leggen de basis, jij presteert.',
]


def versie_a():
    """A, veilig: standaard welkomstmail. Welkom, code (als die er is), één knop, wat je kunt verwachten."""
    rijen = [
        b.logo_rij(),
        b.kop("Welkom bij HÏ Grip",
              intro_html=b.voornaam_aanhef(na=", je aanmelding is binnen. ", zonder="Je aanmelding is binnen. ")
              + "Elke drie weken krijg je één mail van ons.",
              meta_html="Nieuwsbrief"),
        ticket_rij(pad="32px 24px 0"),
        b.cta_rij(SHOP, "Naar de shop", breedte=220, pad="28px 40px 8px"),
        b.kaart(b.label("Wat je kunt verwachten") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + _punten(VERWACHTING),
                pad_boven="28px"),
        b.footer(REDEN, links=FOOTER_LINKS),
    ]
    return dict(onderwerp="Welkom bij HÏ Grip",
                preheader="{% if kortingscode != '' %}Je code {{ kortingscode }} vind je in deze mail. {% endif %}Elke drie weken één mail van ons.",
                titel="Welkom bij HÏ Grip", rijen=rijen, css=CSS)


def versie_b():
    """B, psychologisch: commitment en consistentie. De aanmelding wordt benoemd als eerste stap (vaste slogan),
    daarna precies wat er komt en één kleine volgende stap."""
    tijd = b.tijdlijn([
        (True, "Aangemeld", "Vandaag. Deze mail is je bevestiging."),
        (False, "Elke drie weken", "Eén nieuwsbrief met inhoud waar je in je sport wat aan hebt."),
        (False, "Jij bepaalt", "Afmelden kan altijd, via de link onderaan elke mail."),
    ])
    rijen = [
        b.logo_rij(),
        b.kop("Je eerste stap",
              intro_html="Elke sporter is ooit begonnen met de eerste stap. "
              + b.voornaam_aanhef(met="Die van jou, ", na=", is gezet: je bent aangemeld.", zonder="Die van jou is gezet: je bent aangemeld."),
              meta_html="Nieuwsbrief"),
        b.kaart(b.label("Zo gaat het verder") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + tijd, pad_boven="32px"),
        ticket_rij(pad="16px 24px 0"),
        b.cta_rij(SHOP, "Bekijk de gripsokken", breedte=250, pad="28px 40px 8px"),
        b.footer(REDEN, links=FOOTER_LINKS),
    ]
    return dict(onderwerp="Je eerste stap is gezet",
                preheader="Je bent aangemeld voor de nieuwsbrief van HÏ Grip. Zo gaat het verder.",
                titel="Je eerste stap is gezet | HÏ Grip", rijen=rijen, css=CSS)


def versie_c():
    """C, gedurfd: beeld eerst en links uitgelijnd. Sportfoto als held, korte kop, code groot, knop links."""
    foto = ('<tr><td class="px" style="padding:24px 24px 0;"><a href="' + SHOP + '"><img class="foto" src="' + FOTO + '" width="552" '
            'alt="Tennisspeler in actie op gravel" style="display:block;width:552px;max-width:100%;height:auto;border:0;border-radius:18px;"></a></td></tr>')
    rijen = [
        b.topbalk("Nieuwsbrief"),
        foto,
        b.kop("Welkom", intro_html=b.voornaam_aanhef(met="", na=", vanaf nu krijg je elke drie weken één mail van ons. ",
                                                       zonder="Vanaf nu krijg je elke drie weken één mail van ons. ")
              + "Alleen inhoud waar je in je sport wat aan hebt. Afmelden kan altijd, onderaan elke mail.",
              meta_html="Wij leggen de basis, jij presteert.", align="left", pad="32px 40px 0", klasse="h1xl", grootte=48),
        ticket_rij(pad="28px 24px 0", groot=True),
        b.cta_rij(SHOP, "Naar de shop", breedte=220, pad="28px 40px 8px", align="left"),
        b.footer(REDEN, links=FOOTER_LINKS),
    ]
    return dict(onderwerp="{% if voornaam != '' %}{{ voornaam }}, welkom bij HÏ Grip{% else %}Welkom bij HÏ Grip{% endif %}",
                preheader="Elke drie weken één mail. Alleen inhoud waar je in je sport wat aan hebt.",
                titel="Welkom bij HÏ Grip", rijen=rijen, css=CSS)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
