# Bouwt nieuwsbrief-bedankt/FINAL.html (V3, 26-11-2026): volledig nieuw ontwerp met beeld en tekst verweven + footer V3.
# Gebruik (vanuit deze map): py -3.12 maak_beelden_v3.py && py -3.12 bouw_final_v3.py
# Hergebruikt uit V2 (ongewijzigd): intro-, knop- en notitiebeeld. Nieuw: final-hero en final-band.
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
BUILD = HIER.parents[1] / "_build"
sys.path.insert(0, str(BUILD))
sys.path.insert(0, str(BUILD / "mails"))
import basis as b  # noqa: E402
import basis_v2 as v2  # noqa: E402
import footer_v3  # noqa: E402
import check  # noqa: E402
import onderwerpen  # noqa: E402

NAAM = "nieuwsbrief-bedankt"
SHOP = b.SITE + "/collections/all"
# Opening in de ik-vorm van Lars (onderwerpen.py, 26-11-2026): nieuw introbeeld 'final-intro' (het V2-beeld 'intro' blijft staan).
INTRO_REGELS = ["Elke sporter is ooit begonnen met", "de eerste stap. Die van jou is gezet.",
                "Ik ben blij dat je je hebt aangemeld", "voor onze nieuwsbrief."]


def _maak_intro():
    """Maakt higrip-nieuwsbrief-bedankt-final-intro.jpg en vult het manifest AAN (zoals bouw_final_nieuw.beelden)."""
    import json
    from beelden_v2 import Generator
    g = Generator(NAAM)
    p = g.out / "_teksten.json"
    oud = json.loads(p.read_text(encoding="utf-8"))
    g.manifest = dict(oud)
    g.intro(INTRO_REGELS, naam="final-intro")
    assert all(g.manifest[k] == v for k, v in oud.items() if "-final-intro" not in k), "bestaande beelden zouden veranderen"
    g.bewaar_manifest()


_maak_intro()
MAN = __import__("json").loads((HIER.parent / "assets" / "_teksten.json").read_text(encoding="utf-8"))
INTRO = " ".join(INTRO_REGELS)
KNOP = "Bekijk de gripsokken"
NOTITIE = "Fijn dat je erbij bent. Vraag over je maat of over je sport? Mail ons op info@higrip.nl, dan helpen we je verder."


def maat(naam):
    r = MAN[f"higrip-{NAAM}-{naam}.jpg"]
    return r["w"], r["h"], r["tekst"]


def vol(naam, href=None):
    w, h, alt = maat(naam)
    return v2.beeld(v2.eigen(NAAM, naam), w, h, alt, href)


def main():
    e = lambda n: v2.eigen(NAAM, n)
    rijen = [
        # logo als losse rij boven de hero, zoals in alle V2/V3-mails
        v2.logo_v2(pad="32px 40px 20px"),
        # hero en band lopen over de volle breedte van de mail (600 px), de rest staat op de gewone marge
        '<tr><td align="center" style="padding:0;font-size:0;line-height:0;">' + vol("final-hero", SHOP) + '</td></tr>',
        v2.rij(v2.beeld(e("final-intro"), 335, maat("final-intro")[1], INTRO), pad="4px 40px 36px"),
        '<tr><td align="center" style="padding:0;font-size:0;line-height:0;">' + vol("final-band") + '</td></tr>',
        v2.knop_v2(e("knop"), 280, KNOP, SHOP, pad="12px 40px 0"),
        v2.notitie_v2(e("notitie"), maat("notitie")[1], NOTITIE + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip", pad="44px 48px 8px"),
        footer_v3.footer_v3(),
    ]
    html = v2.document_v2("Je eerste stap is gezet",
                          "Welkom bij HÏ Grip. Elke drie weken één mail van ons.",
                          "Je eerste stap is gezet | HÏ Grip", rijen,
                          prelude="{%- comment -%} HÏ Grip nieuwsbrief-bedankt FINAL V3, gebouwd met nieuwsbrief-bedankt/_bouw. Geen kortingscode: [CHECK: welkomstkorting] staat niet in Feiten & Actuele Staat. {%- endcomment -%}\n",
                          versie="FINAL 26-11-2026 = nieuw ontwerp (beeld en tekst verweven) + footer V3")
    assert html.count("<!-- FOOTER V3 -->") == 1
    html = onderwerpen.pas_toe(NAAM, html)   # onderwerp en preheader 'een mail van Lars'
    uit = HIER.parent / "FINAL.html"
    uit.write_text(html, encoding="utf-8", newline="\n")
    print("geschreven", uit, len(html.encode("utf-8")) // 1024, "KB")
    check._TEKSTEN = None
    return check.main([str(uit)])


if __name__ == "__main__":
    sys.exit(main())
