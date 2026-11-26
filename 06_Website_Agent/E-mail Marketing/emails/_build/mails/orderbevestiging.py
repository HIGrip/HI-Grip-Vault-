# Orderbevestiging (Shopify > Instellingen > Meldingen > Klantmeldingen > Orderbevestiging).
# Drie versies op de gedeelde basis. Bouwen: py -3.12 bouw.py orderbevestiging
import basis as b

NAAM = "orderbevestiging"
REDEN = "Je ontvangt deze e-mail omdat je een bestelling plaatste op higrip.nl."
PRELUDE = ('{%- comment -%} HÏ Grip orderbevestiging, gebouwd met emails/_build. Feiten: 00_Brand_Core/Feiten & Actuele Staat.md. {%- endcomment -%}\n'
           + b.ORDER_PRELUDE)

INTRO_VERVOLG = ('{% if is_pickup %}Je koos voor afhalen bij {{ shipping_method.title }}. Je krijgt een mail zodra hij klaarligt.'
                 '{% elsif is_local %}Je koos voor lokale levering. Je krijgt een bericht zodra we onderweg zijn.'
                 '{% else %}Binnen 1 werkdag gaat hij de deur uit.{% endif %}')


def _overzicht_kaart():
    return b.kaart(b.label("Overzicht")
                   + b.twee_kolommen([(b.info_blok(b.BEZORGING_LABEL, b.BEZORGING_WAARDE), b.info_blok("Factuuradres", b.FACTUURADRES)),
                                      (b.info_blok("Verzendmethode", '{{ shipping_method.title | default: "Zie je bestelling" }}'), b.info_blok("Betaalmethode", b.BETAALMETHODE))]))


def _artikelen_kaart():
    return b.kaart('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td>' + b.label("Artikelen") + '</td>'
                   '<td align="right">' + b.label("Prijs", "right") + '</td></tr></table>'
                   '<div style="height:10px;line-height:10px;font-size:0;">&nbsp;</div>' + b.orderregels() + b.totalen(), pad_boven="28px")


def _vragen(pad="28px 40px 0"):
    return b.tekst_rij('Vragen? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE) + '. Je kunt ook gewoon op deze mail antwoorden.',
                       pad=pad, grootte=14, align="center")


USP = [("1 werkdag", "verzonden", b.VERZENDBELEID), ("30 dagen", "retour", b.RETOURBELEID)]


