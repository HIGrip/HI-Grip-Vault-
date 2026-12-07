---
id: 2026-12-07-backlinks-merchant
titel: "Backlinks & Merchant Center — 7 december 2026"
kerntitel: "Merchant Center nog niet gekoppeld; geen backlinks, wel een vermeldingskans gevonden"
datum: 2026-12-07
bron: routine
routine: backlinks-merchant
categorie: SEO
status: nieuw
prioriteit: P2
samenvatting: "Merchant Center is nog steeds niet gekoppeld (geen account_id), dus geen productstatussen of feedfouten te meten. Websearch naar higrip.nl-vermeldingen en -backlinks (laatste maand) leverde niets op, maar wel één concrete kans: een gripsokken-vergelijkingslijstje dat 10 andere merken noemt, HÏ Grip niet."
gerelateerd: [2026-11-02-backlinks-merchant, 2026-12-07-seo-conversietest-run-11, 2026-12-07-bing-webmaster-meting]
vervangt: []
bronbestand: ""
deadline: ""
---
# Backlinks & Merchant Center — 7 december 2026

> Map: [[Waar staat wat]]

## In het kort
Tweede run van deze module (eerste was 2 november 2026, 35 dagen geleden — ruim boven de 25-dagen-guard). Merchant Center is nog steeds niet gekoppeld: `02_Dashboard/_data/instellingen.json` heeft geen `merchant.account_id`, dus er is geen productstatus, afkeuring of feedfout te meten (bevestigd via directe bestandslezing, `google_data.py merchant` zelf blijft geblokkeerd door de Bash-privacyplugin). Er is geen Ahrefs- of Similarweb-connector beschikbaar, dus backlinks zijn alleen via websearch gecontroleerd (3 zoekopdrachten, binnen het maximum van 6): geen enkele vermelding of backlink naar higrip.nl in de laatste maand, zelfde uitkomst als de eerste run. Eén concrete, nieuwe link-kans: de vergelijkingssite `thuisfitness.nl` heeft een "Beste gripsokken voetbal 2026 – Top 10"-lijstje met 10 andere merken (Prostec, THR, CALSOVO, FitSockr, Jacob & Roy's, S4D, Formidable, La Plete, RemiGoods, RØFF SOCKS) maar noemt HÏ Grip niet — een niche contentsite die al op "gripsokken" rankt en dus een logisch doel voor outreach. De linkinventaris in het geheugen is nog leeg (geen eerder bekende verwijzende URL's om op verval te controleren).

## Kerncijfers
- **0** · Verwijzende domeinen of vermeldingen gevonden (laatste maand)
- **0** · Merchant Center-producten gemeten (niet gekoppeld)
- **1** · Nieuwe link-kans (vergelijkingslijstje zonder HÏ Grip)

## Acties
- [ ] P2 · [merchant] Merchant Center koppelen aan de servicesleutel (zie backlog, ongewijzigd)
- [ ] P3 · [backlinks] Opname aanvragen in gripsokken-vergelijkingslijstjes, zie backlog

## Bevindingen

### Merchant Center
Niet gekoppeld: `instellingen.json` → `merchant.account_id: null`, ongewijzigd sinds 2 november. Geen productstatus (goedgekeurd/afgekeurd/beperkt) of feedfout te meten zolang de koppeling ontbreekt. `google_data.py merchant` zelf kon niet worden geprobeerd: het script is sinds 23 november volledig geblokkeerd door een Bash-privacyplugin (bevat het service-account-e-mailadres), maar de koppelingsstatus was ook rechtstreeks uit het instellingenbestand te lezen, zonder dat script.

### Backlinks
Geen Ahrefs- of Similarweb-connector aangesloten. Websearch (3 van maximaal 6 zoekopdrachten): `"higrip.nl" -site:higrip.nl`, `"HÏ Grip" OR "HI Grip" gripsokken -site:higrip.nl`, `higrip gripsokken review OR samenwerking OR partner -site:higrip.nl` — geen van de drie leverde een vermelding of link naar higrip.nl op; alle resultaten gingen over andere merken (GXOX, Making It Pro, FitSockr, Decathlon-eigen merken) of onverwante producten. Linkinventaris in het geheugen is nog leeg (eerste run vond ook niets), dus geen eerder bekende links om op verval te controleren.

**Nieuwe link-kans:** `thuisfitness.nl/gripsokken-voetbal/` ("Beste gripsokken voetbal van 2026 – Top 10", gecontroleerd via WebFetch) rankt zelf op gripsokken-zoektermen en noemt 10 concurrerende merken zonder HÏ Grip te vermelden. Dit is geen "vermelding zonder link" (de strikte definitie van een link-kans in deze routine), maar wel een concrete outreach-kans: opname aanvragen in dit soort vergelijkingslijstjes. Voorstel staat in de backlog; uitvoeren (contact leggen) doet een mens.

### Doorwerking
Niets opgelost sinds de vorige run (2 nov): Merchant Center-koppeling en de eerste link-kans-poging stonden toen al open resp. leeg.

## Wat niet lukte
- `google_data.py merchant`: volledig geblokkeerd door de Bash-privacyplugin (zie de regressiecheck van deze week). Koppelingsstatus in plaats daarvan rechtstreeks uit `02_Dashboard/_data/instellingen.json` gelezen.
- Geen Ahrefs/Similarweb-connector beschikbaar in deze sessie: backlinks alleen via websearch gecontroleerd, niet via een dedicated backlink-tool.

## Bronnen
- `02_Dashboard/_data/instellingen.json`, 7 december 2026
- Websearch (3 zoekopdrachten), 7 december 2026
- WebFetch `thuisfitness.nl/gripsokken-voetbal/`, 7 december 2026
- `02_Dashboard/_geheugen/seo.md`
- `02_Dashboard/_backlog/ACTIEBACKLOG.md`

## Aantekeningen
