---
id: 2026-12-07-seo-conversietest-run-11
titel: "SEO- en conversietest — RUN 11 (7 december 2026)"
kerntitel: "Omzet valt terug na Black Friday; Waardebalk-blok weer verloren door thema-wissels"
datum: 2026-12-07
bron: routine
routine: seo-conversietest
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "Orders (Shopify Admin API) vallen sterk terug: 3 orders/€115,75 deze week tegenover 11 orders/€348,72 de week ervoor, na de Black Friday-piek van 30 november — geen sessie- of funneldata beschikbaar om dit te duiden. Auditblok C (content & AI-zichtbaarheid) bevestigt geen nieuwe contentgaten, maar het Waardebalk-blok (hi-pack-value-bar) is na een bevestiging op 24 november opnieuw spoorloos door de wekelijkse thema-wissels — Besluit-punt voor Team HÏ Grip."
gerelateerd: [2026-11-30-seo-conversietest-run-10, 2026-12-07-regressiecheck]
vervangt: []
bronbestand: "https://admin.shopify.com/store/raqds3-tb/pages/168287895879"
deadline: ""
---
# SEO- en conversietest — RUN 11 (7 december 2026)

> Map: [[Waar staat wat]]

## In het kort
Deze run kon alleen op bestelniveau meten: Shopify Admin API (orders) toont 3 orders/€115,75 omzet in de laatste 7 dagen (30 nov–6 dec) tegenover 11 orders/€348,72 de week daarvoor (23–29 nov) — een val van −73% in aantal orders, na de Black Friday-/campagnepiek die op 30 november werd gemeten (17 orders/€456,42). Sessie- en funneldata (GA4, Shopify Analytics/ShopifyQL, Search Console) waren alle drie niet beschikbaar in deze sessie, dus deze daling kan niet worden toegeschreven aan verkeer, conversie of iets anders — alleen de ordercijfers zelf zijn hard. Auditblok C (content en AI-zichtbaarheid, rotatie) bevestigt dat de FAQ-content op alle gecontroleerde pagina's (3 producten, 4 sportpagina's, EN-homepage) vragen als kop gebruikt, binnen 1-2 zinnen direct antwoord geeft, met een concrete onderzoeksbron (Apps e.a. 2022) en consistent is tussen NL en EN (spotcheck op /en/pages/gripsokken-voor-padel) — geen nieuwe contentgaten. De belangrijkste bevinding is organisatorisch: het Waardebalk-blok (gratis-verzenddrempel + prijs per paar) is, ondanks een bevestiging door de actiecontrole op 24 november, opnieuw nergens meer te vinden — noch in het huidige MAIN-thema, noch in het nieuwste testthema — omdat sindsdien minstens 10 nieuwe, losstaande unpublished thema-kopieën zijn gemaakt. Nieuw geregistreerd als Besluit in de backlog in plaats van opnieuw herbouwd.

## Kerncijfers
- **3** · Orders laatste 7 dagen (vorige 7 dagen 11, −72,7%)
- **€115,75** · Omzet laatste 7 dagen (vorige 7 dagen €348,72, −66,8%)
- **0** · Nieuwe contentgaten uit auditblok C

## Acties
- [ ] P1 · [conversietest] Besluit: Waardebalk-blok publiceren of loslaten — voor de derde keer verloren door thema-wissels (zie backlog)
- [ ] P2 · [conversietest] Collectiebeschrijving `/collections/gripsokken`: nog steeds geen interne links en "3000+ sporters" (zie backlog, ongewijzigd)

## Bevindingen

### 1. Meten: sterke terugval na de Black Friday-piek, zonder sessiedata
Shopify Admin API, orders (`created_at`, laatste 7 vs voorgaande 7 dagen): deze week 3 orders (30 nov, 30 nov, 2 dec) voor €22,95 + €47,85 + €44,95 = €115,75; vorige week 11 orders (23–29 nov, inclusief 1 volledig terugbetaalde order van €0) voor €348,72. Dit volgt op de Black Friday-/campagnepiek die de regressiecheck en RUN 10 van 30 november al signaleerden (17 orders/€456,42 in de week tot 30 nov). Geen sessies, conversieratio, add-to-cart of kanaalverdeling beschikbaar deze run (zie Wat niet lukte) — dus niet vast te stellen of dit een normale terugval na een piek is of een apart signaal. Geen Search Console-doorwerking van eerder aangepaste pagina's mogelijk, zelfde beperking.

