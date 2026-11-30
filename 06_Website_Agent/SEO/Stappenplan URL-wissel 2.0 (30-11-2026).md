---
titel: "Stappenplan URL-wissel: 2.0 krijgt /products/performance-gripsokken"
datum: 2026-11-30
status: concept, niets live
onderzoek: 2026-11-30-seo-url-wissel-1-0-naar-2-0
---
# Stappenplan URL-wissel: 2.0 krijgt /products/performance-gripsokken

Concept. Niets hiervan staat live. Handles, redirects, varianten en prijzen wijzigt een mens in Shopify; themacode alleen in het werkthema (draai eerst `shopify theme list`). Onderbouwing en cijfers: notitie `02_Dashboard/2026-11-30-seo-url-wissel-1-0-naar-2-0.md`.

## Het doel in één zin

2.0 (alle kleuren) staat op de URL zonder versienummer `/products/performance-gripsokken` en erft de zoekkracht van 1.0. 1.0 blijft tot de voorraad op is gewoon te koop op een eigen URL.

## Hoe de wissel werkt

**Wat Google nu ziet.** De kracht van 1.0 zit nog op de oudste URL `/products/hi-grip-gripsokken-1` (positie 6,4 op "gripsokken", circa 17 klikken per 28 dagen). Die stuurt in twee stappen door naar `/products/performance-gripsokken`. Google heeft die eindpagina nog niet eens geïndexeerd.

**Wat er verandert.**

| URL | Nu | Na de wissel |
|---|---|---|
| `/products/performance-gripsokken` | 1.0 | **2.0, zwart en wit** |
| `/products/performance-gripsokken-1-0` | bestaat niet | **1.0** (te koop tot voorraad op) |
| `/products/hi-grip-gripsokken-1` | 301 → 301 → 1.0 | 301 in één stap → 2.0 |
| `/products/hi-grip-gripsokken` | 301 → 1.0 | 301 in één stap → 2.0 |
| `/products/performance-gripsokken-2-0-zwart` | 2.0 zwart | 301 → 2.0 |
| `/products/performance-gripsokken-2-0-wit` | 2.0 wit | 301 → 2.0 met wit gekozen |
| `/products/performance-grip-socks-2-0-zwart` | onbekend, rankt licht | 301 → 2.0 |

**Hoe je 1.0 nog bereikt.** Niet via de oude URL's (die gaan naar 2.0), maar via links: een regel "Liever de 1.0?" op de 2.0-pagina, de collectie `/collections/gripsokken`, de shop-pagina en de vergelijkpagina. Ook alle huidige 1.0-specifieke links in het thema (padel-pagina's, keuzehulp, maattabel, Verdubbel-actie) wijzen naar `-1-0`.

**Als 1.0 op is.** 1.0 archiveren en een 301 `/products/performance-gripsokken-1-0` → `/products/performance-gripsokken`. Shopify voert een redirect alleen uit als de pagina een 404 geeft, dus archiveren is nodig.

## Besluiten vooraf (mens)

1. **Hoe 2.0 op één URL komt.** Advies: **één product met optie Kleur** (zwart, wit; later meer). Dan wisselt de URL vanzelf (`?variant=`), en een nieuwe kleur is alleen een nieuwe variant. Nadeel: de witte varianten krijgen nieuwe variant-ID's (bundel-app, Verdubbel-actie, feeds en ads nalopen).
   Alternatief: de twee producten laten staan, zwart krijgt de handle en de pagina leest `?kleur=wit`. Minder werk nu, maar het witte product blijft een eigen pagina die je niet kunt doorsturen zolang hij te koop is. Niet aangeraden.
2. **Redirectdoel van `hi-grip-gripsokken-1`.** Advies: naar 2.0, want dat is waar de kracht heen moet. Gevolg: wie via Google op "gripsokken" klikt, ziet 2.0 (€17,95) in plaats van 1.0 (€14,95), met een link naar 1.0.
3. **Ads.** Live ads landen op `/products/performance-gripsokken?ad=`. Na de wissel is dat 2.0. Bevestigen met de Ads Agent of dat gewenst is.

## Stappen

### Fase 1 · Voorbereiden (geen klantimpact)

- [ ] Nulmeting vastleggen: Search Console 28 dagen voor `hi-grip-gripsokken-1`, `performance-gripsokken`, `/en/products/performance-gripsokken`, `-2-0-zwart` (cijfers in de notitie).
- [ ] Search Console › Links: externe links naar `hi-grip-gripsokken-1`, `hi-grip-gripsokken` en `performance-gripsokken` exporteren. Lijst van sites om later te vragen hun link te updaten.
- [ ] Live title, meta description, H1 en canonical van 1.0 en 2.0 noteren (in de browser of Shopify Admin; automatisch ophalen lukte niet).
- [ ] Nagaan waar `/products/performance-grip-socks-2-0-zwart` nu heen gaat.
- [ ] In Shopify Admin › Apps: bundel-app (1/3/5-pack 1.0 en 2.0) en Verdubbel-actie (`gratis-actiepaar-performance-gripsokken`) bekijken: werken ze op product-ID of op handle?

