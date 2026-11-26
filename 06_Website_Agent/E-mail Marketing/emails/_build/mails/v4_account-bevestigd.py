# V4 account-bevestigd (26-11-2026). Teksten = FINAL-v3 (basis A + opening en onderwerp Lars). Bouw = mal orderbevestiging.
# Geen statusbalk: een account heeft geen stappen (de mal heeft hem voor bestellingen). USP's = Feiten & Actuele Staat.
# Variabelen uit de prelude van FINAL-v3: voornaam; knop naar {{ shop.url }}/account.
import basis_v4 as v4

MAIL = "account-bevestigd"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel_auto("Welkom bij HÏ Grip")
    g.intro_auto("Je bestellingen en adressen staan vanaf nu op één plek.")
    g.knop("Naar je account", naam="knop")
    g.notitie_auto("Vragen? Mail naar info@higrip.nl.")


def rijen():
    gegevens = v4.aanhef("je account is actief en ik vind het mooi dat je erbij bent.",
                         "Je account is actief en ik vind het mooi dat je erbij bent.", sub="Account actief")
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v4.knop(v4.img(E("knop"), "{{ shop.url }}/account")),
        v4.kaart(gegevens),
        v4.notitie(E("notitie")),
        v4.usp_strip(["verzending", "retour", "gratis"]),
        v4.footer(),
    ]
