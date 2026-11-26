# Onderwerp, preheader en opening van elke FINAL.html: "een mail van Lars" (_BRIEFING-V3.md, sectie 'Afzender en onderwerp',
# opdracht Lars 25-11-2026). Enige plek voor het onderwerp en de preheader van FINAL. De bouwscripts (bouw_final.py,
# bouw_final_nieuw.py en fase2b_final.py via bouw_final_nieuw, nieuwsbrief-bedankt/_bouw/bouw_final_v3.py) roepen pas_toe()
# aan vlak voor het schrijven van FINAL.html. A, B, C en V2 blijven ongewijzigd.
# De afzendernaam ('Lars van HÏ Grip') staat niet in de HTML: dat is een instelling in Shopify, Sendcloud en SendWILL en
# die zet een mens. Overzicht voor Lars: ../ONDERWERPEN.md.
# Velden per mail:
#   soort        luchtig (opening in de ik-vorm van Lars) of zakelijk (kort en duidelijk, geen promo)
#   onderwerp    het gekozen onderwerp (max 50 tekens, check.py telt de langste Liquid-tak)
#   alternatieven  twee andere opties (alleen voor ONDERWERPEN.md)
#   preheader    nieuwe preheader (max 90), of None = preheader van de basis blijft
#   opening      lijst (oud, nieuw, aantal): live tekst in de opening die vervangen wordt; 'aantal' = verwacht aantal
#                plekken in de HTML, anders stopt de bouw. Openingen die een tekstbeeld zijn, staan in het eigen
#                bouwscript (verlaten-checkout en onderweg: mails/final_<mail>.py, nieuwsbrief-bedankt: _bouw/).
import re

AFZENDER = "Lars van HÏ Grip"

