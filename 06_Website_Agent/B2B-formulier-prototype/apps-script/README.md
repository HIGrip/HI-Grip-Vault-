---
type: kennis
gebied: website-agent
bijgewerkt: 2026-12-01
---

# Apps Script HÏ Belmomenten (info@)

Koppelt het belmoment in het B2B-formulier (`../shopify/`, sectie zk-ask) aan de Google Agenda van info@.

- **Vrije tijden:** de web-app (`doGet`) geeft per werkdag vanaf morgen de vrije halve uren tussen 09:00 en 17:00. Blokkeren: alle afspraken in de agenda van info@, behalve Monday meeting, B2B meeting, alles wat wekelijks herhaalt, afspraken op "vrij" en afspraken die info@ afwees. Uitzonderingen en werktijden staan bovenin `Belmomenten.gs` (`INSTELLINGEN`).
- **Inplannen:** `belmomentenInplannen` draait elke 5 minuten, zoekt Shopify-formuliermails met het veld `Belmoment` en zet per mail één afspraak van 30 minuten in de agenda: titel `Belmoment · naam · organisatie`, telefoonnummer als locatie, alle formuliervelden en de Gmail-link in de beschrijving, melding 10 minuten vooraf. Verwijder je de afspraak, dan komt hij niet terug.
- **Videocall (Google Meet):** kiest de aanvrager "Plan een videocall", dan krijgt de afspraak een Meet-link en stuurt Google Agenda de aanvrager een uitnodiging op het opgegeven e-mailadres. De beschrijving is dan zichtbaar voor de aanvrager en bevat alleen diens eigen gegevens, geen interne links. Botst het tijdstip, dan gaat er geen uitnodiging uit en begint de titel met `DUBBEL ·`. Testen zonder mail: functie `testVideocall` (maakt en verwijdert een afspraak met info@ als enige gast).
- Alleen de vrije tijden zijn openbaar (zonder titels). Inplannen gebeurt alleen vanuit een echte, door Shopify's botcheck gekomen formuliermail.

## Waar het staat

Geïnstalleerd op 01-12-2026 als info@: project *HÏ Belmomenten* (script-ID `1rs2G3ZCdKYBDUMUi8GG6euJX3skY1y_SoAh6DQtNLrdDGIzs0hyrMFYh`), trigger elke 5 minuten, web-app versie 1:
`https://script.google.com/macros/s/AKfycbw-v29RMyQQ8d0DdUg-v2aIinHIYP-Zd38SiBwG_mzVrgn-hixmM3C5JIQzBLTSPL2U/exec`

## Installeren of bijwerken

1. script.google.com als info@ → project *HÏ Belmomenten* → `Belmomenten.gs` en `appsscript.json` (projectinstellingen: manifest tonen) gelijk maken aan deze map.
2. Functie `controleren` draaien: geeft toestemming (agenda, Gmail lezen, triggers) en toont in het logboek wat blokkeert en wat vrij is.
3. Functie `installeren` draaien: zet de trigger van 5 minuten.
4. Implementeren → Nieuwe implementatie → Web-app, uitvoeren als ikzelf, toegang iedereen. De URL (`.../exec`) gaat in de theme-editor bij *Zakelijk: Aanvraag 2.0 → Agendakoppeling*.
5. Na een codewijziging: Implementaties beheren → bestaande implementatie bewerken → nieuwe versie. Zo blijft de URL gelijk.
