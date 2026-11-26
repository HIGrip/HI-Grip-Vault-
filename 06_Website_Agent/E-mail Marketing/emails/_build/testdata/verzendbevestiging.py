# Testdata verzendbevestiging: VERZONNEN dummy (zie verzending_testbasis.py).
from verzending_testbasis import ADR_BE, ADR_NL, ADR_NL_GEEN_NAAM, STATUS, WIT, ZWART, ZWART_ZONDER_FOTO, ful, order

CASES = {
    # volledige zending NL, voornaam, 2 regels, één trackingnummer met URL
    "tracking": order(1042, 4, ful([(ZWART, 3), (WIT, 1)])),
    # GEEN trackingnummer, geen voornaam, geen productafbeelding, geen vervoerder
    "geen-tracking": order(1043, 1, ful([(ZWART_ZONDER_FOTO, 1)], company="", nummers=(), urls=[]), adres=ADR_NL_GEEN_NAAM),
    # deelzending naar BE: 1 van 3 artikelen, twee pakketten (twee trackingnummers), geen voornaam
    "deelzending-2-pakketten": order(1044, 3, ful([(ZWART, 1)], company="DHL", nummers=("JVGL0001044A", "JVGL0001044B")), adres=ADR_BE),
    # trackingnummer zonder URL (handmatig ingevoerd): knop moet naar de bestelpagina
    "nummer-zonder-url": order(1045, 1, ful([(WIT, 1)], company="PostNL", nummers=("3SHIG0001045",), urls=[])),
}
CTA = {"tracking": "https://voorbeeld.invalid/track/3SHIG0001042", "geen-tracking": STATUS,
       "deelzending-2-pakketten": "https://voorbeeld.invalid/track/JVGL0001044A", "nummer-zonder-url": STATUS}
SCREENSHOTS = ["tracking", "geen-tracking", "deelzending-2-pakketten"]

# Haken voor _build/test_links_darkmode.py (fase 2a-toets 24-11): CTA per case, nep-tracking-URL's niet ophalen.
TOEGESTAAN_EXTRA = {"fulfillment"}
from verzending_extra import EIGEN as EIGEN_EXTRA  # eigen assigns en lusnamen van de verzendgroep
CTA_VERWACHT = CTA
NIET_OPHALEN = {u for c in CASES.values() for u in c["fulfillment"]["tracking_urls"]}
DARK_CASE = SCREENSHOTS[0]

# V2 (render_v2.py, 25-11-2026): tekst + alt die per tak moet staan, de knop van de andere tak mag er niet staan.
VOLG, BEKIJK = "Volg je pakket", "Bekijk je bestelling"
ZICHTBAAR = {"tracking": [VOLG, "PostNL", "3SHIG0001042", "Hoi Voorbeeld", "Voorbeeldstraat 1", "4 artikelen", "Maat 39-42"],
             "geen-tracking": [BEKIJK, "Er is nog geen trackingnummer", "Dit is je pakket", "1 artikel"],
             "deelzending-2-pakketten": [VOLG, "DHL", "2 pakketten", "JVGL0001044A", "JVGL0001044B", "Deel van je bestelling", "van de 3", "bus 3"],
             "nummer-zonder-url": [BEKIJK, "3SHIG0001045", "PostNL"]}
NIET_IN_BEELD = {"tracking": [BEKIJK, "Deel van je bestelling"], "geen-tracking": [VOLG, "Hoi"], "deelzending-2-pakketten": [BEKIJK, "Hoi"],
                 "nummer-zonder-url": [VOLG, "Deel van je bestelling"]}
# verzendmail: geen promo, geen verzonnen bezorgbelofte
NOOIT = [r"korting", r"%", r"morgen in huis", r"vandaag bezorgd", r"bekijk de collectie", r"shop nu", r"\bnieuw\b"]
