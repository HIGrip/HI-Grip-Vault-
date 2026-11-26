# Testdata account-bevestigd: VERZONNEN dummy (geen echte klanten).
SHOP = {"url": "https://www.higrip.nl", "name": "HÏ Grip"}
CASES = {
    "met-naam": {"customer": {"first_name": "Voorbeeld"}, "shop": SHOP},
    "geen-naam": {"customer": {"first_name": ""}, "shop": SHOP},
}
# V2 (render_v2.py, 25-11-2026). V1 (render.py, account_extra.py) gebruikt deze namen niet.
ZICHTBAAR = {"met-naam": ["Hoi Voorbeeld", "Welkom in het team", "3500+", "Naar de shop", "info@higrip.nl"],
             "geen-naam": ["Je account op higrip.nl is actief", "Naar de shop"]}
NIET_ZICHTBAAR = {"geen-naam": ["Hoi"]}
NOOIT = [r"korting", r"%", r"\bcode\b"]
CTA_VERWACHT = {k: "https://www.higrip.nl" for k in CASES}
