# Testdata kortingscode-verloopt: VERZONNEN dummy-ontvangers (geen echte klantgegevens).
# hg_-namen zijn placeholders voor nog onbevestigde SendWILL-merge-tags. Code, waarde en datum zijn VOORBEELDEN
# voor de test: de echte code, waarde en einddatum komen uit het verzendsysteem ([CHECK]).
SHOP = "https://www.higrip.nl/collections/all"
AFMELD = "https://www.higrip.nl/voorbeeld-afmeldlink"  # placeholder, wordt niet als echte link getest

CASES = {
    # voornaam, procent, einddatum
    "met-alles": dict(hg_voornaam="Sanne", hg_kortingscode="VOORBEELD10", hg_korting_waarde="10%",
                      hg_einddatum="30 november 2026", hg_afmeld_url=AFMELD),
    # geen voornaam, euro-bedrag, lange code, lange datum
    "geen-naam-lange-code": dict(hg_voornaam="", hg_kortingscode="VOORBEELDWELKOM2026XL", hg_korting_waarde="€5",
                                 hg_einddatum="30 september 2027", hg_afmeld_url=AFMELD),
    # geen waarde en geen einddatum bekend: mail noemt dan geen datum en geen bedrag
    "zonder-waarde-zonder-datum": dict(hg_voornaam="Maximiliaan-Alexander", hg_kortingscode="VOORBEELD10",
                                       hg_korting_waarde="", hg_einddatum="", hg_afmeld_url=AFMELD),
}
SCREENSHOTS = ["met-alles", "geen-naam-lange-code", "zonder-waarde-zonder-datum"]

TOEGESTAAN = {"hg_voornaam", "hg_kortingscode", "hg_korting_waarde", "hg_einddatum", "hg_afmeld_url"}
EIGEN = {"voornaam", "kortingscode", "korting_waarde", "einddatum", "code_einddatum", "afmeld_url", "code_url", "url_encode"}
CTA = {"A": lambda c: "https://www.higrip.nl/discount/" + c["hg_kortingscode"] + "?redirect=/collections/all",
       "B": lambda c: "https://www.higrip.nl/discount/" + c["hg_kortingscode"] + "?redirect=/collections/all",
       "C": lambda c: "https://www.higrip.nl/discount/" + c["hg_kortingscode"] + "?redirect=/collections/all"}
PLACEHOLDER_URLS = {AFMELD}
DARK_CASE = "met-alles"
# Hooks voor het gedeelde _build/test_links_darkmode.py (fase 2). hg_-namen zijn PLACEHOLDERS, geen gedocumenteerde variabelen.
TOEGESTAAN_EXTRA = {"hg_voornaam", "hg_kortingscode", "hg_korting_waarde", "hg_einddatum", "hg_afmeld_url"}
EIGEN_EXTRA = {"voornaam", "kortingscode", "korting_waarde", "einddatum", "code_einddatum", "afmeld_url", "code_url", "url_encode"}
CTA_VERWACHT = {case: CTA["A"](data) for case, data in CASES.items()}
NIET_OPHALEN = {AFMELD}
MOET = {"met-alles": ["VOORBEELD10", "30 november 2026", "Sanne"],
        "geen-naam-lange-code": ["VOORBEELDWELKOM2026XL", "30 september 2027"],
        "zonder-waarde-zonder-datum": ["VOORBEELD10", "Maximiliaan-Alexander"]}
NIET = {"met-alles": [],
        "geen-naam-lange-code": [],
        "zonder-waarde-zonder-datum": ["geldig tot", "Geldig tot", "vervalt hij na", " korting."]}

# V2 (26-11-2026): render_v2.py.
ZICHTBAAR = MOET
NIET_ZICHTBAAR = NIET
NOOIT = [r"laatste kans", r"nog maar", r"bijna weg", r"op is op", r"aftel", r"uur nog"]

