# Testdata orderbevestiging: VERZONNEN dummy-klanten (geen echte klantgegevens).
# Bedragen in centen, zoals Shopify ze aan de money-filter geeft. Prijzen uit Feiten & Actuele Staat (2.0: 1-pack €17,95, 3-pack €44,95).
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"


def regel(titel, maat, aantal, orig, final, pack=None, img=True):
    return {"title": f"{titel} - {maat}", "product": {"title": titel}, "variant": {"title": maat}, "quantity": aantal,
            "original_line_price": orig, "final_line_price": final, "image": IMG if img else None, "groups": [],
            "discount_allocations": [{"amount": orig - final, "discount_application": {"title": pack, "target_selection": "entitled"}}] if pack else []}


BASIS = {"order_status_url": "https://www.higrip.nl/account/orders/voorbeeld", "created_at": "2026-11-24T14:12:00+01:00"}
ADR_NL = {"first_name": "Voorbeeld", "name": "Voorbeeld Klant", "address1": "Voorbeeldstraat 1", "address2": "", "zip": "1234 AB", "city": "Utrecht", "country": "Nederland"}
ADR_BE = {"first_name": "", "name": "Voorbeeld Klant", "address1": "Voorbeeldlaan 2", "address2": "", "zip": "2000", "city": "Antwerpen", "country": "België"}

CASES = {
    # verzenden NL, voornaam, 2 regels (3-pack met packkorting + 1 paar), kortingscode, gratis verzending (boven €35), iDEAL
    "verzenden-korting": dict(BASIS, name="#1042", item_count=4,
                              subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "39-42", 3, 5385, 4495, pack="3-pack"),
                                                   regel("Performance Gripsokken 2.0 Wit", "35-38", 1, 1795, 1795)],
                              discount_applications=[{"type": "discount_code", "title": "VOORBEELD5", "target_selection": "all"}],
                              subtotal_price=5790, shipping_price=0, tax_price=1005, total_price=5790,
                              shipping_address=ADR_NL, billing_address=ADR_NL, shipping_method={"title": "PostNL"},
                              delivery_agreements=[{"delivery_method_type": "shipping"}],
                              transactions=[{"kind": "sale", "status": "success", "gateway_display_name": "iDEAL", "payment_details": {}}]),
    # buitenland (BE), GEEN voornaam, GEEN productafbeelding, betaalde verzending €5,00, Visa, ander factuuradres
    "buitenland-geen-naam-geen-foto": dict(BASIS, name="#1043", item_count=1,
                                           subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "43-47", 1, 1795, 1795, img=False)],
                                           discount_applications=[], subtotal_price=1795, shipping_price=500, tax_price=398, total_price=2295,
                                           shipping_address=ADR_BE, billing_address=dict(ADR_NL, first_name=""), shipping_method={"title": "Verzending buitenland"},
                                           delivery_agreements=[{"delivery_method_type": "shipping"}],
                                           transactions=[{"kind": "sale", "status": "success", "gateway_display_name": "Visa", "payment_details": {"credit_card_last_four_digits": "4242"}}]),
    # afhalen [CHECK: HÏ Grip biedt afhalen mogelijk niet aan; tak bestaat in Shopify]
    "afhalen": dict(BASIS, name="#1044", item_count=1,
                    subtotal_line_items=[regel("Performance Gripsokken 2.0 Wit", "39-42", 1, 1795, 1795)],
                    discount_applications=[], subtotal_price=1795, shipping_price=0, tax_price=312, total_price=1795,
                    shipping_address=ADR_NL, billing_address=ADR_NL, shipping_method={"title": "Afhaalpunt Utrecht (voorbeeld)"},
                    delivery_agreements=[{"delivery_method_type": "pick-up"}],
                    transactions=[{"kind": "sale", "status": "success", "gateway_display_name": "iDEAL", "payment_details": {}}]),
    # lokale levering, met bezorginstructie
    "lokaal": dict(BASIS, name="#1045", item_count=1, delivery_instructions="We bellen je een uur van tevoren (voorbeeld).",
                   subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "39-42", 1, 1795, 1795)],
                   discount_applications=[], subtotal_price=1795, shipping_price=450, tax_price=390, total_price=2245,
                   shipping_address=ADR_NL, billing_address=ADR_NL, shipping_method={"title": "Lokale levering"},
                   delivery_agreements=[{"delivery_method_type": "local"}],
                   transactions=[{"kind": "sale", "status": "success", "gateway_display_name": "iDEAL", "payment_details": {}}]),
}

# Verwachte bedragen per case: (subtotaal regels, korting, verzending, totaal) in centen. render.py controleert de som en de tekst.
VERWACHT = {"verzenden-korting": (6290, 500, 0, 5790), "buitenland-geen-naam-geen-foto": (1795, 0, 500, 2295),
            "afhalen": (1795, 0, 0, 1795), "lokaal": (1795, 0, 450, 2245)}
SCREENSHOTS = ["verzenden-korting", "buitenland-geen-naam-geen-foto", "afhalen"]
