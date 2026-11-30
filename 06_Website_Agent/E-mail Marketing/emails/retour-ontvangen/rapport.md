---
type: rapport
mail: retour-ontvangen
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd
---

# Rapport retour-ontvangen

## Trigger en doel
Het retourpakket is binnen bij HÏ Grip. **[CHECK] Shopify heeft hiervoor geen standaard klantmelding** (wel Return approved, Return declined en Refund). Deze mail moet dus verstuurd worden door de tool die het retourpakket registreert (Sendcloud, MyParcel of Shopify Flow) [CHECK welke]. Doel: de open vraag "is mijn pakket aangekomen?" sluiten, zeggen dat de klant niets meer hoeft te doen en dat de terugbetaling een eigen mail krijgt.

## Bestanden
- `A.html`, `B.html`, `C.html`, `screenshots/` (390 en 800 px per testgeval, plus 390/1280 in licht systeemthema).
- Bron: `_build/mails/retour-ontvangen.py`, testdata `_build/testdata/retour-ontvangen.py`. Gedeelde basis niet gewijzigd.

| Versie | Onderwerp (tekens) | Preheader (tekens) |
|---|---|---|
| A veilig | We hebben je retour voor {{ order.name }} ontvangen (45) | We controleren het pakket. Daarna zetten we je terugbetaling in gang. (69) |
| B psychologisch | Retour {{ order.name }} is binnen. Jij bent klaar (43) | Je hoeft niets meer te doen. Wij controleren en betalen terug. (62) |
| C gedurfd | Ontvangen: je retour voor {{ order.name }} (36) | Na de controle betalen we terug. Daarover krijg je een aparte mail. (67) |

Versies: **A** kop, statusbalk (aangemeld, ontvangen, terugbetaald), artikelen, knop. **B** benoemd principe *open lus sluiten* (Zeigarnik-effect): de kop zegt dat de klant klaar is, een tijdlijn laat zien wie wat doet. **C** andere structuur: links uitgelijnd ontvangstbewijs met Volt-rand, artikelen als bonregels.

## Variabelen
Gebouwd op het Shopify-retourmodel (`order.name`, `order.order_status_url`, `return.line_items`, `customer.first_name`), zodat hij aansluit op retour-aangevraagd en retourlabel. [CHECK] Komt hij uit Sendcloud/MyParcel/Flow, dan moeten de variabelen worden omgezet.

## Feiten
Geen feiten uit Feiten nodig behalve de footerlinks. Bewust **niet** genoemd: terugbetaaltermijn, controleduur, omruilen: staan niet in Feiten. info@ en Instagram: [CHECK] (zelfde als referentie).

## Dronken-oma-test
Ronde 1 = eerste bouw. Ronde 2 = herstel na screenshots: kop B brak op 390 px als "Binnen. Jij / bent klaar", nu vaste regelbreuk na "Binnen.". Statusbalk A gemeten (stip en label gecentreerd, 0 px afwijking op 390 en 800). Geen derde ronde nodig.

| Punt | A r1 | B r1 | C r1 | A r2 | B r2 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 | 5 | 5 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 3 | 4 | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 4 | 5 | 5 | 4 |
| 8 Psychologie | 4 | 5 | 4 | 4 | 5 | 4 |
| **Totaal** | **37** | **37** | **35** | **37** | **38** | **35** |

## Aanbeveling
**B.** Na het wegbrengen wil de klant vooral horen dat het klaar is; "Jij bent klaar" en de tijdlijn voorkomen "is het aangekomen?"-mails. A is de veilige terugval.

## [CHECK]-punten
1. Geen Shopify-standaardmelding: wie verstuurt deze mail (Sendcloud, MyParcel, Flow) en met welke variabelen? Zonder die tool gaat hij niet uit.
2. Terugbetaaltermijn niet in Feiten: nu weggelaten. Als die er komt, past hij in de tijdlijn van B.
3. info@higrip.nl en Instagram niet in Feiten; logo-URL CDN 404 (fase 1).

