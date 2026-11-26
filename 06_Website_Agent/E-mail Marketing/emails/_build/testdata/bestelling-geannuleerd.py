# Testdata bestelling-geannuleerd: VERZONNEN dummy-klanten (geen echte klantgegevens).
# Bedragen in centen. Prijzen uit Feiten & Actuele Staat (2.0: 1 paar €17,95, 3-pack €44,95; verzending €4,50, gratis vanaf €35).
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"
STATUS = "https://www.higrip.nl/account/orders/voorbeeld"


def regel(titel, maat, aantal, orig, final, pack=None, img=True):
    return {"title": f"{titel} - {maat}", "product": {"title": titel}, "variant": {"title": maat}, "quantity": aantal,
            "original_line_price": orig, "final_line_price": final, "image": IMG if img else None, "groups": [],
            "discount_allocations": [{"amount": orig - final, "discount_application": {"title": pack, "target_selection": "entitled"}}] if pack else []}


ADR_NL = {"first_name": "Voorbeeld", "name": "Voorbeeld Klant", "address1": "Voorbeeldstraat 1", "address2": "", "zip": "1234 AB", "city": "Utrecht", "country": "Nederland"}
ADR_BE = {"first_name": "", "name": "Voorbeeld Klant", "address1": "Voorbeeldlaan 2", "address2": "", "zip": "2000", "city": "Antwerpen", "country": "België"}
BASIS = dict(order_status_url=STATUS, created_at="2026-11-24T14:12:00+01:00", cancelled_at="2026-11-25T09:30:00+01:00",
             shipping_method={"title": "PostNL"}, delivery_agreements=[{"delivery_method_type": "shipping"}], customer={"first_name": ""})

CASES = {
    # op verzoek klant, volledig terugbetaald (iDEAL), voornaam, 3-pack + 1 paar, gratis verzending
    "terugbetaald": dict(BASIS, name="#1042", cancel_reason="customer", financial_status="refunded", item_count=4,
                         subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "39-42", 3, 5385, 4495, pack="3-pack"),
                                              regel("Performance Gripsokken 2.0 Wit", "35-38", 1, 1795, 1795)],
                         discount_applications=[], subtotal_price=6290, tax_price=1092, total_price=6290,
                         shipping_address=ADR_NL, billing_address=ADR_NL,
                         transactions=[{"kind": "sale", "status": "success", "gateway_display_name": "iDEAL", "payment_details": {}}]),
    # niet op voorraad, betaling vervallen (voided), GEEN voornaam, GEEN foto, buitenland, betaalde verzending
    "vervallen-geen-naam": dict(BASIS, name="#1043", cancel_reason="inventory", financial_status="voided", item_count=1,
                                subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "43-47", 1, 1795, 1795, img=False)],
                                discount_applications=[], subtotal_price=1795, tax_price=398, total_price=2295,
                                shipping_address=ADR_BE, billing_address=ADR_BE,
                                transactions=[{"kind": "authorization", "status": "success", "gateway_display_name": "Visa", "payment_details": {"credit_card_last_four_digits": "4242"}}]),
    # andere reden (geen zin), betaald maar nog niet terugbetaald: else-tak
    "betaald-nog-geen-refund": dict(BASIS, name="#1047", cancel_reason="other", financial_status="paid", item_count=1,
                                    subtotal_line_items=[regel("Performance Gripsokken 2.0 Wit", "39-42", 1, 1795, 1795)],
                                    discount_applications=[], subtotal_price=1795, tax_price=390, total_price=2245,
                                    shipping_address=ADR_NL, billing_address=ADR_NL,
                                    transactions=[{"kind": "sale", "status": "success", "gateway_display_name": "iDEAL", "payment_details": {}}]),
}
VERWACHT = {"terugbetaald": (6290, 0, 0, 6290), "vervallen-geen-naam": (1795, 0, 500, 2295), "betaald-nog-geen-refund": (1795, 0, 450, 2245)}
SCREENSHOTS = ["terugbetaald", "vervallen-geen-naam", "betaald-nog-geen-refund"]

TOEGESTAAN_EXTRA = {"cancelled_at", "cancel_reason", "financial_status"}
EIGEN_EXTRA = {"annuleerdatum", "m_idx2", "waarom", "geld", "case", "when", "endcase"}  # case/when/endcase zijn Liquid-tags, geen variabelen
NIET_OPHALEN = {STATUS}
DARK_CASE = "terugbetaald"

# V2 (26-11-2026): render_v2.py. Live tekst + alt; NIET_ZICHTBAAR alleen live tekst. Geen promo (NOOIT).
ZICHTBAAR = {"terugbetaald": ["Teruggestort", "€62,90", "op jouw verzoek", "iDEAL", "Gratis", "Hoi Voorbeeld"],
             "vervallen-geen-naam": ["Afgeschreven", "€0,00", "niet op voorraad", "Je betaalt niets", "€5,00", "€22,95"],
             "betaald-nog-geen-refund": ["Betaald bedrag", "€22,45", "We regelen de terugbetaling", "€4,50"]}
NIET_ZICHTBAAR = {"vervallen-geen-naam": ["Hoi", "teruggestort"], "betaald-nog-geen-refund": ["geannuleerd op jouw", "geannuleerd omdat"]}
NOOIT = [r"kortingscode", r"welkomstcode", r"gratis verzending", r"vanaf €35", r"bekijk de gripsokken", r"shop nu", r"1 werkdag"]
CTA_VERWACHT = {k: v["order_status_url"] for k, v in CASES.items()}
