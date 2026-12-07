---
id: 2026-11-30-seo-url-wissel-1-0-naar-2-0
titel: "SEO: 2.0 naar /products/performance-gripsokken, 1.0 naar eigen URL"
kerntitel: "De 1.0-kracht zit nog op hi-grip-gripsokken-1; 2.0 kan die erven via een URL-wissel"
datum: 2026-11-30
bron: los
routine: ""
categorie: SEO
status: in-uitvoering
prioriteit: P1
samenvatting: "De zoekkracht van 1.0 (positie 6,4 op gripsokken) zit nog op de oude URL hi-grip-gripsokken-1; Google heeft /products/performance-gripsokken zelf nog niet geïndexeerd. Door 2.0 als één product met kleurvarianten die URL te geven en 1.0 tot de voorraad op is naar performance-gripsokken-1-0 te verhuizen, erft 2.0 die kracht met één verhuizing. Concept, niets live."
gerelateerd: [2026-11-16-seo-plan-nummer-1-gripsokken, 2026-11-16-seo-gsc-nulmeting-gripsokken, 2026-11-30-seo-geo-sitemap-audit, 2026-12-01-seo-blauwdruk-productpaginas, 2026-12-03-seo-striking-distance, 2026-12-07-bing-webmaster-meting]
vervangt: []
bronbestand: "06_Website_Agent/SEO/Stappenplan URL-wissel 2.0 (30-11-2026).md"
deadline: ""
---
# SEO: 2.0 naar /products/performance-gripsokken, 1.0 naar eigen URL

> Map: [[Waar staat wat]]

## In het kort

Aanleiding: 2.0 staat als twee producten (`-2-0-zwart`, `-2-0-wit`) en de URL wisselt niet mee met de kleur. De vraag was of 2.0 naar één URL kan zonder SEO opnieuw op te bouwen, en of 2.0 de kracht van 1.0 kan erven nu 1.0 afloopt als de voorraad op is.

Conclusie: ja. Geef 2.0 de versieloze URL `/products/performance-gripsokken`, verhuis 1.0 naar `/products/performance-gripsokken-1-0` en stuur alle oude URL's in één stap door. 1.0 blijft bereikbaar via links tot de voorraad op is. Het volledige stappenplan: [[Stappenplan URL-wissel 2.0 (30-11-2026)]].

## Kerncijfers

- **6,4** · Positie op "gripsokken" van /products/hi-grip-gripsokken-1 (GSC, 31-10 t/m 27-11, alle landen)
- **17** · Klikken in 28 dagen op hi-grip-gripsokken-1 (4.551 vertoningen)
- **0** · Vertoningen van /products/performance-gripsokken zelf (niet geïndexeerd)
- **196** · Vertoningen van -2-0-zwart in 28 dagen (positie 5,8)

## Acties

- [x] P1 · Besluit: 2.0 als één product met optie Kleur op /products/performance-gripsokken, 1.0 naar /products/performance-gripsokken-1-0 (stappenplan 06_Website_Agent/SEO) (besluit Lars 7-12-2026: doen)
- [x] P1 · Besluit: redirectdoel van hi-grip-gripsokken-1 en hi-grip-gripsokken wordt 2.0 (niet 1.0) (besluit Lars 7-12-2026: doen)
- [x] P1 · Nagaan of bundel-app en Verdubbel-actie (gratis-actiepaar-performance-gripsokken) op handle of op product-ID werken
- [ ] P1 · Live ads op /products/performance-gripsokken?ad= laten toetsen door de Ads Agent: mogen ze na de wissel op 2.0 landen
- [ ] P2 · Search Console Links-export maken voor hi-grip-gripsokken-1, hi-grip-gripsokken en performance-gripsokken
- [x] P2 · Nagaan waar /products/performance-grip-socks-2-0-zwart heen stuurt
- [ ] P3 · Ongebruikt snippet product-schema.liquid met standaard-aggregateRating verwijderen in het werkthema

## Bevindingen

### De kracht zit op de oude URL
Search Console (URL-inspectie): Google kiest `hi-grip-gripsokken-1` als eigen canonical (geïndexeerd, crawl 26-11), ondanks de 301 sinds 25-9. `/products/performance-gripsokken`: "Discovered, currently not indexed". `/products/hi-grip-gripsokken`: onbekend bij Google. 90 dagen: 46 klikken, 7.352 vertoningen, positie 6,9. Zoektermen naast gripsokken: grip sokken (pos. 20,6), hi grip (1,7), sportsokken met grip, lange gripsokken, typfouten.

### Engelse URL telt mee
`/en/products/performance-gripsokken`: 5 klikken, 1.625 vertoningen, positie 9,0 (90 dagen), vooral "grip socks". Deelt de handle, dus verhuist mee.

