# Bezorgd (Shopify > Meldingen > Verzendupdate: Bezorgd / Delivered). Doel: bevestigen dat het er is, hulp als het er niet is.
# Bouwen: py -3.12 bouw.py bezorgd
import basis as b
import verzending_extra as x

NAAM = "bezorgd"
REDEN = "Je ontvangt deze e-mail omdat de vervoerder meldt dat bestelling {{ name }} is bezorgd."
PRELUDE = ('{%- comment -%} HÏ Grip bezorgd, gebouwd met emails/_build. {%- endcomment -%}\n' + x.LEVER_PRELUDE + x.TRACK_PRELUDE)
TOEGESTAAN = {"name", "order_status_url", "fulfillment", "item_count", "shipping_address", "billing_address", "customer", "delivery_agreements"}

_ZIN = "JE pakket is bezorgd{% if trk_bedrijf != '' %} door {{ trk_bedrijf }}{% endif %}. "
INTRO = x.aanhef(_ZIN.replace("JE", "je"), _ZIN.replace("JE", "Je")) + "Veel plezier met je gripsokken."
ZOEK = ('Niet gevonden? Kijk bij de buren, in je brievenbus of op een veilige plek bij de deur. '
        '{% if heeft_tracking %}Bij de vervoerder zie je waar het is afgeleverd. {% endif %}Is het er echt niet, mail ons dan met je bestelnummer {{ name }}.')
RETOUR = 'Past de maat niet? Je hebt 30 dagen om het terug te sturen. ' + b.tekstlink(b.RETOURBELEID, "Zo werkt retourneren", b.WHITE) + '.'


def versie_a():
    """A, veilig: statusbalk compleet, inhoud, hulp bij niet gevonden, knop naar de bestelling."""
    return dict(onderwerp="Bestelling {{ name }} is bezorgd",
                preheader="Je pakket is er. Niet gevonden? Hier lees je wat je kunt doen.",
                titel="Bestelling {{ name }} bezorgd | HÏ Grip",
                rijen=[b.logo_rij(), b.kop("Je pakket is bezorgd", intro_html=INTRO, meta_html="Bestelling {{ name }}"),
                       b.statusbalk(["Bevestigd", "Verzonden", "Bezorgd"], gedaan=3),
                       x.deel_melding(pad="22px 40px 0"),
                       b.kaart(b.label("Bezorgd") + x.regels(), pad_boven="30px"),
                       b.tekst_rij(ZOEK, pad="24px 40px 0", grootte=14, align="center"),
                       b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=250, pad="26px 40px 8px"),
                       b.tekst_rij(RETOUR, pad="18px 40px 0", grootte=13, align="center"), x.vragen(pad="18px 40px 0"), b.footer(REDEN)])


def versie_b():
    """B, psychologisch: het moment van uitpakken. Eerst 'het is er', dan direct het antwoord op de twee zorgen die nu spelen:
    'ik zie het niet' en 'past het wel'. Geen verkoop: de klant moet eerst ervaren."""
    zorgen = b.kaart(b.label("Pakket niet gevonden?") + '<div style="font-size:14px;line-height:22px;color:' + b.SOFT + ';padding-top:6px;">' + ZOEK.replace('Niet gevonden? ', '', 1) + '</div>'
                     + '<div style="height:18px;line-height:18px;font-size:0;border-bottom:1px solid ' + b.LINE + ';">&nbsp;</div><div style="height:18px;line-height:18px;font-size:0;">&nbsp;</div>'
                     + b.label("Maat niet goed?") + '<div style="font-size:14px;line-height:22px;color:' + b.SOFT + ';padding-top:6px;">' + RETOUR.replace('Past de maat niet? ', '', 1) + '</div>', pad_boven="28px")
    return dict(onderwerp="Ze zijn er: bestelling {{ name }}",
                preheader="Je gripsokken zijn bezorgd. Niet gevonden of maat niet goed? Het antwoord staat erin.",
                titel="Bezorgd | HÏ Grip",
                rijen=[b.logo_rij(), b.kop("Ze zijn er", intro_html=INTRO, meta_html="Bestelling {{ name }}"),
                       x.deel_melding(pad="20px 40px 0"),
                       b.kaart(b.label("In je pakket") + x.regels(thumb=48), pad_boven="28px"), zorgen,
                       b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=250, pad="28px 40px 8px"),
                       x.vragen(pad="18px 40px 0"), b.footer(REDEN)])


def versie_c():
    """C, gedurfd: kop 'Bezorgd.' met de bestemming eronder, links uitgelijnd, geen statusbalk, korte lijst, tekstlinks i.p.v. kaarten."""
    return dict(onderwerp="Bezorgd: {{ name }}",
                preheader="Je pakket staat er. Niet gevonden? Hier lees je wat je doet.",
                titel="Bezorgd: {{ name }} | HÏ Grip",
                rijen=[b.topbalk("Bezorgd &middot; {{ name }}"),
                       b.kop("Bezorgd", intro_html=INTRO, align="left", pad="44px 40px 0", klasse="h1xl", grootte=56),
                       x.deel_melding(pad="20px 40px 0", align="left"),
                       '<tr><td class="px" style="padding:28px 40px 0;">' + b.label("In dit pakket") + x.regels(thumb=72) + '</td></tr>',
                       b.tekst_rij(ZOEK, pad="20px 40px 0", grootte=14), b.tekst_rij(RETOUR, pad="14px 40px 0", grootte=14),
                       b.cta_rij("{{ order_status_url }}", "Bekijk je bestelling", breedte=250, pad="26px 40px 0", align="left"),
                       x.vragen(pad="22px 40px 0", align="left"), b.footer(REDEN)])


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
