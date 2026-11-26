# V4: zet alle vaste beelden van de V4-mails die nog NIET op de Shopify-CDN staan in ../_upload/ en schrijft UPLOADLIJST.md.
# Er wordt niets geüpload: alleen kopiëren en een HEAD-check op de CDN (bestaat het bestand daar al?).
# Gebruik: py -3.12 upload_v4.py
import re
import shutil
import sys
import urllib.request
from datetime import date
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import basis_v4 as v4  # noqa: E402
from bouw_v4 import MAILS  # noqa: E402


def op_cdn(bestand):
    try:
        req = urllib.request.Request(v4.CDN + bestand, method="HEAD")
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status == 200
    except Exception:  # noqa: BLE001
        return False


def lokaal(bestand):
    for map_ in [v4.GEDEELD_V4] + sorted(v4.OUTPUT.glob("*/assets")) + [v4.OUTPUT.parent / "orderbevestiging" / "assets"]:
        if (map_ / bestand).exists():
            return map_ / bestand
    return None


def main():
    gebruik = {}
    for m in MAILS:
        html = (v4.OUTPUT / m / "FINAL.html").read_text(encoding="utf-8")
        for src in re.findall(r'<img[^>]+src="([^"{]+)"', html):
            gebruik.setdefault(src.split("/")[-1], set()).add(m)
    v4.UPLOAD.mkdir(exist_ok=True)
    nieuw, al = [], []
    for bestand in sorted(gebruik):
        if op_cdn(bestand):
            al.append(bestand)
            continue
        bron = lokaal(bestand)
        if bron is None:
            raise SystemExit(f"FOUT: {bestand} niet op de CDN en niet lokaal")
        shutil.copy2(bron, v4.UPLOAD / bestand)
        w, h = v4.maat(bestand)
        nieuw.append((bestand, w, h, (v4.UPLOAD / bestand).stat().st_size, bron.parent.relative_to(v4.OUTPUT).as_posix()))
    gedeeld = [r for r in nieuw if r[0].startswith("higrip-mail-")]
    eigen = [r for r in nieuw if not r[0].startswith("higrip-mail-")]
    rij = lambda r: f"| `{r[0]}` | {r[1]}x{r[2]} (bestand 2x) | {r[3] // 1024 or 1} KB | {', '.join(sorted(gebruik[r[0]]))} |"  # noqa: E731
    md = ["---", "type: overzicht", f"datum: {date.today():%Y-%m-%d}", "eigenaar: Website Agent", "status: voorstel", "---", "",
          "# Uploadlijst klantmails V4", "", "> Map: [[E-mail Marketing]]", "",
          "Alle beelden in deze map moeten naar **Shopify Admin, Content, Files**, met exact deze bestandsnaam. Shopify zet ze dan op",
          f"`{v4.CDN}<bestandsnaam>`; die URL staat al in de FINAL.html-bestanden. Uploaden doet een mens (Lars of Timo); er is niets geüpload.",
          "Gemaakt met `_build/upload_v4.py` (HEAD-check op de CDN per bestand). Na het uploaden: `py -3.12 _build/upload_v4.py` opnieuw;",
          "dan hoort deze lijst leeg te zijn.", "",
          f"Totaal te uploaden: **{len(nieuw)}** ({len(gedeeld)} gedeeld, {len(eigen)} per mail). Al op de CDN en hergebruikt: {len(al)}.", "",
          "## Gedeeld (één keer, voor alle mails)", "", "| Bestand | Weergave | Grootte | Gebruikt in |", "|---|---|---|---|"]
    md += [rij(r) for r in gedeeld]
    md += ["", "## Per mail", "", "| Bestand | Weergave | Grootte | Gebruikt in |", "|---|---|---|---|"]
    md += [rij(r) for r in eigen]
    md += ["", "## Al op de CDN (niet opnieuw uploaden)", ""] + [f"- `{b}` ({', '.join(sorted(gebruik[b]))})" for b in al]
    md += ["", "## Let op", "",
           "- `higrip-mail-footer-copyright.jpg` bevat het jaartal 2026. In januari een nieuw beeld maken met `_build/gedeeld_v4.py`.",
           "- De footer-iconen staan nu als JPG op #0A0A0A (`higrip-mail-icoon-*.jpg`); de PNG's van V3 (`higrip-footer-*.png`) zijn voor V4 niet nodig.",
           "- Productfoto's komen live uit Shopify (`img_url`) en staan hier niet in.", ""]
    (v4.UPLOAD / "UPLOADLIJST.md").write_text("\n".join(md), encoding="utf-8")
    print(f"te uploaden {len(nieuw)} ({len(gedeeld)} gedeeld, {len(eigen)} eigen), al op CDN {len(al)}: {al}")


if __name__ == "__main__":
    main()
