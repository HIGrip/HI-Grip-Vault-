---
titel: "Checklist samenvoegen 2.0 zwart en wit tot één product (stap 1)"
datum: 2026-12-08
status: concept, niets live, uitvoering door een mens in Shopify Admin
vervolg: "Stappenplan URL-wissel 2.0 (30-11-2026)"
---
# Checklist samenvoegen 2.0 zwart en wit tot één product (stap 1)

Concept. Niets hiervan is gedaan. Alles in Shopify Admin doet een mens (Lars of Timo). Geen agent wijzigt producten, prijzen, voorraad of redirects. Variant-ID's, voorraad en barcodes in dit bestand staan er bewust niet in: noteer ze zelf bij stap A (onbekend = **[HÏ GRIP]**).

**Wat dit is.** Stap 1 zet `performance-gripsokken-2-0-zwart` en `performance-gripsokken-2-0-wit` samen in één product met opties Kleur en Maat, handle `performance-gripsokken-2-0`. Stap 2 (later, besluit Lars 7-12) is de volledige URL-wissel naar `/products/performance-gripsokken`, zie het blok onderaan en [[Stappenplan URL-wissel 2.0 (30-11-2026)]] en [[SEO-blauwdruk productpagina's 1.0 en 2.0 (01-12-2026)]].

**Eerlijk over het SEO-risico.** Als stap 2 komt, verhuist de 2.0 twee keer: `-2-0-zwart` naar `-2-0`, en later `-2-0` naar `performance-gripsokken`. Elke verhuizing kost even zoekkracht en Google heeft tijd nodig om te herindexeren. Het risico is klein omdat de 2.0-URL's nu weinig verkeer hebben (de kracht zit op `hi-grip-gripsokken-1`, zie [[2026-11-30-seo-url-wissel-1-0-naar-2-0]]), maar het is er. Het echte gevaar is een keten (A naar B naar C): Google volgt maar een beperkt aantal stappen en elke schakel verliest tempo. Bij stap 2 worden daarom alle oude redirects opnieuw geschreven met het eindpunt als doel, zodat elke oude URL in één stap landt (zie het blok "Stap 2 later").

## A. Voorbereiding (geen klantimpact)

Noteer in een eigen notitie of sheet (niet in de vault als het klantdata raakt; hier zijn het alleen productgegevens):

- [ ] Per product (zwart en wit), per maat (35-38, 39-42, 43-47): **variant-ID**, **SKU**, **barcode (EAN)** en **voorraad**. Verwachting uit [[Performance Grip Socks 2.0]]: SKU's PGSZ201/202/203 (zwart) en PGSW201/202/203 (wit); EAN's zwart 9110024809242 / ...259 / ...266 en wit 9110024809211 / ...228 / ...235. Controleer of Shopify dit ook zo heeft, noteer afwijkingen.
- [ ] Voorraad: die was eerder negatief. Noteer de actuele voorraad per variant en zet in het nieuwe product de echte telling, niet een negatief getal.
- [ ] Prijzen per variant en compare-at-prijs vastleggen (nu 1-pack €17,95 per variant, packs via Section Store).
- [ ] Template van beide producten noteren (moet gelijk blijven aan nu).
- [ ] Inventariseer wat de oude variant-ID's of handles gebruikt:
  - **Section Store**: bundels (1/3/5-pack 2.0) per product. Werkt de bundel op product-ID of variant-ID? Noteer ze, ze moeten op het nieuwe product opnieuw gekoppeld worden.
  - **Verdubbel-actie** (`gratis-actiepaar-performance-gripsokken`) en de koppeling in `settings_data`.
  - **Teamorder / Teamlink** (`/pages/teamorder`) en kortingscodes TEAM-staffel: verwijzen ze naar de oude producten?
  - **Meta-catalogus en Merchant Center**: producten, variant-ID's, `item_group_id`.
  - **Live ads** met landings-URL op `-2-0-zwart` of `-2-0-wit` (vraag de Ads Agent of Meta Ads Manager om een lijst). Noteer ad-naam en URL.
  - Interne links in het thema en in blogs/pagina's naar `-2-0-zwart`/`-2-0-wit` (de Website Agent levert de lijst uit het werkthema; blogs in Admin zelf nalopen).
- [ ] Nulmeting Search Console, 28 dagen: `-2-0-zwart`, `-2-0-wit`, `performance-grip-socks-2-0-zwart` en de `/en/`-versies.
- [ ] Controleer met `curl -sI` wat deze URL's nu doen (uitkomst op 8-12 staat onderaan in "Meting op 8-12").
- [ ] Controleer dat de handle `performance-gripsokken-2-0` vrij is. Is hij bezet, dan maakt Shopify er `-1` achter: stop dan en meld het.

## B. Nieuw product (concept)

- [ ] Product maken in status **Concept** met opties **Kleur** (Zwart, Wit) en **Maat** (35-38, 39-42, 43-47). Optienamen precies "Kleur" en "Maat" (de schemacode vindt ze op naam).
- [ ] Titel en beschrijving gelijk aan de huidige 2.0-pagina. Geen titel- of metawijziging bij deze stap.
- [ ] Handle: `performance-gripsokken-2-0`.
- [ ] Prijzen per variant gelijk aan nu (uit A).
- [ ] Per variant: **SKU** en **barcode** (EAN uit A). De schema-code zet SKU en GTIN per variant in de JSON-LD alleen als ze hier staan.
- [ ] Voorraad per variant overzetten (uit A, gemeten, niet negatief).
- [ ] Media: alle foto's van beide producten, per kleur gekoppeld aan de varianten van die kleur (Admin: variant openen, media kiezen). Alt-teksten met model en kleur ("Performance Gripsokken 2.0 zwart ...").
- [ ] Thematemplate gelijk aan nu (de huidige 2.0-template).
- [ ] Verkoopkanalen en collecties gelijk aan nu.
- [ ] **Themastap vóór het publiceren:** nieuw product-ID en bundel-ID toevoegen aan `snippets/hi-pack-data.liquid` (Design Agent, in het werkthema; `wissel.py --pack-id/--pack-regel`). Het snippet kent nu alleen drie vaste product-ID's (regel 7 tot 9). Zonder regel voor het nieuwe product toont het koopblok €0,00. Dit gaat samen met de kleurwissel-bouw live.
- [ ] **Alle themalinks naar het ene product** (besluit Lars 8-12: elke link naar zwart of wit gaat naar de 2.0-URL): `wissel.py <thema-map> --nieuw performance-gripsokken-2-0 --alles --zwart-id <ID> --wit-id <ID>`, eerst als dry-run, dan met `--uitvoeren`. Dit dekt ook de homepage-funnel, footer, kleurknoppen en A/B-pagina's.
- [ ] **Verdubbel-actie blijft uit** tot de koppeling per kleur is opgelost: na het omzetten wijzen `betaald_2` en `betaald_3` naar hetzelfde product, terwijl `gratis_2`/`gratis_3` nog het zwarte en het witte gratis paar zijn. Eerst bepalen hoe één betaald product naar het juiste gratis paar per kleur wijst (Design Agent / app), dan pas activeren. Stand 8-12 (Lars): de gratis-actiepaar-producten staan offline, dus nu geen klantimpact; dit punt geldt pas als de actie terugkomt.
- [ ] Voorbeeld bekijken in het werkthema. De kleurwissel op de pagina (hi-pdp) bouwt de Design Agent; zonder die bouw laadt het werkthema nog twee producten. Publiceer pas als die bouw in het thema staat dat live staat of tegelijk live gaat. [HÏ GRIP]: bevestig met Design Agent wanneer dat zo ver is.
- [ ] **Publiceren** van het nieuwe product en meteen **archiveren** van `-2-0-zwart` en `-2-0-wit` (Shopify stuurt een redirect alleen uit bij een 404 of bij handle-wijziging, dus archiveren is nodig voor de redirects in C). Doe B en C achter elkaar in één rustig moment.

## C. Redirects in één stap (Online Store, Navigatie, URL-omleidingen)

Allemaal direct naar het eindpunt, geen schakels. Voor een kleur gebruik je alleen de vorm `?variant=<ID>` (alleen die vorm pakt ook de server op via `product.selected_variant`). Vul de variant-ID's van het nieuwe product in (staan in Admin in de URL van de variant).

| Van | Naar |
|---|---|
| `/products/performance-gripsokken-2-0-zwart` | `/products/performance-gripsokken-2-0?variant=<zwart-ID>` |
| `/products/performance-gripsokken-2-0-wit` | `/products/performance-gripsokken-2-0?variant=<wit-ID>` |
| `/products/performance-grip-socks-2-0-zwart` | `/products/performance-gripsokken-2-0` |
| `/products/performance-grip-socks-2-0-wit` | `/products/performance-gripsokken-2-0` |
| `/products/performance-grip-socks-2-0-wit-1` | `/products/performance-gripsokken-2-0` |

Let op:
- Eerst controleren wat deze oude URL's nu doen (zie "Meting op 8-12"). `performance-grip-socks-2-0-wit-1` stuurt nu door naar `performance-grip-socks-2-0-wit` en dan verder. Beide staan daarom als eigen rij in de tabel, zodat er geen keten overblijft.
- Shopify zet bij de `/en/`-markt het pad `/en/products/...` voor dezelfde handle. Controleer na het aanmaken of `/en/products/performance-gripsokken-2-0-zwart` en `-wit` ook doorsturen. Zo niet, voeg `/en/`-redirects toe (Admin accepteert dat pad als "Van").
- Geen redirect-vinkje bij een handle-wijziging gebruiken waar dat een keten zou maken. Eén URL, één redirect.

## D. Direct testen

- [ ] `curl -sI` op elke oude URL uit C (ook `/en/`): precies **één 301** naar de nieuwe URL, daarna **200**. Geen tweede 301.
- [ ] Nieuwe pagina: kleurkeuze zwart en wit, URL krijgt `?variant=`, foto's wisselen mee, prijs en voorraad kloppen.
- [ ] Koopblok toont de juiste prijs (niet €0,00): controle van de `hi-pack-data`-regel voor het nieuwe product-ID en bundel-ID.
- [ ] Add-to-cart en **checkout per kleur en per maat** (testorder, zonder echte betaling).
- [ ] **Bundels** (1/3/5-pack, Section Store): prijs 3-pack €44,95 en 5-pack €69,95 met gratis verzending blijven kloppen, ook bij gemengde kleuren.
- [ ] Verdubbel-actie, Teamorder en Teamlink nog werkend.
- [ ] Bekijk de JSON-LD op de nieuwe pagina (paginabron, zoek `ProductGroup`): `variesBy` bevat color en size, 6 varianten, elke variant met `sku`, `gtin`, `color`, `size`, `offers.url` met `?variant=`. Valideer in de Rich Results Test. Geen `aggregateRating`.
- [ ] Zowel nl als `/en/`.

## E. Nazorg

- [ ] Bundels opnieuw koppelen als ze niet automatisch meegingen (Section Store).
- [ ] Meta-catalogus en Merchant Center: nieuwe producten en variant-ID's, GTIN per variant, `item_group_id`. Oude items laten verlopen.
- [ ] Live ads: landings-URL's vervangen door de nieuwe URL (met `?variant=` per kleur). Dat doet de mens in Ads Manager; de Ads Agent adviseert alleen.
- [ ] Interne links in blogs en pagina's die nog naar `-zwart`/`-wit` wijzen vervangen door de nieuwe URL (redirect is vangnet, geen eindoplossing).
- [ ] Search Console: URL-inspectie en indexering aanvragen voor `/products/performance-gripsokken-2-0`; sitemap controleren op de nieuwe en de verdwenen URL's.
- [ ] [[Feiten & Actuele Staat]] bijwerken (handle, varianten). Alleen Operations of Lars wijzigt Brand Core, dus meld dit als actie.
- [ ] Na 2 en 4 weken meten tegen de nulmeting.

## Stap 2 later (volledige URL-wissel)

Volgens het besluit van Lars (7-12) en [[SEO-blauwdruk productpagina's 1.0 en 2.0 (01-12-2026)]]: 2.0 krijgt `/products/performance-gripsokken`, 1.0 gaat naar `-1-0`. Uitvoering volgt [[Stappenplan URL-wissel 2.0 (30-11-2026)]] fase 3. Wat dan anders is dan nu:

- Het product heet dan al `performance-gripsokken-2-0`. Handle wijzigen naar `performance-gripsokken` **zonder** het redirectvinkje (de oude handle `-2-0` krijgt zelf een redirect in de volgende regel).
- **Alle redirects uit C worden herschreven** zodat ze direct naar `/products/performance-gripsokken` gaan (de kleur-URL's met `?variant=<ID>`, de varianten blijven hetzelfde ID houden omdat het product hetzelfde blijft):
  - `-2-0-zwart` naar `/products/performance-gripsokken?variant=<zwart-ID>`
  - `-2-0-wit` naar `/products/performance-gripsokken?variant=<wit-ID>`
  - `performance-grip-socks-2-0-zwart` en `-wit-1` naar `/products/performance-gripsokken`
  - nieuw: `-2-0` naar `/products/performance-gripsokken`
  - plus de bestaande 1.0-redirects uit het stappenplan (`hi-grip-gripsokken-1`, `hi-grip-gripsokken`).
- Daarna per oude URL `curl -sI` doen: exact één 301, geen keten. Controleer ook `/en/`.
- Voor stap 2 de nulmeting opnieuw nemen en 2 weken na stap 1 beginnen als dat kan, zodat Google stap 1 heeft verwerkt voordat de tweede verhuizing komt.
- Interne links, feeds en ads dan direct op de eindpunt-URL zetten, niet op `-2-0`.

## Meting op 8-12-2026 (oude URL's, `curl`)

De live site gaf voor de meeste verzoeken `429 Too Many Requests` (rate limit van Shopify op herhaalde verzoeken). Alleen wat bevestigd is:

| URL | Uitkomst |
|---|---|
| `/products/performance-gripsokken-2-0-zwart` | 200 (geen redirect) |
| `/products/performance-grip-socks-2-0-wit-1` | 301 naar `/products/performance-grip-socks-2-0-wit` (daarna niet verder gemeten) |
| `/products/performance-gripsokken-2-0-wit`, `performance-grip-socks-2-0-zwart`, `performance-grip-socks-2-0-wit`, `performance-gripsokken-2-0` en alle `/en/`-varianten | **niet gemeten** (429) |

Herhaal de meting op een rustig moment voor je de redirects maakt.

> Map: [[06 Website Agent — Index]]