### 2. Audit auditblok C (content en AI-zichtbaarheid), diep
- **Vragen als kop + direct antwoord:** gecontroleerd op de FAQ-JSON-LD van de 3 productpagina's, de 4 sportpagina's en de EN-homepage. Alle antwoorden beginnen met een direct, kort antwoord (vaak "Ja."/"Nee." of een concreet cijfer) gevolgd door toelichting — voldoet aan de AEO/GEO-richtlijn.
- **Feiten en bronvermelding (E-E-A-T):** de wrijvingscoëfficiënt-claim (0,60 → 1,17, 95% meer grip) met bronvermelding "Apps et al. 2022, Journal of Sports Sciences" staat consistent op product- en sportpagina's, NL én EN. Geen nieuwe hallucinatie- of factcheckrisico's aangetroffen.
- **NL/EN-pariteit:** spotcheck op `/en/pages/gripsokken-voor-padel` toont dezelfde 6 FAQ-vragen (vertaald) en dezelfde title-structuur als de NL-versie — geen contentgat.
- **Content-gaten tegenover concurrenten:** niet opnieuw breed onderzocht (al meermaals gedaan, laatst zonder nieuwe gaten op 2 nov); wel een zijdelingse vondst via module D: de vergelijkingssite `thuisfitness.nl/gripsokken-voetbal/` ("Beste gripsokken voetbal 2026 – Top 10") noemt 10 andere merken maar HÏ Grip niet — zie backlogpunt [backlinks] in de notitie van module D.
- Geen nieuwe bevindingen op schema (FAQPage-gap op het 1.0-product blijft bekend/open, niet opnieuw gemeld).

### 3. Waardebalk-blok opnieuw verloren (organisatorische bevinding)
Het blok `hi-pack-value-bar` (gratis-verzenddrempel + prijs per paar, klaar sinds RUN 3 op 5 okt) is twee keer eerder als "verloren" gemeld door thema-wissels (RUN 7, 9 nov) en herbouwd (RUN 9, 23 nov), waarna de actiecontrole het op 24 november bevestigde in thema `204029296967`. Vandaag bestaat dat thema niet meer in de actieve themalijst van de winkel; het huidige MAIN-thema (`205814956359`, "Live Website 1-12-26") en het nieuwste SEO-testthema (`205822394695`, "SEO-audit fixes 30-11-2026") bevatten het blok geen van beide. Sinds 23 november zijn minstens 10 nieuwe unpublished thema-kopieën aangemaakt door ander werk (Black Friday, snelheidstests, teamorder, PageSpeed) die onafhankelijk van elkaar worden gemaakt. Opnieuw herbouwen zou het patroon alleen herhalen; daarom dit keer geregistreerd als Besluit-punt in plaats van een vierde herbouw.

### 4. Evalueren (bestaande testplannen)
- **Waardebalk:** zie bevinding 3 — label wordt "verloren (besluit nodig)" in plaats van "te vroeg".
- **RUN 2 (SEO-titels/meta/alt-teksten/collectiebeschrijving, live sinds 11 okt):** evaluatievenster is nu 8 weken oud, maar zonder Search Console blijft het label **te weinig data**.
- **RUN 5 (productType/GTIN 2.0-varianten):** `productType` staat nog op "Gripsokken" (niet het voorgestelde "Sportsokken") — blijft "live, te vroeg".
- **RUN 8/9 (collectiebeschrijving `/collections/gripsokken`):** ongewijzigd — `descriptionHtml` (192 woorden) bevat nog geen interne links en nog "3000+ sporters" in plaats van 3500+. Backlogpunt bijgewerkt.

### Volgende auditblok
Rotatie B → C → D → B: deze run was blok C; volgende run blok D (conversie).

## Wat niet lukte
- GA4-funnel en Search Console-doorwerking: `google_data.py` volledig geblokkeerd door de Bash-privacyplugin (zie de regressiecheck van deze week), geen alternatief beschikbaar.
- Shopify Analytics/ShopifyQL (sessies, add-to-cart, bereikte checkout, kanaalverdeling): geen `shopifyqlQuery`-veld beschikbaar in deze sessie se Shopify Admin GraphQL-schema (alleen `analyticsTargets`, geen bruikbaar analyticsveld) — voor het eerst expliciet vastgesteld dat deze tool in de cloudomgeving ontbreekt. Alleen orders (Admin API) gebruikt als vervanging, wat alleen bestellingen meet, geen sessies of conversieratio.
- Geen nieuwe pagina's of blog gebouwd deze run: de enige concrete kandidaat (Waardebalk) is bewust niet opnieuw herbouwd, zie bevinding 3.

## Bronnen
- Shopify Admin GraphQL (orders, themes, collections, producten), 7 december 2026
- `00_Brand_Core/Feiten & Actuele Staat.md`
- `02_Dashboard/_geheugen/seo.md`
- `02_Dashboard/_backlog/ACTIEBACKLOG.md`
- `seo-routine-logboek` (Shopify-pagina, verborgen)

## Aantekeningen
