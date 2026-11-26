# Bouwt een V2-mail: OUTPUT/<mailnaam>/V2.html uit mails/v2_<mailnaam>.py (versie_v2() + PRELUDE) en draait check.py.
# Gebruik: py -3.12 bouw_v2.py verlaten-checkout   (eerst beelden_v2.py, anders kent check.py de tekst in beeld niet)
import importlib
import sys
from datetime import date
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "mails"))
import basis_v2 as v2  # noqa: E402
import check  # noqa: E402


def bouw(mail):
    mod = importlib.import_module("v2_" + mail)
    d = mod.versie_v2()
    html = v2.document_v2(d["onderwerp"], d["preheader"], d["titel"], d["rijen"], prelude=mod.PRELUDE,
                          extra_css=d.get("extra_css", ""), versie=f"V2 {date.today():%d-%m-%Y}")
    uit = v2.OUTPUT / mail / "V2.html"
    uit.write_text(html, encoding="utf-8", newline="\n")
    print(f"== gebouwd {uit} ({len(html.encode('utf-8')) // 1024} KB)")
    return check.main([str(uit)])


if __name__ == "__main__":
    sys.exit(max(bouw(m) for m in sys.argv[1:]))
