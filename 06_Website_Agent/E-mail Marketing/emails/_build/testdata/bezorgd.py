# Testdata bezorgd: VERZONNEN dummy (zie verzending_testbasis.py).
from verzending_testbasis import ADR_BE, ADR_NL, ADR_NL_GEEN_NAAM, STATUS, WIT, ZWART, ZWART_ZONDER_FOTO, ful, order

CASES = {
    "bezorgd": order(1042, 4, ful([(ZWART, 3), (WIT, 1)])),
    "deelzending-geen-naam": order(1044, 3, ful([(ZWART, 1)], company="DHL", nummers=("JVGL0001044A",)), adres=ADR_BE),
    "geen-tracking": order(1043, 1, ful([(ZWART_ZONDER_FOTO, 1)], company="", nummers=(), urls=[]), adres=ADR_NL_GEEN_NAAM),
}
# Knop gaat bij bezorgd altijd naar de bestelpagina (pakket is er; tracking alleen als tekstlink in de zoekhulp).
CTA = {k: STATUS for k in CASES}
SCREENSHOTS = ["bezorgd", "deelzending-geen-naam", "geen-tracking"]

# Haken voor _build/test_links_darkmode.py (fase 2a-toets 24-11): CTA per case, nep-tracking-URL's niet ophalen.
TOEGESTAAN_EXTRA = {"fulfillment"}
from verzending_extra import EIGEN as EIGEN_EXTRA  # eigen assigns en lusnamen van de verzendgroep
CTA_VERWACHT = CTA
NIET_OPHALEN = {u for c in CASES.values() for u in c["fulfillment"]["tracking_urls"]}
DARK_CASE = SCREENSHOTS[0]

# V2 (render_v2.py, 26-11-2026): knop altijd naar de bestelpagina; geen korting of verkoop.
ZICHTBAAR = {"bezorgd": ["Bekijk je bestelling", "Ze zijn er", "Hoi Voorbeeld", "Bestelling #1042", "Maat 39-42", "Pakket niet gevonden", "30 dagen"],
             "deelzending-geen-naam": ["Je pakket is bezorgd", "Deel van je bestelling", "van de 3"],
             "geen-tracking": ["Je pakket is bezorgd", "Maat 43-47", "Bestelling #1043"]}
NIET_IN_BEELD = {"bezorgd": ["Volg je pakket", "Deel van je bestelling"], "deelzending-geen-naam": ["Hoi", "Volg je pakket"],
                 "geen-tracking": ["Hoi", "Volg je pakket", "Deel van je bestelling"]}
NOOIT = [r"korting", r"%", r"shop nu", r"bekijk de collectie", r"bestel opnieuw"]
