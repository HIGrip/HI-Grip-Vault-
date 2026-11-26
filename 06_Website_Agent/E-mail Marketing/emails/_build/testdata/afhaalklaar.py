# Testdata afhaalklaar: VERZONNEN dummy-klanten (geen echte klantgegevens). Afhaalpunt is verzonnen.
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"
STATUS = "https://www.higrip.nl/account/orders/voorbeeld"


def regel(titel, maat, aantal, prijs, img=True):
    return {"title": f"{titel} - {maat}", "product": {"title": titel}, "variant": {"title": maat}, "quantity": aantal,
            "original_line_price": prijs, "final_line_price": prijs, "image": IMG if img else None, "groups": [], "discount_allocations": []}


ADR = {"first_name": "Voorbeeld", "name": "Voorbeeld Klant", "address1": "Voorbeeldstraat 1", "address2": "", "zip": "1234 AB", "city": "Utrecht", "country": "Nederland"}
GEEN = {"first_name": "", "name": "", "address1": "", "address2": "", "zip": "", "city": "", "country": ""}
TX = [{"kind": "sale", "status": "success", "gateway_display_name": "iDEAL", "payment_details": {}}]

CASES = {
    # voornaam, 2 regels met foto, afhaalpunt bekend
    "met-naam": dict(name="#1044", order_status_url=STATUS, created_at="2026-11-24T14:12:00+01:00", item_count=4,
                     subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "39-42", 3, 4495), regel("Performance Gripsokken 2.0 Wit", "35-38", 1, 1795)],
                     discount_applications=[], subtotal_price=6290, total_price=6290, tax_price=1092,
                     shipping_address=ADR, billing_address=ADR, customer={"first_name": "Voorbeeld"},
                     shipping_method={"title": "Afhaalpunt Utrecht (voorbeeld)"}, delivery_agreements=[{"delivery_method_type": "pick-up"}], transactions=TX),
    # GEEN voornaam (ook geen adres, gebruikelijk bij afhalen), GEEN foto, GEEN titel van de afhaalmethode
    "geen-naam-geen-locatie": dict(name="#1046", order_status_url=STATUS, created_at="2026-11-24T14:12:00+01:00", item_count=1,
                                   subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "43-47", 1, 1795, img=False)],
                                   discount_applications=[], subtotal_price=1795, total_price=1795, tax_price=312,
                                   shipping_address=GEEN, billing_address=GEEN, customer={"first_name": ""},
                                   shipping_method={"title": ""}, delivery_agreements=[{"delivery_method_type": "pick-up"}], transactions=TX),
}
SCREENSHOTS = list(CASES)

EIGEN_EXTRA = {"locatie"}
NIET_OPHALEN = {STATUS}
DARK_CASE = "met-naam"

# V2 (render_v2.py, 26-11-2026): knop altijd naar de bestelpagina; afhaalbon met bestelnummer; geen verzend-USP en geen promo.
CTA_VERWACHT = {k: STATUS for k in CASES}
ZICHTBAAR = {"met-naam": ["Bekijk afhaaldetails", "Klaar om af te halen", "Hoi Voorbeeld", "Laat dit zien bij het afhaalpunt", "#1044",
                          "Afhaalpunt Utrecht (voorbeeld)", "Bestelnummer #1044", "Maat 39-42", "Aantal 3"],
             "geen-naam-geen-locatie": ["Bekijk afhaaldetails", "Je bestelling ligt klaar", "Zie je bestelpagina", "#1046", "Maat 43-47"]}
NIET_IN_BEELD = {"met-naam": ["Zie je bestelpagina"], "geen-naam-geen-locatie": ["Hoi"]}
NOOIT = [r"korting", r"%", r"shop nu", r"1 werkdag", r"verzonden", r"\u20ac", r"gratis"]
