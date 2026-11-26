# V2 wachtwoord resetten (Shopify Customer account password reset), 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbeveling rapport.md, geruststelling en controle). Doel: veilig een nieuw wachtwoord kiezen.
# STRAK: geen foto, geen promo, geen USP-strip, geen persoonlijke notitie, geen shop- of Instagramlink. Precies één knop.
# Variabelen gelijk aan A/B/C (rapport.md): customer.first_name, customer.reset_password_url.
# Bouwen: py -3.12 beelden_v2.py wachtwoord-resetten && py -3.12 bouw_v2.py wachtwoord-resetten && py -3.12 render_v2.py wachtwoord-resetten
import importlib

import account_v2_extra as x
import basis_v2 as v2

V1 = importlib.import_module("wachtwoord-resetten")
NAAM = "wachtwoord-resetten"
URL = V1.URL
PRELUDE = V1.PRELUDE   # [CHECK] geldigheid link en accountvariant, + voornaam als string

# ---------- tekst in beeld ----------
TITEL = (["NIEUW", "WACHTWOORD"], ".")
KNOP = "Kies een nieuw wachtwoord"
KADER = ("Was jij dit niet?", ["Geen zorgen. Zonder klik op de knop", "verandert er niets. Je huidige", "wachtwoord blijft werken."])
FALLBACK = ["Werkt de knop niet? Open deze link:"]
VOET = ["Je ontvangt deze e-mail omdat er een nieuw", "wachtwoord is aangevraagd voor je account", "op higrip.nl."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.knop(KNOP)
    x.kader(g, *KADER)
    x.klein(g, FALLBACK, "fallback")
    g.voet(VOET)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    m = lambda n: v2.maat(NAAM, n)
    j = " ".join
    rijen = [
        v2.logo_v2(),
        v2.rij(v2.beeld(e("titel"), 520, m("titel")[1], "Nieuw wachtwoord."), pad="36px 40px 0"),
        x.aanhef_rij("kies hieronder een nieuw wachtwoord voor je account op higrip.nl.",
                     "Kies hieronder een nieuw wachtwoord voor je account op higrip.nl."),
        v2.knop_v2(e("knop"), 280, KNOP, URL, pad="30px 40px 0"),
        v2.rij(v2.beeld(e("kader"), 335, m("kader")[1], KADER[0] + " " + j(KADER[1])), pad="32px 40px 0"),
        x.fallback_v2(e("fallback"), m("fallback")[1], j(FALLBACK), URL, pad="26px 40px 0"),
        x.footer_strak(e("voet"), m("voet")[1], "Ga door waar anderen stoppen. " + j(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="Nieuw wachtwoord aangevraagd",
                preheader="Was jij dit niet? Dan verandert er niets. Was jij het wel? Gebruik de knop.",
                titel="Nieuw wachtwoord | HÏ Grip", rijen=rijen)
