# Accountuitnodiging (Shopify > Instellingen > Meldingen > Klantmeldingen > Customer account invite).
# Alleen klassieke klantaccounts. Bouwen: py -3.12 bouw.py accountuitnodiging
import basis as b
import account_extra as x

NAAM = "accountuitnodiging"
REDEN = "Je ontvangt deze e-mail omdat er voor jou een account is aangemaakt op higrip.nl."
URL = "{{ customer.account_activation_url }}"
PRELUDE = ('{%- comment -%} HÏ Grip accountuitnodiging, gebouwd met emails/_build. Variabelen: customer.first_name, customer.account_activation_url. '
           '[CHECK] higrip.nl/account stuurt op 24-11-2026 door naar de nieuwe Shopify-klantaccounts (inloggen met code); dan verstuurt Shopify deze mail niet. {%- endcomment -%}\n'
           + x.PRELUDE_KLANT)

WEIGEREN = ('Niet voor jou bedoeld? Open de link en weiger de uitnodiging. Dan gebeurt er niets met je e-mailadres.'
            '{%- comment -%} [CHECK] Shopify noemt de knop op de activatiepagina "Decline"; de Nederlandse tekst op higrip.nl is niet gecontroleerd. {%- endcomment -%}')


def versie_a():
    """A, veilig: inhoud en volgorde van de Shopify-standaard (wat er is, knop, weigeren) in de stijl van de referentie."""
    rijen = [
        b.logo_rij(),
        b.kop("Activeer je account",
              intro_html=b.voornaam_aanhef(na=", je account op higrip.nl staat klaar. ", zonder="Je account op higrip.nl staat klaar. ") + "Kies een wachtwoord en je bent binnen.",
              meta_html="Uitnodiging van HÏ Grip"),
        b.cta_rij(URL, "Activeer je account", breedte=250),
        b.tekst_rij(WEIGEREN, pad="0 40px 0", grootte=14, align="center"),
        x.fallback_link(URL),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Je HÏ Grip-account staat klaar",
                preheader="Kies een wachtwoord en je bent binnen.",
                titel="Activeer je account | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: de stap klein maken (inspanningsheuristiek). Eén stap is al gedaan, jij doet er nog één."""
    tijd = b.tijdlijn([
        (True, "Account aangemaakt", "Dat hebben wij al gedaan."),
        (False, "Kies een wachtwoord", "Klik op de knop hieronder. Dit is de enige stap voor jou."),
        (False, "Je bent binnen", "Je bestellingen en adressen staan op één plek."),
    ])
    rijen = [
        b.logo_rij(),
        b.kop("Nog één stap",
              intro_html=b.voornaam_aanhef(na=", je account op higrip.nl staat klaar. ", zonder="Je account op higrip.nl staat klaar. ") + "Activeer hem met één wachtwoord.",
              meta_html="Uitnodiging van HÏ Grip"),
        b.kaart(b.label("Zo ben je binnen") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + tijd, pad_boven="32px"),
        b.cta_rij(URL, "Activeer je account", breedte=250, pad="32px 40px 20px"),
        b.tekst_rij(WEIGEREN, pad="0 40px 0", grootte=14, align="center"),
        x.fallback_link(URL),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Je account staat klaar, nog één stap",
                preheader="Wij maakten je account al aan. Kies een wachtwoord en je bent binnen.",
                titel="Nog één stap | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: links uitgelijnd, een wit uitnodigingsticket als enige lichtvlak met de zwarte knop erin, uitleg eronder."""
    ticket = x.licht_kaart(
        '<div style="font-size:13px;line-height:20px;color:' + b.RING + ';">{% if voornaam != \'\' %}Voor {{ voornaam }}{% else %}Voor jou{% endif %}</div>'
        '<div class="h1" style="font-size:34px;line-height:38px;font-weight:800;text-transform:uppercase;color:' + b.INK + ';padding-top:8px;">Activeer je account.</div>'
        '<div style="font-size:15px;line-height:24px;color:#3A3A3C;padding-top:12px;">Je account op higrip.nl staat klaar. Kies een wachtwoord en je bent binnen.</div>'
        '<div style="padding-top:24px;">' + b.cta(URL, "Activeer je account", breedte=250, variant="zwart") + '</div>',
        pad_boven="36px")
    wat = ('<tr><td class="px" style="padding:28px 40px 0;">' + b.label("Wat je krijgt")
           + b.twee_kolommen([(b.info_blok("Bestellingen", "Alles op één plek"), b.info_blok("Adressen", "Bewaard voor de volgende keer"))]) + '</td></tr>')
    rijen = [
        b.topbalk("Accountuitnodiging"),
        ticket,
        wat,
        b.tekst_rij(WEIGEREN, pad="28px 40px 0", grootte=14),
        x.fallback_link(URL, align="left"),
        x.vragen(pad="20px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Uitnodiging: activeer je HÏ Grip-account",
                preheader="Je account op higrip.nl staat klaar. Kies een wachtwoord en je bent binnen.",
                titel="Uitnodiging | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
