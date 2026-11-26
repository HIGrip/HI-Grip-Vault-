# Bouwt OUTPUT/<mailnaam>/A.html, B.html, C.html uit _build/mails/<mailnaam>.py en draait daarna check.py.
# Gebruik: py -3.12 bouw.py orderbevestiging
import importlib
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "mails"))
import basis  # noqa: E402
import check  # noqa: E402

VERSIE = "fase1-2026-11-24"


def bouw(mailnaam):
    mod = importlib.import_module(mailnaam)
    doel = basis.OUTPUT / mailnaam
    doel.mkdir(exist_ok=True)
    paden = []
    for letter, maker in mod.VERSIES.items():
        v = maker()
        html = basis.document(v["onderwerp"], v["preheader"], v["titel"], v["rijen"], prelude=mod.PRELUDE + v.get("prelude", ""),
                              extra_css=v.get("css", ""), versie=f"{mailnaam} {letter} {VERSIE}")
        p = doel / f"{letter}.html"
        p.write_text(html, encoding="utf-8", newline="\n")
        paden.append(str(p))
        print("geschreven", p)
    return check.main(paden)


if __name__ == "__main__":
    sys.exit(max(bouw(m) for m in sys.argv[1:]))