### Fase 2 · Werkthema aanpassen (nooit live)

- [ ] `hi-pdp-buy` en `hi-pdp.js`: geschikt maken voor één 2.0-product met kleurvariant (startkleur uit `?variant=`, URL wisselt mee). Schema (`hi-product-schema`) blijft ProductGroup, zonder aggregateRating.
- [ ] Op de 2.0-pagina een link "Liever de 1.0?" naar `/products/performance-gripsokken-1-0`.
- [ ] Alle themaverwijzingen herzien (lijst uit het onderzoek):
  - naar 2.0 laten wijzen: homepage (`index.json`, `hp-02`), footer `hp-13`, `sh-3`, `sh-1` ItemList, `hg-pd-deals`, shop, vergelijken, teamorder, missie/visie, sport-, ad- en ab-pagina's (ook de directe `-wit`-links).
  - naar `-1-0` laten wijzen: padel-snippets (`padel-hero`, `padel-products`, `padel-sticky-cta`, `padel-final-cta`, `padel-product-showcase`, `padel-reviews`), `shop-keuzehulp`, `shop-size-row`, `collection.json`, `product.json`, `page.veelgestelde-vragen.json`, en de Verdubbel-koppeling in `settings_data` (`betaald_1`).
  - blogartikelen (geschiedenis-gripsokken, krachttraining, pilates) in Shopify Admin nalopen.
- [ ] Preview van het werkthema testen op 375 en 1440: kleurwissel, URL, add-to-cart per kleur, bundels, link naar 1.0.

### Fase 3 · De wissel (één rustig moment, alles achter elkaar, mens in Shopify Admin)

- [ ] 2.0 als één product met optie Kleur klaarzetten (concept, nog niet zichtbaar). Prijzen gelijk aan nu.
- [ ] 1.0: handle → `performance-gripsokken-1-0`. Vinkje "redirect maken" **uit** (anders wijst de oude URL naar 1.0).
- [ ] 2.0: handle → `performance-gripsokken`, product actief zetten.
- [ ] Oude 2.0-producten zwart en wit archiveren.
- [ ] Redirects (Online Store › Navigatie › URL-omleidingen), elk in één stap:
  - `hi-grip-gripsokken-1` → `/products/performance-gripsokken`
  - `hi-grip-gripsokken` → `/products/performance-gripsokken`
  - `hi-grip-gripsokken-34-39` → `/products/performance-gripsokken-1-0` (maat 34 bestaat alleen bij 1.0; eerst nagaan wat deze handle nu doet)
  - `performance-gripsokken-2-0-zwart` → `/products/performance-gripsokken?variant=<zwart>`
  - `performance-gripsokken-2-0-wit` → `/products/performance-gripsokken?variant=<wit>`
  - `performance-grip-socks-2-0-zwart` → `/products/performance-gripsokken`
- [ ] Werkthema live zetten (alleen op expliciete opdracht).
- [ ] Direct testen: elke oude URL met `curl -sI` (één 301, daarna 200), ook `/en/`-varianten en higripsportswear.com; kleurwissel; checkout met 1.0 en 2.0; bundels; Verdubbel-actie; een oude 1.0-variantlink (`performance-gripsokken?variant=<1.0-ID>`).

### Fase 4 · Nazorg

- [ ] Search Console: URL-inspectie aanvragen voor `/products/performance-gripsokken` en `-1-0`; sitemap controleren.
- [ ] Merchant Center en Meta-catalogus: nieuwe URL's en variant-ID's, GTIN per variant.
- [ ] Feiten & Actuele Staat bijwerken (handles, varianten).
- [ ] Sites uit de linkexport vragen hun link te updaten (mens verstuurt).
- [ ] Na 2 en 4 weken meten tegen de nulmeting. Pas daarna title en meta description van 2.0 optimaliseren (niet tegelijk met de wissel).
- [ ] Zodra 1.0 op is: archiveren + 301 `-1-0` → `/products/performance-gripsokken`, links naar 1.0 weghalen.

## Wat mee moet naar de 2.0-pagina

De zoektermen waarop 1.0 nu gevonden wordt: gripsokken, grip sokken, sportsokken met grip, lange gripsokken, en voor `/en/` grip socks. De huidige 2.0-pagina (H1 "Performance Gripsokken 2.0", 10 FAQ's) dekt "gripsokken" al. Maat 34 bestaat alleen bij 1.0 (2.0: 35–38 · 39–42 · 43–47); de FAQ "Zijn er gripsokken in maat 34?" moet naar 1.0 verwijzen zolang die er is.

> Map: [[06 Website Agent — Index]]
