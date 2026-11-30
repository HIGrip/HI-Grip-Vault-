---
type: overzicht
datum: 2026-11-26
eigenaar: Website Agent
status: voorstel
---

# Klantmails: afzender en onderwerpen (een mail van Lars)

**[ACTIE LARS: afzendernaam instellen in Shopify-meldingen, Sendcloud en SendWILL]** Voorstel: `Lars van HÏ Grip`. Dit is een instelling in die systemen en staat niet in de HTML. Een mens zet hem; agents zetten niets in Shopify, Sendcloud of SendWILL.

Opdracht van Lars, 25-11-2026 (`_BRIEFING-V3.md`, sectie "Afzender en onderwerp"): elke mail moet voelen als een mail van Lars, met een pakkend onderwerp. Het gekozen onderwerp staat als `<!-- ONDERWERP: -->` op regel 2 van elke `FINAL.html`. Bron van onderwerp, preheader en de live-tekstopening: `_build/onderwerpen.py` (de bouwscripts lezen dat bestand, nooit met de hand in FINAL.html wijzigen). Tussen haakjes: aantal tekens zoals `check.py` telt (Liquid-variabelen met voorbeeldlengte, langste tak). Grens: onderwerp 50, preheader 90.

## Onderwerpen

| Mail | Soort | Afzender (voorstel) | Gekozen onderwerp | Alternatieven | Preheader |
|---|---|---|---|---|---|
| verlaten-checkout | luchtig | Lars van HÏ Grip | **Hé, je bent iets vergeten** (25) | Ik heb je winkelwagen voor je bewaard (37) / Je winkelwagen wacht nog op je (30) | Maar geen zorgen, ik heb je winkelwagen voor je bewaard. (56) |
| onderweg | luchtig | Lars van HÏ Grip | **Je pakket komt vandaag naar je toe** (34) | Goed nieuws: vandaag binnen (27) / Vandaag binnen: bestelling {{ name }} (32) | Bestelling {{ name }} is vandaag onderweg naar je deur. Zo mis je hem niet. (70) |
| bezorgd | luchtig | Lars van HÏ Grip | **Ze zijn er! Je gripsokken zijn bezorgd** (38) | Je pakket is er (15) / Bezorgd: bestelling {{ name }} (25) | Veel plezier ermee. Niet gevonden? Hier lees je wat je kunt doen. (65) |
| account-bevestigd | luchtig | Lars van HÏ Grip | **Welkom, je account is actief** (28) | Fijn dat je er bent, je account staat aan (41) / Je account staat klaar (22) | Lars hier. Je bestellingen en adressen staan vanaf nu op één plek. (66) |
| nieuwsbrief-bedankt | luchtig | Lars van HÏ Grip | **Welkom, je eerste stap is gezet** (31) | Je eerste stap is gezet (23) / Fijn dat je erbij bent (22) | Lars hier. Elke drie weken krijg je één mail van ons, niet meer. (64) |
| kortingscode-verloopt | luchtig | Lars van HÏ Grip | **Even een seintje: je kortingscode werkt nog** (43) | Je code werkt nog tot {{ einddatum }} (32, met echte datum max 39) / Niet vergeten: je kortingscode staat nog open (45) | Code {{ kortingscode }} ({{ korting_waarde }} korting) werkt nog. Vul hem in bij het afrekenen. (77; zonder waarde valt het deel tussen haakjes weg) |
| accountuitnodiging | zakelijk | Lars van HÏ Grip | **Nog één stap en je account is klaar** (35) | Je account staat klaar, nog één stap (36) / Kies je wachtwoord en je bent binnen (36) | Je account staat al klaar. Kies een wachtwoord en je bent binnen. (65) |
| afhaalklaar | zakelijk | Lars van HÏ Grip | **Je bestelling {{ name }} ligt voor je klaar** (38) | Klaar om op te halen: {{ name }} (27) / Je kunt je bestelling komen ophalen (35) | Je kunt je bestelling ophalen. Neem je bestelnummer {{ name }} mee. (62, ongewijzigd) |
| bestelling-geannuleerd | zakelijk | Lars van HÏ Grip | **Je bestelling {{ name }} is geannuleerd** (34) | Bestelling {{ name }} is geannuleerd (31) / Ter bevestiging: {{ name }} is geannuleerd (37) | Per situatie: "We hebben {bedrag} teruggestort." / "Er is niets afgeschreven." / "Zo zit het met je betaling." + "We versturen niets." (54, ongewijzigd) |
| besteloverzicht | zakelijk | Lars van HÏ Grip | **Je bestelling staat klaar, alleen nog afrekenen** (47) | Alleen nog afrekenen: bestelling {{ name }} (38) / Ik heb je bestelling {{ name }} klaargezet (37) | Artikelen en prijzen zijn ingevuld. Jij klikt op afrekenen, wij versturen. (74, ongewijzigd) |
| betaling-mislukt | zakelijk | Lars van HÏ Grip | **Oeps, je betaling is niet gelukt** (32, ongewijzigd: opening van Lars) | Je betaling is niet gelukt (26) / Er ging iets mis met je betaling (32) | Bekijk je bestelling en rond hem af, nu het nog kan. (52, ongewijzigd) |
| betaling-vereist | zakelijk | Lars van HÏ Grip | **Je bestelling {{ name }} wacht nog op betaling** (41) | Nog te betalen: bestelling {{ name }} (32) / Betaling open voor bestelling {{ name }} (35) | Openstaand: {bedrag}. Betalen kan tot {datum}. / De termijn is verlopen. (51, ongewijzigd) |
| bezorging-mislukt | zakelijk | Lars van HÏ Grip | **Je pakket kon nog niet bezorgd worden** (37) | Bezorging van {{ name }} is niet gelukt (34) / Oeps, je pakket is nog niet bij je (34) | {Vervoerder} kon je pakket niet afleveren. In de track & trace zie je wat er nu gebeurt. / Bekijk de status online. (86, ongewijzigd) |
| contactformulier-bevestiging | zakelijk | Lars van HÏ Grip | **Je bericht is binnen, we komen bij je terug** (43) | We hebben je bericht ontvangen (30) / Bedankt voor je bericht (23) | Hieronder staat je bericht nog even op een rij. (47) |
| retour-aangevraagd | zakelijk | Lars van HÏ Grip | **Hier is je retourlabel voor {{ order.name }}** (38); zonder label: **Je retouraanvraag is binnen** | Je retourlabel voor {{ order.name }} (30) / Retour {{ order.name }}: je label zit erbij (37) | Met label: "We hebben je retouraanvraag ontvangen. Hierbij je retourlabel." / zonder: "... Je label volgt apart." (62, ongewijzigd) |
| retour-ontvangen | zakelijk | Lars van HÏ Grip | **Je retourpakket is bij ons binnen** (33) | Ontvangen: je retour voor {{ order.name }} (36) / Je retour {{ order.name }} is aangekomen (34) | Na de controle betalen we terug. Daarover krijg je een aparte mail. (67, ongewijzigd) |
| terugbetaling | zakelijk | Lars van HÏ Grip | **We hebben je geld teruggestort** (30) | Je terugbetaling voor {{ name }} is gedaan (37) / Terugbetaling voor bestelling {{ name }} (35) | We hebben {bedrag} teruggestort via {betaalmethode}. (55, ongewijzigd) |
| verzendupdate | zakelijk | Lars van HÏ Grip | **Je pakket heeft een nieuwe trackcode** (36) | Update voor bestelling {{ name }} (28) / Nieuwe trackinggegevens voor {{ name }} (34) | Je trackinggegevens zijn bijgewerkt. Hetzelfde pakket, alleen een nieuwe code. (78, ongewijzigd) |
| wachtwoord-resetten | zakelijk | Lars van HÏ Grip | **Je wachtwoord opnieuw instellen** (31) | Nieuw wachtwoord aangevraagd (28) / Hier is je link voor een nieuw wachtwoord (41) | Was jij dit niet? Dan verandert er niets. Was jij het wel? Gebruik de knop. (75, ongewijzigd) |

