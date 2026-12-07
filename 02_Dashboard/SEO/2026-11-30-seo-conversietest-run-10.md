---
id: 2026-11-30-seo-conversietest-run-10
titel: "SEO- en conversietest — RUN 10 (30 november 2026)"
kerntitel: "Omzet herstelt sterk (Black Friday); collectiebeschrijving en 2.0-voorraad blijven kapot"
datum: 2026-11-30
bron: routine
routine: seo-conversietest
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "Shopify Analytics bevestigt een forse omzetpiek (€456,42, 17 orders, was €22,95/1 order) door een actieve Black Friday-/productcampagne — niet door SEO. Auditblok B (producten en collecties) bevestigt dat de collectiebeschrijving terug is maar nog de oude, linkloze versie met verouderde '3000+ sporters' toont, en dat de negatieve 2.0-voorraad verder is opgelopen."
gerelateerd: [2026-11-23-seo-conversietest-run-9, 2026-11-30-regressiecheck, 2026-12-07-seo-conversietest-run-11]
vervangt: []
bronbestand: ""
deadline: ""
---
# SEO- en conversietest — RUN 10 (30 november 2026)

> Map: [[Waar staat wat]]

## In het kort
Shopify Analytics breekt het patroon van vier omzetloze weken op zes: deze week 957 sessies (vorige 7 dagen 369, +159%), 17 orders en €456,42 omzet (vorige week 1 order/€22,95). De piek wordt duidelijk gedreven door betaalde social (Black Friday-campagne + rugby/voetbal-productcampagnes, landend vooral op `/products/performance-gripsokken-2-0-zwart` en de homepage), niet door organisch zoekverkeer — Search Console was deze week niet beschikbaar om dat te bevestigen. Auditblok B (producten en collecties, roulatie) leverde twee concrete bevindingen op: de collectiebeschrijving van `/collections/gripsokken` is terug, maar het is de oude versie zonder interne links en met het vervallen "3000+ sporters" (bevestigde waarde: 3500+); en het 1.0-product heeft nog steeds thin/herhaalde alt-teksten tegenover de rijke alt-teksten van de 2.0-varianten. De negatieve voorraad op alle zes 2.0-varianten (bekend sinds 16 nov) is verder opgelopen, wat extra risicovol is tijdens een omzetpiek.

## Kerncijfers
- **€456,42** · Omzet laatste 7 dagen (vorige 7 dagen €22,95, +1.790%)
- **17** · Orders laatste 7 dagen (vorige 7 dagen 1)
- **957** · Sessies laatste 7 dagen (vorige 7 dagen 369, +159%)

## Acties
- [ ] P1 · Besluit: negatieve 2.0-voorraad is verder opgelopen tijdens de Black Friday-piek (zie backlog) — bevestig echte voorraadstatus
- [ ] P2 · [conversietest] Collectiebeschrijving `/collections/gripsokken`: aangeleverde 161-woorden-versie (met links + 3500+) plakken (zie backlog)
- [ ] P2 · [conversietest] Alt-teksten 1.0-product herschrijven, net als de 2.0-varianten (zie backlog)

## Bevindingen

### 1. Meten: sterk herstel, gedreven door betaalde campagnes
Shopify Analytics (7 vs 7 dagen): sessies 957 (+159%), conversieratio 1,57% (vorige 0,27%), add-to-cart 47 (vorige 11), bereikte checkout 29 (vorige 4), omzet €456,42 (vorige €22,95), 17 orders (vorige 1), gemiddelde orderwaarde €25,67. Sessies per kanaal: social 511 (0% conversie in dit model — vermoedelijk attributievertraging/last-click op direct), direct 378 (1,32%), search 43 (4,65% — hoogste conversie, kleinste volume). Top-landingspagina's: `/products/performance-gripsokken-2-0-zwart` (324), `/` (303), `/products/performance-gripsokken-2-0-wit` (152). UTM-campagnes bevestigen de bron: "Black Friday campagne" (fb, 82), "HG_NL_Rugby_Voetbal_Product_2026-11-20" (fb+ig, 140), een sok-vergelijkingsadvertentie (fb+ig, 85). Dit is dus een betaalde-social-piek, geen SEO-effect — niet toeschrijven aan een van de lopende SEO-testplannen. Opvallend, niet verder onderzocht: 32 sessies landden op `/password` (buiten scope van deze routine).

