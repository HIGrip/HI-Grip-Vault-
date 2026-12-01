"""Bouwt de mailregels van info@higrip.nl.

regels.json is de bron. Dit script controleert de regels, zet ze in HI-Mailregels.gs
(het blok tussen // <regels> en // </regels>) en schrijft het overzicht Mailregels.md.
Daarna: HI-Mailregels.gs uploaden in Apps Script en in de sheet HÏ Mail > Filters bijwerken.

Gebruik: python bouw.py            bouwen
         python bouw.py --check    alleen controleren, niets schrijven
"""
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

MAP = Path(__file__).resolve().parent
BRON = MAP / "regels.json"
SCRIPT = MAP / "HI-Mailregels.gs"
OVERZICHT = MAP / "Mailregels.md"

INBOX = {
    "Blijft": "blijft in de inbox",
    "Direct weg": "meteen uit de inbox (filter)",
    "Na lezen weg": "uit de inbox zodra hij gelezen is (vangnet, binnen 10 min)",
    "Na 1 dag weg": "na 1 dag uit de inbox (vangnet)",
    "Na 7 dagen weg": "na 7 dagen uit de inbox (vangnet)",
}
# Werkt wel in een Gmail-zoekopdracht, maar niet in een filter
NIET_IN_FILTER = re.compile(r"(?<![\w-])(is|in|label|older_than|newer_than|after|before|older|newer):", re.I)
MAX_LENGTE = 1000


def term(waarde):
    waarde = waarde.strip().replace('"', "")
    return f'"{waarde}"' if re.search(r"[\s()]", waarde) else waarde


def groep(veld, waarden):
    delen = [term(w) for w in waarden]
    return f"{veld}:{delen[0]}" if len(delen) == 1 else f"{veld}:({' OR '.join(delen)})"


def zoekopdracht(r):
    delen = []
    if r["van"]:
        delen.append(groep("from", r["van"]))
    if r["onderwerp"]:
        delen.append(groep("subject", r["onderwerp"]))
    delen += [f"-subject:{term(w)}" for w in r["niet"]]
    if r["extra"]:
        delen.append(f"({r['extra']})")
    return " ".join(delen)


def laad():
    data = json.loads(BRON.read_text(encoding="utf-8"))
    regels = []
    for r in data["regels"]:
        r = {
            "naam": r.get("naam", "").strip(),
            "van": [v.strip().lower() for v in r.get("van", []) if v.strip()],
            "onderwerp": [v.strip() for v in r.get("onderwerp", []) if v.strip()],
            "niet": [v.strip() for v in r.get("niet", []) if v.strip()],
            "extra": r.get("extra", "").strip(),
            "label": r.get("label", "").strip(),
            "inbox": r.get("inbox", "Blijft").strip(),
            "notitie": r.get("notitie", "").strip(),
        }
        r["q"] = zoekopdracht(r)
        regels.append(r)
    return data, regels


def controleer(regels):
    fouten, waarschuwingen = [], []
    namen, queries = {}, {}
    for r in regels:
        n = r["naam"] or "(zonder naam)"
        if not r["naam"]:
            fouten.append("Een regel heeft geen naam.")
        elif r["naam"] in namen:
            fouten.append(f"Naam komt twee keer voor: {n}")
        namen[r["naam"]] = r
        if not (r["van"] or r["onderwerp"] or r["extra"]):
            fouten.append(f"{n}: geen van, onderwerp of extra; het filter zou alle mail raken.")
        if not re.match(r"^\d\d ", r["label"]):
            fouten.append(f"{n}: label '{r['label']}' begint niet met twee cijfers en een spatie.")
        if r["inbox"] not in INBOX:
            fouten.append(f"{n}: inbox '{r['inbox']}' bestaat niet. Kies uit: {', '.join(INBOX)}.")
        if NIET_IN_FILTER.search(r["extra"]):
            fouten.append(f"{n}: extra bevat een zoekterm die in een Gmail-filter niet werkt ({r['extra']}).")
        if len(r["q"]) > MAX_LENGTE:
            fouten.append(f"{n}: zoekopdracht is langer dan {MAX_LENGTE} tekens.")
        if r["q"] in queries:
            fouten.append(f"{n}: zelfde zoekopdracht als {queries[r['q']]}.")
        queries[r["q"]] = n

    # Twee regels op dezelfde afzender zonder onderscheid op onderwerp raken dezelfde mail
    for i, a in enumerate(regels):
        for b in regels[i + 1:]:
            gedeeld = set(a["van"]) & set(b["van"])
            onderscheid = a["onderwerp"] or a["niet"] or b["onderwerp"] or b["niet"] or a["extra"] or b["extra"]
            if gedeeld and not onderscheid:
                waarschuwingen.append(f"{a['naam']} en {b['naam']} raken allebei {', '.join(sorted(gedeeld))}.")
    return fouten, waarschuwingen