Zakelijke mails (annulering, terugbetaling, wachtwoord, betaling) hebben geen promo in onderwerp of preheader.

## Opening in de ik-vorm (alleen de luchtige mails)

| Mail | Was | Nu | Hoe |
|---|---|---|---|
| verlaten-checkout | Maar geen zorgen, we hebben je winkelwagen voor je bewaard. | Maar geen zorgen, ik heb je winkelwagen voor je bewaard. | Tekstbeeld `final-intro` opnieuw gemaakt (`mails/final_verlaten-checkout.py`) |
| onderweg | Je pakket is vandaag onderweg naar je deur. Zorg dat iemand kan opendoen, dan mis je het niet. | Ik heb goed nieuws: je pakket komt vandaag naar je deur. Zorg dat iemand kan opendoen, dan mis je het niet. | Nieuw tekstbeeld `higrip-onderweg-final-intro.jpg` (`mails/final_onderweg.py`); V2-beeld `intro` blijft staan |
| bezorgd | ... Veel plezier met je gripsokken. | ... Ik hoop dat je veel plezier hebt van je gripsokken. | Live tekst |
| account-bevestigd | Hoi {naam}, je account is actief. | Hoi {naam}, je account is actief en ik vind het mooi dat je erbij bent. | Live tekst |
| nieuwsbrief-bedankt | ... Die van jou is gezet: je bent aangemeld voor onze nieuwsbrief. | ... Die van jou is gezet. Ik ben blij dat je je hebt aangemeld voor onze nieuwsbrief. | Nieuw tekstbeeld `higrip-nieuwsbrief-bedankt-final-intro.jpg` (`nieuwsbrief-bedankt/_bouw/bouw_final_v3.py`); V2-beeld `intro` blijft staan |
| kortingscode-verloopt | Hoi {naam}, je hebt nog een kortingscode van HÏ Grip. | Hoi {naam}, even een seintje van mij: je hebt nog een kortingscode tegoed. | Live tekst |

