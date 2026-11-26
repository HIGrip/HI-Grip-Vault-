# V2 account bevestigd (Customer account welcome), 25-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: C v2, de sportieve versie van 25-11 (keuze Lars, _BRIEFING-V2.md). Doel: welkom heten en het merk laten voelen;
# verleiden mag hier (README V2, Regels V2). Beeldtaal: NEW SUBSCRIBERS #1 en RESULTAAT TELT. uit HiGripMedia/Emailmarketing
# (grote kop, cursief accent, echte sportfoto), zonder hun korting of claims.
# Variabelen gelijk aan A/B/C (rapport.md): customer.first_name, shop.url.
# Bouwen: py -3.12 beelden_v2.py account-bevestigd && py -3.12 bouw_v2.py account-bevestigd && py -3.12 render_v2.py account-bevestigd
import importlib

import account_v2_extra as x
import basis_v2 as v2

V1 = importlib.import_module("account-bevestigd")
NAAM = "account-bevestigd"
PRELUDE = V1.PRELUDE          # [CHECK]-commentaar van V1 + voornaam als string
SHOP = "{{ shop.url }}"
# Eigen eventfoto (TVB Open 2026, map Campagnes _ Events): drie tennissers op gravel, alleen benen en rackets in beeld,
# geen gezichten, dus geen herkenbare persoon. HÏ Grip-sokken zichtbaar.
FOTO_BRON = "Campagnes _ Events/FOTO'S TVB OPEN 2026/20260719-KC8A0087.jpg"
FOTO_ALT = "Drie tennissers op een gravelbaan met rackets, van onderen gezien, met witte HÏ Grip-gripsokken"

# ---------- tekst in beeld (één plek: BEELDEN maakt de jpg, versie_v2 gebruikt dezelfde tekst als alt) ----------
KICKER = "Je staat in de selectie"
TITEL = (["WELKOM IN", "HET TEAM"], ".")
INTRO = ["Wij leggen de basis, jij presteert."]
GETAL = ("3500+", "sporters gingen je voor.", "Nu speel jij mee.")
SCHEMA = [("1", "Snelle aftrap", "Binnen 1 werkdag verzonden.", "verzonden", v2.VERZENDBELEID),
          ("30", "Wisselen mag", "30 dagen om te retourneren.", "retour", v2.RETOURBELEID),
          ("€35", "Gratis verzending", "Vanaf een bestelling van €35.", "gratis", v2.VERZENDBELEID)]
KNOP = "Naar de shop"
NOTITIE = ["Fijn dat je erbij bent. Je bestellingen en", "adressen vind je vanaf nu onder Account",
           "op higrip.nl. Vraag over je maat? Mail ons", "op info@higrip.nl, dan helpen we je verder."]
VOET = ["Je ontvangt deze e-mail omdat je een account", "hebt geactiveerd op higrip.nl."]


def BEELDEN(g):
    x.kicker(g, KICKER)
    g.titel(*TITEL)
    g.intro(INTRO)
    g.foto(FOTO_BRON, "foto", 552, 300, FOTO_ALT, focus=(0.5, 0.75), donker=0.12)
    x.getal(g, *GETAL)
    for i, (groot, titel, tekst, naam, _) in enumerate(SCHEMA):
        x.schemarij(g, groot, titel, tekst, "schema-" + naam, lijn_boven=(i == 0))
    g.knop(KNOP)
    g.notitie(NOTITIE)
    g.voet(VOET)


def _alt(regels):
    return " ".join(regels)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    m = lambda n: v2.maat(NAAM, n)
    notitie_alt = _alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"
    voet_alt = "Ga door waar anderen stoppen. " + _alt(VOET) + " © HÏ Grip"
    schema = "".join('<div>' + v2.beeld(e("schema-" + naam), 335, m("schema-" + naam)[1], groot + " " + titel + ". " + tekst, href) + '</div>'
                     for groot, titel, tekst, naam, href in SCHEMA)
    rijen = [
        v2.logo_v2(),
        v2.rij(v2.beeld(e("kicker"), 335, m("kicker")[1], KICKER), pad="36px 40px 0"),
        v2.rij(v2.beeld(e("titel"), 520, m("titel")[1], "Welkom in het team."), pad="14px 40px 0"),
        x.aanhef_rij("je account op higrip.nl is actief.", "Je account op higrip.nl is actief."),
        v2.rij(v2.beeld(e("intro"), 335, m("intro")[1], _alt(INTRO)), pad="6px 40px 0"),
        v2.rij(v2.beeld(e("foto"), 552, 300, FOTO_ALT, SHOP, extra="border-radius:18px;"), pad="30px 24px 0"),
        v2.rij(v2.beeld(e("getal"), 335, m("getal")[1], _alt(GETAL)), pad="34px 40px 0"),
        v2.rij(schema, pad="26px 40px 0"),
        v2.knop_v2(e("knop"), 280, KNOP, SHOP, pad="34px 40px 8px"),
        v2.notitie_v2(e("notitie"), m("notitie")[1], notitie_alt, pad="32px 48px 8px"),
        v2.footer_v2([v2.LINK_VERZENDING, v2.LINK_RETOUR], e("voet"), m("voet")[1], voet_alt),
    ]
    return dict(onderwerp="Welkom in het team. Tijd om te spelen",
                preheader="Je account op higrip.nl is actief. Nu speel jij mee met 3500+ sporters.",
                titel="Welkom in het team | HÏ Grip", rijen=rijen)
