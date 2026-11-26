# FINAL onderweg (V3, _BRIEFING-V3.md, 26-11-2026): V2 + knop "Bekijk track & trace" + footer V3. Verder gelijk aan V2.
# De knop gaat eerst naar een vragenpagina op higrip.nl ("hoe ben je bij ons gekomen" en dergelijke) en die stuurt de
# klant daarna door naar het track & trace-overzicht. De pagina bestaat nog niet en wordt hier NIET gebouwd (rapport.md
# beschrijft wat hij moet doen). De tracking-URL gaat mee als parameter: Shopify Liquid heeft het filter url_encode
# (shopify.dev/docs/api/liquid/filters/url_encode), dus dat kan technisch. Zonder tracking-URL blijft de knop van V2
# "Bekijk je bestelling" naar de bestelpagina: er is dan niets om naar door te sturen.
# Bouwen: py -3.12 final_fase2b.py onderweg
import importlib

import basis_v2 as v2
import footer_v3
import verzending_v2 as vz

V2M = importlib.import_module("v2_onderweg")
NAAM = "onderweg"
BASIS = "V2"
VRAGENPAGINA = "https://www.higrip.nl/pages/[CHECK: vragenpagina]"   # zoals _BRIEFING-V3.md: handle invullen zodra de pagina bestaat
KNOP = "Bekijk track & trace"
# Opening in de ik-vorm van Lars (onderwerpen.py, 26-11-2026): eigen introbeeld 'final-intro', de V2-titel blijft.
INTRO = ["Ik heb goed nieuws: je pakket komt", "vandaag naar je deur. Zorg dat iemand", "kan opendoen, dan mis je het niet."]
PRELUDE = (V2M.PRELUDE
           + "{%- comment -%} [CHECK: vragenpagina] Handle van de nieuwe pagina invullen zodra hij bestaat. Die pagina moet de parameter "
             "tracking alleen doorsturen naar bekende vervoerders (geen open redirect, zie rapport.md). {%- endcomment -%}\n"
           + "{%- capture vragen_url -%}" + VRAGENPAGINA + "?tracking={{ trk_url | url_encode }}{%- endcapture -%}\n")


def BEELDEN(g):
    g.knop(KNOP, naam="final-knop-trackentrace")
    g.intro(INTRO, naam="final-intro")


def _kop_intro(pad="36px 40px 0"):
    """Als vz.kop_intro, maar met het introbeeld in de ik-vorm (final-intro)."""
    tw_, th = v2.maat(NAAM, "titel")
    iw, ih = v2.maat(NAAM, "final-intro")
    return v2.rij('<div>' + v2.beeld(v2.eigen(NAAM, "titel"), tw_, th, "Vandaag binnen.") + '</div>'
                  '<div style="padding-top:14px;">' + v2.beeld(v2.eigen(NAAM, "final-intro"), iw, ih, " ".join(INTRO)) + '</div>', pad)


def _knop(pad="30px 40px 0"):
    """Met tracking-URL: 'Bekijk track & trace' naar de vragenpagina (met de tracking-URL als parameter).
    Zonder: 'Bekijk je bestelling' naar de bestelpagina, gelijk aan V2. Eén knop per render."""
    tt = v2.beeld(v2.eigen(NAAM, "final-knop-trackentrace"), 280, 52, "Bekijk track &amp; trace", "{{ vragen_url }}")
    best = v2.beeld(v2.gedeeld("knop-bestelling"), 280, 52, vz.KNOP_BESTELLING, "{{ cta_url }}")
    return v2.rij("{% if heeft_tracking %}" + tt + "{% else %}" + best + "{% endif %}", pad)


def versie_final():
    d = V2M.versie_v2()
    rijen = list(d["rijen"])
    oud_knop = vz.knop_tracking(pad="30px 40px 0")
    oud_footer = vz.footer(NAAM, V2M.VOET)
    assert rijen.count(oud_knop) == 1 and rijen[-1] == oud_footer, "V2-opbouw onderweg veranderd: eerst uitzoeken"
    rijen[rijen.index(oud_knop)] = _knop()
    oud_kop = vz.kop_intro(NAAM, "Vandaag binnen.", " ".join(V2M.INTRO))
    assert rijen.count(oud_kop) == 1, "V2-kop onderweg veranderd: eerst uitzoeken"
    rijen[rijen.index(oud_kop)] = _kop_intro()
    rijen[-1] = footer_v3.footer_v3()
    return dict(d, rijen=rijen, familie="V2")
