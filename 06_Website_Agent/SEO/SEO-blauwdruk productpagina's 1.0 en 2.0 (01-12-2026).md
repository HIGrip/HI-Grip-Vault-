---
titel: "SEO-blauwdruk productpagina's 1.0 en 2.0"
datum: 2026-12-01
status: concept, niets live
vervangt: "Stappenplan URL-wissel 2.0 (30-11-2026)"
onderzoek: 2026-12-01-seo-blauwdruk-productpaginas
---
# SEO-blauwdruk productpagina's 1.0 en 2.0

Concept. Niets staat live. Handles, redirects, varianten en prijzen wijzigt een mens in Shopify; themacode alleen in het werkthema (eerst `shopify theme list`). Dit document vervangt de volgorde in [[Stappenplan URL-wissel 2.0 (30-11-2026)]]; de controlelijsten daar (thema-verwijzingen, redirects, nazorg) blijven geldig.

## 1. De vijf principes (wat de beste partijen doen)

| # | Principe | Bron | Wat het voor ons betekent |
|---|---|---|---|
| 1 | **Stabiele URL voor het huidige model, versie-URL voor het vorige model** | John Mueller (Google), 12-11-2024 en eerder het "FooBarPhone"-voorbeeld | `/products/performance-gripsokken` = altijd het nieuwste model. 1.0 naar `/products/performance-gripsokken-1-0`. Bij een 3.0 later verandert er niets aan de hoofd-URL. |
| 2 | **Het vorige model wordt niet naar het nieuwe gecanonicaliseerd** | Mueller: oudere versies houden hun eigen URL | 1.0 krijgt een eigen canonical en eigen, unieke content. Pas na uitverkoop een 301. |
| 3 | **Eén pagina voor alle kleuren, elke kleur met een eigen URL die de pagina voorselecteert** | Google Search Central, product variants (single-page) | 2.0 wordt één product met opties Kleur en Maat. `?variant=` toont direct de juiste foto, prijs en voorraad. Canonical = de basis-URL. |
| 4 | **Elk woord heeft precies één doelpagina (keyword mapping)** | Standaard bij e-commerce-bureaus tegen kannibalisatie | 2.0 claimt "gripsokken"; 1.0 claimt "gripsokken 1.0" en de kleine maat (34); de vergelijkpagina claimt "verschil"; de collectie wordt later de hub. |
| 5 | **Uitverkocht model: geen "uitverkocht"-pagina laten hangen, maar 301 naar de opvolger** | Conductor, Portent e.a. (consensus, niet Google zelf) | Zodra 1.0 echt op is: direct archiveren + 301 naar 2.0. Geen weken met een lege pagina (soft-404-risico). |

**Kanttekening op principe 1:** Mueller geeft ook aan dat het wijzigen van URL's risico geeft. Bij ons is het risico klein: de huidige `performance-gripsokken` is niet eens geïndexeerd; de kracht zit op `hi-grip-gripsokken-1`, en die stuurt na de wissel in één stap naar 2.0.

**Zoekresultaten "gripsokken":** daar ranken vooral categoriepagina's (bol, Decathlon, Voetbaldirect, Befit) en vergelijkingsgidsen. De productpagina van 2.0 kan de positie nu houden, maar op de lange termijn hoort het hoofdwoord bij de collectie `/collections/gripsokken`. Zie het SEO-plan van 16-11 (optie B nu, A na tractie).

## 2. De structuur in één oogopslag

