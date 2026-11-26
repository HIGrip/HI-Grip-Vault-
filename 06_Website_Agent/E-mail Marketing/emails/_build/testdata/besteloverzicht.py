# Testdata besteloverzicht (Draft order invoice): VERZONNEN dummy-klanten, geen echte gegevens. Bedragen in centen.
# Prijzen uit Feiten & Actuele Staat (2.0: 1-pack €17,95, 3-pack €44,95).
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"


def regel(titel, maat, aantal, orig, final, korting=None, img=True):
    return {"title": f"{titel} - {maat}", "product": {"title": titel}, "variant": {"title": maat}, "quantity": aantal,
            "original_line_price": orig, "final_line_price": final, "image": IMG if img else None, "groups": [],
            "applied_discounts": [{"title": korting, "amount": orig - final}] if korting else []}


ADR = {"first_name": "Voorbeeld", "name": "Voorbeeld Klant", "address1": "Voorbeeldstraat 1", "address2": "", "zip": "1234 AB", "city": "Utrecht", "country": "Nederland"}
LEEG = {"first_name": "", "name": "", "address1": "", "address2": "", "zip": "", "city": "", "country": ""}

CASES = {
    # consument: voornaam, 2 regels waarvan 1 met regelkorting, extra orderkorting €5, gratis verzending, reservering, incl. btw
    "korting-reservering": dict(name="#D12", invoice_url="https://www.higrip.nl/voorbeeld/invoices/voorbeeld", item_count=4, requires_shipping=True,
                                line_items=[regel("Performance Gripsokken 2.0 Zwart", "39-42", 3, 5385, 4495, korting="3-pack"),
                                            regel("Performance Gripsokken 2.0 Wit", "35-38", 1, 1795, 1795)],
                                subtotal_price=5790, shipping_price=0, tax_price=1005, total_price=5790, amount_due_now=5790,
                                reserve_inventory_until="2026-12-01T23:59:00+01:00",
                                shipping_address=ADR, billing_address=ADR, customer={"first_name": "Voorbeeld"}),
    # zakelijk (B2B): GEEN voornaam, GEEN productafbeelding, geen reservering, prijzen excl. btw (btw apart), verzending €4,50, aanbetaling
    "zakelijk-geen-naam-geen-foto": dict(name="#D13", invoice_url="https://www.higrip.nl/voorbeeld/invoices/voorbeeld2", item_count=10, requires_shipping=True,
                                         line_items=[regel("Performance Gripsokken 2.0 Zwart", "39-42", 10, 16490, 16490, img=False)],
                                         subtotal_price=16490, shipping_price=450, tax_price=3557, total_price=20497, amount_due_now=10000,
                                         reserve_inventory_until=None, shipping_address=dict(ADR, first_name=""), billing_address=LEEG, customer={"first_name": ""}),
}
# render.py: (subtotaal regels, korting, verzending, totaal). Zakelijk heeft btw apart, die som controleert ZICHTBAAR hieronder.
VERWACHT = {"korting-reservering": (6290, 500, 0, 5790)}
ZICHTBAAR = {"korting-reservering": ["€62,90", "−€5,00", "Gratis", "€57,90", "1 december 2026", "3-pack"],
             "zakelijk-geen-naam-geen-foto": ["€164,90", "€4,50", "€35,57", "€204,97", "€100,00"]}
NIET_ZICHTBAAR = {"zakelijk-geen-naam-geen-foto": ["Gratis", "vast tot", "vastgehouden", "Korting", r"incl\. .* btw"]}
NOOIT = [r"\bstaat klaar\b"]
SCREENSHOTS = ["korting-reservering", "zakelijk-geen-naam-geen-foto"]
LICHT_CASE = "korting-reservering"
CTA = {"A": "invoice_url", "B": "invoice_url", "C": "invoice_url"}
# Draft order properties + Line item properties (bron V)
TOEGESTAAN = {"name", "invoice_url", "line_items", "subtotal_price", "shipping_price", "tax_price", "total_price", "amount_due_now",
              "reserve_inventory_until", "requires_shipping", "item_count", "shipping_address", "billing_address", "customer"}
EIGEN = {"btw_los", "nu_betalen", "heeft_reservering", "reserveerdatum", "reserveerdatum_m"}

# Haken voor _build/test_links_darkmode.py (fase 2a-toets 24-11): knop wijst naar invoice_url, niet naar order_status_url.
TOEGESTAAN_EXTRA = TOEGESTAAN
EIGEN_EXTRA = EIGEN
CTA_VERWACHT = {k: v["invoice_url"] for k, v in CASES.items()}
DARK_CASE = LICHT_CASE

# FINAL V3 (render_final.py, 26-11-2026): opbouw van de orderbevestiging (optie D) met overzichtspaneel en adressen.
FINAL = dict(ZICHTBAAR={"korting-reservering": [z for z in ZICHTBAAR["korting-reservering"] if z != "−€5,00"] + ["Korting", "€5,00", "hier is je besteloverzicht", "Vastgehouden tot 1 december 2026",
                                                                                   "Voorbeeldstraat 1, 1234 AB Utrecht", "Gelijk aan bezorgadres", "Reken je bestelling af"],
                        "zakelijk-geen-naam-geen-foto": ZICHTBAAR["zakelijk-geen-naam-geen-foto"] + ["Hier is je besteloverzicht", "Nu te betalen €100,00 (aanbetaling)",
                                                                                                     "Voorbeeldstraat 1", "Gelijk aan bezorgadres"]},
             NIET_ZICHTBAAR={"zakelijk-geen-naam-geen-foto": NIET_ZICHTBAAR["zakelijk-geen-naam-geen-foto"] + ["Vastgehouden"],
                             "korting-reservering": ["aanbetaling", "Btw "]},
             NOOIT=NOOIT + [r"Volg ons op Instagram", r"Verzendmethode", r"Betaalmethode"])