ONDERWERPEN = {
    "verlaten-checkout": dict(
        soort="luchtig",
        onderwerp="Hé, je bent iets vergeten",
        alternatieven=["Ik heb je winkelwagen voor je bewaard", "Je winkelwagen wacht nog op je"],
        preheader="Maar geen zorgen, ik heb je winkelwagen voor je bewaard.",
        opening_beeld="Maar geen zorgen, ik heb je winkelwagen voor je bewaard. (mails/final_verlaten-checkout.py)"),
    "onderweg": dict(
        soort="luchtig",
        onderwerp="Je pakket komt vandaag naar je toe",
        alternatieven=["Goed nieuws: vandaag binnen", "Vandaag binnen: bestelling {{ name }}"],
        preheader="Bestelling {{ name }} is vandaag onderweg naar je deur. Zo mis je hem niet.",
        opening_beeld="Ik heb goed nieuws: je pakket komt vandaag naar je deur. Zorg dat iemand kan opendoen, dan mis je het niet. (mails/final_onderweg.py)"),
    "bezorgd": dict(
        soort="luchtig",
        onderwerp="Ze zijn er! Je gripsokken zijn bezorgd",
        alternatieven=["Je pakket is er", "Bezorgd: bestelling {{ name }}"],
        preheader="Veel plezier ermee. Niet gevonden? Hier lees je wat je kunt doen.",
        opening=[("Veel plezier met je gripsokken.", "Ik hoop dat je veel plezier hebt van je gripsokken.", 1)]),
    "account-bevestigd": dict(
        soort="luchtig",
        onderwerp="Welkom, je account is actief",
        alternatieven=["Fijn dat je er bent, je account staat aan", "Je account staat klaar"],
        preheader="Lars hier. Je bestellingen en adressen staan vanaf nu op één plek.",
        opening=[("</strong>, je account is actief. {% else %}Je account is actief. {% endif %}",
                  "</strong>, je account is actief en ik vind het mooi dat je erbij bent. "
                  "{% else %}Je account is actief en ik vind het mooi dat je erbij bent. {% endif %}", 1)]),
    "nieuwsbrief-bedankt": dict(
        soort="luchtig",
        onderwerp="Welkom, je eerste stap is gezet",
        alternatieven=["Je eerste stap is gezet", "Fijn dat je erbij bent"],
        preheader="Lars hier. Elke drie weken krijg je één mail van ons, niet meer.",
        opening_beeld="Elke sporter is ooit begonnen met de eerste stap. Die van jou is gezet. Ik ben blij dat je je hebt aangemeld voor onze nieuwsbrief. (nieuwsbrief-bedankt/_bouw)"),
    "kortingscode-verloopt": dict(
        soort="luchtig",
        onderwerp="Even een seintje: je kortingscode werkt nog",
        alternatieven=["Je code werkt nog tot {{ einddatum }}", "Niet vergeten: je kortingscode staat nog open"],
        preheader="Code {{ kortingscode }}{% if korting_waarde != '' %} ({{ korting_waarde }} korting){% endif %} werkt nog. Vul hem in bij het afrekenen.",
        opening=[(", je hebt nog een kortingscode van HÏ Grip. ", ", even een seintje van mij: je hebt nog een kortingscode tegoed. ", 1),
                 ("Je hebt nog een kortingscode van HÏ Grip. ", "Even een seintje van mij: je hebt nog een kortingscode tegoed. ", 1)]),
    "accountuitnodiging": dict(
        soort="zakelijk",
        onderwerp="Nog één stap en je account is klaar",
        alternatieven=["Je account staat klaar, nog één stap", "Kies je wachtwoord en je bent binnen"],
        preheader="Je account staat al klaar. Kies een wachtwoord en je bent binnen."),
    "afhaalklaar": dict(
        soort="zakelijk",
        onderwerp="Je bestelling {{ name }} ligt voor je klaar",
        alternatieven=["Klaar om op te halen: {{ name }}", "Je kunt je bestelling komen ophalen"],
        preheader=None),
    "bestelling-geannuleerd": dict(
        soort="zakelijk",
        onderwerp="Je bestelling {{ name }} is geannuleerd",
        alternatieven=["Bestelling {{ name }} is geannuleerd", "Ter bevestiging: {{ name }} is geannuleerd"],
        preheader=None),
    "besteloverzicht": dict(
        soort="zakelijk",
        onderwerp="Je bestelling staat klaar, alleen nog afrekenen",
        alternatieven=["Alleen nog afrekenen: bestelling {{ name }}", "Ik heb je bestelling {{ name }} klaargezet"],
        preheader=None),
    "betaling-mislukt": dict(
        soort="zakelijk",
        onderwerp="Oeps, je betaling is niet gelukt",
        alternatieven=["Je betaling is niet gelukt", "Er ging iets mis met je betaling"],
        preheader=None),
    "betaling-vereist": dict(
        soort="zakelijk",
        onderwerp="Je bestelling {{ name }} wacht nog op betaling",
        alternatieven=["Nog te betalen: bestelling {{ name }}", "Betaling open voor bestelling {{ name }}"],
        preheader=None),
    "bezorging-mislukt": dict(
        soort="zakelijk",
        onderwerp="Je pakket kon nog niet bezorgd worden",
        alternatieven=["Bezorging van {{ name }} is niet gelukt", "Oeps, je pakket is nog niet bij je"],
        preheader=None),
    "contactformulier-bevestiging": dict(
        soort="zakelijk",
        onderwerp="Je bericht is binnen, we komen bij je terug",
        alternatieven=["We hebben je bericht ontvangen", "Bedankt voor je bericht"],
        preheader="Hieronder staat je bericht nog even op een rij."),
    "retour-aangevraagd": dict(
        soort="zakelijk",
        onderwerp="{% if return.deliveries.first.return_label.public_file_url != blank %}Hier is je retourlabel voor {{ order.name }}{% else %}Je retouraanvraag is binnen{% endif %}",
        alternatieven=["Je retourlabel voor {{ order.name }}", "Retour {{ order.name }}: je label zit erbij"],
        preheader=None),
    "retour-ontvangen": dict(
        soort="zakelijk",
        onderwerp="Je retourpakket is bij ons binnen",
        alternatieven=["Ontvangen: je retour voor {{ order.name }}", "Je retour {{ order.name }} is aangekomen"],
        preheader=None),
    "terugbetaling": dict(
        soort="zakelijk",
        onderwerp="We hebben je geld teruggestort",
        alternatieven=["Je terugbetaling voor {{ name }} is gedaan", "Terugbetaling voor bestelling {{ name }}"],
        preheader=None),
    "verzendupdate": dict(
        soort="zakelijk",
        onderwerp="Je pakket heeft een nieuwe trackcode",
        alternatieven=["Update voor bestelling {{ name }}", "Nieuwe trackinggegevens voor {{ name }}"],
        preheader=None),
    "wachtwoord-resetten": dict(
        soort="zakelijk",
        onderwerp="Je wachtwoord opnieuw instellen",
        alternatieven=["Nieuw wachtwoord aangevraagd", "Hier is je link voor een nieuw wachtwoord"],
        preheader=None),
}

_PREHEADER = re.compile(r'(<div class="preheader" style="[^"]*">)(.*?)(</div>)', re.S)


def preheader_van(html):
    m = _PREHEADER.search(html)
    return m.group(2) if m else ""


def onderwerp_van(html):
    m = re.search(r"<!--\s*ONDERWERP:\s*(.*?)\s*-->", html)
    return m.group(1) if m else ""


def pas_toe(mail, html):
    """Zet onderwerp, preheader en (live) opening van FINAL volgens ONDERWERPEN. Stopt als iets niet precies één keer past."""
    d = ONDERWERPEN[mail]
    r = html.split("\n")
    assert r[1].startswith("<!-- ONDERWERP: ") and r[2].startswith("<!-- VERSIE: "), f"{mail}: kopregels onverwacht"
    r[1] = "<!-- ONDERWERP: " + d["onderwerp"] + " -->"
    if " + onderwerp Lars" not in r[2]:
        r[2] = r[2].replace(" | gebouwd", " + onderwerp Lars (onderwerpen.py)", 1)
    html = "\n".join(r)
    if d.get("preheader") is not None:
        n = len(_PREHEADER.findall(html))
        assert n == 1, f"{mail}: {n} preheaders"
        html = _PREHEADER.sub(lambda m: m.group(1) + d["preheader"] + m.group(3), html, count=1)
    for oud, nieuw, aantal in d.get("opening", []):
        n = html.count(oud)
        assert n == aantal, f"{mail}: opening '{oud[:40]}' staat {n}x in de HTML, verwacht {aantal}x"
        html = html.replace(oud, nieuw)
    return html
