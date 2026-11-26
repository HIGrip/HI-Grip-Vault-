# Testdata onderweg: VERZONNEN dummy (zie verzending_testbasis.py).
# estimated_delivery_at vult Shopify alleen bij carrier-calculated rates van o.a. USPS/UPS/FedEx; voor NL dus meestal leeg.
from verzending_testbasis import ADR_BE, ADR_NL, ADR_NL_GEEN_NAAM, STATUS, WIT, ZWART, ZWART_ZONDER_FOTO, ful, order


def _met_datum(f, iso):
    f = dict(f)
    f["estimated_delivery_at"] = iso
    return f


CASES = {
    "vandaag": order(1042, 4, ful([(ZWART, 3), (WIT, 1)])),
    # tweede pakket van dezelfde order, één artikel
    "los-pakket": order(1046, 2, ful([(WIT, 1)], nummers=("3SHIG0001046",))),
    "deelzending-geen-naam": order(1044, 3, ful([(ZWART, 1)], company="DHL", nummers=("JVGL0001044A", "JVGL0001044B")), adres=ADR_BE),
    "geen-tracking": order(1043, 1, ful([(ZWART_ZONDER_FOTO, 1)], company="", nummers=(), urls=[]), adres=ADR_NL_GEEN_NAAM),
}
CTA = {"vandaag": "https://voorbeeld.invalid/track/3SHIG0001042", "los-pakket": "https://voorbeeld.invalid/track/3SHIG0001046",
       "deelzending-geen-naam": "https://voorbeeld.invalid/track/JVGL0001044A", "geen-tracking": STATUS}
SCREENSHOTS = ["vandaag", "deelzending-geen-naam", "geen-tracking"]

# Haken voor _build/test_links_darkmode.py (fase 2a-toets 24-11): CTA per case, nep-tracking-URL's niet ophalen.
TOEGESTAAN_EXTRA = {"fulfillment"}
from verzending_extra import EIGEN as EIGEN_EXTRA  # eigen assigns en lusnamen van de verzendgroep
CTA_VERWACHT = CTA
NIET_OPHALEN = {u for c in CASES.values() for u in c["fulfillment"]["tracking_urls"]}
DARK_CASE = SCREENSHOTS[0]

# V2 (render_v2.py, 26-11-2026): tekst + alt per tak; de knop van de andere tak mag er niet staan; geen promo, geen tijdstip.
VOLG, BEKIJK = "Volg je pakket", "Bekijk je bestelling"
ZICHTBAAR = {"vandaag": [VOLG, "Hoi Voorbeeld", "PostNL brengt je pakket vandaag", "3SHIG0001042", "Voorbeeldstraat 1", "4 artikelen", "Niet thuis"],
             "los-pakket": [VOLG, "Deel van je bestelling", "van de 2", "3SHIG0001046"],
             "deelzending-geen-naam": [VOLG, "DHL brengt je pakket vandaag", "2 pakketten", "Deel van je bestelling", "bus 3"],
             "geen-tracking": [BEKIJK, "De vervoerder brengt je pakket vandaag", "Er is nog geen trackingnummer", "1 artikel"]}
NIET_IN_BEELD = {"vandaag": [BEKIJK, "Deel van je bestelling"], "los-pakket": [BEKIJK], "deelzending-geen-naam": [BEKIJK, "Hoi"],
                 "geen-tracking": [VOLG, "Hoi", "Deel van je bestelling"]}
NOOIT = [r"korting", r"%", r"shop nu", r"bekijk de collectie", r"\b\d{1,2}:\d{2}\b", r"tussen \d"]

# FINAL V3 (fase2b_final.py, 26-11-2026): knop 'Bekijk track & trace' naar de vragenpagina, met de tracking-URL als parameter
# (url_encode). Zonder tracking blijft 'Bekijk je bestelling' naar de bestelpagina.
from urllib.parse import quote_plus as _qp  # noqa: E402

TT = "Bekijk track & trace"
VRAGEN = "https://www.higrip.nl/pages/[CHECK: vragenpagina]?tracking="
FINAL = dict(
    CTA_VERWACHT={k: (VRAGEN + _qp(v) if v != STATUS else v) for k, v in CTA.items()},
    ZICHTBAAR={k: [TT if z == VOLG else z for z in v] for k, v in ZICHTBAAR.items()},
    NIET_IN_BEELD={k: v + [VOLG] + ([TT] if k == "geen-tracking" else [BEKIJK]) for k, v in NIET_IN_BEELD.items()},
)
