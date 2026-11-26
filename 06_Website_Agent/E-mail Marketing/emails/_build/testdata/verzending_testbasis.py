# Gedeelde VERZONNEN testdata voor de groep verzending en levering (fase 2b). Geen echte klantgegevens.
# Trackingnummers en tracking-URL's zijn nep (domein voorbeeld.invalid bestaat niet en wordt nooit geopend).
IMG = "https://www.higrip.nl/cdn/shop/files/HI_Grip_gripsokken_wit_grippatroon.jpg"
STATUS = "https://www.higrip.nl/account/orders/voorbeeld"


def li(titel, maat, img=True):
    return {"title": f"{titel} - {maat}", "product": {"title": titel}, "variant": {"title": maat}, "image": IMG if img else None, "groups": []}


ZWART = li("Performance Gripsokken 2.0 Zwart", "39-42")
WIT = li("Performance Gripsokken 2.0 Wit", "35-38")
ZWART_ZONDER_FOTO = li("Performance Gripsokken 2.0 Zwart", "43-47", img=False)

ADR_NL = {"first_name": "Voorbeeld", "name": "Voorbeeld Klant", "address1": "Voorbeeldstraat 1", "address2": "", "zip": "1234 AB", "city": "Utrecht", "country": "Nederland"}
ADR_NL_GEEN_NAAM = dict(ADR_NL, first_name="")
ADR_BE = {"first_name": "", "name": "Voorbeeld Klant", "address1": "Voorbeeldlaan 2", "address2": "bus 3", "zip": "2000", "city": "Antwerpen", "country": "België"}

SHIP = [{"delivery_method_type": "shipping"}]
LOCAL = [{"delivery_method_type": "local"}]
PICKUP = [{"delivery_method_type": "pick-up"}]


def ful(regels, company="PostNL", nummers=("3SHIG0001042",), urls=None):
    """regels: lijst (line_item, aantal). urls None = één nep-URL per nummer; [] = geen URL's."""
    if urls is None:
        urls = [f"https://voorbeeld.invalid/track/{n}" for n in nummers]
    return {"tracking_company": company, "tracking_numbers": list(nummers), "tracking_urls": list(urls),
            "item_count": sum(a for _, a in regels),
            "fulfillment_line_items": [{"line_item": l, "quantity": a} for l, a in regels]}


def order(nr, item_count, fulfillment, adres=ADR_NL, delivery=SHIP, **extra):
    d = {"name": f"#{nr}", "order_status_url": STATUS, "item_count": item_count, "fulfillment": fulfillment,
         "shipping_address": adres, "billing_address": adres, "customer": {"first_name": adres.get("first_name", "")},
         "delivery_agreements": delivery}
    d.update(extra)
    return d
