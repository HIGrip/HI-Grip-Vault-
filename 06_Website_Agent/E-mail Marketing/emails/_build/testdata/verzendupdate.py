# Testdata verzendupdate: VERZONNEN dummy (zie verzending_testbasis.py).
from verzending_testbasis import ADR_BE, ADR_NL, ADR_NL_GEEN_NAAM, STATUS, WIT, ZWART, ZWART_ZONDER_FOTO, ful, order

CASES = {
    "nieuwe-code": order(1042, 4, ful([(ZWART, 3), (WIT, 1)], nummers=("3SHIG0001042X",))),
    # vervoerder wisselt en splitst in twee pakketten (deelzending), geen voornaam
    "twee-pakketten": order(1044, 3, ful([(ZWART, 1)], company="DHL", nummers=("JVGL0001044A", "JVGL0001044B")), adres=ADR_BE),
    # update waarbij tracking-URL ontbreekt: knop naar bestelpagina
    "geen-url": order(1043, 1, ful([(ZWART_ZONDER_FOTO, 1)], company="", nummers=("3SHIG0001043",), urls=[]), adres=ADR_NL_GEEN_NAAM),
}
CTA = {"nieuwe-code": "https://voorbeeld.invalid/track/3SHIG0001042X", "twee-pakketten": "https://voorbeeld.invalid/track/JVGL0001044A", "geen-url": STATUS}
SCREENSHOTS = ["nieuwe-code", "twee-pakketten", "geen-url"]

# Haken voor _build/test_links_darkmode.py (fase 2a-toets 24-11): CTA per case, nep-tracking-URL's niet ophalen.
TOEGESTAAN_EXTRA = {"fulfillment"}
from verzending_extra import EIGEN as EIGEN_EXTRA  # eigen assigns en lusnamen van de verzendgroep
CTA_VERWACHT = CTA
NIET_OPHALEN = {u for c in CASES.values() for u in c["fulfillment"]["tracking_urls"]}
DARK_CASE = SCREENSHOTS[0]

# V2 (render_v2.py, 26-11-2026): tekst + alt per tak; de knop van de andere tak mag er niet staan; geen promo.
VOLG, BEKIJK = "Volg je pakket", "Bekijk je bestelling"
ZICHTBAAR = {"nieuwe-code": [VOLG, "Niets aan de hand", "Hoi Voorbeeld", "3SHIG0001042X", "PostNL", "Voorbeeldstraat 1", "4 artikelen", "Maat 39-42"],
             "twee-pakketten": [VOLG, "DHL", "2 pakketten", "JVGL0001044A", "JVGL0001044B", "Deel van je bestelling", "van de 3", "Hier is je nieuwe code"],
             "geen-url": [BEKIJK, "3SHIG0001043", "Vervoerder", "Hier is je nieuwe code", "1 artikel"]}
NIET_IN_BEELD = {"nieuwe-code": [BEKIJK, "Deel van je bestelling"], "twee-pakketten": [BEKIJK, "Hoi"], "geen-url": [VOLG, "Hoi", "Deel van je bestelling"]}
NOOIT = [r"korting", r"%", r"shop nu", r"bekijk de collectie", r"\bnieuw binnen\b"]
