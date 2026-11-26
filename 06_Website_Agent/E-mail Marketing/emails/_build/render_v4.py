# Render V4 (26-11-2026): rendert de FINAL.html van de V4-mails met de testdata, ZONDER opnieuw te bouwen
# (fase2b_final.py bouwt eerst; bouw_v4.py is de enige bouwer van V4). Zelfde tests en screenshots als render_final.py
# (390 en 800 px), plus gesimuleerde Gmail-donkere modus (--gmail-donker staat hier altijd aan).
# Gebruik: py -3.12 render_v4.py [mail ...]        Daarna maak_preview.py.
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import fase2b_final  # noqa: E402  (zet NIEUW voor de fase-2b-mails en de uitgebreide date-filter)
fase2b_final._naar_testdata()
import render_final  # noqa: E402
MAILS = ["bezorgd", "bezorging-mislukt", "terugbetaling", "verzendupdate", "retour-ontvangen", "account-bevestigd",
         "verlaten-checkout", "besteloverzicht", "betaling-mislukt", "betaling-vereist", "kortingscode-verloopt",
         "afhaalklaar", "bestelling-geannuleerd", "accountuitnodiging", "wachtwoord-resetten", "contactformulier-bevestiging",
         "retour-aangevraagd"]   # = bouw_v4.MAILS (fase 1, 2a, 2b)
# (bouw_v4 hier niet importeren: die zet mails/ vooraan in sys.path, dan laadt render_final mails/<mail>.py als testdata)

if __name__ == "__main__":
    if "--gmail-donker" not in sys.argv:
        sys.argv.append("--gmail-donker")
    namen = [a for a in sys.argv[1:] if not a.startswith("--")] or MAILS
    rc = 0
    for m in namen:
        if not render_final.check.is_v4((render_final.b.OUTPUT / m / "FINAL.html").read_text(encoding="utf-8")):
            print("FOUT", m, "FINAL.html is geen V4")
            rc = 1
            continue
        rc = max(rc, render_final.render(m, shots="--geen-shots" not in sys.argv))
    print("TOTAAL V4:", "OK" if rc == 0 else "FOUT")
    sys.exit(rc)