def schrijf_script(regels, versie):
    tekst = SCRIPT.read_text(encoding="utf-8")
    begin, eind = "// <regels>", "// </regels>"
    if tekst.count(begin) != 1 or tekst.count(eind) != 1:
        sys.exit(f"Markeringen {begin} en {eind} niet precies één keer gevonden in {SCRIPT.name}.")
    regels_js = ",\n".join(
        "  " + json.dumps({k: r[k] for k in ("naam", "q", "label", "inbox")}, ensure_ascii=False) for r in regels
    )
    blok = (
        f"{begin} Gegenereerd door bouw.py uit regels.json. Niet met de hand bewerken.\n"
        f"const VERSIE = '{versie}';\n"
        f"const REGELS = [\n{regels_js},\n];\n"
        f"{eind}"
    )
    voor = tekst[: tekst.index(begin)]
    na = tekst[tekst.index(eind) + len(eind):]
    SCRIPT.write_text(voor + blok + na, encoding="utf-8", newline="\n")


def cel(waarde):
    return waarde.replace("|", "\\|") if waarde else ""


def schrijf_overzicht(regels, data, versie):
    per_label = {}
    for r in regels:
        per_label.setdefault(r["label"], []).append(r)

    # Navigatieregel (> Map: ...) bewaren als vault_nav.py die al heeft gezet
    nav = []
    if OVERZICHT.exists():
        nav = [r for r in OVERZICHT.read_text(encoding="utf-8").splitlines() if r.startswith("> Map:")][:1]

    regels_md = [
        "---",
        "type: overzicht",
        "gebied: agent-infrastructuur",
        f"bijgewerkt: {datetime.now():%Y-%m-%d}",
        "---",
        "",
        "# Mailregels info@higrip.nl",
        "",
        "Gmail-filters labelen nieuwe mail meteen en halen mail met **Direct weg** meteen uit de inbox. "
        "Een script ruimt elke 10 minuten als vangnet mail op die **Na lezen weg** heeft en al gelezen is. "
        "Mail met een ster, 🔴 Actie vereist of 🟡 Wachten op antwoord gaat nooit automatisch uit de inbox.",
        "",
        "Iets aanpassen: vraag het Claude, of draai `/mailcheck` voor verbetervoorstellen. "
        "Bron: `regels.json` in deze map. Dit overzicht maakt `bouw.py`; niet met de hand bewerken.",
        "",
        f"Versie {versie}. Live te zien in de Google Sheet *HÏ Mailregels* (info@): tab Filters, en op Overzicht moet "
        "Versie regels hetzelfde zijn.",
        "",
        "| Inbox | Betekenis |",
        "|---|---|",
    ]
    regels_md += [f"| {k} | {v} |" for k, v in INBOX.items()]
    for label in sorted(per_label):
        regels_md += ["", f"## {label}", "", "| Regel | Van | Onderwerp | Inbox | Notitie |", "|---|---|---|---|---|"]
        for r in sorted(per_label[label], key=lambda x: x["naam"].lower()):
            onderwerp = ", ".join(r["onderwerp"])
            if r["niet"]:
                onderwerp = (onderwerp + "; " if onderwerp else "") + "niet: " + ", ".join(r["niet"])
            if r["extra"]:
                onderwerp = (onderwerp + "; " if onderwerp else "") + "extra: " + r["extra"]
            regels_md.append(
                f"| {cel(r['naam'])} | {cel(', '.join(r['van']))} | {cel(onderwerp)} | {r['inbox']} | {cel(r['notitie'])} |"
            )
    if data.get("genegeerd"):
        regels_md += ["", "## Genegeerd bij /mailcheck", "", ", ".join(sorted(data["genegeerd"]))]
    # Buiten 02_Dashboard staat de navigatieregel van vault_nav.py onderaan
    if nav:
        regels_md += ["", nav[0]]

    OVERZICHT.write_text("\n".join(regels_md) + "\n", encoding="utf-8", newline="\n")


def main():
    data, regels = laad()
    fouten, waarschuwingen = controleer(regels)
    for w in waarschuwingen:
        print("Let op:", w)
    if fouten:
        for f in fouten:
            print("Fout:", f)
        sys.exit(1)
    # Versie volgt uit de inhoud: zelfde regels, zelfde versie. Vergelijk met "Versie regels" in de sheet.
    kern = json.dumps([{k: r[k] for k in ("naam", "q", "label", "inbox")} for r in regels], ensure_ascii=False, sort_keys=True)
    versie = f"{len(regels)} regels · {hashlib.sha1(kern.encode('utf-8')).hexdigest()[:7]}"
    if "--check" in sys.argv:
        print(f"In orde: versie {versie}.")
        return
    schrijf_script(regels, versie)
    schrijf_overzicht(regels, data, versie)
    print(f"Gebouwd: {len(regels)} regels, versie {versie}.")
    print("Volgende stap: HI-Mailregels.gs uploaden en in de sheet HÏ Mail > Filters bijwerken.")


if __name__ == "__main__":
    main()
