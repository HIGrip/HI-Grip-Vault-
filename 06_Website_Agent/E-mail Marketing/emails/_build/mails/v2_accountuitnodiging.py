# V2 accountuitnodiging (Shopify Customer account invite), 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbeveling rapport.md, inspanningsheuristiek: een stap is al gedaan, jij doet er nog een).
# Doel: activeren. Zakelijk en vriendelijk, geen foto en geen promo: de enige actie is de activatieknop.
# Variabelen gelijk aan A/B/C (rapport.md): customer.first_name, customer.account_activation_url.
# Bouwen: py -3.12 beelden_v2.py accountuitnodiging && py -3.12 bouw_v2.py accountuitnodiging && py -3.12 render_v2.py accountuitnodiging
import importlib

import account_v2_extra as x
import basis_v2 as v2

V1 = importlib.import_module("accountuitnodiging")
NAAM = "accountuitnodiging"
URL = V1.URL
PRELUDE = (V1.PRELUDE
           + "{%- comment -%} [CHECK] Shopify noemt de knop op de activatiepagina \"Decline\"; de Nederlandse tekst op higrip.nl is niet gecontroleerd. {%- endcomment -%}\n")

# ---------- tekst in beeld (één plek: BEELDEN maakt de jpg, versie_v2 gebruikt dezelfde tekst als alt) ----------
TITEL = (["NOG ÉÉN STAP"], ".")
STATUS = (["Aangemaakt", "Wachtwoord", "Binnen"], 1, 1)
STATUS_ALT = "Account aangemaakt gedaan. Nu: Wachtwoord kiezen. Daarna: Binnen."
INTRO = ["Wij maakten je account al aan. Kies een", "wachtwoord en je bestellingen en adressen", "staan op één plek."]
KNOP = "Activeer je account"
WEIGEREN = ["Niet voor jou bedoeld? Open de link en weiger", "de uitnodiging. Dan gebeurt er niets met je", "e-mailadres."]
FALLBACK = ["Werkt de knop niet? Open deze link:"]
NOTITIE = ["Vraag over je account of je bestelling?", "Mail ons op info@higrip.nl, dan helpen we", "je verder."]
VOET = ["Je ontvangt deze e-mail omdat er voor jou een", "account is aangemaakt op higrip.nl."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.status(*STATUS)
    g.intro(INTRO)
    g.knop(KNOP)
    x.klein(g, WEIGEREN, "weigeren", size=13)
    x.klein(g, FALLBACK, "fallback")
    g.notitie(NOTITIE)
    g.voet(VOET)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    m = lambda n: v2.maat(NAAM, n)
    j = " ".join
    rijen = [
        v2.logo_v2(),
        v2.rij(v2.beeld(e("titel"), 520, m("titel")[1], "Nog één stap."), pad="36px 40px 0"),
        x.aanhef_rij("je account op higrip.nl staat klaar.", "Je account op higrip.nl staat klaar."),
        v2.rij(v2.beeld(e("status"), 335, 60, STATUS_ALT), pad="30px 40px 0"),
        v2.rij(v2.beeld(e("intro"), 335, m("intro")[1], j(INTRO)), pad="22px 40px 0"),
        v2.knop_v2(e("knop"), 280, KNOP, URL, pad="30px 40px 0"),
        v2.rij(v2.beeld(e("weigeren"), 335, m("weigeren")[1], j(WEIGEREN)), pad="22px 40px 0"),
        x.fallback_v2(e("fallback"), m("fallback")[1], j(FALLBACK), URL),
        v2.notitie_v2(e("notitie"), m("notitie")[1], j(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip", pad="36px 48px 8px"),
        v2.footer_v2([v2.LINK_VERZENDING, v2.LINK_RETOUR], e("voet"), m("voet")[1],
                     "Ga door waar anderen stoppen. " + j(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="Je account staat klaar, nog één stap",
                preheader="Wij maakten je account al aan. Kies een wachtwoord en je bent binnen.",
                titel="Nog één stap | HÏ Grip", rijen=rijen)
