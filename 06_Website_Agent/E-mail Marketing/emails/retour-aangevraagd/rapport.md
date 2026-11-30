---
type: rapport
mail: retour-aangevraagd
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport retour-aangevraagd

## Trigger en doel
Shopify > Instellingen > Meldingen > Klantmeldingen > Retouren > **Return request received** (Retouraanvraag ontvangen) [CHECK: exacte Nederlandse naam in de admin]. Gaat uit als een klant via zijn account een retour aanvraagt (self-serve returns). Doel: bevestigen dat de aanvraag binnen is, en vooral: **de klant hoeft nog niets te doen**, het label en de instructies komen in de volgende mail (retourlabel / Return request approved).

## Bestanden
- `A.html`, `B.html`, `C.html` (Liquid, plakklaar in de Shopify-editor), `screenshots/` (390 en 800 px per testgeval, plus 390/1280 in licht systeemthema).
- Bron: `_build/mails/retour-aangevraagd.py`, testdata `_build/testdata/retour-aangevraagd.py`.
- Extra component (gedeelde basis niet gewijzigd): `_build/retour_extra.py` met `retourregels()` (return.line_items), `genummerd()` (stappen met Liquid-teller), `vragen()`, `datum_nl()` en een eigen test (`py -3.12 retour_extra.py test retour-aangevraagd`).

| Versie | Onderwerp (tekens) | Preheader (tekens) |
|---|---|---|
| A veilig | Retouraanvraag {{ order.name }} ontvangen (35) | We bekijken je aanvraag. Je hoort van ons zodra hij is beoordeeld. (66) |
| B psychologisch | Je retouraanvraag is binnen (27) | Je hoeft nu niets te doen. Je krijgt een mail zodra we hem hebben beoordeeld. (77) |
| C gedurfd | {{ order.name }}: retour aangevraagd (30) | Even niets doen. We bekijken je aanvraag en mailen je daarna wat je moet doen. (78) |

Versies: **A** volgt de volgorde van de Shopify-standaard (kop, uitleg, knop, artikelen). **B** benoemd principe *zichtbaar proces / geruststelling*: statusbalk (stap 1 van 3) en tijdlijn "wat er nu gebeurt", knop onderaan. **C** andere structuur: links uitgelijnd, topbalk, de boodschap "Even niets doen" is de kop, twee kolommen Wij / Jij, grote productfoto's.

## Variabelen en bron
| Variabele | Bron |
|---|---|
| `return.line_items` met `title_without_variant`, `variant.title`, `quantity`, `image` | Shopify-standaardtemplate retourmeldingen (help.shopify.com, exchange-notifications/return-created en return-approved) |
| `return.requested_at` | Shopify changelog "new Liquid variables for request submission times in notifications" [CHECK: in de editor-preview bevestigen; zonder waarde valt de datum weg] |
| `order.name`, `order.order_status_url` | Shopify-standaardtemplate retourmeldingen |
| `customer.first_name` | Shopify notificatievariabelen [CHECK: bevestigen in deze melding; leeg = aanhef zonder naam] |

## Feiten (bron: 00_Brand_Core/Feiten & Actuele Staat.md)
| Feit in de mail | Sectie |
|---|---|
| /pages/retourbeleid, /pages/verzendbeleid, higrip.nl (footer) | Verzending en retour |
| info@higrip.nl, Instagram higrip.nl | [CHECK] niet in Feiten, overgenomen uit de goedgekeurde referentie |

Bewust **niet** in de mail: de termijn van 30 dagen (die geldt voor het aanvragen, niet meer relevant zodra de aanvraag binnen is), kosten, beoordelingstermijn, terugbetaaltermijn of ruilvoorwaarden: staan niet in Feiten.

## Dronken-oma-test
Ronde 1 = eerste volledige bouw. Ronde 2 = alleen techniek (datumfilter crashte zonder `requested_at`; teksten en opmaak gelijk), dus de score is gelijk gebleven. Geen derde ronde nodig.

| Punt | A r1 | B r1 | C r1 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 4 |
| 8 Psychologie | 4 | 5 | 4 |
| **Totaal** | **37** | **38** | **35** |

Feiten 4 overal door info@/Instagram [CHECK]. C verliest op herkenning (klein logo in topbalk) en tekst ("Even niets doen" als kop vraagt een seconde uitleg).

## Aanbeveling
**B.** De klant ziet in één oogopslag waar hij staat (1 van 3) en dat hij nu niets hoeft te doen; dat voorkomt dat hij ongevraagd een pakket opstuurt of mailt "en nu?". A is de veilige terugvaloptie.

