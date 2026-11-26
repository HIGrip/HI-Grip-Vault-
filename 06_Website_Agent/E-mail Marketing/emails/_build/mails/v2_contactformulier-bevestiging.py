# V2 contactformulier-bevestiging, 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# GEEN standaard Shopify-mail; verzendsysteem onbekend [CHECK]. Daarom statisch: geen Liquid, geen placeholders
# (x.statisch() zet Liquid-commentaar om naar HTML-commentaar en faalt hard bij overgebleven Liquid).
# Uitgangsversie: B (aanbeveling rapport.md, de open lus sluiten). Doel: geruststellen dat het bericht binnen is. Geen knop.
# Bouwen: py -3.12 beelden_v2.py contactformulier-bevestiging && py -3.12 bouw_v2.py contactformulier-bevestiging && py -3.12 render_v2.py contactformulier-bevestiging
import importlib

import account_v2_extra as x
import basis_v2 as v2

V1 = importlib.import_module("contactformulier-bevestiging")
NAAM = "contactformulier-bevestiging"
PRELUDE = V1.PRELUDE   # HTML-commentaar met de [CHECK]-punten, geen Liquid

# ---------- tekst in beeld ----------
TITEL = (["BERICHT", "ONTVANGEN"], ".")
INTRO = ["Bedankt voor je bericht. Dit gebeurt er nu."]
STATUS = (["Ontvangen", "Wij lezen", "Antwoord"], 1, 1)
STATUS_ALT = "Ontvangen gedaan. Nu: Wij lezen het. Daarna: Antwoord per mail."
NU = ["Je hoeft niets te doen.", "Je krijgt antwoord per mail,", "op het adres dat je invulde."]
NOTITIE = ["Wil je iets aanvullen? Mail naar", "info@higrip.nl. Gaat het over een", "bestelling? Zet dan je bestelnummer erbij."]
VOET = ["Je ontvangt deze e-mail omdat je een bericht", "stuurde via het contactformulier op higrip.nl."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS)
    x.klein(g, NU, "nu", size=16, kleur=(255, 255, 255))
    g.notitie(NOTITIE)
    g.voet(VOET)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    m = lambda n: v2.maat(NAAM, n)
    j = " ".join
    rijen = [
        v2.logo_v2(),
        v2.rij(v2.beeld(e("titel"), 520, m("titel")[1], "Bericht ontvangen."), pad="36px 40px 0"),
        v2.rij(v2.beeld(e("intro"), 335, m("intro")[1], j(INTRO)), pad="14px 40px 0"),
        v2.rij(v2.beeld(e("status"), 335, 60, STATUS_ALT), pad="30px 40px 0"),
        v2.rij(v2.beeld(e("nu"), 335, m("nu")[1], j(NU)), pad="26px 40px 0"),
        v2.notitie_v2(e("notitie"), m("notitie")[1], j(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip", pad="36px 48px 8px"),
        v2.usp_strip_v2([(v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID),
                         (v2.gedeeld("usp-vragen"), "Vragen? info@higrip.nl", "mailto:" + v2.CONTACT)], pad="32px 24px 0"),
        v2.footer_v2([v2.LINK_VERZENDING, v2.LINK_RETOUR], e("voet"), m("voet")[1],
                     "Ga door waar anderen stoppen. " + j(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="Bericht ontvangen. Dit gebeurt er nu",
                preheader="Je bericht staat bij ons. Je krijgt antwoord per mail.",
                titel="Bericht ontvangen | HÏ Grip", rijen=[x.statisch(r) for r in rijen])
