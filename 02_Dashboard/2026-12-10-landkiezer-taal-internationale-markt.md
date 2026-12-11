---
id: 2026-12-10-landkiezer-taal-internationale-markt
titel: "Land- en taalkiezer: waarom de taal niet meeverandert met het land"
kerntitel: "Land en taal zijn bewust los: buitenland start Engels, Nederlands blijft kiesbaar"
datum: 2026-12-10
bron: los
routine: ""
categorie: Techniek
status: nieuw
prioriteit: P3
samenvatting: "Land en taal zijn in Shopify Markets twee losse keuzes. Dat is bewust zo gehouden: buitenlandse bezoekers starten in het Engels en kunnen Nederlands kiezen. Wat dubbel voelt, is de weergave van twee kiezers in de header; dat los je op in het thema, niet in Markets."
gerelateerd: [2026-11-30-seo-geo-sitemap-audit, 2026-11-23-regressiecheck]
vervangt: []
bronbestand: ""
deadline: ""
---
# Land- en taalkiezer: waarom de taal niet meeverandert met het land

> Map: [[Waar staat wat]]

## In het kort
Timo merkte dat je in de header zowel een land als een taal (NL/EN) kunt kiezen, en dat een land kiezen de taal niet verandert. Oorzaak: twee Shopify Markets, elk met Nederlands en Engels. Op 10-12-2026 is Nederlands op de internationale markt kort uitgezet en dezelfde dag weer aangezet. Besluit Timo: een Nederlandstalige bezoeker in het buitenland (of een Belg) moet Nederlands kunnen kiezen. De opzet blijft dus zoals hij was.

## Acties
- [ ] P3 · Land- en taalkiezer in de header van het werkthema duidelijker maken (één knop "Land / taal" of een label per kiezer), zodat het niet als dubbele keuze voelt
- [ ] P3 · Besluit: Franse en Duitse vertaling toevoegen via Translate & Adapt of bij Engels en Nederlands blijven

## Bevindingen
### Opzet (ongewijzigd)
- `www.higrip.nl` (markt Nederland): standaard Nederlands, extra taal Engels (`/en`).
- `www.higripsportswear.com` (markt EU: AT, BE, CH, DE, FR, GB, IT, LU, PL, PT, RO): standaard Engels, extra taal Nederlands (`/nl`).
- Shopify houdt bij een landwissel de huidige taal aan als de doelmarkt die heeft. Wie in het Nederlands Frankrijk kiest, blijft Nederlands lezen. Wie direct binnenkomt op higripsportswear.com, krijgt Engels. Een Franse of Duitse versie bestaat niet (`/fr` geeft 404).

### Test 10-12-2026
- Nederlands uitgezet op higripsportswear.com via de Admin API (`webPresenceUpdate`): `/nl` gaf 404, hreflang `nl-<land>` verdween. Gevolg: Belgen en Nederlandstaligen in het buitenland konden geen Nederlands meer kiezen.
- Dezelfde dag teruggezet op verzoek van Timo. Gecontroleerd: `/nl` geeft weer 200 en de 11 hreflang-tags `nl-<land>` staan weer op higrip.nl.

## Bronnen
- Shopify Admin API: `shopLocales` en `webPresences`, 10-12-2026
- Live controle met curl op www.higrip.nl en www.higripsportswear.com, 10-12-2026
