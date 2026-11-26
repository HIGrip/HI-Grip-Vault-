# FINAL retour-ontvangen (V3, _BRIEFING-V3.md, 26-11-2026): "De bovenste balk zoals bij A en B, de rest zoals C."
# Bovenste balk van A en B = het gecentreerde logo (logo_rij). C begint met topbalk (logo links, bestelnummer rechts);
# die wordt vervangen door logo_rij. Het bestelnummer staat in C ook op het ontvangstbewijs, dus er gaat niets verloren.
# De rest is C, ongewijzigd, met footer V3. Bouwen: py -3.12 final_fase2b.py retour-ontvangen
import importlib

import basis as b
import footer_v3

V1 = importlib.import_module("retour-ontvangen")
NAAM = "retour-ontvangen"
BASIS = "C"
PRELUDE = V1.PRELUDE + V1.versie_c().get("prelude", "")


def BEELDEN(g):
    """Geen nieuwe beelden: C is live tekst."""


def versie_final():
    v = V1.versie_c()
    r = list(v["rijen"])
    assert r[0] == b.topbalk("Bestelling {{ bestelling }}") and r[-1] == b.footer(V1.REDEN), "C-opbouw retour-ontvangen veranderd"
    return dict(v, rijen=[b.logo_rij()] + r[1:-1] + [footer_v3.footer_v3()], familie="A")
