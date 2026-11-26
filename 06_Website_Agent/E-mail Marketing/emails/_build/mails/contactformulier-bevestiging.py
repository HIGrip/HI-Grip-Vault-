# Contactformulier-bevestiging. GEEN standaard Shopify-mail: Shopify stuurt het contactformulier alleen naar de winkel.
# Verzendsysteem onbekend [CHECK] (Shopify Flow, Shopify Forms, helpdesk-app of mailbox-autoreply). Daarom statische HTML
# zonder Liquid of placeholders: werkt in elk systeem. Geen app installeren zonder akkoord. Bouwen: py -3.12 bouw.py contactformulier-bevestiging
import basis as b
import account_extra as x

NAAM = "contactformulier-bevestiging"
REDEN = "Je ontvangt deze e-mail omdat je een bericht stuurde via het contactformulier op higrip.nl."
PRELUDE = ('<!-- HÏ Grip contactformulier-bevestiging, gebouwd met emails/_build. Statisch, geen variabelen. '
           '[CHECK] verzendsysteem onbekend: geen standaard Shopify-melding. '
           '[CHECK] reactietermijn staat niet in Feiten & Actuele Staat en wordt daarom niet genoemd. '
           '[CHECK] info@higrip.nl staat niet in Feiten (komt uit de referentie). -->\n')

USP = [("1 werkdag", "verzonden", b.VERZENDBELEID), ("30 dagen", "retour", b.RETOURBELEID), ("&euro;35", "gratis verzending vanaf", b.VERZENDBELEID)]
AANVULLEN = ('Wil je iets aanvullen? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE)
             + '. Gaat het over een bestelling, zet dan je bestelnummer erbij.')
FOOTER = x.footer_statisch(REDEN)


def versie_a():
    """A, veilig: wat een standaard autoreply zegt (ontvangen, we antwoorden per mail), in de stijl van de referentie. Geen knop."""
    rijen = [
        b.logo_rij(),
        b.kop("Bericht ontvangen", intro_html="Bedankt voor je bericht. Het is goed bij ons binnengekomen. We antwoorden per mail, op het adres dat je invulde.",
              meta_html="Contact HÏ Grip"),
        b.tekst_rij("Je hoeft verder niets te doen.", pad="28px 40px 0", grootte=16, kleur=b.WHITE, align="center"),
        b.tekst_rij(AANVULLEN, pad="12px 40px 0", grootte=14, align="center"),
        FOOTER,
    ]
    return dict(onderwerp="We hebben je bericht ontvangen",
                preheader="Bedankt. We antwoorden per mail, op het adres dat je invulde.",
                titel="Bericht ontvangen | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: de open lus sluiten. Een korte tijdlijn laat zien waar je bericht nu is en wat de volgende stap is."""
    tijd = b.tijdlijn([
        (True, "Bericht ontvangen", "Je bericht staat bij ons."),
        (False, "Wij lezen het", "Je hoeft niets te doen."),
        (False, "Je krijgt antwoord", "Per mail, op het adres dat je invulde."),
    ])
    rijen = [
        b.logo_rij(),
        b.kop("Bericht ontvangen", intro_html="Bedankt voor je bericht. Dit gebeurt er nu.", meta_html="Contact HÏ Grip"),
        b.kaart(b.label("Waar je bericht nu is") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + tijd, pad_boven="32px"),
        b.tekst_rij(AANVULLEN, pad="28px 40px 0", grootte=14, align="center"),
        FOOTER,
    ]
    return dict(onderwerp="Bericht ontvangen. Dit gebeurt er nu",
                preheader="Je bericht staat bij ons. Je krijgt antwoord per mail.",
                titel="Bericht ontvangen | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: zelfhulp eerst. Links uitgelijnd; de drie vaste antwoorden uit Feiten staan bovenaan, de bevestiging is de kop."""
    rijen = [
        b.topbalk("Contact"),
        b.kop("Je bericht is binnen", intro_html="We antwoorden per mail. Gaat je vraag over verzending of retour? Het snelle antwoord staat hieronder.",
              align="left", pad="44px 40px 0", klasse="h1xl", grootte=44),
        '<tr><td class="px" style="padding:32px 40px 0;">' + b.label("Snel antwoord") + '</td></tr>',
        b.usp_strip(USP, pad_boven="10px"),
        b.tekst_rij("Staat je antwoord er niet bij? Dan hoor je van ons per mail, op het adres dat je invulde.", pad="24px 40px 0", grootte=15, kleur=b.SOFT),
        b.tekst_rij(AANVULLEN, pad="12px 40px 0", grootte=14),
        FOOTER,
    ]
    return dict(onderwerp="Je bericht is binnen",
                preheader="We antwoorden per mail. Snel antwoord over verzending en retour staat hieronder.",
                titel="Je bericht is binnen | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
