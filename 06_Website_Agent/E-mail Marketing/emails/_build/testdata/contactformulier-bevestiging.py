# Testdata contactformulier-bevestiging: de mail is statisch (geen variabelen). Case 'standaard' rendert via python-liquid;
# account_extra.py toont daarnaast de RUWE bron zonder render (systeem onbekend), case 'ruw-zonder-render'.
CASES = {"standaard": {}}
# V2 (render_v2.py, 25-11-2026). V1 (render.py, account_extra.py) gebruikt deze namen niet.
ZICHTBAAR = {"standaard": ["Bericht ontvangen", "Je hoeft niets te doen", "info@higrip.nl", "bestelnummer", "30 dagen retour"]}
# geen reactietermijn: staat niet in Feiten
NOOIT = [r"korting", r"%", r"\buur\b", r"werkdagen", r"binnen 24", r"vandaag"]

# FINAL V3 (render_final.py, 26-11-2026): met kort overzicht van het bericht. hg_naam, hg_email en hg_bericht zijn PLACEHOLDERS
# (verzendsysteem onbekend, [CHECK]); de waarden hieronder zijn verzonnen. Test ook: HTML in het bericht wordt ge-escaped, lang bericht wordt ingekort.
_LANG = "Ik twijfel over mijn maat. " * 25
FINAL = dict(CASES={"met-bericht": {"hg_naam": "Voorbeeld Klant", "hg_email": "klant@voorbeeld.nl",
                                    "hg_bericht": "Hoi! Ik twijfel tussen maat 39-42 en 43-47.\nWelke raad je aan voor <b>volleybal</b>?"},
                    "lang-bericht": {"hg_naam": "", "hg_email": "klant@voorbeeld.nl", "hg_bericht": _LANG},
                    "zonder-gegevens": {}},
             ZICHTBAAR={"met-bericht": ["We hebben je bericht ontvangen", "Je bericht", "Naam Voorbeeld Klant", "E-mail klant@voorbeeld.nl",
                                        "Welke raad je aan voor &lt;b&gt;volleybal&lt;/b&gt;?", "We komen zo snel mogelijk bij je terug"],
                        "lang-bericht": ["E-mail klant@voorbeeld.nl", "..."],
                        "zonder-gegevens": ["We hebben je bericht ontvangen", "We komen zo snel mogelijk bij je terug"]},
             NIET_ZICHTBAAR={"lang-bericht": ["Naam"], "zonder-gegevens": ["Je bericht", "Naam", "E-mail"]},
             NOOIT=NOOIT + [r"retour", r"stap", r"\bu\b", r"\buw\b", r"bestelnummer"],
             SCREENSHOTS=["met-bericht", "lang-bericht", "zonder-gegevens"])
