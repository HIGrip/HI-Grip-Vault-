# Testdata terugbetaling: VERZONNEN dummy-klanten (geen echte klantgegevens). Bedragen in centen.
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"
STATUS = "https://www.higrip.nl/account/orders/voorbeeld"


def li(titel, maat, img=True):
    return {"title": f"{titel} - {maat}", "product": {"title": titel}, "variant": {"title": maat}, "image": IMG if img else None}


ADR_NL = {"first_name": "Voorbeeld", "name": "Voorbeeld Klant", "address1": "Voorbeeldstraat 1", "zip": "1234 AB", "city": "Utrecht", "country": "Nederland"}
ADR_LEEG = dict(ADR_NL, first_name="")
SALE = {"kind": "sale", "status": "success", "gateway_display_name": "iDEAL", "amount": 6290}

CASES = {
    # volledige terugbetaling, voornaam, 2 producten met foto, iDEAL
    "volledig": dict(name="#1042", order_status_url=STATUS, total_price=6290, billing_address=ADR_NL, shipping_address=ADR_NL, customer={"first_name": "Voorbeeld"},
                     refund_line_items=[{"line_item": li("Performance Gripsokken 2.0 Zwart", "39-42"), "quantity": 3},
                                        {"line_item": li("Performance Gripsokken 2.0 Wit", "35-38"), "quantity": 1}],
                     transactions=[SALE, {"kind": "refund", "status": "success", "gateway_display_name": "iDEAL", "amount": 6290}]),
    # deels terugbetaald (1 paar), GEEN voornaam, GEEN foto, Visa
    "deels-geen-naam": dict(name="#1048", order_status_url=STATUS, total_price=4950, billing_address=ADR_LEEG, shipping_address=ADR_LEEG, customer={"first_name": ""},
                            refund_line_items=[{"line_item": li("Performance Gripsokken 2.0 Wit", "43-47", img=False), "quantity": 1}],
                            transactions=[dict(SALE, gateway_display_name="Visa", amount=4950), {"kind": "refund", "status": "success", "gateway_display_name": "Visa", "amount": 1795}]),
    # alleen een bedrag terug (bijv. verzendkosten), GEEN producten, GEEN gateway-naam
    "zonder-producten": dict(name="#1049", order_status_url=STATUS, total_price=2245, billing_address=ADR_NL, shipping_address=ADR_NL, customer={"first_name": "Voorbeeld"},
                             refund_line_items=[],
                             transactions=[dict(SALE, amount=2245), {"kind": "refund", "status": "success", "gateway_display_name": "", "amount": 450},
                                           {"kind": "refund", "status": "failure", "gateway_display_name": "", "amount": 999}]),
}
SCREENSHOTS = list(CASES)

TOEGESTAAN_EXTRA = {"refund_line_items"}
EIGEN_EXTRA = {"terug", "terug_via", "volledig", "r"}
NIET_OPHALEN = {STATUS}
DARK_CASE = "volledig"
# Eigen controle (render.py kent alleen VERWACHT voor ordertotalen): verwacht teruggestort bedrag per case, in centen.
TERUG_VERWACHT = {"volledig": 6290, "deels-geen-naam": 1795, "zonder-producten": 450}

# V2 (render_v2.py): bedrag, betaalmethode en volledig/deels per case; mislukte refund (€9,99) nooit zichtbaar; geen promo
CTA_VERWACHT = {c: STATUS for c in CASES}
ZICHTBAAR = {"volledig": ["€62,90", "Volledig terugbetaald via iDEAL", "Hoi", "Voorbeeld", "#1042", "Performance Gripsokken 2.0 Zwart", "Maat 39-42", "Aantal 3", "hangt af van je bank"],
             "deels-geen-naam": ["€17,95", "Deels terugbetaald via Visa", "De terugbetaling voor bestelling #1048", "Performance Gripsokken 2.0 Wit", "Maat 43-47"],
             "zonder-producten": ["€4,50", "via je betaalmethode", "Je betaalmethode", "#1049"]}
NIET_ZICHTBAAR = {"deels-geen-naam": ["Hoi", "Volledig", "€49,50"], "zonder-producten": ["€9,99", "€14,49", "Waarvoor je geld terugkrijgt", "Aantal"],
                  "volledig": ["Deels"]}
NOOIT = [r"korting", r"shop nu", r"bestel nu", r"gratis", r"nieuwe collectie", r"binnen \d+ (werk)?dagen", r"1 werkdag", r"\d+ werkdagen"]
