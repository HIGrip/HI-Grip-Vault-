# Testdata cadeaubon: VERZONNEN dummy-gegevens (geen echte klanten, geen echte codes). Bedragen in centen.
# Velden volgens https://shopify.dev/docs/api/liquid/objects/gift_card en /recipient.
SHOP = {"url": "https://www.higrip.nl", "name": "HÏ Grip"}
BON_URL = "https://checkout.shopify.com/gift_cards/voorbeeld/0000voorbeeld"
PASS_URL = "https://hi-grip.myshopify.com/v1/passes/pass.com.shopify.giftcardnext/voorbeeld/"
KIM = {"first_name": "Kim", "name": "Kim Voorbeeld"}

CASES = {
    # zelf gekocht of door de winkel aan een bekende klant gegeven, voornaam bekend, geen vervaldatum, Apple Wallet aan
    "zelf-geen-vervaldatum": dict(shop=SHOP, gift_card={
        "balance": 2500, "initial_value": 2500, "code": "TEST 0000 0000 0001", "expires_on": None, "message": None,
        "recipient": None, "customer": {"first_name": "Robin", "name": "Robin Voorbeeld"}, "url": BON_URL, "pass_url": PASS_URL}),
    # cadeau voor een ontvanger, met kort bericht en vervaldatum, geen Apple Wallet
    "cadeau-met-bericht": dict(shop=SHOP, gift_card={
        "balance": 5000, "initial_value": 5000, "code": "TEST 0000 0000 0002", "expires_on": "2027-11-24",
        "message": "Veel plezier op de baan!",
        "recipient": {"nickname": "Sam", "name": "Sam Voorbeeld", "email": "sam@example.com"},
        "customer": KIM, "url": BON_URL, "pass_url": None}),
    # cadeau met een lang bericht (Shopify staat tot 200 tekens toe): C valt terug op een normale kop met berichtkaart
    "cadeau-lang-bericht": dict(shop=SHOP, gift_card={
        "balance": 3000, "initial_value": 3000, "code": "TEST 0000 0000 0004", "expires_on": None,
        "message": "Gefeliciteerd met je verjaardag! Voor je nieuwe seizoen op het veld, zodat je nooit meer wegglijdt in je schoenen. Liefs",
        "recipient": {"nickname": None, "name": "Noor", "email": "noor@example.com"},
        "customer": KIM, "url": BON_URL, "pass_url": None}),
    # door de winkel uitgegeven zonder klantnaam en zonder bericht, wel vervaldatum
    "geen-naam-vervaldatum": dict(shop=SHOP, gift_card={
        "balance": 1795, "initial_value": 1795, "code": "TEST 0000 0000 0003", "expires_on": "2027-05-31", "message": None,
        "recipient": None, "customer": None, "url": BON_URL, "pass_url": None}),
}
SCREENSHOTS = ["zelf-geen-vervaldatum", "cadeau-met-bericht", "cadeau-lang-bericht", "geen-naam-vervaldatum"]

# instellingen voor test_links_darkmode.py (gedeelde hooks, fase 2)
TOEGESTAAN_EXTRA = {"gift_card", "shop"}
EIGEN_EXTRA = {"voornaam", "afzender", "is_cadeau", "vervaldatum", "maanden", "m_idx", "kort_bericht", "blen"}
DARK_CASE = "cadeau-met-bericht"
NIET_OPHALEN = {BON_URL, PASS_URL}
CTA_VERWACHT = {c: BON_URL for c in CASES}  # A, B en C: één knop naar gift_card.url
# eigen tekstcontrole (py -3.12 mails/cadeaubon.py --test cadeaubon)
VERWACHT_TEKST = {"zelf-geen-vervaldatum": ["€25,00", "TEST 0000 0000 0001", "Geen vervaldatum", "Apple Wallet", "Robin"],
                  "cadeau-met-bericht": ["€50,00", "Geldig tot 24 november 2027", "Veel plezier op de baan!", "Kim", "Sam"],
                  "cadeau-lang-bericht": ["€30,00", "Noor", "Gefeliciteerd met je verjaardag!", "Kim"],
                  "geen-naam-vervaldatum": ["€17,95", "Geldig tot 31 mei 2027"]}
VERBODEN_TEKST = ["None", " nil", "Hoi ,", "Voor  ", "Van  "]

# V2 (render_v2.py): zichtbaar = live tekst + alt; de titel-tak (cadeau of zelf) via NIET_IN_BEELD
ZICHTBAAR = {k: v + ["Bekijk je cadeaubon", "Vul je code in bij het afrekenen"] for k, v in VERWACHT_TEKST.items()}
ZICHTBAAR["cadeau-met-bericht"] += ["Een cadeau voor jou", "Kim geeft je een cadeaubon", "Bericht van Kim"]
ZICHTBAAR["zelf-geen-vervaldatum"] += ["Je cadeaubon staat klaar", "TEST 0000 0000 0001"]
NIET_IN_BEELD = {"zelf-geen-vervaldatum": ["Een cadeau voor jou"], "geen-naam-vervaldatum": ["Een cadeau voor jou", "Apple Wallet"],
                 "cadeau-met-bericht": ["Je cadeaubon staat klaar", "Apple Wallet"], "cadeau-lang-bericht": ["Je cadeaubon staat klaar"]}
NIET_ZICHTBAAR = {"geen-naam-vervaldatum": ["Hoi", "Bericht", "None"], "zelf-geen-vervaldatum": ["Bericht", "Geldig tot"],
                  "cadeau-lang-bericht": ["Geldig tot"]}
NOOIT = [r"korting", r"shop nu", r"bestel nu", r"\bgratis\b", r"None", r"\bnil\b"]
