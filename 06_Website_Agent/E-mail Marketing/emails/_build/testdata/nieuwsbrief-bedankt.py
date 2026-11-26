# Testdata nieuwsbrief-bedankt: VERZONNEN dummy-abonnees (geen echte klantgegevens).
# hg_-namen zijn placeholders voor nog onbevestigde SendWILL-merge-tags. Code, waarde en datum hieronder zijn
# VOORBEELDEN voor de test, geen voorstel: of er een aanmeldcode bestaat staat niet in Feiten ([CHECK]).
SHOP = "https://www.higrip.nl/collections/all"
AFMELD = "https://www.higrip.nl/voorbeeld-afmeldlink"  # placeholder, wordt niet als echte link getest

CASES = {
    # voornaam, code met procent, einddatum
    "met-code": dict(hg_voornaam="Sanne", hg_kortingscode="VOORBEELD10", hg_korting_waarde="10%",
                     hg_code_einddatum="30 november 2026", hg_afmeld_url=AFMELD),
    # geen voornaam, geen code: het codeblok moet verdwijnen
    "zonder-code-geen-naam": dict(hg_voornaam="", hg_kortingscode="", hg_korting_waarde="", hg_code_einddatum="",
                                  hg_afmeld_url=AFMELD),
    # lange naam en lange code, euro-bedrag, geen einddatum (mobiel afbreken, tab-glyph €)
    "lange-code-geen-datum": dict(hg_voornaam="Maximiliaan-Alexander", hg_kortingscode="VOORBEELDWELKOM2026XL",
                                  hg_korting_waarde="€5", hg_code_einddatum="", hg_afmeld_url=AFMELD),
}
SCREENSHOTS = ["met-code", "zonder-code-geen-naam", "lange-code-geen-datum"]

# Voor test_links_darkmode_fase2e.py (aangepaste kopie, zie rapport.md)
TOEGESTAAN = {"hg_voornaam", "hg_kortingscode", "hg_korting_waarde", "hg_code_einddatum", "hg_afmeld_url"}
EIGEN = {"voornaam", "kortingscode", "korting_waarde", "code_einddatum", "afmeld_url"}
CTA = {"A": lambda c: SHOP, "B": lambda c: SHOP, "C": lambda c: SHOP}
PLACEHOLDER_URLS = {AFMELD}
DARK_CASE = "met-code"
# Hooks voor het gedeelde _build/test_links_darkmode.py (fase 2). hg_-namen zijn PLACEHOLDERS, geen gedocumenteerde variabelen.
TOEGESTAAN_EXTRA = set(TOEGESTAAN)
EIGEN_EXTRA = set(EIGEN)
CTA_VERWACHT = {case: SHOP for case in CASES}
NIET_OPHALEN = {AFMELD}
# Tekst die per case WEL of NIET in de uitvoer moet staan
MOET = {"met-code": ["VOORBEELD10", "10% korting", "30 november 2026", "Sanne"],
        "zonder-code-geen-naam": [],
        "lange-code-geen-datum": ["VOORBEELDWELKOM2026XL", "€5 korting", "Maximiliaan-Alexander"]}
NIET = {"met-code": [],
        "zonder-code-geen-naam": ["Jouw code", "Vul hem in", "korting"],
        "lange-code-geen-datum": ["geldig tot"]}

# V2 (26-11-2026): render_v2.py.
ZICHTBAAR = MOET
NIET_ZICHTBAAR = dict(NIET, **{"zonder-code-geen-naam": ["Jouw code", "Vul hem in", "korting", "Welkom bij HÏ Grip,"]})
ZICHTBAAR = dict(ZICHTBAAR, **{"zonder-code-geen-naam": list(ZICHTBAAR.get("zonder-code-geen-naam", [])) + ["Welkom bij HÏ Grip."]})
NOOIT = [r"exclusive", r"behind the scenes", r"trends in sport", r"performance tips", r"laatste kans"]
