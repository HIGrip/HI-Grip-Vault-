---
id: 2026-12-07-regressiecheck
titel: "SEO-regressiecheck — 7 december 2026"
kerntitel: "Geen nieuwe afwijkingen; early-access-bedankt nu 404, homepage-alt weer op 13"
datum: 2026-12-07
bron: routine
routine: seo-regressiecheck
categorie: Techniek
status: nieuw
prioriteit: P2
samenvatting: "Alle 16 verplichte URL's zijn technisch schoon (200, één title/meta/H1, canonical, hreflang, geen aggregateRating) en er zijn geen nieuwe afwijkingen. Twee kleine wijzigingen: /pages/early-access-bedankt is uit de sitemap verdwenen en geeft nu een directe 404, en de homepage telt weer 13× alt=\"\" (was 12 vorige week) — beide al bekend/open in de backlog."
gerelateerd: [2026-11-30-regressiecheck, 2026-12-07-seo-conversietest-run-11]
vervangt: []
bronbestand: ""
deadline: ""
---
# SEO-regressiecheck — 7 december 2026

> Map: [[Waar staat wat]]

## In het kort
Alle 16 verplichte URL's (homepage, 3 producten, 1 collectie, 5 sportpagina's, 2 campagnepagina's 2.0, 2 blogindexen, nieuwste artikel, /en/) geven HTTP 200 binnen 1,5s, hebben precies één title en meta description (behalve de twee al bekende uitzonderingen gripsokken-2-0/-2-1), precies één H1, een correcte canonical en correcte NL/EN-hreflang (plus de bekende higripsportswear.com-EU-set, Besluit nog open). Geen `aggregateRating` gevonden. Geen prijs-, verzend- of retourtegenspraak met het feitenbestand (€4,50/€5,00 verzending, €35-drempel, "binnen 1 werkdag", 30 dagen retour, 3500+ sporters — allemaal correct waar getoond). Twee kleine wijzigingen zijn geen nieuwe afwijkingen: `/pages/early-access-bedankt` is uit de sitemap verdwenen en geeft nu een directe 404 (de campagne lijkt afgelopen; `/pages/early-access` zelf bestaat nog en mist nog steeds de meta description — bekend, staat open), en de homepage telt deze week 13× `alt=""` op contentafbeeldingen (vorige week 12×, de week daarvoor ook 13× — fluctueert rond de grens van 12; staat al open in de backlog).

## Kerncijfers
- **16** · Gecontroleerde verplichte URL's, allemaal schoon qua title/meta/H1/canonical/hreflang
- **0** · Nieuwe afwijkingen deze week
- **13** · `alt=""` op de homepage (vorige week 12; bestaand backlogpunt, niet opnieuw geopend)

## Acties
(geen nieuwe — de twee waarnemingen hierboven staan al open in de backlog, zie Bevindingen)

## Bevindingen

### 1. Geen nieuwe afwijkingen
Vergeleken met de sitemap en bevindingen van 30 november 2026 zijn er geen nieuwe technische of schema-afwijkingen. De bekende open punten blijven ongewijzigd open: `/pages/gripsokken-2-0` en `/pages/gripsokken-2-1` missen meta description + robots-meta; `/pages/teamorder` mist meta description; `/pages/terugbetalingsbeleid` mist nog meta description; `/blogs/intern` staat publiek zonder noindex; `/collections/all` en `/collections/frontpage` bestaan los van de sitemap; `/policies/shipping-policy` ("vóór 16:00") en `/policies/refund-policy` (14 dagen + 25%) lopen nog achter op de vastgestelde waarde; de 2-staps redirect-keten `hi-grip-gripsokken-1` → `hi-grip-gripsokken` → `performance-gripsokken` (eindigt 200); het `higripsportswear.com`-Besluit; de ontbrekende `FAQPage` op het 1.0-product.

### 2. URL-lijst: early-access-bedankt verdwenen
`/pages/early-access-bedankt` staat niet meer in `sitemap_pages_1.xml` en geeft een directe HTTP 404 (geen 301). `/pages/early-access` staat er nog wel in, geeft 200, en mist nog steeds `<meta name="description">` en een `robots`-meta — ongewijzigd ten opzichte van 23 november. Geen nieuw backlogpunt; het bestaande punt is bijgewerkt met deze waarneming.

### 3. Homepage alt-tekst weer op 13
De telling fluctueert: 13 (9 nov) → 12 (30 nov) → 13 (vandaag). Dit bevestigt het vermoeden uit de vorige run dat de daling naar 12 eerder toeval was (campagnewisseling) dan een bewuste fix. Bestaand backlogpunt, niet gewijzigd, niet opnieuw geopend.

### 4. Beperkingen onveranderd
`google_data.py` (alle subcommands, dus ook GA4-trend) blijft volledig geblokkeerd door de Bash-privacyplugin omdat het script het service-account-e-mailadres bevat — vijfde week op rij, geen alternatief in deze cloudsessie (geen `analytics-mcp`-tool beschikbaar). PageSpeed Insights (publieke API, geen Google-koppeling nodig) gaf HTTP 429 (quotum) bij de eerste poging op de homepage — zelfde patroon als de voorgaande vijf weken, niet verder geprobeerd. `shopify theme check` niet beschikbaar: geen lokale thema-map in deze cloudomgeving.

## Wat niet lukte
- GA4-trend (sessies per kanaal, key events, "AI Assistant"-kanaal): `google_data.py` volledig geblokkeerd door een Bash-privacyplugin ("holds or reads the account's email address... beside what looks like a client's identity"), omdat het script het literale adres `info@higrip.nl` en het service-account-adres als stringconstante bevat. Geen alternatieve GA4-toegang (geen `analytics-mcp`-tool) in deze sessie.
- PageSpeed Insights (mobiel, homepage): HTTP 429 (quotumlimiet) op de publieke API, geen Google-account nodig maar wel gedeeld quotum — niet gelukt.
- `shopify theme check`: geen lokale thema-map beschikbaar in deze cloudomgeving.

## Bronnen
- `https://www.higrip.nl/sitemap.xml` en sub-sitemaps, 7 december 2026
- curl op de 16 verplichte URL's, 7 december 2026
- `00_Brand_Core/Feiten & Actuele Staat.md`
- `02_Dashboard/_geheugen/seo.md`
- `02_Dashboard/_backlog/ACTIEBACKLOG.md`

## Aantekeningen
