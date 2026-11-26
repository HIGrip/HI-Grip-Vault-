# Testdata retourlabel (Return approved): VERZONNEN dummy-klanten, geen echte klantgegevens.
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"
STATUS = "https://www.higrip.nl/account/orders/voorbeeld"
LABEL = "https://www.higrip.nl/voorbeeld/retourlabel-1042.pdf"   # verzonnen, wordt niet opgehaald


def regel(titel, maat, aantal, img=True):
    return {"title": f"{titel} - {maat}", "title_without_variant": titel, "variant": {"title": maat}, "quantity": aantal, "image": IMG if img else None}


ADR = {"first_name": "Voorbeeld"}
CASES = {
    # label + vervoerder + trackcode, voornaam, twee artikelen met foto
    "label-trackcode": {"order": {"name": "#1042", "order_status_url": STATUS, "shipping_address": ADR, "billing_address": ADR},
                        "customer": {"first_name": "Voorbeeld"},
                        "return": {"deliveries": [{"carrier_name": "PostNL", "tracking_number": "3SVOORBEELD123",
                                                   "return_label": {"public_file_url": LABEL}}],
                                   "line_items": [regel("Performance Gripsokken 2.0 Zwart", "39-42", 1),
                                                  regel("Performance Gripsokken 2.0 Wit", "35-38", 2)]}},
    # geen label (komt apart), geen vervoerder, geen trackcode, geen naam, geen foto, product zonder maat
    "zonder-label": {"order": {"name": "#1043", "order_status_url": STATUS, "shipping_address": {"first_name": ""}, "billing_address": {"first_name": " "}},
                     "customer": {"first_name": ""},
                     "return": {"deliveries": [], "line_items": [regel("Performance Tubes Zwart", "Default Title", 1, img=False)]}},
}
CTA_VERWACHT = {"label-trackcode": LABEL, "zonder-label": STATUS}
NIET_OPHALEN = {LABEL, STATUS}
DARK_CASE = "label-trackcode"
SCREENSHOTS = ["label-trackcode", "zonder-label"]
TOEGESTAAN_EXTRA = {"return", "order"}
EIGEN_EXTRA = {"return_delivery_first", "labelurl", "heeft_label", "vervoerder", "trackcode", "voornaam", "bestelling", "cta_url", "line_item"}

ZICHTBAAR = {"label-trackcode": ["#1042", "Voorbeeld", "PostNL", "3SVOORBEELD123", "Performance Gripsokken 2.0 Zwart", "39-42", "retourlabel"],
             "zonder-label": ["#1043", "Performance Tubes Zwart", "aparte mail"]}
VERBODEN = [r"Hoi\s*,", r"Default Title", r"korting", r"bestel nu", r"shop nu", r"gratis retour"]
VERBODEN_PER_CASE = {"zonder-label": [r"Download je retourlabel", r"Maat\b", r"Trackcode: ", r"PostNL"]}

# V2 (render_v2.py): NIET_IN_BEELD = live tekst + alt (de verkeerde tak), NIET_ZICHTBAAR = alleen live tekst, NOOIT = geen promo of verzonnen termijn
NIET_IN_BEELD = {"zonder-label": ["Download je retourlabel", "Meer dan dit hoef je niet te doen"],
                 "label-trackcode": ["Wacht op je retourlabel", "Volgt in een aparte mail"]}
NIET_ZICHTBAAR = {"zonder-label": ["PostNL", "Maat ", "Hoi", "Vervoerder", "Trackcode", "Default Title"]}
NOOIT = [r"korting", r"shop nu", r"bestel nu", r"gratis", r"binnen \d+ (werk)?dagen", r"1 werkdag", r"geldig tot"]
