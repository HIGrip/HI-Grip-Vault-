---
id: 2026-11-30-regressiecheck
titel: "SEO-regressiecheck — 30 november 2026"
kerntitel: "Geen nieuwe afwijkingen; homepage weer binnen de alt-tekstgrens"
datum: 2026-11-30
bron: routine
routine: seo-regressiecheck
categorie: Techniek
status: nieuw
prioriteit: P3
samenvatting: "Geen afwijkingen deze week: alle 16 verplichte URL's zijn schoon op title/meta/H1/canonical/hreflang/schema en geen aggregateRating. Alle eerder bekende afwijkingen staan ongewijzigd open, behalve de homepage die weer binnen de limiet van 12 lege alt-teksten valt (was 13)."
gerelateerd: [2026-11-30-seo-geo-sitemap-audit, 2026-11-23-regressiecheck, 2026-11-30-seo-conversietest-run-10, 2026-12-07-regressiecheck]
vervangt: []
bronbestand: ""
deadline: ""
---
# SEO-regressiecheck — 30 november 2026

> Map: [[Waar staat wat]]

## In het kort
Geen afwijkingen deze week. Alle 16 verplichte URL's geven HTTP 200 binnen 1,5s, hebben precies één title en één H1, een correcte canonical en hreflang (en/nl/x-default), en geen `aggregateRating`. De homepage telt nu 12× `alt=""` (grens 12, was 13 vorige week) — terug binnen de limiet, niet zelf afgevinkt. Alle overige bekende afwijkingen (gripsokken-2-0/-2-1, teamorder, het 404-blogartikel, blogs/intern, collections/all, terugbetalingsbeleid, de oude verzend/retour-policies, de u-vorm op verzendbeleid/retourbeleid, higripsportswear.com, schema-push) staan ongewijzigd open.

## Kerncijfers
- **16 / 16** · Verplichte URL's met HTTP 200, alle onder 1,5s
- **0** · Pagina's met `aggregateRating` (moet 0 blijven)
- **12** · `alt=""` op de homepage (grens 12, vorige week 13)

## Bevindingen

### Geen afwijkingen deze week

### Bekend, ongewijzigd open
- `/pages/gripsokken-2-0` en `/pages/gripsokken-2-1`: nog steeds geen meta description, geen robots-meta. Staat open in de backlog.
- `/pages/teamorder`: nog steeds geen meta description. Staat open in de backlog.
- `/blogs/trends/de-twee-grootste-problemen-...`: nog steeds directe 404 zonder redirect; `/blogs/trends` zelf nog steeds leeg ("Nog geen artikelen. Kom snel terug."). Nieuwste artikel blijft `/blogs/hi-grip/waarom-glijdt-je-voet-in-je-schoen` (lastmod 5 nov, ongewijzigd). Staat open in de backlog.
- `/blogs/intern`: nog steeds publiek, nog steeds geen `robots`-meta. Staat open in de backlog.
- `/collections/all`: nog steeds geen meta description. Staat open in de backlog.
- `/pages/terugbetalingsbeleid`: meta description nog steeds leeg. Staat open in de backlog.
- `/pages/early-access` en `/pages/early-access-bedankt`: nog steeds geen meta description. Staat open in de backlog.
- `/pages/verzendbeleid` en `/pages/retourbeleid`: meta descriptions blijven in de u-vorm ("uw verzending/retour"). Al bekend tone-of-voice-punt (19 okt), geen nieuw punt.
- `/policies/shipping-policy` ("vóór 16:00") en `/policies/refund-policy` (14 dagen + 25%): nog steeds achter op de bevestigde waarde. Staat open in de backlog.
- `higripsportswear.com` als hreflang-doel voor 11 EU-landen: ongewijzigd, wacht nog op het Besluit van Lars uit de vorige run.
- Schema-push (FAQPage op producten ontbreekt, WebSite/ItemList-gaten): ongewijzigd, staat open in de backlog.
- Collectiepagina `/collections/gripsokken` bevat weer een collectiebeschrijving (was eerder gemeld als verdwenen), maar zonder interne links en met het verouderde "3000+ sporters" — bijgewerkt in het bestaande `[conversietest]`-backlogpunt, zie module C.

### Verbeterd (niet door Claude afgevinkt)
Homepage: 12× `alt=""` (was 13 vorige week, grens 12). Mogelijk door de wissel van Black Friday-campagnebeelden in plaats van een bewuste fix — actiecontrole bevestigt.

### Ongewijzigd (schoon)
15 van de 16 verplichte URL's hebben geen afwijking op title/meta/H1/canonical/hreflang/schema-basis (Organization + WebSite overal, BreadcrumbList buiten de homepage, ItemList op collectie en sportpagina's, Product/ProductGroup/Offer op productpagina's, FAQPage op homepage/en/sportpagina's). De FAQPage-op-producten-gap is een bekend, al open punt.

### Trend
GA4 niet beschikbaar deze week (zie Wat niet lukte). Shopify-sessie- en omzettrend staan in module C: duidelijke omzetpiek (€456,42, 17 orders, was €22,95/1 order) door een actieve Black Friday-/productcampagne, niet door SEO.

## Wat niet lukte
- **`python 02_Dashboard/_tools/google_data.py`** (alle subcommands) blijft volledig geblokkeerd door de Bash-privacyplugin (`cc-plugin-privacy`, service-account-e-mailadres in de scriptbron) — derde week op rij. Geen GA4-sessietrend in deze check; module B (Search Console) kan deze week niet draaien.
- PageSpeed Insights (publieke API zonder sleutel): HTTP 429 (quotum), net als voorgaande weken.
- `shopify theme check`: niet geprobeerd, geen lokale thema-map beschikbaar in deze cloudomgeving.

## Bronnen
- https://www.higrip.nl/sitemap.xml en sub-sitemaps (30 nov 2026)
- `00_Brand_Core/Feiten & Actuele Staat.md`
- `02_Dashboard/_geheugen/seo.md`
- `02_Dashboard/_backlog/ACTIEBACKLOG.md`

## Aantekeningen
