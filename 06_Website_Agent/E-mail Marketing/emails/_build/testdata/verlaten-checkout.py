# Testdata verlaten checkout (Abandoned checkout): VERZONNEN dummy-klanten. Bedragen in centen. Prijzen en maten uit Feiten (2.0).
# Correctie ronde 1: subtotal_line_items in plaats van line_items, afmeldplaceholder, case zonder maat (Default Title).
# Het artikel in "zonder-maat" is een verzonnen testartikel, geen bestaand HÏ Grip-product.
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"
AFMELD = "https://www.higrip.nl/voorbeeld-afmeldlink"  # placeholder voor de echte afmeldvariabele, wordt niet als echte link getest


def regel(titel, maat, aantal, orig, final, img=True):
    titel_volledig = titel if maat == "Default Title" else f"{titel} - {maat}"
    return {"title": titel_volledig, "product": {"title": titel}, "variant": {"title": maat}, "quantity": aantal,
            "original_line_price": orig, "final_line_price": final, "image": IMG if img else None, "groups": [], "discount_allocations": []}


LEEG = dict(shipping_address={"first_name": ""}, billing_address={"first_name": ""})
CASES = {
    # onder de drempel: 1 artikel €17,95, verzending nog niet gekozen (shipping_price 0) -> "Kies je in de checkout" en "nog €17,05"
    "onder-drempel-1-artikel": dict(url="https://www.higrip.nl/voorbeeld/checkouts/voorbeeld", hg_afmeld_url=AFMELD,
                                    subtotal_line_items=[regel("Performance Gripsokken 2.0 Wit", "35-38", 1, 1795, 1795)],
                                    subtotal_price=1795, shipping_price=0, total_price=1795, customer={"first_name": "Voorbeeld"}, **LEEG),
    # boven de drempel, 2 regels, GEEN voornaam, tweede regel zonder foto. Som regels: 44,95 + 17,95 = 62,90
    "boven-drempel-geen-naam": dict(url="https://www.higrip.nl/voorbeeld/checkouts/voorbeeld2", hg_afmeld_url=AFMELD,
                                    subtotal_line_items=[regel("Performance Gripsokken 2.0 Zwart", "43-47", 3, 4495, 4495),
                                                         regel("Performance Gripsokken 2.0 Wit", "39-42", 1, 1795, 1795, img=False)],
                                    subtotal_price=6290, shipping_price=0, total_price=6290, customer={"first_name": ""}, **LEEG),
    # artikel zonder maat (Default Title), met voornaam, verzending gekozen (€4,50, Feiten)
    "zonder-maat": dict(url="https://www.higrip.nl/voorbeeld/checkouts/voorbeeld3", hg_afmeld_url=AFMELD,
                        subtotal_line_items=[regel("Voorbeeldartikel", "Default Title", 1, 1000, 1000)],
                        subtotal_price=1000, shipping_price=450, total_price=1450, customer={"first_name": "Voorbeeld"}, **LEEG),
}
VERWACHT = {}
ZICHTBAAR = {"onder-drempel-1-artikel": ["€17,95", "Kies je in de checkout", "Afmelden"],
             "boven-drempel-geen-naam": ["€62,90", "€44,95", "Gratis", "Afmelden"],
             "zonder-maat": ["€10,00", "€4,50", "€14,50", "Afmelden"]}
NIET_ZICHTBAAR = {"onder-drempel-1-artikel": ["Gratis$", "Default Title"], "boven-drempel-geen-naam": ["Hoi", "Nog €"],
                  "zonder-maat": [r"\bmaat\b", "gripsokken", "Default Title", "Gratis$"]}
# kaartgrens: geen verzonnen schaarste, korting, deadline of voorraadclaim
NOOIT = [r"\bstaat klaar\b", r"korting", r"op is op", r"bijna uitverkocht", r"voorraad", r"nog maar", r"vandaag nog", r"laatste kans", r"\bverloopt\b", r"\buur\b", r"%"]
SCREENSHOTS = ["onder-drempel-1-artikel", "boven-drempel-geen-naam", "zonder-maat"]
LICHT_CASE = "onder-drempel-1-artikel"
CTA = {"A": "url", "B": "url", "C": "url"}
TOEGESTAAN = {"url", "subtotal_line_items", "subtotal_price", "shipping_price", "total_price", "shipping_address", "billing_address", "customer", "hg_afmeld_url"}
EIGEN = {"tot_gratis", "held", "heeft_maat", "afmeld_url"}
# voor test_links_darkmode.py (algemene vorm)
TOEGESTAAN_EXTRA = TOEGESTAAN
EIGEN_EXTRA = EIGEN | {"offset"}
CTA_VERWACHT = {k: v["url"] for k, v in CASES.items()}
NIET_OPHALEN = {AFMELD}
DARK_CASE = LICHT_CASE

# FINAL V3 (render_final.py, 26-11-2026): zelfde cases; daarnaast de nieuwe toon en knop. Geen afmeldvariabele meer (footer V3, [CHECK: afmeldlink]).
FINAL = dict(ZICHTBAAR={k: v + ["Hé, je bent iets vergeten", "winkelwagen voor je bewaard", "Terug naar je winkelwagen"] for k, v in ZICHTBAAR.items()},
             NIET_ZICHTBAAR={k: v + ["Klaar voor de volgende move", "Gekozen en checkout"] for k, v in NIET_ZICHTBAAR.items()})
