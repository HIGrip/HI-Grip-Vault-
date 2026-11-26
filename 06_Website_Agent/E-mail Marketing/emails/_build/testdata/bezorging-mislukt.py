# Testdata bezorging-mislukt: VERZONNEN dummy-klanten (geen echte klantgegevens). Trackinggegevens zijn verzonnen.
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"
STATUS = "https://www.higrip.nl/account/orders/voorbeeld"
TRACK = "https://www.higrip.nl/voorbeeld-track-en-trace/3SVOORBEELD0001"  # verzonnen, bestaat niet


def regel(titel, maat, aantal, img=True):
    li = {"title": f"{titel} - {maat}", "product": {"title": titel}, "variant": {"title": maat}, "quantity": aantal, "image": IMG if img else None, "groups": []}
    return {"line_item": li, "quantity": aantal}


ADR_NL = {"first_name": "Voorbeeld", "name": "Voorbeeld Klant", "address1": "Voorbeeldstraat 1", "address2": "", "zip": "1234 AB", "city": "Utrecht", "country": "Nederland"}
ADR_BE = {"first_name": "", "name": "Voorbeeld Klant", "address1": "Voorbeeldlaan 2", "address2": "bus 3", "zip": "2000", "city": "Antwerpen", "country": "België"}

CASES = {
    # met trackinggegevens, voornaam, 2 producten met foto
    "met-tracking": dict(name="#1042", order_status_url=STATUS, shipping_address=ADR_NL, customer={"first_name": "Voorbeeld"},
                         fulfillment={"tracking_company": "PostNL", "tracking_numbers": ["3SVOORBEELD0001"], "tracking_urls": [TRACK], "item_count": 4,
                                      "fulfillment_line_items": [regel("Performance Gripsokken 2.0 Zwart", "39-42", 3), regel("Performance Gripsokken 2.0 Wit", "35-38", 1)]}),
    # GEEN tracking, GEEN vervoerder, GEEN voornaam, GEEN productfoto, buitenland met address2
    "geen-tracking-geen-naam": dict(name="#1043", order_status_url=STATUS, shipping_address=ADR_BE, customer={"first_name": ""},
                                    fulfillment={"tracking_company": "", "tracking_numbers": [], "tracking_urls": [], "item_count": 1,
                                                 "fulfillment_line_items": [regel("Performance Gripsokken 2.0 Zwart", "43-47", 1, img=False)]}),
}
SCREENSHOTS = list(CASES)

# Voor test_links_darkmode.py (fase 2-uitbreiding): gedocumenteerde variabelen van deze mail, verwachte CTA per case,
# verzonnen URL's die niet opgehaald worden, en de case voor de licht-thema-screenshots.
TOEGESTAAN_EXTRA = {"fulfillment", "customer"}
EIGEN_EXTRA = {"voornaam", "track_url", "track_nr", "vervoerder", "vervoerder_start", "cta_url", "f"}
CTA_VERWACHT = {"met-tracking": TRACK, "geen-tracking-geen-naam": STATUS}
NIET_OPHALEN = {TRACK, STATUS}
DARK_CASE = "met-tracking"

# V2 (render_v2.py, 26-11-2026): geruststellend, geen promo, geen USP-strip, geen beloofde termijn of tweede poging.
ZICHTBAAR = {"met-tracking": ["Volg je pakket", "Je pakket wacht op je", "Geen zorgen", "Hoi Voorbeeld", "PostNL, trackingnummer 3SVOORBEELD0001",
                              "PostNL kon je pakket deze keer niet afgeven", "In de track & trace zie je", "Voorbeeldstraat 1", "Maat 39-42"],
             "geen-tracking-geen-naam": ["Bekijk je bestelling", "Dit is de stand van je pakket", "Bestelling #1043", "De vervoerder kon je pakket",
                                         "Op je bestelpagina zie je de laatste status", "bus 3", "België"]}
NIET_IN_BEELD = {"met-tracking": ["Bekijk je bestelling", "Op je bestelpagina zie je de laatste status"],
                 "geen-tracking-geen-naam": ["Volg je pakket", "Hoi", "In de track & trace zie je"]}
NOOIT = [r"korting", r"%", r"\\bshop\\b", r"\\bshoppen\\b", r"collectie", r"1 werkdag", r"gratis", r"binnen \d+ (dagen|werkdagen)", r"morgen"]