### 2. Audit auditblok B (producten en collecties), diep
- **Collectiebeschrijving `/collections/gripsokken`:** staat weer op de pagina (bevestigd via `descriptionHtml` én de live HTML, circa 190 woorden) — dat corrigeert de eerdere melding (16/23 nov) dat ze "verdwenen" was. Het is echter de oude tekst (vergelijkbaar met RUN 2, 28 sep): geen interne links naar de sportpagina's of de vergelijkingspagina, en het verouderde "3000+ sporters" terwijl de homepage zelf al correct 3500+ toont. SEO-titel blijft 61 tekens (1 te lang). Backlogpunt bijgewerkt, zie backlog.
- **Voorraad 2.0-varianten:** via de Shopify Admin API alle zes varianten negatief (PGSZ201 -7, PGSZ202 -28, PGSZ203 -37, PGSW201 -10, PGSW202 -20, PGSW203 -36) — verder opgelopen t.o.v. 23 nov (-6/-23/-30/-8/-15/-24), wat te verwachten is gezien de omzetpiek deze week. Ook de twee "Gratis actiepaar"-producten (verdubbel-app) op de 2.0-kleuren staan licht negatief. Product-schema toont nog steeds `InStock`. Backlogpunt (Besluit) bijgewerkt.
- **Producttype en structuurdata:** alle drie hoofdproducten hebben `productType: "Gripsokken"` (niet "Sportsokken", zoals RUN 5's concept voorstelde — dat concept lijkt niet volledig doorgevoerd, verder niet onderzocht), en gestructureerde metafields (`google_product_category`, kleur, doelgroep, activiteit, materiaal) voor Google Shopping/AI-agents. Geen `tags` op de hoofdproducten.
- **Alt-teksten:** de 2.0-producten (zwart/wit) hebben unieke, beschrijvende alt-teksten per foto (bv. "Sporter draagt zwarte HÏ Grip gripsokken tijdens het voetballen") — dit is duidelijk de RUN 2-verbetering. Het 1.0-product heeft dat niet: 1 lege alt-tekst en 4 identieke alt-teksten ("HÏ Grip Gripsokken HÏ Grip"), geen van alle beschrijvend. Nieuw backlogpunt, zie backlog.
- Geen nieuwe bevindingen op SEO-titel/meta description van de productpagina's zelf (al schoon, zie module A).

### 3. Evalueren (bestaande testplannen)
- **Waardebalk (hi-pack-value-bar):** blijft "te vroeg" — staat sinds 23 nov herbouwd in het actuele unpublished thema 204029296967, nog niet gepubliceerd door de eigenaar. Geen wijziging deze run.
- **RUN 2 (SEO-titels/meta/alt-teksten/collectiebeschrijving, live sinds 11 okt):** het evaluatievenster (4-8 weken) is nu 7 weken oud, maar Search Console is deze week niet beschikbaar (zie Wat niet lukte) — label blijft **te weinig data** in plaats van een definitief "werkt"/"werkt niet". Op de pagina zelf is intussen wel duidelijk dat de collectiebeschrijving en alt-teksten deels teruggevallen zijn op oudere versies (zie boven), wat een schone CTR-evaluatie toch zou vertroebelen.
- **RUN 5 (productType/GTIN 2.0-varianten):** blijft "live, te vroeg"; `productType` staat overigens nog op de oude waarde "Gripsokken" (zie boven).
- **RUN 8/9 (collectiebeschrijving/links):** zie bevinding 2 hierboven — geen "werkt"/"werkt niet" van toepassing, de content staat simpelweg nog niet in de aangeleverde vorm live.

### Volgende auditblok
Rotatie B → C → D → B: deze run was blok B; volgende run blok C (content en AI-zichtbaarheid).

## Wat niet lukte
- Search Console-hergebruik (doorwerking van eerder aangepaste pagina's) kon niet: `google_data.py` blijft volledig geblokkeerd door de Bash-privacyplugin (zie de regressiecheck van deze week). Geen alternatieve bron voor GSC-cijfers beschikbaar in deze sessie.
- GA4-funnel: zelfde blokkade; alleen Shopify Analytics gebruikt voor de meting.
- `theme_bash` niet gebruikt deze run (geen themawijziging nodig); geen poging gedaan om de Waardebalk te publiceren (dat besluit ligt bij Team HÏ Grip).

## Bronnen
- Shopify Analytics (ShopifyQL, `run-analytics-query`), 30 nov 2026
- Shopify Admin GraphQL (producten, varianten, metafields, media), 30 nov 2026
- `02_Dashboard/_geheugen/seo.md`
- `02_Dashboard/_backlog/ACTIEBACKLOG.md`

## Aantekeningen
