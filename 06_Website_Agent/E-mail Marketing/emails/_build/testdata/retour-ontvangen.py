# Testdata retour ontvangen: VERZONNEN dummy-klanten, geen echte klantgegevens.
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"
STATUS = "https://www.higrip.nl/account/orders/voorbeeld"


def regel(titel, maat, aantal, img=True):
    return {"title": f"{titel} - {maat}", "title_without_variant": titel, "variant": {"title": maat}, "quantity": aantal, "image": IMG if img else None}


CASES = {
    # voornaam, twee artikelen met foto
    "twee-artikelen": {"order": {"name": "#1042", "order_status_url": STATUS, "shipping_address": {"first_name": "Voorbeeld"}},
                       "customer": {"first_name": "Voorbeeld"},
                       "return": {"line_items": [regel("Performance Gripsokken 2.0 Zwart", "39-42", 1),
                                                 regel("Performance Gripsokken 2.0 Wit", "35-38", 2)]}},
    # geen naam (spatie), geen foto, product zonder maat
    "geen-naam-geen-foto": {"order": {"name": "#1043", "order_status_url": STATUS, "shipping_address": {"first_name": " "}},
                            "customer": {"first_name": ""},
                            "return": {"line_items": [regel("Performance Tubes Zwart", "Default Title", 1, img=False)]}},
}
CTA_VERWACHT = {k: STATUS for k in CASES}
NIET_OPHALEN = {STATUS}
DARK_CASE = "twee-artikelen"
SCREENSHOTS = list(CASES)
TOEGESTAAN_EXTRA = {"return", "order"}
EIGEN_EXTRA = {"voornaam", "bestelling", "line_item"}

ZICHTBAAR = {"twee-artikelen": ["#1042", "Voorbeeld", "Performance Gripsokken 2.0 Zwart", "39-42", "ontvangen"],
             "geen-naam-geen-foto": ["#1043", "Performance Tubes Zwart"]}
VERBODEN = [r"Hoi\s*,", r"Default Title", r"korting", r"bestel nu", r"shop nu", r"binnen \d+ (werk)?dagen", r"\d+ dagen"]
VERBODEN_PER_CASE = {"geen-naam-geen-foto": [r"Maat\b"]}

# V2 (render_v2.py): zichtbaar = live tekst + alt van de beelden; NIET_ZICHTBAAR alleen live tekst; NOOIT = geen promo of verzonnen termijn
ZICHTBAAR["twee-artikelen"] += ["Hoi", "Maat 39-42", "Aantal 2", "Jij bent klaar", "aparte mail", "30 dagen retour"]
ZICHTBAAR["geen-naam-geen-foto"] += ["Dit hebben we ontvangen", "Jij bent klaar"]
NIET_ZICHTBAAR = {"twee-artikelen": ["Default Title"], "geen-naam-geen-foto": ["Hoi", "Maat ", "Default Title"]}
NOOIT = [r"korting", r"shop nu", r"bestel nu", r"gratis", r"binnen \d+ (werk)?dagen", r"1 werkdag", r"\d+ werkdagen", r"omruil"]

# FINAL V3 (fase2b_final.py, 26-11-2026): logo bovenaan zoals A en B, verder C (ontvangstbewijs).
FINAL = dict(
    ZICHTBAAR={"twee-artikelen": ["HÏ Grip", "Retour binnen", "Hoi Voorbeeld", "Ontvangstbewijs", "#1042", "Ontvangen, wordt gecontroleerd",
                                  "Performance Gripsokken 2.0 Zwart", ", maat 39-42", "2x", "aparte mail", "Bekijk je bestelling"],
               "geen-naam-geen-foto": ["Retour binnen", "Dit hebben we van je ontvangen", "#1043", "Performance Tubes Zwart", "1x"]},
    NIET_ZICHTBAAR={"twee-artikelen": ["Default Title"], "geen-naam-geen-foto": ["Hoi", ", maat", "Default Title"]},
)