def versie_a():
    """A, veilig: volgorde van de Shopify-standaard (kop, knop, artikelen, klantgegevens) in de stijl van de referentie."""
    rijen = [
        b.logo_rij(),
        b.kop("Je bestelling is bevestigd", intro_html=b.voornaam_aanhef(na=", je bestelling is rond. ", zonder="Je bestelling is rond. ") + INTRO_VERVOLG,
              meta_html="Bestelling {{ name }} &middot; {{ besteldatum }}"),
        '{%- if is_shipping -%}' + b.statusbalk(["Bevestigd", "Verzonden", "Bezorgd"], gedaan=1) + '{%- endif -%}',
        b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=250),
        _artikelen_kaart(),
        _overzicht_kaart(),
        '{%- if is_shipping -%}' + b.usp_strip(USP, pad_boven="28px").replace('width="33%"', 'width="50%"').replace("width:33%", "width:50%") + '{%- endif -%}',
        _vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Bestelling {{ name }} is bevestigd",
                preheader="Bestelling {{ name }} van {{ besteldatum }}. {% if is_shipping %}Binnen 1 werkdag verzonden.{% else %}Alles staat hieronder.{% endif %}",
                titel="Bestelling {{ name }} bevestigd | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: verwachting managen. Een tijdlijn van wat er nu gebeurt, vóór het bonnetje."""
    stap2 = ('{% if is_pickup %}Wij leggen hem klaar{% elsif is_local %}Wij maken hem klaar{% else %}Wij pakken hem in{% endif %}',
             '{% if is_pickup %}Je krijgt een mail zodra je hem kunt ophalen bij {{ shipping_method.title }}.'
             '{% elsif is_local %}Je krijgt een bericht zodra we onderweg zijn.'
             '{% else %}Binnen 1 werkdag verzonden. Je krijgt een mail zodra hij onderweg is.{% endif %}')
    stap3 = ('{% if is_pickup %}Jij haalt hem op{% else %}Bij jou{% endif %}',
             '{% if is_pickup %}Neem je bestelnummer {{ name }} mee.{% else %}{{ shipping_address.address1 }}, {{ shipping_address.city }}{% endif %}')
    tijd = b.tijdlijn([(True, "Bestelling bevestigd", "{{ besteldatum }}, bestelnummer {{ name }}"), (False,) + stap2, (False,) + stap3])
    rijen = [
        b.logo_rij(),
        b.kop("Gelukt", intro_html=b.voornaam_aanhef(na=", je bestelling is binnen. ", zonder="Je bestelling is binnen. ") + "Dit gebeurt er nu.",
              meta_html="Bestelling {{ name }}"),
        b.kaart(b.label("Wat er nu gebeurt") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + tijd, pad_boven="32px"),
        b.tekst_rij('Past het niet? Je hebt 30 dagen om te retourneren. ' + b.tekstlink(b.RETOURBELEID, "Zo werkt retourneren", b.WHITE) + '.',
                    pad="20px 40px 0", grootte=14, align="center"),
        b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=250, pad="28px 40px 8px"),
        _artikelen_kaart(),
        _overzicht_kaart(),
        _vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Gelukt: zo gaat bestelling {{ name }} verder",
                preheader="{% if is_pickup %}Je krijgt een mail zodra hij klaarligt.{% elsif is_local %}Je krijgt een bericht zodra we onderweg zijn.{% else %}Binnen 1 werkdag verzonden. Je krijgt een mail zodra hij onderweg is.{% endif %}",
                titel="Bestelling {{ name }}: dit gebeurt er nu | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: links uitgelijnd en nummer-eerst. Bestelnummer als kop, totaal groot, producten groot, knop onderaan."""
    totaal_blok = ('<tr><td class="px" style="padding:28px 40px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
                   'style="border-top:1px solid ' + b.LINE + ';border-bottom:1px solid ' + b.LINE + ';"><tr>'
                   '<td valign="middle" style="padding:18px 0;">' + b.label("Totaal") + '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';padding-top:2px;">'
                   '{{ item_count }} {% if item_count == 1 %}artikel{% else %}artikelen{% endif %}{% if betaling != "" %} &middot; {{ betaling }}{% endif %}</div></td>'
                   '<td valign="middle" align="right" class="keep-white" style="padding:18px 0;font-size:34px;line-height:38px;font-weight:800;color:' + b.WHITE + ';white-space:nowrap;">{{ total_price | money }}</td>'
                   '</tr></table></td></tr>')
    producten = '<tr><td class="px" style="padding:12px 40px 0;">' + b.orderregels(thumb=88) + b.totalen() + '</td></tr>'
    gegevens = ('<tr><td class="px" style="padding:20px 40px 0;">' + b.twee_kolommen([
        (b.info_blok(b.BEZORGING_LABEL, b.BEZORGING_WAARDE), b.info_blok("Factuuradres", b.FACTUURADRES)),
        (b.info_blok("Verzendmethode", '{{ shipping_method.title | default: "Zie je bestelling" }}'), b.info_blok("Datum", "{{ besteldatum }}"))]) + '</td></tr>')
    belofte = ('{%- if is_shipping -%}' + b.tekst_rij('<span class="keep-volt" style="color:' + b.VOLT + ';font-weight:600;">Binnen 1 werkdag verzonden.</span> '
                                                     '30 dagen retour. ' + b.tekstlink(b.VERZENDBELEID, "Verzending") + ' &middot; ' + b.tekstlink(b.RETOURBELEID, "Retourneren"),
                                                     pad="28px 40px 0", grootte=14) + '{%- endif -%}')
    rijen = [
        b.topbalk("Orderbevestiging"),
        b.kop("Bestelling {{ name }}", intro_html=b.voornaam_aanhef(na=", staat genoteerd. ", zonder="Staat genoteerd. ") + INTRO_VERVOLG,
              meta_html="Bevestigd op {{ besteldatum }}", align="left", pad="44px 40px 0", klasse="h1xl", grootte=48),
        totaal_blok,
        producten,
        gegevens,
        belofte,
        b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=250, pad="32px 40px 8px", align="left"),
        _vragen(pad="20px 40px 0").replace('align="center"', 'align="left"').replace("text-align:center", "text-align:left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Bevestigd: bestelling {{ name }}",
                preheader="{{ item_count }} {% if item_count == 1 %}artikel{% else %}artikelen{% endif %}, totaal {{ total_price | money }}. {% if is_shipping %}Binnen 1 werkdag verzonden.{% endif %}",
                titel="Bestelling {{ name }} | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
