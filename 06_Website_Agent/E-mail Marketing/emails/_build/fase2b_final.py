# V3 fase 2b (26-11-2026): FINAL.html voor onderweg, retour-aangevraagd, retour-ontvangen en kortingscode-verloopt.
# Gebruikt dezelfde stappen als fase 2a (bouw_final_nieuw.bouw en render_final.render), zonder die bestanden te wijzigen:
# de vier mails worden hier tijdelijk aan NIEUW toegevoegd. Opbouw per mail: mails/final_<mailnaam>.py.
# Testen: waarden uit het dict FINAL in testdata/<mailnaam>.py. Elke testmelding is FOUT (geen regressievergelijking,
# want de inhoud is bewust anders dan de basis).
# De lokale date-filter van render.py kent geen %s, %H en %M; voor de statische timer van kortingscode-verloopt staat hier
# een uitgebreide versie (zelfde uitkomst voor de bestaande formaten). Shopify en SendWILL rekenen zelf.
# Gebruik: py -3.12 fase2b_final.py [mail ...] [--geen-shots]      Daarna maak_preview.py.
import sys
from datetime import datetime
from pathlib import Path

HIER = Path(__file__).resolve().parent
# mails/ en testdata/ hebben modules met dezelfde naam (onderweg, retourlabel, ...): bouwen met mails/ vooraan,
# daarna de mails-modules uit het geheugen halen en renderen met testdata/ vooraan.
for p in (HIER, HIER / "mails"):
    sys.path.insert(0, str(p))
import bouw_final  # noqa: E402,F401  (vooraf laden: bij import zet hij mails/ vooraan in sys.path)
import bouw_final_nieuw as bfn  # noqa: E402
import render  # noqa: E402

# check.py of render.py zet testdata/ vooraan; voor het bouwen moet mails/ winnen.
sys.path[:] = [str(HIER / "mails")] + [p for p in sys.path if Path(p).resolve() not in (HIER / "mails", HIER / "testdata")]
for _n in [n for n, m in sys.modules.items() if getattr(m, "__file__", None) and Path(m.__file__).resolve().parent == HIER / "testdata"]:
    del sys.modules[_n]
MAILS = {
    "onderweg": ("V2", "V2 + knop 'Bekijk track & trace' via de vragenpagina"),
    "retour-aangevraagd": ("nieuw", "aanvraag ontvangen + retourlabel in de hoofdrol (retourlabel-mail vervalt)"),
    "retour-ontvangen": ("C", "bovenste balk zoals A en B, de rest zoals C"),
    "kortingscode-verloopt": ("A", "A uitgewerkt met statische timer (dagen, uren, einddatum)"),
}
bfn.NIEUW.update(MAILS)


def datum(v, fmt="%Y-%m-%d", **_):
    d = datetime.now().astimezone() if v in ("now", "today") else datetime.fromisoformat(str(v))
    if fmt == "%s":
        return str(int(d.timestamp()))
    return d.strftime(fmt.replace("%-d", str(d.day)).replace("%-m", str(d.month)))


render.env.add_filter("date", datum)


def _naar_testdata():
    mails = HIER / "mails"
    for naam, mod in list(sys.modules.items()):
        f = getattr(mod, "__file__", None)
        if f and Path(f).resolve().parent == mails:
            del sys.modules[naam]
    sys.path[:] = [p for p in sys.path if Path(p).resolve() != mails]
    sys.path.insert(0, str(HIER / "testdata"))


if __name__ == "__main__":
    namen = [a for a in sys.argv[1:] if not a.startswith("--")] or list(MAILS)
    rc = max(bfn.bouw(m) for m in namen)
    _naar_testdata()
    import render_final  # noqa: E402
    for m in namen:
        rc = max(rc, render_final.render(m, shots="--geen-shots" not in sys.argv))
    print("TOTAAL:", "OK" if rc == 0 else "FOUT")
    sys.exit(rc)
