# V4 accountuitnodiging (26-11-2026, fase 2b). Teksten = FINAL-v3 (V2 + footer V3 + onderwerp Lars). Bouw = mal orderbevestiging.
# Variabelen uit de prelude van FINAL-v3: voornaam (customer.first_name), customer.account_activation_url.
# 'Werkt de knop niet? Open deze link:' staat live in de kaart naast de link (briefing V4: korte vaste zin naast een
# variabele mag live blijven), want live tekst buiten een bg-panel wordt in Gmail-donker omgedraaid.
# USP's = account-bevestigd (Feiten & Actuele Staat): 1 werkdag verzonden, 30 dagen retour, gratis vanaf €35.
import basis_v4 as v4
import account_v2_extra as x

MAIL = "accountuitnodiging"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731
URL = "{{ customer.account_activation_url }}"


def BEELDEN(g):
    g.titel_auto("Nog één stap")
    g.intro_auto("Wij maakten je account al aan. Kies een wachtwoord en je bestellingen en adressen staan op één plek.")
    g.status(["Aangemaakt", "Wachtwoord", "Binnen"], gedaan=1, huidig=1, naam="status")
    g.zet_tekst("status", "Account aangemaakt. Nu: wachtwoord kiezen. Daarna: binnen.")
    g.knop("Activeer je account", naam="knop")
    x.klein(g, ["Niet voor jou bedoeld? Open de link en weiger", "de uitnodiging. Dan gebeurt er niets met je", "e-mailadres."],
            "weigeren", size=13)
    g.notitie_auto("Vraag over je account of je bestelling? Mail ons op info@higrip.nl, dan helpen we je verder.")


def fallback(url, lijn=True):
    return (('<div style="height:16px;line-height:16px;font-size:0;border-bottom:1px solid ' + v4.LINE + ';">&nbsp;</div>' if lijn else '')
            + '<div style="padding-top:' + ('14' if lijn else '0') + 'px;font-size:13px;line-height:20px;color:' + v4.MUTED + ';">Werkt de knop niet? Open deze link:</div>'
            '<div style="padding-top:4px;font-size:12px;line-height:18px;"><a href="' + url + '" class="keep-white" '
            'style="color:#FFFFFF;text-decoration:underline;word-break:break-all;overflow-wrap:anywhere;">' + url + '</a></div>')


def rijen():
    gegevens = v4.aanhef("je account op higrip.nl staat klaar.", "Je account op higrip.nl staat klaar.") + fallback(URL)
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v4.status(E("status")),
        v4.knop(v4.img(E("knop"), URL)),
        v4.kaart(gegevens),
        v4.blok(E("weigeren"), pad="24px 48px 0"),
        v4.notitie(E("notitie")),
        v4.usp_strip(["verzending", "retour", "gratis"]),
        v4.footer(),
    ]
