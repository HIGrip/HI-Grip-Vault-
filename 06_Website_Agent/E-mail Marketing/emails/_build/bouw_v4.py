# Bouwt ../<mail>/FINAL.html volgens V4 (briefing ../_BRIEFING-V4.md): de mal van de orderbevestiging met de teksten,
# het onderwerp, de preheader en de Liquid-prelude van de vorige ronde (FINAL-v3.html, ongewijzigd overgenomen).
# Stappen per mail:
#   1. eerste keer: FINAL.html -> FINAL-v3.html (bewaard; daarna nooit meer overschreven)
#   2. beelden: BEELDEN(g) uit mails/v4_<mail>.py -> ../<mail>/assets/higrip-<mail>-v4-*.jpg (manifest aangevuld)
#   3. FINAL.html = basis_v4.document_v4(onderwerp, preheader, titel uit FINAL-v3, rijen() uit mails/v4_<mail>.py)
#   4. check.py op FINAL.html (V4-eisen zijn dan FOUT, niet INFO); exit 0 verplicht
# Gedeelde beelden eerst: py -3.12 gedeeld_v4.py.   Gebruik: py -3.12 bouw_v4.py [mail ...]
import importlib
import re
import shutil
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "mails"))
import basis_v4 as v4  # noqa: E402
import check  # noqa: E402
from beelden_v4 import Generator4  # noqa: E402

MAILS = ["bezorgd", "bezorging-mislukt", "terugbetaling", "verzendupdate", "retour-ontvangen", "account-bevestigd",
         # fase 2a (26-11-2026)
         "verlaten-checkout", "besteloverzicht", "betaling-mislukt", "betaling-vereist", "kortingscode-verloopt",
         # fase 2b (26-11-2026)
         "afhaalklaar", "bestelling-geannuleerd", "accountuitnodiging", "wachtwoord-resetten", "contactformulier-bevestiging",
         "retour-aangevraagd"]


def uit_v3(bron):
    r = bron.split("\n")
    onderwerp = re.match(r"<!-- ONDERWERP: (.*) -->$", r[1]).group(1)
    prelude = "\n".join(r[3:]).split('<html lang="nl"', 1)[0]
    titel = re.search(r"<title>(.*?)</title>", bron).group(1)
    start = bron.index('<div class="preheader"')
    eind = bron.index("</div>\n", bron.index("</div>\n", start) + 7) + 7
    return onderwerp, prelude, titel, bron[start:eind]


def bouw(mail):
    map_ = v4.OUTPUT / mail
    final, oud = map_ / "FINAL.html", map_ / "FINAL-v3.html"
    if not oud.exists():
        assert not check.is_v4(final.read_text(encoding="utf-8")), f"{mail}: FINAL.html is al V4 en FINAL-v3.html ontbreekt"
        shutil.copy2(final, oud)
        print("   bewaard", oud.name)
    onderwerp, prelude, titel, pre = uit_v3(oud.read_text(encoding="utf-8"))
    mod = importlib.import_module("v4_" + mail)
    g = Generator4(mail)
    mod.BEELDEN(g)
    g.bewaar_manifest()
    check._TEKSTEN = None   # manifest net aangevuld
    html = v4.document_v4(onderwerp, pre, titel, mod.rijen(), prelude=prelude,
                          versie="FINAL V4 26-11-2026 = mal orderbevestiging (optie D), teksten/onderwerp/preheader/prelude uit FINAL-v3.html",
                          extra_css=getattr(mod, "CSS", ""))
    final.write_text(html, encoding="utf-8")
    print("   geschreven", final)
    return check.main([str(final)])


if __name__ == "__main__":
    namen = sys.argv[1:] or MAILS
    rc = 0
    for m in namen:
        print("== V4", m)
        rc = max(rc, bouw(m))
    sys.exit(rc)
