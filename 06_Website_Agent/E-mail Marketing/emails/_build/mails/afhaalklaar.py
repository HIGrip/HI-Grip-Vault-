# Afhaalklaar. Shopify-melding "Ready for local pickup" (Klaar voor afhalen). INVENTARIS #8.
# [CHECK] Of HÏ Grip afhalen aanbiedt staat niet in Feiten & Actuele Staat. Deze mail is klaar voor het geval het aan gaat.
# Bouwen: py -3.12 bouw.py afhaalklaar
import basis as b

NAAM = "afhaalklaar"
REDEN = "Je ontvangt deze e-mail omdat je bestelling op higrip.nl klaarligt om af te halen."

PRELUDE = ('{%- comment -%} HÏ Grip klaar voor afhalen, gebouwd met emails/_build. [CHECK] afhaallocatie, openingstijden en '
           'wat de klant moet meenemen staan niet in Feiten; de mail verwijst daarvoor naar de afhaallocatie en de bestelpagina. {%- endcomment -%}\n'
           + b.ORDER_PRELUDE +
           "{%- assign locatie = shipping_method.title | default: '' | strip -%}\n")

LOCATIE = "{% if locatie != '' %}{{ locatie }}{% else %}Zie je bestelpagina{% endif %}"
# Wat de klant meeneemt: alleen het bestelnummer, dat staat vast in de mail. [CHECK] of een ID of de mail zelf nodig is.
MEENEMEN = "Je bestelnummer {{ name }}. Laat deze e-mail zien, dan zoeken we je bestelling er snel bij."
DETAILS = "Het adres en de openingstijden van het afhaalpunt staan op je bestelpagina."


def _vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Lukt ophalen niet of heb je een vraag? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE)
                       + ' met je bestelnummer {{ name }}, of antwoord op deze mail.', pad=pad, grootte=14, align=align)


def versie_a():
    """A, veilig: standaard Shopify-opbouw. Kop, status, knop, afhaalgegevens, artikelen."""
    rijen = [
        b.logo_rij(),
        b.kop("Klaar om af te halen",
              intro_html=b.voornaam_aanhef(na=", je ", zonder="Je ") + "bestelling ligt voor je klaar. Je kunt hem ophalen bij het afhaalpunt hieronder.",
              meta_html="Bestelling {{ name }}"),
        b.statusbalk(["Besteld", "Klaar", "Opgehaald"], gedaan=2, huidig=None),
        b.cta_rij("{{ order_status_url }}", "Bekijk afhaaldetails", breedte=260),
        b.kaart(b.label("Afhalen") + b.twee_kolommen([(b.info_blok("Afhaalpunt", LOCATIE), b.info_blok("Neem mee", "Bestelnummer {{ name }}"))])
                + '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';padding-top:14px;">' + DETAILS + '</div>', pad_boven="8px"),
        b.kaart(b.label("Klaar voor je") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + b.orderregels(thumb=48, toon_prijs=False)),
        _vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Je bestelling {{ name }} ligt klaar",
                preheader="Je kunt je bestelling ophalen. Neem je bestelnummer {{ name }} mee.",
                titel="Bestelling {{ name }} ligt klaar | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: implementatie-intentie (waar, wanneer, wat mee). Wie die drie vooraf weet, haalt sneller op."""
    tijd = b.tijdlijn([(True, "Waar", LOCATIE),
                       (True, "Wanneer", "Vanaf nu, tijdens de openingstijden van het afhaalpunt. Die staan op je bestelpagina."
                        "{%- comment -%} [CHECK] openingstijden en hoe lang de bestelling blijft liggen {%- endcomment -%}"),
                       (True, "Neem mee", MEENEMEN)])
    rijen = [
        b.logo_rij(),
        b.kop("Je grip ligt klaar",
              intro_html=b.voornaam_aanhef(na=", ", zonder="") + "{% if voornaam != '' %}je{% else %}Je{% endif %} bestelling staat voor je klaar. Dit heb je nodig om hem op te halen.",
              meta_html="Bestelling {{ name }}"),
        b.kaart(b.label("Zo haal je hem op") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + tijd, pad_boven="32px"),
        b.cta_rij("{{ order_status_url }}", "Bekijk afhaaldetails", breedte=260, pad="28px 40px 8px"),
        b.kaart(b.label("Klaar voor je") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + b.orderregels(thumb=48, toon_prijs=False), pad_boven="24px"),
        _vragen(pad="20px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Je grip ligt klaar: {{ name }}",
                preheader="Waar, wanneer en wat je meeneemt om je bestelling op te halen.",
                titel="Je grip ligt klaar | HÏ Grip", rijen=rijen)


def _ticket():
    """Afhaalbon: groot bestelnummer als het ene ding dat de klant laat zien. Links uitgelijnd, Volt-rand links."""
    return ('<tr><td class="px" style="padding:32px 40px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            'style="background-color:' + b.PANEL + ';border-radius:16px;border-left:4px solid ' + b.VOLT + ';"><tr><td style="padding:24px 28px;">'
            + b.label("Laat dit zien bij het afhaalpunt") +
            '<div class="keep-white h1xl" style="font-size:44px;line-height:50px;font-weight:800;color:' + b.WHITE + ';padding-top:8px;letter-spacing:1px;">{{ name }}</div>'
            '<div class="keep-white" style="font-size:15px;line-height:22px;color:' + b.SOFT + ';padding-top:10px;">'
            '{% if voornaam != \'\' %}' + b.naam('{{ voornaam }}') + ' &middot; {% endif %}' + LOCATIE + '</div>'
            '</td></tr></table></td></tr>')


def versie_c():
    """C, andere structuur: afhaalbon. Topbalk, korte kop, de bon met het bestelnummer, dan pas details en artikelen."""
    rijen = [
        b.topbalk("Klaar voor afhalen"),
        b.kop("Ophalen maar", intro_html=b.voornaam_aanhef(na=", ", zonder="") + "{% if voornaam != '' %}je{% else %}Je{% endif %} bestelling ligt klaar. Laat het bestelnummer hieronder zien bij het afhaalpunt.",
              align="left", pad="44px 40px 0", klasse="h1xl", grootte=48),
        _ticket(),
        b.tekst_rij(DETAILS, pad="20px 40px 0", grootte=14),
        '<tr><td class="px" style="padding:28px 40px 0;">' + b.label("Klaar voor je") + b.orderregels(thumb=48, toon_prijs=False) + '</td></tr>',
        b.cta_rij("{{ order_status_url }}", "Bekijk afhaaldetails", breedte=260, align="left", pad="24px 40px 8px"),
        _vragen(pad="16px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Ophalen maar: {{ name }} ligt klaar",
                preheader="Laat je bestelnummer {{ name }} zien bij het afhaalpunt.",
                titel="Ophalen maar | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
