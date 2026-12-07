---
id: 2026-12-07-bing-webmaster-meting
titel: "Bing Webmaster: tweede meting na de nulmeting van september"
kerntitel: "Copilot citeert higrip.nl 404 keer in drie maanden, bijna altijd de homepage"
datum: 2026-12-07
bron: los
routine: ""
categorie: SEO
status: nieuw
prioriteit: P2
samenvatting: "Copilot citeerde higrip.nl in drie maanden 404 keer. Op de zoekvraag gripsokken heeft HÏ Grip 18,5% van alle citaties, maar 349 van de 404 citaties gaan naar de homepage en maar 13 naar de productpagina. Het Bing-zoekverkeer ligt per dag ongeveer vier keer hoger dan in de nulmeting, Bing ziet nu 3 verwijzende domeinen en IndexNow blijkt al via Shopify te lopen, maar alleen voor productpagina's."
gerelateerd: [2026-11-30-seo-geo-sitemap-audit, 2026-11-30-seo-url-wissel-1-0-naar-2-0, 2026-12-07-backlinks-merchant]
vervangt: []
bronbestand: "https://www.bing.com/webmasters/aiperformance?siteUrl=https://www.higrip.nl/"
deadline: ""
---
# Bing Webmaster: tweede meting na de nulmeting van september

> Map: [[Waar staat wat]]

## In het kort

Dit is de tweede meting na de nulmeting van 28-9-2026 in [[Bing Webmaster Tools — GEO-aanvulling]]. De periode is 7-9 t/m 5-12-2026 (de standaard "3 M" in Bing Webmaster). De gegevens zijn in Chrome uit het dashboard gelezen, omdat de API-key niet op deze Mac staat.

Wat nieuw is: Bing heeft een rapport **AI Performance** (bèta). Het laat zien hoe vaak Copilot en partners higrip.nl als bron noemen. Dat is precies de GEO-meting die in september nog ontbrak.

## Kerncijfers

- **404** · Citaties in Copilot en partners (7-9 t/m 5-12)
- **18,54%** · Citatieaandeel op de zoekvraag "gripsokken" (241 citaties)
- **9,5** · Bing-vertoningen per dag · was 2,3 (nulmeting)
- **3** · Verwijzende domeinen volgens Bing · was 0

## Acties

- [ ] P2 · Productpagina /products/performance-gripsokken laten citeren door Copilot: duidelijke antwoordzinnen (wat zijn gripsokken, meetbare grip, maten) bovenaan de pagina, want nu krijgt de homepage 349 van de 404 citaties en de productpagina maar 13
- [ ] P2 · Na de URL-wissel de nieuwe en de doorverwezen product-URL's handmatig indienen via URL Submission in Bing Webmaster, omdat IndexNow via Shopify alleen nieuwe of gewijzigde producten meldt
- [ ] P3 · Bing AI Performance (citaties en citatieaandeel op "gripsokken") maandelijks meenemen in de GEO-meting naast GA4

## Bevindingen

### 1. Copilot citeert HÏ Grip al flink, op de zoekvraag "gripsokken"
- 404 citaties in drie maanden, gemiddeld 1 geciteerde pagina per dag met citaties. De eerste citaties verschenen in de tweede week van september. Vanaf begin oktober zijn er bijna elke week citaties.
- Twee zoekvragen waarvoor Copilot higrip.nl gebruikt (Grounding Queries):
  - **gripsokken**: 241 citaties, 18,54% citatieaandeel (Bing labelt de intent als informatief).
  - **high grip**: 11 citaties, 47,83% citatieaandeel.
- Bing meldt zelf dat het een steekproef is en dat de cijfers nog kunnen veranderen.

### 2. Bijna alle citaties gaan naar de homepage
| Pagina | Citaties |
|---|---|
| / (homepage) | 349 |
| /products/performance-gripsokken | 13 |
| /blogs/hi-grip/wat-zijn-gripsokken | 12 |
| /blogs/hi-grip/welke-maat-gripsokken (zonder www) | 10 |
| /blogs/hi-grip/hoe-zorg-ik-voor-mijn-gripsokken | 5 |
| /en/blogs/hi-grip/de-wetenschap-achter-gripsokken | 4 |
| /blogs/trends/waarom-gripsokken-verplicht-zijn-bij-pilates | 4 |
| overige 5 pagina's | 1 à 2 |

De productpagina en de uitlegblogs worden weinig geciteerd. Een citatie naar de productpagina brengt een lezer direct bij de koopknop; een citatie naar de homepage kost een extra klik.

### 3. Het Bing-zoekverkeer groeit
- 859 vertoningen en 42 klikken (CTR 4,89%) in 90 dagen, tegen 502 vertoningen en 19 klikken in ruim zeven maanden bij de nulmeting. Per dag zijn dat ongeveer vier keer zoveel vertoningen. Let op: de periodes overlappen van 7-9 t/m 25-9.
- 142 unieke zoektermen (was 104).
- Top: higrip 142 vertoningen / 19 klikken (positie 5,1), **grip sokken 119 / 2 (positie 4,0, was 40 vertoningen)**, high grip 32 / 5, higrip socks 7.
- "grip sokken" staat op positie 4 maar krijgt maar 1,7% CTR. De zoekterm groeit, de klikken blijven achter.
- Merkvarianten met tikfouten blijven vaak voorkomen (hi grib, himgrip, higripp, high gripz, hicrip).
- Opvallende zoekterm: "hï grip sokken 1,17 0,60 95% grip wetenschappelijk" (6 vertoningen). Iemand zoekt op de wrijvingscijfers. De claims worden dus opgezocht.
- Pagina's: homepage 347 vertoningen / 36 klikken; productpagina 23 / 2; over-ons 14; wat-zijn-gripsokken 9. Er zijn ook /en/-pagina's met vertoningen.

### 4. Backlinks: van 0 naar 3 verwijzende domeinen
cbinsights.com, findglocal.com en klantenervaringen.com, met elk 1 link. Het zijn bedrijvengidsen en reviewverzamelaars met weinig autoriteit. De backlinkactie zelf staat al in de backlog (vergelijkingslijstjes, zie [[2026-12-07-backlinks-merchant]]).

### 5. IndexNow staat al aan via Shopify, maar alleen voor producten
De kennisnotitie zei "IndexNow nog niet ingesteld". Dat klopt niet: Shopify meldt nieuwe en gewijzigde productpagina's automatisch via IndexNow (19 URL's sinds september, laatste op 23-11: gratis-actiepaar-performance-gripsokken-2-0-zwart). Blogs en pagina's staan er niet tussen. Bij de gemelde URL's zitten ook dubbele productversies (performance-grip-socks-2-0-wit-1, hi-grip-gripsokken-1). Dat sluit aan op de URL-wissel in [[2026-11-30-seo-url-wissel-1-0-naar-2-0]]. Een eigen IndexNow-key is dus niet meer nodig voor producten. Voor blogs blijft handmatig indienen via URL Submission een optie.

## Wat niet lukte

De Bing-API-key staat niet op deze Mac (geen _prive/API-keys.md en geen ~/.config/claude-seo). De meting is daarom met de hand gedaan in het Bing Webmaster-dashboard via Chrome. Crawlfouten, Site Scan en Recommendations zijn niet bekeken.

## Bronnen

- Bing Webmaster Tools, Search Performance, AI Performance, Backlinks en IndexNow voor https://www.higrip.nl/, gelezen op 7-12-2026
- Nulmeting: [[Bing Webmaster Tools — GEO-aanvulling]]

## Aantekeningen