## Getest en niet getest
Getest: `bouw.py` (check.py 0 fouten), `check.py` los op A/B/C.html (0 fouten), `render.py` (6 renders, 2 cases: naam + twee artikelen met foto / zonder naam, zonder foto, zonder maat), `test_links_darkmode.py` RESULTAAT OK, eigen inhoudstest (geen termijnen, geen "Default Title", geen losse komma, geen promo): OK. Screenshots 390 en 800 px zelf bekeken in twee rondes.
Niet getest: Gmail, Outlook, Apple Mail, render in een echte verzendtool. Niets opgeslagen, geactiveerd of verstuurd; live niet aangeraakt.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_retour-ontvangen.py` en `_build/retour_v2.py`, bouwbasis V2. Uitgangsversie: **B** (38/40). A, B en C zijn inhoudelijk niet gewijzigd.
- Onderwerp: "Retour {{ order.name }} is binnen. Jij bent klaar" (43 tekens). Preheader: "Je hoeft niets meer te doen. Wij controleren en betalen terug." (62).
- Opbouw: logo, kop "BINNEN. JIJ BENT KLAAR.", intro, statusbalk Opgestuurd / Ontvangen / Terugbetaald, twee stappen "Wij controleren je retour" en "Wij betalen je terug", knop "Bekijk je bestelling", paneel "Wat we ontvingen" (live tekst), notitie van Lars Cretz, USP-strip, footer.
- Zakelijk, geen foto, geen promo. Geen termijn voor controle of terugbetaling en geen omruilen (niet in Feiten).

### Drie verbeteringen ten opzichte van B
1. **Waar staat mijn retour, in één beeld.** De statusbalk toont Opgestuurd en Ontvangen als gedaan en Terugbetaald als volgende stap. B had alleen een tijdlijn in tekst.
2. **Wie doet wat.** De twee stappen beginnen allebei met "Wij"; "Daar hoef jij niets voor te doen" en "Daarover krijg je een aparte mail" sluiten de open lus.
3. **Een persoon bij vragen over geld.** De notitie van Lars Cretz noemt de terugbetaling expliciet, zodat de klant weet waar hij terecht kan als het lang duurt.

### Dronken-oma-test V2
| Punt | B | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Kop + statusbalk |
| 2 Actie | 5 | 5 | Eén knop, en zichtbaar dat er niets hoeft |
| 3 Doel = trigger | 5 | 5 | Geen promo, geen termijn (`NOOIT`-test 0 treffers) |
| 4 Logica | 5 | 5 | 2 cases: naam + twee artikelen met foto / geen naam, geen foto, geen maat |
| 5 Feiten | 4 | 4 | Afzender van deze mail en terugbetaaltermijn onbekend |
| 6 Design | 4 | 4 | Geen scroll op 390/800, upload en clienttest open |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Open lus sluiten |
| **Totaal** | **38** | **38** | De winst zit in beeld en duidelijkheid; de V1-schaal stond al op 5 |

### [CHECK]-punten V2
1. Geen Shopify-standaardmelding: wie verstuurt deze mail (Sendcloud, MyParcel, Flow)? Blijft het grootste open punt.
2. Terugbetaaltermijn niet in Feiten: niet genoemd.
3. Uploaden naar Shopify Files (mens).

### Uploadlijst V2 (`retour-ontvangen/assets/`)
`higrip-retour-ontvangen-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-stappen.jpg`, `-notitie.jpg`, `-usp-status.jpg`, `-voet.jpg` (7).

### Getest V2
`beelden_v2.py`, `bouw_v2.py` (0 fouten), `render_v2.py` (2 cases, exit 0). 4 screenshots 390/800 zelf bekeken. Niet getest: clients, afbeeldingen uit, render in de verzendtool. Niets geüpload of opgeslagen.

## V3 (26-11-2026)
Bestand: `FINAL.html`, gebouwd met `_build/mails/final_retour-ontvangen.py` via `_build/fase2b_final.py`. Basis: **C** met de bovenste balk van A en B (keuze Lars).
- Wat anders is dan C: de topbalk (logo links, bestelnummer rechts) is vervangen door het gecentreerde logo van A en B, en footer V3. De rest is C, ongewijzigd (ontvangstbewijs, kop "Retour binnen", knop, vragenregel). Het bestelnummer staat nog op het ontvangstbewijs, er gaat niets verloren.
- Trade-off (één zin): het logo staat gecentreerd boven een links uitgelijnde mail; zo gevraagd, en het is het vaste merkmoment bovenaan in alle mails.

### Dronken-oma-test FINAL
| Punt | C | FINAL | Toelichting |
|---|---|---|---|
| 1 Herkenning | 4 | 5 | Merklogo bovenaan zoals de andere mails, daarna meteen "Retour binnen" |
| 2 Actie | 5 | 5 | Eén knop naar de bestelling (render: href) |
| 3 Doel = trigger | 5 | 5 | Gelijk aan C |
| 4 Logica | 5 | 5 | Met naam en foto, zonder naam en zonder maat |
| 5 Feiten | 4 | 4 | Geen terugbetaaltermijn genoemd (NOOIT-test) |
| 6 Design | 4 | 4 | Gecentreerd logo boven links uitgelijnde inhoud |
| 7 Tekst | 4 | 4 | Gelijk aan C |
| 8 Psychologie | 4 | 4 | Gelijk aan C |
| **Totaal** | **35** | **36** | |

### Getest FINAL (26-11-2026)
`fase2b_final.py`: check.py 0 fouten op `FINAL.html`; 2 cases gerenderd, 0 testmeldingen, footerregels en Volt-Ï zichtbaar. Screenshots `screenshots/FINAL--twee-artikelen--390.png`, `--800.png`, `FINAL--geen-naam-geen-foto--390.png`, `--800.png` zelf bekeken. Geen nieuwe beelden (live tekst); kop-logo is `higrip-orderbev-logo-wit.png` van de A-familie, dat op de CDN een 404 gaf (zie fase 1, [BESLISSING LARS]); in de screenshot staat het geüploade jpg-logo. Niet getest: clients, afbeeldingen uit, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
