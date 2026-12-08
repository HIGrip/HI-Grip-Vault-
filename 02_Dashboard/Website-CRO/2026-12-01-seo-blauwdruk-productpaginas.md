---
id: 2026-12-01-seo-blauwdruk-productpaginas
titel: "SEO-blauwdruk productpagina's 1.0 en 2.0"
kerntitel: "Stabiele URL voor het nieuwste model, versie-URL voor 1.0, kleuren als varianten"
datum: 2026-12-01
bron: los
routine: ""
categorie: SEO
status: in-uitvoering
prioriteit: P1
samenvatting: "Google (Mueller) adviseert een stabiele URL voor het huidige model en een eigen versie-URL voor het vorige; Google's variantrichtlijn vraagt één pagina per product met een voorselecterende URL per kleur. Voor HÏ Grip: 2.0 als één product op /products/performance-gripsokken, 1.0 met eigen canonical op -1-0, een modelkiezer op beide pagina's en per pagina één hoofdzoekwoord. Concept, niets live."
gerelateerd: [2026-11-30-seo-url-wissel-1-0-naar-2-0, 2026-11-16-seo-plan-nummer-1-gripsokken, 2026-12-03-seo-striking-distance, 2026-12-08-pdp-secties-concurrentie-onderzoek]
vervangt: []
bronbestand: "06_Website_Agent/SEO/SEO-blauwdruk productpagina's 1.0 en 2.0 (01-12-2026).md"
deadline: ""
---
# SEO-blauwdruk productpagina's 1.0 en 2.0

> Map: [[Waar staat wat]]

## In het kort

Vraag: hoe richten de beste partijen modelopvolging en kleurvarianten in, en hoe krijgen beide productpagina's de best mogelijke SEO en een logische werking? Uitwerking: [[SEO-blauwdruk productpagina's 1.0 en 2.0 (01-12-2026)]]. Bouwt voort op [[2026-11-30-seo-url-wissel-1-0-naar-2-0]].

## Acties

- [x] P1 · Besluit: blauwdruk vaststellen (2.0 één product op /products/performance-gripsokken, 1.0 op -1-0 met eigen canonical, modelkiezer) (besluit Lars 7-12-2026: doen). De nieuwe 2.0-productpagina staat al live op de twee aparte URL's -2-0-zwart en -2-0-wit; de blauwdruk gaat over het samenvoegen op de hoofd-URL
- [ ] P1 · Werkthema: modelkiezer en kleurwissel met ?variant= in de URL bouwen in hi-pdp-buy (Website Agent, niet live)
- [ ] P1 · Werkthema: hi-product-schema variesBy color+size en color/size per variant uit de opties halen
- [ ] P2 · /pages/gripsokken-2-0 en /pages/gripsokken-2-1 uit de sitemap halen of doorsturen
- [ ] P2 · Titels en meta's uit de blauwdruk laten toetsen door Website Copy Agent en Website-QA; live pas 2 tot 4 weken na de wissel

## Bevindingen

### Stabiele URL voor het huidige model
Mueller (LinkedIn, 12-11-2024, via Search Engine Roundtable): gebruik een stabiele URL voor de huidige versie; oudere versies houden hun eigen versie-URL en worden niet naar de stabiele URL gecanonicaliseerd. Eerder gaf hij hetzelfde advies voor een telefoonmodel per jaar. Hij waarschuwt ook dat URL's wijzigen risico heeft; bij HÏ Grip is dat klein omdat /products/performance-gripsokken nog niet geïndexeerd is.

### Varianten op één pagina
Google Search Central (product variants): bij varianten op één pagina hoort één canonical voor de ProductGroup (basis-URL zonder variant), moet elke variant met een eigen URL voor te selecteren zijn (juiste foto, prijs, voorraad), heeft elke variant een uniek ID (gtin/sku) en worden variesBy, productGroupID en hasVariant aanbevolen. Het huidige schema heeft variesBy alleen size en haalt de kleur uit één productmetaveld; dat moet per variant.

### Uitverkocht model
Consensus van bureaus (Conductor, Portent, Hallam): een definitief verdwenen product met opvolger krijgt een 301 naar die opvolger; een pagina vol "uitverkocht" riskeert een soft 404. Geen primaire Google-bron gevonden voor dit punt.

### Zoekresultaten "gripsokken"
In de zoekresultaten staan vooral categoriepagina's (bol, Decathlon, Voetbaldirect, Befit) en vergelijkingsgidsen. Dat ondersteunt de lijn uit het SEO-plan van 16-11: productpagina houdt de positie nu, collectie wordt op termijn de hub. Let op: de zoektool is niet NL-gelokaliseerd.

## Wat niet lukte

Geen agency-casestudy specifiek over modelopvolging gevonden; de aanpak steunt op Google-bronnen en bureauconsensus. Zoekresultaten niet vanuit een Nederlandse Google-sessie gecontroleerd. Dashboard-sync en publicatie niet gedaan: deze sessie draait niet op info@.

## Bronnen

- https://www.seroundtable.com/google-seo-advice-on-version-history-pages-38394.html
- https://www.seroundtable.com/google-url-change-old-new-content-25675.html
- https://developers.google.com/search/docs/appearance/structured-data/product-variants
- https://www.conductor.com/academy/discontinued-products/
- https://portent.com/blog/seo/how-to-manage-out-of-stock-products-to-preserve-your-seo.htm
- https://hallam.agency/blog/seo-best-practice-for-discontinued-products/
- Thema: `C:\Users\Test\Werk\theme-seo-audit\snippets\hi-product-schema.liquid`

## Aantekeningen
