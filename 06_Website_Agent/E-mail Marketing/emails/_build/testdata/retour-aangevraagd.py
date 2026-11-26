# Testdata retour aangevraagd: VERZONNEN dummy (geen echte klantgegevens). Bedragen in centen.
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"
STATUS = "https://www.higrip.nl/account/orders/voorbeeld"


def regel(titel, maat, aantal, prijs, img=True):
    return {"title_without_variant": titel, "variant": {"title": maat}, "quantity": aantal, "final_line_price": prijs, "image": IMG if img else None}


CASES = {
    # voornaam, aanvraagdatum, twee artikelen met foto
    "twee-artikelen": {"order": {"name": "#1042", "order_status_url": STATUS}, "customer": {"first_name": "Voorbeeld"},
                       "return": {"requested_at": "2026-11-24T10:05:00+01:00",
                                  "line_items": [regel("Performance Gripsokken 2.0 Zwart", "39-42", 1, 1795),
                                                 regel("Performance Gripsokken 2.0 Wit", "35-38", 2, 3590)]}},
    # geen voornaam (spatie), geen aanvraagdatum, geen foto, product zonder maat
    "geen-naam-geen-foto": {"order": {"name": "#1043", "order_status_url": STATUS}, "customer": {"first_name": " "},
                            "return": {"requested_at": None,
                                       "line_items": [regel("Performance Gripsokken 2.0 Zwart", "Default Title", 1, 1795, img=False)]}},
}
CTA_VERWACHT = {k: STATUS for k in CASES}
DUMMY_URLS = {STATUS}
SCREENSHOTS = ["twee-artikelen", "geen-naam-geen-foto"]
# haken voor het gedeelde test_links_darkmode.py
TOEGESTAAN_EXTRA = {"order", "return", "customer", "return.line_items", "return.requested_at", "order.name", "order.order_status_url", "customer.first_name"}
EIGEN_EXTRA = {"voornaam", "aanvraagdatum", "maanden_aanvraagdatum", "m_idx_aanvraagdatum", "line_item", "stapnr"}
NIET_OPHALEN = {STATUS, IMG}
DARK_CASE = "twee-artikelen"

# V2 (render_v2.py): zichtbaar = live tekst + alt van de beelden; NIET_ZICHTBAAR alleen live tekst; NOOIT = geen promo of verzonnen termijn
ZICHTBAAR = {"twee-artikelen": ["Voorbeeld", "#1042", "24 november 2026", "Performance Gripsokken 2.0 Zwart", "Maat 39-42", "Aantal 2", "niets te doen", "30 dagen retour"],
             "geen-naam-geen-foto": ["Dit stuur je terug", "#1043", "Performance Gripsokken 2.0 Zwart", "niets te doen"]}
NIET_ZICHTBAAR = {"twee-artikelen": ["Default Title"], "geen-naam-geen-foto": ["Hoi", "Maat ", "aangevraagd op", "Default Title"]}
NOOIT = [r"korting", r"shop nu", r"bestel nu", r"gratis", r"binnen \d+ (werk)?dagen", r"1 werkdag"]

# FINAL V3 (fase2b_final.py, 26-11-2026): 'We hebben je retouraanvraag ontvangen, hierbij je retourlabel'. Draait op de
# variabelen van Return approved (zie mails/final_retour-aangevraagd.py), dus dezelfde testcases als retourlabel.
from retourlabel import CASES as _RL_CASES, LABEL  # noqa: E402

FINAL = dict(
    CASES=_RL_CASES,
    SCREENSHOTS=list(_RL_CASES),
    CTA_VERWACHT={"label-trackcode": LABEL, "zonder-label": STATUS},
    ZICHTBAAR={"label-trackcode": ["Je retourlabel.", "We hebben je retouraanvraag ontvangen. Hierbij je retourlabel.", "Retourlabel",
                                   "Bestelling #1042", "PostNL", "3SVOORBEELD123", "Download je retourlabel", "1. Print je label",
                                   "Hoi Voorbeeld", "Performance Gripsokken 2.0 Zwart", "Maat 39-42", "Aantal 2", "30 dagen retour"],
               "zonder-label": ["Aanvraag ontvangen.", "Je retourlabel volgt in een aparte mail.", "Bekijk je bestelling",
                                "1. Wacht op je retourlabel", "Dit stuur je terug", "Performance Tubes Zwart"]},
    NIET_IN_BEELD={"label-trackcode": ["Aanvraag ontvangen", "Wacht op je retourlabel", "aparte mail", "Bekijk je bestelling"],
                   "zonder-label": ["Download je retourlabel", "Hierbij je retourlabel", "PostNL", "3SVOORBEELD"]},
    NIET_ZICHTBAAR={"label-trackcode": ["Default Title"], "zonder-label": ["Hoi", "Maat ", "Default Title"]},
    NOOIT=NOOIT + [r"niets te doen", r"geldig tot"],
)
