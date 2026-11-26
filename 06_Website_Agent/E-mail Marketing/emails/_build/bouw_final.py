# Bouwt OUTPUT/<mailnaam>/FINAL.html (V3, _BRIEFING-V3.md): de door Lars gekozen basis (A of V2) met de nieuwe footer
# uit footer_v3.py. Verder verandert er NIETS: de mail wordt gebouwd met dezelfde bouwfuncties als A.html/V2.html en alleen
# de footerfunctie wordt vervangen. Controle vooraf: de basis zonder vervanging moet byte-gelijk zijn aan het bestaande
# A.html/V2.html (op de VERSIE-regel na), anders stopt het script. Daarna draait check.py.
# Gebruik: py -3.12 bouw_final.py afhaalklaar bezorgd ...   (zonder argument: alle mails uit BASIS)
import importlib
import sys
from datetime import date
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "mails"))
import basis as b  # noqa: E402
import basis_v2 as v2  # noqa: E402
import check  # noqa: E402
import footer_v3  # noqa: E402
import onderwerpen  # noqa: E402

# Basis per mail: keuze Lars, _BRIEFING-V3.md (tabel 'Per mail').
BASIS = {"afhaalklaar": "V2", "bestelling-geannuleerd": "V2", "accountuitnodiging": "V2", "account-bevestigd": "A",
         "bezorgd": "A", "bezorging-mislukt": "A", "terugbetaling": "A", "verzendupdate": "A", "wachtwoord-resetten": "V2"}

# Alle footerfuncties die de A- en V2-mails gebruiken (README). Elke variant wordt dezelfde footer V3.
FOOTERS = [("basis", "footer"), ("basis_v2", "footer_v2"), ("verzending_v2", "footer"), ("account_v2_extra", "footer_strak"),
           ("retour_v2", "footer_service"), ("account_extra", "footer_statisch")]


def _maak(mail, basis):
    if basis == "A":
        mod = importlib.import_module(mail)
        v = mod.VERSIES["A"]()
        return lambda versie: b.document(v["onderwerp"], v["preheader"], v["titel"], v["rijen"], prelude=mod.PRELUDE + v.get("prelude", ""),
                                         extra_css=v.get("css", ""), versie=versie)
    mod = importlib.import_module("v2_" + mail)
    d = mod.versie_v2()
    return lambda versie: v2.document_v2(d["onderwerp"], d["preheader"], d["titel"], d["rijen"], prelude=mod.PRELUDE,
                                         extra_css=d.get("extra_css", ""), versie=versie)


def _zonder_versie(html):
    r = html.split("\n")
    return "\n".join(r[:2] + r[3:])


def bouw(mail):
    basis = BASIS[mail]
    bestaand = (b.OUTPUT / mail / (basis + ".html")).read_text(encoding="utf-8")
    oud_versie = bestaand.split("\n")[2]
    # 1. zonder vervanging: moet gelijk zijn aan het bestaande basisbestand
    origineel = {}
    for modnaam, fn in FOOTERS:
        m = importlib.import_module(modnaam)
        origineel[(modnaam, fn)] = getattr(m, fn)
    nagebouwd = _maak(mail, basis)("")
    if _zonder_versie(nagebouwd) != _zonder_versie(bestaand):
        print(f"FOUT {mail}: nabouw van {basis} wijkt af van {basis}.html; FINAL niet gebouwd (eerst uitzoeken)")
        return 1
    # 2. met footer V3
    for modnaam, fn in FOOTERS:
        setattr(importlib.import_module(modnaam), fn, lambda *a, **k: footer_v3.footer_v3())
    try:
        html = _maak(mail, basis)(f"FINAL {date.today():%d-%m-%Y} = {basis} + footer V3 ({oud_versie[14:60].strip()})")
    finally:
        for (modnaam, fn), f in origineel.items():
            setattr(importlib.import_module(modnaam), fn, f)
    n = html.count("<!-- FOOTER V3 -->")
    resten = [t for t in ("higrip-orderbev-link-", "higrip-orderbev-voet", "padding:32px 16px 40px", "Ga door waar anderen stoppen") if t in html]
    if n != 1 or resten:
        print(f"FOUT {mail}: footer V3 {n}x, resten oude footer: {resten}")
        return 1
    # 3. verder niets veranderd: alles buiten de footer gelijk aan de basis
    kop, rest = html.split("<!-- FOOTER V3 -->", 1)
    staart = rest.split("<!-- /FOOTER V3 -->", 1)[1]
    print(f"== {mail}: basis {basis}, kop gelijk aan basis tot de footer: {bestaand.startswith(_zonder_versie(kop)[:0]) and _zonder_versie(kop).rstrip() in _zonder_versie(bestaand)}, "
          f"staart gelijk: {_zonder_versie(bestaand).rstrip().endswith(staart.strip())}")
    # 4. onderwerp, preheader en opening 'een mail van Lars' (onderwerpen.py, _BRIEFING-V3.md)
    html = onderwerpen.pas_toe(mail, html)
    uit = b.OUTPUT / mail / "FINAL.html"
    if uit.exists() and check.is_v4(uit.read_text(encoding="utf-8")):   # V4 (26-11-2026): nooit terug naar V3
        print(f"   OVERGESLAGEN {mail}: FINAL.html is V4 (bouw_v4.py); de V3-versie staat in FINAL-v3.html")
        return 0
    uit.write_text(html, encoding="utf-8", newline="\n")
    print(f"   geschreven {uit} ({len(html.encode('utf-8')) // 1024} KB)")
    return check.main([str(uit)])


if __name__ == "__main__":
    namen = sys.argv[1:] or list(BASIS)
    sys.exit(max(bouw(m) for m in namen))