# FINAL V3 (fase2b_final.py, 26-11-2026): timer uit hg_einddatum_iso (placeholder, [CHECK]). Sinds de Cloudflare-timer
# (_timer-worker/) staan dagen, uren, minuten en seconden in het beeld; de mail heeft het beeld (alt met de einddatum) en de
# einddatum als live tekst. De testdata rekent vanaf NU; de verwachte tekst komt uit dezelfde datum.
from datetime import datetime as _dt, timedelta as _td  # noqa: E402

_NU = _dt.now().astimezone().replace(second=0, microsecond=0)
_MND = "januari februari maart april mei juni juli augustus september oktober november december".split()


def _tot(d):
    return f"Geldig tot {d.day} {_MND[d.month - 1]} {d.year}, {d:%H:%M}"


def _alt(d):
    return f"Je code is nog geldig tot {d.day} {_MND[d.month - 1]} {d.year}, {d:%H:%M}"


_EIND, _KORT, _VORBIJ = _NU + _td(days=3, hours=5, minutes=30), _NU + _td(hours=7, minutes=30), _NU - _td(hours=2)
_HALFUUR = _NU + _td(minutes=30)
_FCASES = {
    # echte einddatum over 3 dagen en 5,5 uur: timer, voornaam, procent
    "met-alles": dict(CASES["met-alles"], hg_einddatum="", hg_einddatum_iso=_EIND.isoformat()),
    # laatste dag: geen naam, euro-bedrag, lange code
    "laatste-dag-lange-code": dict(CASES["geen-naam-lange-code"], hg_einddatum="", hg_einddatum_iso=_KORT.isoformat()),
    # nog een half uur: de live timer staat er nu ook (de statische versie toonde onder een uur alleen de datum)
    "laatste-half-uur": dict(CASES["met-alles"], hg_einddatum="", hg_einddatum_iso=_HALFUUR.isoformat()),
    # einddatum al voorbij: geen timer en geen datum (niet versturen, [CHECK])
    "einddatum-voorbij": dict(CASES["met-alles"], hg_einddatum="", hg_einddatum_iso=_VORBIJ.isoformat()),
    # geen waarde en geen einddatum bekend: geen timer, geen datum, geen bedrag
    "zonder-waarde-zonder-datum": CASES["zonder-waarde-zonder-datum"],
}
FINAL = dict(
    CASES=_FCASES,
    SCREENSHOTS=["met-alles", "laatste-dag-lange-code", "zonder-waarde-zonder-datum"],
    CTA_VERWACHT={c: CTA["A"](d) for c, d in _FCASES.items()},
    ZICHTBAAR={"met-alles": ["Je code is nog geldig", "Sanne", "VOORBEELD10", _alt(_EIND), _tot(_EIND),
                             f"gebruiken tot {_EIND.day} {_MND[_EIND.month - 1]} {_EIND.year}", "Shop met je code", "klaar bij het afrekenen", "10% korting"],
               "laatste-dag-lange-code": ["VOORBEELDWELKOM2026XL", _alt(_KORT), _tot(_KORT), "€5 korting", "Shop met je code"],
               "laatste-half-uur": [_alt(_HALFUUR), _tot(_HALFUUR), "Shop met je code"],
               "einddatum-voorbij": ["Je kunt hem nog gebruiken", "VOORBEELD10"],
               "zonder-waarde-zonder-datum": ["VOORBEELD10", "Maximiliaan-Alexander", "Je kunt hem nog gebruiken"]},
    NIET_ZICHTBAAR={"laatste-dag-lange-code": [r"\d+ dagen? \d+ uur", "Hoi"],
                    "einddatum-voorbij": ["Nog geldig", "Geldig tot", "gebruiken tot"],
                    "zonder-waarde-zonder-datum": ["Nog geldig", "Geldig tot", "gebruiken tot", " korting."]},
    # ook de alt van het timerbeeld mag er dan niet staan (dan is er geen timer)
    NIET_IN_BEELD={"einddatum-voorbij": ["nog geldig tot", "Geldig tot"],
                   "zonder-waarde-zonder-datum": ["nog geldig tot", "Geldig tot"]},
)
