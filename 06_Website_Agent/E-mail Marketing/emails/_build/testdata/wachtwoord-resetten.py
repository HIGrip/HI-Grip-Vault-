# Testdata wachtwoord-resetten: VERZONNEN dummy (geen echte klanten). URL is een voorbeeld, geen echte resetlink.
URL = "https://www.higrip.nl/account/reset/1234567890/voorbeeldtoken0123456789abcdef0123456789abcdef-1795555555"
CASES = {
    "met-naam": {"customer": {"first_name": "Voorbeeld", "reset_password_url": URL}},
    "geen-naam": {"customer": {"first_name": None, "reset_password_url": URL}},
}
# V2 (render_v2.py, 25-11-2026). V1 (render.py, account_extra.py) gebruikt deze namen niet.
ZICHTBAAR = {"met-naam": ["Hoi Voorbeeld", "Kies een nieuw wachtwoord", "Was jij dit niet?", URL],
             "geen-naam": ["Kies hieronder een nieuw wachtwoord", "Kies een nieuw wachtwoord", URL]}
NIET_ZICHTBAAR = {"geen-naam": ["Hoi"]}
# geen promo of upsell in een wachtwoordmail (dronken-oma punt 3), ook niet in de tekst in beeld
NOOIT = [r"korting", r"%", r"\bshop\b", r"collectie", r"instagram", r"gratis", r"retour", r"verzend", r"3500", r"gripsok", r"uur\b", r"minuten"]
CTA_VERWACHT = {k: URL for k in CASES}