## [CHECK]-punten
1. Exacte naam en beschikbaarheid van de melding (self-serve returns moet aan staan).
2. `return.requested_at` en `customer.first_name` in de editor-preview bevestigen.
3. Beoordelingstermijn ("binnen X werkdagen") staat niet in Feiten: nu weggelaten.
4. info@higrip.nl en Instagram niet in Feiten (zelfde punt als orderbevestiging); logo-URL op de CDN gaf 404 in fase 1.

## Getest en niet getest
Getest: `bouw.py` (check.py 0 fouten, A/B/C), `render.py` (6 renders, 2 cases: met naam, datum en twee artikelen / zonder naam, datum en foto, product zonder maat), `test_links_darkmode.py` RESULTAAT OK (variabelen, CTA HTML + VML naar order_status_url in alle 6 renders, links 200, dark-mode-klassen, licht systeemthema 390/1280 achtergrond #0A0A0A, geen horizontale scroll), eigen `retour_extra.py test` OK. Screenshots 390 en 800 px zelf bekeken: geen overlap, statusbalk recht, "Default Title" verborgen, geen losse komma zonder naam.
Niet getest: Gmail, Outlook, Apple Mail, render in Shopify zelf (Liquid-filters lokaal met python-liquid nagebootst). Niets opgeslagen, geactiveerd of verstuurd; live niet aangeraakt.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_retour-aangevraagd.py` en `_build/retour_v2.py` (gedeelde onderdelen voor retour en cadeaubon), bouwbasis V2 (`_build/README.md`, sectie V2). Uitgangsversie: **B** (38/40). A, B en C zijn inhoudelijk niet gewijzigd.
- Onderwerp: "Je retouraanvraag is binnen" (27 tekens). Preheader: "Je hoeft nu niets te doen. Je krijgt een mail zodra we hem hebben beoordeeld." (77 tekens).
- Opbouw: logo, kop "RETOUR AANGEVRAAGD.", intro, statusbalk Aangevraagd / Beoordeling / Opsturen, melding "Je hoeft nu niets te doen", knop "Bekijk je bestelling", paneel met de artikelen (live tekst), notitie van Lars Cretz, USP-strip (30 dagen retour, Status, Vragen), footer.
- Doel: geruststellen, zakelijk. Geen foto, geen promo. Variabelen gelijk aan A/B/C.

### Drie verbeteringen ten opzichte van B
1. **Wat je nu niet moet doen, als eigen blok.** "Je hoeft nu niets te doen. Pak nog niets in en stuur nog niets op." staat los, direct boven de knop. Dat voorkomt het grootste risico van deze mail: een pakket dat al onderweg is voordat het label er is.
2. **Statusbalk in de familiestijl.** Aangevraagd met Volt-vinkje, Beoordeling als huidige stap, Opsturen nog open. De klant ziet in één blik dat er nog een mail komt.
3. **Twijfel weg met een persoon.** De notitie van Lars Cretz noemt maattwijfel en geeft info@higrip.nl; de USP-strip herhaalt 30 dagen retour (Feiten, Verzending en retour).

### Dronken-oma-test V2
| Punt | B | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Kop + statusbalk in de eerste schermhoogte |
| 2 Actie | 5 | 5 | Eén knop; de melding zegt dat er nu niets hoeft |
| 3 Doel = trigger | 5 | 5 | Geen promo (`NOOIT`-test 0 treffers) |
| 4 Logica | 5 | 5 | 2 cases: naam + datum + twee artikelen met foto / geen naam, geen foto, geen maat, geen datum |
| 5 Feiten | 4 | 4 | Alleen 30 dagen retour; info@ en Instagram nog [CHECK] |
| 6 Design | 4 | 4 | Geen scroll op 390/800 (gemeten), beelden nog niet geüpload, geen clienttest |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Verwachting managen + persoon |
| **Totaal** | **38** | **38** | Winst zit in beeld en duidelijkheid; de V1-schaal stond al op 5 |

### [CHECK]-punten V2
1. Uploaden naar Shopify Files (mens) onder exact deze namen.
2. info@higrip.nl en Instagram staan niet in Feiten (zelfde als V1).

### Uploadlijst V2 (`retour-aangevraagd/assets/`)
`higrip-retour-aangevraagd-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-melding.jpg`, `-notitie.jpg`, `-usp-status.jpg`, `-voet.jpg` (7). Gedeeld en al geüpload: logo, achtergrond, knop-bestelling, usp-retour, usp-vragen, footerlinks.

### Getest V2
`beelden_v2.py`, `bouw_v2.py` (check.py 0 fouten), `render_v2.py` (2 cases, exit 0: zichtbare tekst, niet-zichtbare takken, CTA 3x naar de bestelstatus, geen Liquid-resten, geen "Hoi ,"). Screenshots `screenshots/V2--<case>--390.png` en `--800.png` (4) zelf bekeken. Niet getest: Gmail, Outlook, Apple Mail, afbeeldingen uit, render in Shopify. Niets geüpload of opgeslagen.

## V3 (26-11-2026)
Bestand: `FINAL.html`, gebouwd met `_build/mails/final_retour-aangevraagd.py` via `_build/fase2b_final.py`. Basis: **nieuw** (keuze Lars): "We hebben je retouraanvraag ontvangen, hierbij je retourlabel". De losse retourlabel-mail vervalt.
- Opbouw: logo, kop "JE RETOURLABEL." met "We hebben je retouraanvraag ontvangen. Hierbij je retourlabel.", dan de **labelkaart** als held (gestippelde rand zoals een label, "Retourlabel", "Bestelling #…", vervoerder en trackcode, knop "Download je retourlabel" erin), drie stappen (print, pak in en plak, breng weg), paneel "Dit stuur je terug" met de artikelen, notitie van Lars, USP-strip, footer V3.
- Zonder label (tak): kop "AANVRAAG ONTVANGEN.", "Je retourlabel volgt in een aparte mail.", knop "Bekijk je bestelling", stap 1 "Wacht op je retourlabel".
- Variabelen: die van **Return approved** (zelfde als de oude retourlabel-mail): `return.deliveries[].return_label.public_file_url`, `carrier_name`, `tracking_number`, `return.line_items`, `order.name`, `order.order_status_url`, voornaam uit verzend-/factuuradres of klant. Reden: bij "Return request received" bestaat nog geen label.
- [BESLISSING LARS] Welke Shopify-melding deze template krijgt. Voorstel: plaatsen onder **Retour goedgekeurd** (Return approved) en HÏ Grip keurt de aanvraag direct goed met het label erbij; "Retourverzoek ontvangen" dan uitzetten of laten staan met V2 (dan krijgt de klant twee mails).
- [CHECK] Shopify-retourlabels bestaan alleen in de VS en Canada: het label moet bij het goedkeuren zelf geüpload worden (MyParcel of Sendcloud). Wie de retourkosten betaalt en hoe lang het label geldig is staat niet in Feiten, dus niet genoemd.
- Bewust weg uit V2: "Je hoeft nu niets te doen" (klopt niet meer nu het label erbij zit) en de statusbalk.

### Dronken-oma-test FINAL
| Punt | V2 | FINAL | Toelichting |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | "JE RETOURLABEL." en de labelkaart direct eronder |
| 2 Actie | 5 | 5 | Eén knop per tak (render: label-URL 1x, zonder label bestelpagina) |
| 3 Doel = trigger | 5 | 5 | Aanvraag bevestigd en label in één mail, zoals Lars vroeg |
| 4 Logica | 5 | 5 | Met en zonder label; verkeerde tak nergens zichtbaar (NIET_IN_BEELD) |
| 5 Feiten | 4 | 4 | Kosten en geldigheid label niet in Feiten, bewust niet genoemd |
| 6 Design | 4 | 4 | Kaart in de huisstijl (wit, grijs, Volt alleen in de stapcijfers); beelden nog niet geüpload |
| 7 Tekst | 5 | 5 | check.py 0 fouten, alt = tekst in beeld |
| 8 Psychologie | 5 | 5 | Eén plek, alles wat je nodig hebt: minder "waar blijft mijn label?"-mails |
| **Totaal** | **38** | **38** | |

### Uploadlijst FINAL (`assets/`)
Nieuw: `higrip-retour-aangevraagd-final-titel-label.jpg`, `-final-titel-geen-label.jpg`, `-final-intro-label.jpg`, `-final-intro-geen-label.jpg`, `-final-knop-label.jpg`, `-final-stappen-label.jpg`, `-final-stappen-geen-label.jpg` (7). Uit V2: `-notitie.jpg`, `-usp-status.jpg`. Gedeeld: `higrip-orderbev-knop-bestelling`, `-usp-retour`, `-usp-vragen`, `-logo`. Plus de 3 footer-iconen uit `_build/footer_v3_assets/`.

### Getest FINAL (26-11-2026)
`fase2b_final.py`: check.py 0 fouten op `FINAL.html`; 2 cases (de testcases van retourlabel: met label en trackcode, zonder label en zonder naam) gerenderd, 0 testmeldingen, footerregels en Volt-Ï zichtbaar. Screenshots `screenshots/FINAL--label-trackcode--390.png`, `--800.png`, `FINAL--zonder-label--390.png`, `--800.png` zelf bekeken; na de eerste screenshot de rand van de labelkaart lichter gemaakt (#55565A naar #909194) zodat het label de held is. Niet getest: Gmail, Outlook, Apple Mail, afbeeldingen uit, render in Shopify, een echte labelbijlage. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
