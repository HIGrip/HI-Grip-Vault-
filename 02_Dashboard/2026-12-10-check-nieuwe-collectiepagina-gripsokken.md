---
id: 2026-12-10-check-nieuwe-collectiepagina-gripsokken
titel: "Check nieuwe collectiepagina gripsokken (10-12-2026)"
kerntitel: "Opzet klopt, maar eerst afronden: doorverwijzing, mobiele foto's en de 2.0-wissel"
datum: 2026-12-10
bron: los
routine: ""
categorie: SEO
status: nieuw
prioriteit: P1
samenvatting: "Eén shoppagina op /collections/gripsokken is de juiste opzet, maar het werkthema is nog niet klaar om live te gaan. De productblokken staan met de hand vast, waardoor de 1.0-kaart bij de 2.0-URL-wissel naar het verkeerde product wijst."
gerelateerd: [2026-12-10-seo-check-concept-2-0-vs-1-0, 2026-12-10-golive-homepage-stappenplan]
vervangt: []
bronbestand: ""
deadline: ""
---
# Check nieuwe collectiepagina gripsokken (10-12-2026)

> Map: [[Waar staat wat]]

## In het kort
Werkthema 206448394567. De keuze voor een echte collectie-URL is goed. Voor live: oude pagina doorverwijzen, mobiel label, collectietekst. Voor de 2.0-wissel: productblokken aan de collectie koppelen.
## Kerncijfers
- **110** · Sessies op /pages/collection (GA4, 28 dagen, mobiel + desktop opgeteld)
- **1** · Sessie op /collections/gripsokken (zelfde periode)
- **220 KB** · Hoverfoto's, tegen 57 KB voor de twee zichtbare sokken
## Acties
- [ ] P1 · Nieuwe shoppagina uit thema 206448394567 overzetten naar homepagethema 206120517959, want dat staat voor 11-12 gepland om live te gaan; niet los publiceren
- [x] P1 · Op livegang: pagina /pages/collection verbergen en 301 naar /collections/gripsokken (pagina staat nu nog gepubliceerd)
- [ ] P1 · hi-shop-2: 1.0-kaart loskoppelen van handle performance-gripsokken vóór de 2.0-URL-wissel, anders toont die kaart prijs en link van de 2.0
- [x] P2 · hi-shop-2 mobiel: productlabel bedekt de bovenkant en het logo van de sok
- [x] P2 · hi-shop-2: hoverfoto's alleen laden op apparaten met hover, en srcset toevoegen
- [ ] P2 · Links en redirects naar /collections/all (blogs, ontdek-jouw-sport, FAQ, 404, /winkel, /winkelwagen) direct naar /collections/gripsokken
- [ ] P2 · Engelse versie: vaste NL-links en NL-teksten in de hi-shop-secties controleren; /en/collections/gripsokken krijgt al bezoek
- [ ] P2 · Besluit: mikt de collectie op "gripsokken" (advies) of het 2.0-product (staat zo in het SEO-pakket)?
## Bevindingen
### Opzet
Google adviseert menu, categorie, product met gewone links. De pagina doet dat: H1, gewone links, CollectionPage-schema, canonical via Shopify. Een 301 is nodig omdat anders twee shoppagina's bestaan.
### Vaste productblokken
hi-shop-2 leest twee vaste handles en gebruikt de collectie niet. Een nieuw product of nieuwe foto verschijnt niet vanzelf. Na de URL-wissel is performance-gripsokken de 2.0.
### Zoekwoord
Het SEO-pakket geeft "gripsokken" aan het 2.0-product en "kies je gripsok" aan de collectie; de nieuwe pagina heeft H1 "Gripsokken". Dat spreekt elkaar tegen. Organisch is het verkeer klein: 7 sessies collectie, 30 op het 1.0-product (90 dagen).
### Meerdere werkthema's
Homepage, 2.0-wissel en shop staan in aparte thema's. Wie er een publiceert zonder samenvoegen, draait de andere terug. Homepagethema 206120517959 (gepland 11-12) heeft gecontroleerd nog de oude collectie-opzet en stuurt het menu naar /pages/collection. Met alleen de 301 erbij komen klanten dan op de oude collectiepagina.
### Collecties/all
/collections/all stuurt door met meta refresh plus noindex, nofollow; links daarheen geven hun waarde niet door.
## Wat niet lukte
Echte laadtijd (PageSpeed) en de HTML van de preview: higrip.nl gaf 429. Oordeel over snelheid komt uit themacode, bestandsgroottes en screenshots. Geen browsertest van knoppen. Sub-agents en Website-QA zijn niet ingezet. Dashboard niet gesynct of gepubliceerd: dit account is geen eigenaar.
## Bronnen
Themabestanden, Shopify Admin, GA4 476032345, https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure
## Aantekeningen