### 2.0-kleuren
Zwart en wit zijn twee producten met hetzelfde template; `hi-pdp-buy` wisselt de kleur client-side en de URL wisselt niet (geen pushState in `hi-pdp.js`). Zwart is geïndexeerd (zwarte gripsokken pos. 11,4), wit niet. Er bestaat ook een derde handle `performance-grip-socks-2-0-zwart` (298 vertoningen, 90 dagen).

### Interne verwijzingen en koppelingen
In het thema verwijzen homepage, footer, shop-, vergelijk-, sport- en ad-pagina's naar `performance-gripsokken` en de kleur-URL's; padel-snippets, keuzehulp, maattabel en FAQ naar oude 1.0-handles. `settings_data` koppelt de Verdubbel-actie op handle (`betaald_1` = performance-gripsokken, gratis = gratis-actiepaar-performance-gripsokken): die moet bij de wissel mee naar `-1-0`.

### Reviews en schema
Geen reviewapp en geen aggregateRating in het gerenderde schema; er gaat dus geen rating mee en er mag er ook geen bij komen.

### Advies over het moment
Geen titelwijziging tegelijk met de wissel (lijn van het SEO-plan van 16-11): eerst wisselen, na 2 tot 4 weken meten, dan pas title en meta optimaliseren.

## Wat niet lukte

Live HTML ophalen: Shopify gaf 403 en daarna 429 op product-, collectie- en .js-URL's. Live title, meta, H1 en JSON-LD zijn daarom niet geverifieerd; thema-analyse via de lokale kopie theme-seo-audit (basis live thema van 30-11). Backlinks: geen Moz-, Bing- of DataForSEO-sleutels; GSC Links niet via de API. Merchant Center: geen account_id in instellingen.json. Dashboard-sync en publicatie niet gedaan: deze sessie draait niet op info@.

## Bronnen

- Search Console via `02_Dashboard/_tools/google_data.py pagina` en de URL Inspection API (SEO Agent, 30-11)
- Thema: `C:\Users\Test\Werk\theme-seo-audit` (hi-pdp-buy, hi-pdp.js, hi-product-schema, settings_data)
- https://www.higrip.nl/sitemap_products_1.xml
- [[2026-11-16-seo-plan-nummer-1-gripsokken]], [[2026-11-16-seo-gsc-nulmeting-gripsokken]]

## Aantekeningen

- 2026-12-04 · Hermeting Denzel (Search Console API, alleen lezen; 28 d = 04-11 t/m 01-12, 90 d = 03-09 t/m 01-12; ruwe JSON in de Hermes-scratchmap `gsc_gripsokken20_2026-12-04.json`). Exact "gripsokken", NL, 28 d: `hi-grip-gripsokken-1` 3.405 vertoningen, 12 klikken, pos. 6,4; homepage 112 (11,4); 2.0-pagina's 0. `-2-0-zwart` (alle landen, 28 d): 211 vertoningen, 1 klik, pos. 6,0, bijna alleen merktermen (higrip, hi grip) en "zwarte gripsokken" (pos. 11,6). Zoekopdrachten met "2.0": max. 5 vertoningen in 90 dagen (niemand zoekt op "gripsokken 2.0"). URL-inspectie: `/products/performance-gripsokken` nu **wel geïndexeerd** (crawl 02-12; op 30-11 nog niet), `hi-grip-gripsokken-1` nog geïndexeerd als eigen canonical (crawl 26-11), `-2-0-wit` onbekend bij Google, `/pages/gripsokken-2-0` noindex. HTTP-keten 04-12: `hi-grip-gripsokken-1` → `hi-grip-gripsokken` → `performance-gripsokken` (1.0, 200). Collectie linkt nog naar `hi-grip-gripsokken-1` en `performance-grip-socks-2-0-wit-1` (beide doorsturend). Conclusie ongewijzigd: verbeteren via de URL-wissel, niet opnieuw opbouwen; besluit ligt bij Lars.
- 2026-12-04 · Uitvoering ligt bij een collega van Team HÏ Grip (melding Lars). Er is bewust geen kaart voor de Website Agent gemaakt; start er geen zonder opdracht van Lars, om dubbel werk te voorkomen. Aanvullingen uit het gesprek met Lars, nog niet in het stappenplan: (1) de 1.0-pagina krijgt bij de wissel een eigen titel als "vorige model" (de huidige titel "Performance Gripsokken" is te algemeen); (2) na 2 en 4 weken in GSC controleren of `-1-0` vertoningen krijgt op "gripsokken" en zo ja, noindex of eerder archiveren; (3) de 2.0-pagina na de wissel ook op de spelling "grip sokken" schrijven (NL, 4-11 t/m 1-12: gripsokken 3.519 vertoningen, grip sokken 345). Snelheid: de hoofdfoto van 2.0 zwart laadt op 04-12 met srcset, fetchpriority high en AVIF (19 KB bij 360 px); de PageSpeed-score is niet zelf gemeten (PSI-API staat uit, 403).