| Pagina | URL | Hoofdzoekwoord | Ondersteunend |
|---|---|---|---|
| 2.0 | `/products/performance-gripsokken` | gripsokken | grip sokken, sportsokken met grip, gripsokken zwart/wit, gripsokken voetbal/padel (via sportpagina's) |
| 2.0 per kleur | `…?variant=<id>` | geen eigen doel (canonical naar de basis) | zwarte gripsokken, witte gripsokken via alt-tekst en kleurnaam |
| 1.0 | `/products/performance-gripsokken-1-0` | gripsokken 1.0 | gripsokken maat 34, het originele model |
| Vergelijken | `/pages/gripsokken-vergelijken` | verschil gripsokken 1.0 en 2.0 | welke gripsokken kiezen |
| Collectie | `/collections/gripsokken` | (op termijn) gripsokken kopen | alle modellen, keuzehulp, FAQ |
| EN | `/en/products/performance-gripsokken` | grip socks | volgt dezelfde wissel |

## 3. Logische productpagina's: de modelkiezer

Zoals Apple en On het doen: bovenaan de koopkolom, boven de kleurkeuze, een keuze tussen modellen.

```
Model   [ 2.0  ]  [ 1.0 ]        ← echte links (<a href>), dus crawlbaar
Kleur   ● Zwart  ○ Wit          ← wisselt de variant, URL krijgt ?variant=
Maat    35–38 · 39–42 · 43–47
```

- **Model = andere pagina** (link naar de andere URL). **Kleur en maat = varianten op dezelfde pagina.** Dat is de regel die alles logisch houdt, ook voor nieuwe kleuren of een 3.0.
- Op 1.0 staat bij de modelkiezer een korte regel: "Nieuw model: 2.0 met [kernverschil]". Op 2.0: "Zoek je maat 34? Kies 1.0." Feitelijk en kort, zonder gedachtestreepjes.
- De kleurwissel werkt de URL bij met `history.replaceState` (`?variant=<id>`), zodat delen, terugknop en advertenties naar de juiste kleur gaan.
- Breadcrumb zichtbaar en in schema: Home › Gripsokken › Performance Gripsokken 2.0 (of 1.0).

## 4. Technische specificatie per pagina

### 2.0 (`/products/performance-gripsokken`)
- **Shopify:** één product, opties `Kleur` (Zwart, Wit) en `Maat`. Elke variant eigen GTIN uit de EAN-lijst en eigen SKU. Kleurfoto's gekoppeld aan de varianten.
- **Canonical:** basis-URL zonder `?variant` (Shopify standaard).
- **Schema (`hi-product-schema`):**
  - `variesBy`: `["https://schema.org/color", "https://schema.org/size"]` (nu alleen size).
  - `color` per variant uit de optie Kleur, niet uit het productmetaveld (dat geeft nu één waarde voor het hele product).
  - `size` per variant uit de optie Maat, niet uit `variant.title` (die wordt "Zwart / 39-42").
  - `url` op de ProductGroup = basis-URL; per variant `url` met `?variant=` (staat al goed).
  - Geen `aggregateRating` (geen echte productreviews).
- **Theme:** `hi-pdp-buy` laadt nu twee producten (`p_zwart`, `p_wit`); ombouwen naar één product met kleuropties. Startkleur uit `?variant=`.
- **Merchant Center:** elke variant eigen `link` met `?variant=`, `item_group_id` = product-ID, kleur en maat als attributen.

### 1.0 (`/products/performance-gripsokken-1-0`)
- **Canonical:** naar zichzelf. Nooit naar 2.0 zolang 1.0 te koop is.
- **Schema:** eigen ProductGroup (variesBy size), eigen GTIN's.
- **Content:** eigen, niet gekopieerd van 2.0. Wat 1.0 uniek maakt: maat 34–39 · 40–46, het prijspunt, het originele model. FAQ: "Wat is het verschil met 2.0?" met link.
- **Na uitverkoop:** archiveren, 301 naar `/products/performance-gripsokken`, links naar 1.0 weghalen, feed bijwerken.

### Overal
- Interne links wijzen altijd direct naar de eind-URL, nooit naar een redirect.
- `/pages/gripsokken-2-0` en `/pages/gripsokken-2-1` (kopieën van de 2.0-pagina, in de sitemap) uit de sitemap halen of doorsturen: ze concurreren met de productpagina.
- Alt-teksten per foto met model en kleur ("Performance Gripsokken 2.0 zwart, zool met grip").
- Bij de wissel de titel **niet** tegelijk ingrijpend herschrijven (lijn SEO-plan 16-11). De titels hieronder gaan 2 tot 4 weken na de wissel live, na de eerste meting.

## 5. Titels en meta-beschrijvingen (concept, live na meting)

Claims alleen volgens het feitenbestand; het 95%-getal mag in de meta alleen met bron, dus hier niet gebruikt.

**2.0, title**
- Variant A (Performance): `Performance Gripsokken 2.0 | Grip voor voetbal, padel & meer | HÏ Grip`
- Variant B (Probleem): `Gripsokken die niet verschuiven | Performance 2.0 | HÏ Grip`
- Aanbeveling: A voor de hoofdpagina (zoekwoord vooraan, breed), B als test via de titeltest in de SEO-routine.

**2.0, meta description**
- Variant A (Performance): `Performance Gripsokken 2.0: grip in je schoen, zodat jij niet meer glijdt. Zwart of wit, maat 35 tot 47. Vandaag besteld, binnen 1 werkdag verzonden.`
- Variant B (Sociaal bewijs): `De gripsokken die spelers van Oranje dragen. Performance 2.0 in zwart of wit, maat 35 tot 47. Gratis verzending vanaf €35.`
- Aanbeveling: B zodra "Gedragen door spelers van Oranje" in het feitenbestand definitief is (staat er sinds 27-11); anders A.

**1.0, title**
- Variant A (Identiteit): `Performance Gripsokken 1.0 | Het originele model | HÏ Grip`
- Variant B (Probleem): `Gripsokken in maat 34 | Performance 1.0 | HÏ Grip`
- Aanbeveling: A als hoofdtitel; B alleen als Search Console laat zien dat "maat 34"-zoekopdrachten 1.0 vinden.

**1.0, meta description**
- Variant A (Performance): `Het originele model Performance Gripsokken in maat 34 tot 46. Grip in je schoen voor voetbal en elke andere sport. Bekijk ook de nieuwe 2.0.`
- Variant B (Urgentie): `Performance Gripsokken 1.0 zolang de voorraad strekt. Maat 34 tot 46, grip voor elke sport. Liever het nieuwste model? Kies 2.0.`
- Aanbeveling: A nu; B in de laatste weken van de voorraad.

Elke kop en meta gaat langs de Website Copy Agent en Website-QA vóór iemand hem live zet.

## 6. Volgorde (vervangt de fases van 30-11)

1. **Nulmeting** (staat in de onderzoeksnotitie van 30-11) en Search Console Links-export.
2. **Werkthema:** modelkiezer, kleurwissel met URL, `hi-pdp-buy` op één product, schema-aanpassingen, alle interne links (lijst in het stappenplan van 30-11). Testen op 375 en 1440.
3. **Shopify Admin (mens, één rustig moment):** 2.0 als één product klaarzetten, 1.0 handle naar `-1-0` (vinkje redirect uit), 2.0 handle naar `performance-gripsokken`, oude 2.0-producten archiveren, redirects in één stap, werkthema live op expliciete opdracht.
4. **Direct testen:** alle oude URL's (één 301), kleur-URL's, `/en/`, checkout, bundels, Verdubbel-actie.
5. **Week 1:** URL-inspectie aanvragen, Merchant- en Meta-feed bijwerken, feitenbestand bijwerken.
6. **Week 2 tot 4:** meten tegen de nulmeting; daarna titels en meta's uit §5 live.
7. **Maand 1 tot 3:** collectie `/collections/gripsokken` uitbouwen als hub (SEO-plan 16-11); 2-4 relevante backlinks naar de 2.0-URL.
8. **1.0 op:** archiveren + 301 naar 2.0.

## 7. Succesmaat

- Na 4 weken: `/products/performance-gripsokken` geïndexeerd als Google-canonical, positie "gripsokken" niet slechter dan 7,0 (nulmeting 6,4).
- Na 3 maanden: positie "gripsokken" 5 of beter, 1.0 vindbaar op "gripsokken 1.0" en "gripsokken maat 34".
- Geen 404's of redirectketens in de crawl.

> Map: [[06 Website Agent — Index]]
