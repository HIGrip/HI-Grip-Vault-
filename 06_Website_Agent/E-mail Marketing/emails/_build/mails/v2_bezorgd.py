# V2 bezorgd, 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbevolen in rapport.md): het moment van uitpakken, daarna de twee zorgen (niet gevonden, maat).
# Doel: blij maken en twijfel wegnemen. Foto mag (briefing V2): eigen campagnefoto, verpakte gripsokken op zwart, geen persoon.
# Geen korting of verkoop: de klant moet eerst ervaren. Knop naar de bestelpagina.
# Variabelen gelijk aan A/B/C (rapport.md). PRELUDE van V1 hergebruikt.
# Bouwen: py -3.12 beelden_v2.py bezorgd && py -3.12 bouw_v2.py bezorgd && py -3.12 render_v2.py bezorgd
import importlib

import basis_v2 as v2
import verzending_v2 as vz

V1 = importlib.import_module("bezorgd")
NAAM = "bezorgd"
PRELUDE = V1.PRELUDE
FOTO_BRON = "Campagnes _ Events/FOTO'S TVB OPEN 2026/20260719-KC8A0031.jpg"   # eigen beeld, geen persoon
FOTO_ALT = "Rijen verpakte witte HÏ Grip-gripsokken met zwarte labels op een zwarte achtergrond"

TITEL = (["ZE ZIJN ER"], ".")
INTRO = ["Je pakket is bezorgd. Trek ze aan,", "je volgende training wacht."]
STATUS = (["Bevestigd", "Verzonden", "Bezorgd"], 3, None)
STATUS_ALT = "Bevestigd, verzonden en bezorgd."
NOTITIE = ["Pakket niet gevonden? Kijk bij de buren", "of op een veilige plek bij de deur. Is het", "er echt niet? Mail ons op info@higrip.nl."]
RETOUR = ["Past de maat niet? Je hebt 30 dagen", "om je bestelling terug te sturen."]
VOET = ["Je ontvangt deze e-mail omdat de vervoerder meldt", "dat je bestelling is bezorgd."]


def BEELDEN(g):
    g.foto(FOTO_BRON, "foto", 552, 300, FOTO_ALT, focus=(0.5, 0.45))
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS)
    g.notitie(NOTITIE)
    g.intro(RETOUR, naam="retour")
    g.voet(VOET)


def versie_v2():
    pakket = (v2.aanhef("je pakket is bezorgd.", "Je pakket is bezorgd.", sub="Bestelling {{ name }}")
              + vz.ruimte(18) + vz.inhoud("In je pakket") + vz.deel_v2())
    rijen = [
        v2.logo_v2(),
        v2.rij(v2.beeld(v2.eigen(NAAM, "foto"), 552, 300, FOTO_ALT, extra="border-radius:18px;"), pad="32px 24px 0"),
        vz.kop_intro(NAAM, "Ze zijn er.", " ".join(INTRO)),
        vz.status_eigen(NAAM, STATUS_ALT),
        v2.knop_v2(v2.gedeeld("knop-bestelling"), 280, "Bekijk je bestelling", "{{ order_status_url }}"),
        v2.paneel(pakket),
        vz.notitie(NAAM, NOTITIE),
        vz.tekstbeeld(NAAM, "retour", " ".join(RETOUR), href=v2.RETOURBELEID, pad="8px 40px 0"),
        v2.usp_strip_v2(vz.USP_STANDAARD, pad="32px 24px 0"),
        vz.footer(NAAM, VOET),
    ]
    return dict(onderwerp="Ze zijn er: bestelling {{ name }}",
                preheader=V1.versie_b()["preheader"],
                titel="Bezorgd | HÏ Grip", rijen=rijen)
