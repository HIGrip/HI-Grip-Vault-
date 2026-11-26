# Testdata accountuitnodiging: VERZONNEN dummy (geen echte klanten). URL is een voorbeeld, geen echte activatielink.
URL = "https://www.higrip.nl/account/activate/1234567890/voorbeeldtoken0123456789abcdef-1795555555"
SHOP = {"url": "https://www.higrip.nl", "name": "HÏ Grip"}
CASES = {
    "met-naam": {"customer": {"first_name": "Voorbeeld", "account_activation_url": URL}, "shop": SHOP},
    # geen voornaam (Shopify-klant zonder naam) en een voornaam die alleen een spatie is
    "geen-naam": {"customer": {"first_name": None, "account_activation_url": URL}, "shop": SHOP},
    "naam-spatie": {"customer": {"first_name": " ", "account_activation_url": URL}, "shop": SHOP},
}
SCREENSHOTS = ["met-naam", "geen-naam"]
# V2 (render_v2.py, 25-11-2026). V1 (render.py, account_extra.py) gebruikt deze namen niet.
ZICHTBAAR = {"met-naam": ["Hoi Voorbeeld", "Nog één stap", "Activeer je account", "weiger de uitnodiging", URL],
             "geen-naam": ["Je account op higrip.nl staat klaar", "Activeer je account", URL],
             "naam-spatie": ["Je account op higrip.nl staat klaar"]}
NIET_ZICHTBAAR = {"geen-naam": ["Hoi"], "naam-spatie": ["Hoi"]}
NOOIT = [r"korting", r"%", r"\bshop\b"]
CTA_VERWACHT = {k: URL for k in CASES}
