# Testdata betaling mislukt (Payment error): VERZONNEN dummy-klanten. Bedragen in centen. Prijzen uit Feiten (2.0).
# Betaalmethode-namen in de testdata zijn fictief ('Voorbeeldbank'); welke methodes HÏ Grip aanbiedt staat niet in Feiten.
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"


def regel(titel, maat, aantal, orig, final, img=True):
    return {"title": f"{titel} - {maat}", "product": {"title": titel}, "variant": {"title": maat}, "quantity": aantal,
            "original_line_price": orig, "final_line_price": final, "image": IMG if img else None, "groups": [], "discount_allocations": []}


ADR = {"first_name": "Voorbeeld", "name": "Voorbeeld Klant", "address1": "Voorbeeldstraat 1", "address2": "", "zip": "1234 AB", "city": "Utrecht", "country": "Nederland"}
BASIS = dict(created_at="2026-11-24T10:00:00+01:00", order_status_url="https://www.higrip.nl/voorbeeld/orders/voorbeeld", delivery_agreements=[],
             discount_applications=[], shipping_method={"title": "Standaard"})

CASES = {
    # consument, mislukte transactie met naam van de betaalmethode, gratis verzending
    "met-betaalmethode": dict(BASIS, name="#1201", subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "39-42", 5, 6995, 6995)],
                              subtotal_price=6995, total_price=6995, tax_price=1214,
                              transactions=[{"kind": "sale", "status": "failure", "gateway_display_name": "Voorbeeldbank", "payment_details": {}}],
                              shipping_address=ADR, billing_address=ADR, customer={"first_name": "Voorbeeld"}),
    # GEEN voornaam, GEEN transactie-naam (error zonder gateway), geen foto, verzending €4,50
    "geen-naam-geen-methode": dict(BASIS, name="#1202", subtotal_line_items=[regel("Performance Gripsokken 2.0 Wit", "35-38", 1, 1795, 1795, img=False)],
                                   subtotal_price=1795, total_price=2245, tax_price=390,
                                   transactions=[{"kind": "sale", "status": "error", "gateway_display_name": "", "payment_details": {}}],
                                   shipping_address=dict(ADR, first_name=""), billing_address=dict(ADR, first_name=""), customer={"first_name": ""}),
}
VERWACHT = {"met-betaalmethode": (6995, 0, 0, 6995), "geen-naam-geen-methode": (1795, 0, 450, 2245)}
ZICHTBAAR = {"met-betaalmethode": ["via Voorbeeldbank", "niets", "€69,95"], "geen-naam-geen-methode": ["niets", "€22,45", "€4,50"]}
NIET_ZICHTBAAR = {"geen-naam-geen-methode": [r"\bvia\s+voor", "Hoi"]}
NOOIT = [r"\bstaat klaar\b", r"korting", r"op voorraad", r"Klarna", r"iDEAL", r"vaker dan"]
SCREENSHOTS = ["met-betaalmethode", "geen-naam-geen-methode"]
LICHT_CASE = "met-betaalmethode"
CTA = {"A": "order_status_url", "B": "order_status_url", "C": "order_status_url"}
TOEGESTAAN = {"name", "created_at", "order_status_url", "delivery_agreements", "discount_applications", "transactions", "shipping_method",
              "subtotal_line_items", "subtotal_price", "total_price", "tax_price", "shipping_address", "billing_address", "customer", "delivery_instructions"}
EIGEN = {"mislukt_via"}
# V2 (25-11-2026): render_v2.py controleert dat de knop naar order_status_url wijst.
CTA_VERWACHT = {k: v["order_status_url"] for k, v in CASES.items()}

# FINAL V3 (render_final.py, 26-11-2026): Lars wil GEEN bedrag. Dus geen enkel eurobedrag, geen totalen, geen 'afgeschreven'-claim; wel de artikelen.
FINAL = dict(VERWACHT={},
             ZICHTBAAR={"met-betaalmethode": ["Oeps, er is iets misgegaan", "Je betaling is niet gelukt", "nu het nog kan", "Rond je bestelling af",
                                              "Hoi Voorbeeld", "dit zit in je bestelling", "Bestelling #1201", "Performance Gripsokken 2.0 Zwart", "Aantal 5"],
                        "geen-naam-geen-methode": ["Oeps, er is iets misgegaan", "Dit zit in je bestelling", "Bestelling #1202", "Maat 35-38"]},
             NIET_ZICHTBAAR={"geen-naam-geen-methode": ["Hoi"]},
             NOOIT=NOOIT + [r"€", r"afgeschreven", r"subtotaal", r"totaal", r"btw", r"Voorbeeldbank"])
