# Bouwt OUTPUT/<mailnaam>/FINAL.html (V3, _BRIEFING-V3.md, fase 2a, 26-11-2026) voor de mails die Lars INHOUDELIJK anders wil
# (niet alleen een nieuwe footer, daarvoor is bouw_final.py): verlaten-checkout, besteloverzicht, betaling-mislukt, betaling-vereist,
# contactformulier-bevestiging. Per mail staat de opbouw in mails/final_<mailnaam>.py (PRELUDE, BEELDEN(g), versie_final()).
# Stappen: 1. nieuwe tekstbeelden (namen 'final-*', zodat de V2-beelden blijven staan) en het manifest _teksten.json AANVULLEN
#          (beelden_v2.maak() overschrijft het manifest; dat zou de alt-controle van V2 breken), 2. FINAL.html met footer V3,
#          3. controle: footer precies 1x, geen resten van een oude footer, check.py.
# Gebruik: py -3.12 bouw_final_nieuw.py [mail ...]   (zonder argument: alle mails uit NIEUW). Daarna render_final.py en maak_preview.py.
import importlib
import json
import sys
from datetime import date
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "mails"))
import basis as b  # noqa: E402
import basis_v2 as v2  # noqa: E402
import check  # noqa: E402
import onderwerpen  # noqa: E402

# mail: (basis waarop FINAL voortbouwt, wat Lars wil; _BRIEFING-V3.md tabel 'Per mail')
NIEUW = {
    "verlaten-checkout": ("V2", "toon 'Hé, je bent iets vergeten. Maar geen zorgen...', winkelwagen, één knop terug"),
    "besteloverzicht": ("orderbevestiging D", "bijna gelijk aan de orderbevestiging, alleen anders waar het doel anders is"),
    "betaling-mislukt": ("nieuw", "'Oeps', geen bedrag, één knop afronden"),
    "betaling-vereist": ("A + stappen V2", "statusbalk uit V2, verder A"),
    "contactformulier-bevestiging": ("nieuw", "bericht ontvangen, kort overzicht, we komen zo snel mogelijk terug"),
}
RESTEN = ("higrip-orderbev-link-", "higrip-orderbev-voet", "padding:32px 16px 40px", "Ga door waar anderen stoppen", "-voet.jpg")


def beelden(mail, mod):
    from beelden_v2 import Generator
    g = Generator(mail)
    p = g.out / "_teksten.json"
    oud = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    g.manifest = dict(oud)
    mod.BEELDEN(g)
    nieuw = sorted(set(g.manifest) - set(oud))
    gewijzigd = sorted(k for k in oud if g.manifest.get(k) != oud[k] and "-final-" not in k)
    if gewijzigd:
        raise SystemExit(f"FOUT {mail}: bestaande V2-beelden zouden veranderen: {gewijzigd}")
    g.bewaar_manifest()
    return nieuw


def bouw(mail):
    mod = importlib.import_module("final_" + mail)
    print(f"== {mail} (basis {NIEUW[mail][0]})")
    nieuw = beelden(mail, mod)
    print(f"   nieuwe of bijgewerkte beelden: {[n for n in nieuw] or 'geen (hergebruik)'}")
    d = mod.versie_final()
    versie = f"FINAL {date.today():%d-%m-%Y} = {NIEUW[mail][0]}: {NIEUW[mail][1]} + footer V3"
    if d["familie"] == "A":
        html = b.document(d["onderwerp"], d["preheader"], d["titel"], d["rijen"], prelude=mod.PRELUDE, extra_css=d.get("css", ""), versie=versie)
    else:
        html = v2.document_v2(d["onderwerp"], d["preheader"], d["titel"], d["rijen"], prelude=mod.PRELUDE, extra_css=d.get("extra_css", ""), versie=versie)
    n = html.count("<!-- FOOTER V3 -->")
    resten = [t for t in RESTEN if t in html]
    if n != 1 or resten:
        print(f"FOUT {mail}: footer V3 {n}x, resten oude footer: {resten}")
        return 1
    html = onderwerpen.pas_toe(mail, html)   # onderwerp, preheader en opening 'een mail van Lars'
    uit = b.OUTPUT / mail / "FINAL.html"
    if uit.exists() and check.is_v4(uit.read_text(encoding="utf-8")):   # V4 (26-11-2026): nooit terug naar V3
        print(f"   OVERGESLAGEN {mail}: FINAL.html is V4 (bouw_v4.py); de V3-versie staat in FINAL-v3.html")
        return 0
    uit.write_text(html, encoding="utf-8", newline="\n")
    print(f"   geschreven {uit} ({len(html.encode('utf-8')) // 1024} KB)")
    check._TEKSTEN = None   # check.py bewaart de manifesten; na nieuwe beelden opnieuw inlezen
    return check.main([str(uit)])


if __name__ == "__main__":
    namen = sys.argv[1:] or list(NIEUW)
    sys.exit(max(bouw(m) for m in namen))
