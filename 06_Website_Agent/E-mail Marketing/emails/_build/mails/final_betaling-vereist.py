# FINAL betaling vereist (Shopify Payment reminder), V3 26-11-2026 (_BRIEFING-V3.md): "Neem de stappen van V2 over. Layout en tekst
# voor de rest van A." Dus: A.html (mails/betaling-vereist.py, versie_a) ongewijzigd, plus de statusbalk van V2
# (higrip-betaling-vereist-status.jpg: Besteld gedaan, nu Betalen, daarna Verzenden) direct onder de kop, en footer V3 in plaats van de A-footer.
# Variabelen gelijk aan A (rapport.md). Bouwen: py -3.12 bouw_final_nieuw.py betaling-vereist
import importlib

import basis as b
import basis_v2 as v2
import footer_v3

A = importlib.import_module("betaling-vereist")
NAAM = "betaling-vereist"
PRELUDE = A.PRELUDE
STATUS_ALT = "Besteld gedaan. Nu: betalen. Daarna: verzenden."   # zelfde alt als V2


def BEELDEN(g):
    pass   # hergebruik de V2-statusbalk


def versie_final():
    v = A.versie_a()
    rijen = list(v["rijen"])
    assert rijen[1].startswith('<tr><td align="center" class="px"') and "Er staat nog een betaling open" in rijen[1], "kop van A niet gevonden"
    assert rijen[-1] == b.footer(A.REDEN), "laatste rij van A is niet de A-footer"
    rijen[-1] = footer_v3.footer_v3()
    rijen.insert(2, v2.rij(v2.beeld(v2.eigen(NAAM, "status"), 335, 60, STATUS_ALT), pad="30px 40px 0"))
    return dict(familie="A", onderwerp=v["onderwerp"], preheader=v["preheader"], titel=v["titel"], rijen=rijen, css=v.get("css", ""))
