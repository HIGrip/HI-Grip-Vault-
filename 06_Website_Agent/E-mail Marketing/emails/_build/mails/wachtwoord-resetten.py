# Wachtwoord resetten (Shopify > Instellingen > Meldingen > Klantmeldingen > Customer account password reset).
# Alleen klassieke klantaccounts. GEEN promo, precies één CTA. Bouwen: py -3.12 bouw.py wachtwoord-resetten
import basis as b
import account_extra as x

NAAM = "wachtwoord-resetten"
REDEN = "Je ontvangt deze e-mail omdat er een nieuw wachtwoord is aangevraagd voor je account op higrip.nl."
URL = "{{ customer.reset_password_url }}"
PRELUDE = ('{%- comment -%} HÏ Grip wachtwoord resetten, gebouwd met emails/_build. Variabelen: customer.first_name, customer.reset_password_url. '
           'Geen promo, geen productlinks, één knop. [CHECK] Hoe lang de link geldig is staat niet in de bronnen en wordt daarom niet genoemd. '
           '[CHECK] higrip.nl/account stuurt op 24-11-2026 door naar de nieuwe Shopify-klantaccounts (inloggen met code); dan verstuurt Shopify deze mail niet. {%- endcomment -%}\n'
           + x.PRELUDE_KLANT)

NIET_JIJ = "Niet aangevraagd? Dan hoef je niets te doen. Je wachtwoord blijft hetzelfde."
# Footer zonder tagline: de mail blijft puur functioneel.
FOOTER = b.footer(REDEN, tagline=False)


def versie_a():
    """A, veilig: Shopify-standaard (wat er is aangevraagd, knop, negeren als jij het niet was) in de stijl van de referentie."""
    rijen = [
        b.logo_rij(),
        b.kop("Nieuw wachtwoord",
              intro_html=b.voornaam_aanhef(na=", je vroeg om een nieuw wachtwoord ", zonder="Je vroeg om een nieuw wachtwoord ") + "voor je account op higrip.nl. Kies er hieronder een.",
              meta_html="Account HÏ Grip"),
        b.cta_rij(URL, "Kies een nieuw wachtwoord", breedte=290),
        b.tekst_rij(NIET_JIJ, pad="0 40px 0", grootte=14, align="center"),
        x.fallback_link(URL),
        x.vragen(),
        FOOTER,
    ]
    return dict(onderwerp="Kies een nieuw wachtwoord",
                preheader="Je vroeg om een nieuw wachtwoord. Met de knop kies je er een.",
                titel="Nieuw wachtwoord | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: geruststelling en controle. Wie deze mail niet verwacht schrikt; de mail zegt meteen dat zonder klik niets verandert."""
    gerust = b.kaart('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                     '<td valign="top" width="40" style="width:40px;">' + b._stip(True, False).replace(' align="center"', '') + '</td>'
                     '<td valign="top" style="padding-left:4px;"><div class="keep-white" style="font-size:16px;line-height:24px;font-weight:600;color:' + b.WHITE + ';">Was jij dit niet?</div>'
                     '<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';padding-top:2px;">Geen zorgen. Zonder klik op de knop verandert er niets. Je huidige wachtwoord blijft werken.</div></td>'
                     '</tr></table>', pad_boven="8px")
    rijen = [
        b.logo_rij(),
        b.kop("Nieuw wachtwoord",
              intro_html=b.voornaam_aanhef(na=", kies", zonder="Kies") + " hieronder een nieuw wachtwoord voor je account op higrip.nl.",
              meta_html="Aangevraagd voor je HÏ Grip-account"),
        b.cta_rij(URL, "Kies een nieuw wachtwoord", breedte=290, pad="32px 40px 28px"),
        gerust,
        x.fallback_link(URL, pad="24px 40px 0"),
        x.vragen(),
        FOOTER,
    ]
    return dict(onderwerp="Nieuw wachtwoord aangevraagd",
                preheader="Was jij dit niet? Dan verandert er niets. Was jij het wel? Gebruik de knop.",
                titel="Nieuw wachtwoord | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: een keuze in twee kaarten, links uitgelijnd. Jij vroeg het aan (met knop) of niet (niets doen)."""
    knop = '<div style="padding-top:20px;">' + b.cta(URL, "Kies een nieuw wachtwoord", breedte=290) + '</div>'
    rijen = [
        b.topbalk("Wachtwoord"),
        b.kop("Wachtwoord vergeten",
              intro_html=b.voornaam_aanhef(na=", er is een nieuw wachtwoord aangevraagd ", zonder="Er is een nieuw wachtwoord aangevraagd ") + "voor je account op higrip.nl.",
              align="left", pad="44px 40px 0", klasse="h1xl", grootte=44),
        x.keuze_kaart("Jij vroeg dit aan", "Kies met de knop een nieuw wachtwoord.", extra=knop, pad_boven="32px"),
        x.keuze_kaart("Jij vroeg dit niet aan", "Doe dan niets. Je wachtwoord blijft hetzelfde."),
        x.fallback_link(URL, align="left", pad="24px 40px 0"),
        x.vragen(pad="20px 40px 0", align="left"),
        FOOTER,
    ]
    return dict(onderwerp="Wachtwoord vergeten? Kies een nieuw",
                preheader="Vroeg jij dit aan? Kies een nieuw wachtwoord. Niet jij? Dan hoef je niets te doen.",
                titel="Wachtwoord vergeten | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