Layout en footer zijn niet veranderd (diff per FINAL.html: alleen regel 2 en 3, de preheader en bij de luchtige mails de openingsregel).

## Open punten

- [ACTIE LARS: afzendernaam instellen] in Shopify-meldingen, Sendcloud en SendWILL. Let op: in Shopify geldt de afzendernaam voor alle klantmeldingen tegelijk, ook voor mails die al live staan.
- verlaten-checkout en betaling-mislukt: het onderwerp stond al in de toon van Lars en is niet veranderd.
- [CHECK: uploaden naar Shopify Files] drie nieuwe of gewijzigde tekstbeelden: `higrip-verlaten-checkout-final-intro.jpg` (inhoud veranderd), `higrip-onderweg-final-intro.jpg` (nieuw), `higrip-nieuwsbrief-bedankt-final-intro.jpg` (nieuw).
- [CHECK: onderwerpveld] In Shopify staat het onderwerp in een apart veld. Variabelen die de mail zelf in de prelude aanmaakt (`terug`, `einddatum`) bestaan daar niet; daarom gebruiken de gekozen onderwerpen alleen standaardvariabelen (`name`, `order.name`, `return`) of geen. Het alternatief "Je code werkt nog tot {{ einddatum }}" werkt alleen met de echte SendWILL-merge-tag.
- [CHECK] retour-aangevraagd: de keuze met of zonder label in het onderwerp gebruikt de bestaande voorwaarde op `return.deliveries.first.return_label.public_file_url`. In de lokale test (python-liquid) valt de zonder-label-test toch in de label-tak; in Shopify is een lege waarde gelijk aan `blank`. Bevestigen in de Shopify-editor.

> Map: [[06 Website Agent — Index]]
