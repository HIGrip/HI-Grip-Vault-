# Testdata betaling vereist (Payment reminder): VERZONNEN dummy-klanten. Bedragen in centen. Prijzen uit Feiten (2.0).
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"


def regel(titel, maat, aantal, orig, final, img=True):
    return {"title": f"{titel} - {maat}", "product": {"title": titel}, "variant": {"title": maat}, "quantity": aantal,
            "original_line_price": orig, "final_line_price": final, "image": IMG if img else None, "groups": [], "discount_allocations": []}


ADR = {"first_name": "Voorbeeld", "name": "Voorbeeld Klant", "address1": "Voorbeeldstraat 1", "address2": "", "zip": "1234 AB", "city": "Utrecht", "country": "Nederland"}
BASIS = dict(created_at="2026-11-20T10:00:00+01:00", order_status_url="https://www.higrip.nl/voorbeeld/orders/voorbeeld", delivery_agreements=[],
             discount_applications=[], transactions=[], shipping_method={"title": "Standaard"})

CASES = {
    # consument, termijn nog niet verlopen (vervaldatum in de toekomst), gratis verzending boven €35
    "op-tijd": dict(BASIS, name="#1101", subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "39-42", 3, 4495, 4495)],
                    subtotal_price=4495, total_price=4495, tax_price=780,
                    payment_schedule={"amount_due": 4495, "due_at": "2030-12-08T23:59:00+01:00"},
                    shipping_address=ADR, billing_address=ADR, customer={"first_name": "Voorbeeld"}),
    # zakelijk, termijn VERLOPEN, geen voornaam, geen foto, verzending €4,50, deel al betaald (openstaand < totaal)
    "te-laat-zakelijk-geen-naam": dict(BASIS, name="#1102", subtotal_line_items=[regel("Performance Gripsokken 2.0 Wit", "35-38", 1, 1795, 1795, img=False)],
                                       subtotal_price=1795, total_price=2245, tax_price=390,
                                       payment_schedule={"amount_due": 1245, "due_at": "2026-11-01T23:59:00+01:00"},
                                       shipping_address=dict(ADR, first_name=""), billing_address=dict(ADR, first_name=""), customer={"first_name": ""}),
}
VERWACHT = {"op-tijd": (4495, 0, 0, 4495), "te-laat-zakelijk-geen-naam": (1795, 0, 450, 2245)}
ZICHTBAAR = {"op-tijd": ["€44,95", "8 december 2030", "Gratis"], "te-laat-zakelijk-geen-naam": ["€12,45", "1 november 2026", "verlopen", "€22,45"]}
NIET_ZICHTBAAR = {"op-tijd": ["verlopen", "herinnering"], "te-laat-zakelijk-geen-naam": ["Hoi", "vóór 1 november"]}
NOOIT = [r"\bstaat klaar\b", r"incasso", r"boete", r"rente", r"korting"]
SCREENSHOTS = ["op-tijd", "te-laat-zakelijk-geen-naam"]
LICHT_CASE = "op-tijd"
CTA = {"A": "order_status_url", "B": "order_status_url", "C": "order_status_url"}
TOEGESTAAN = {"name", "created_at", "order_status_url", "delivery_agreements", "discount_applications", "transactions", "shipping_method",
              "subtotal_line_items", "subtotal_price", "total_price", "tax_price", "payment_schedule", "shipping_address", "billing_address", "customer",
              "delivery_instructions"}
EIGEN = {"vervaldatum", "vervaldatum_m", "te_laat", "nu_s", "verval_s"}
# V2 (25-11-2026): render_v2.py controleert dat de knop naar order_status_url wijst.
CTA_VERWACHT = {k: v["order_status_url"] for k, v in CASES.items()}

# FINAL V3 (render_final.py, 26-11-2026): A + de stappen (statusbalk) van V2.
FINAL = dict(ZICHTBAAR={k: v + ["Besteld gedaan. Nu: betalen. Daarna: verzenden.", "Er staat nog een betaling open"] for k, v in ZICHTBAAR.items()})
