---
id: 2026-12-02-funnel-90-dagen-tegen-benchmark
titel: "Funnel 90 dagen tegen branchegemiddelden: waar verliest HÏ Grip de meeste klanten"
kerntitel: "De site converteert op gemiddeld niveau; Paid Social en meting lekken"
datum: 2026-12-02
bron: los
routine: ""
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "Zonder Paid Social converteert higrip.nl rond 2%, boven het Shopify-gemiddelde van 1,4%; het grote lek is betaald verkeer: van 1.569 advertentieklikken laden er maar 864 de pagina en Meta kost nu €203 per aankoop bij €40 orderwaarde. Daarnaast meet GA4 maar 56% van de Shopify-orders en is circa 20% van het verkeer bot- of buitenlandruis, dus de cijfers in GA4 zelf zijn te negatief."
gerelateerd: [2026-11-30-funnel-ga4-week-23-29-nov, 2026-11-29-roas-benchmarks-gripsokken, 2026-11-23-funnel-ga4-verkeersbronnen, 2026-11-04-ads-resultaten-verbeteringen, 2026-11-30-weekoverzicht, 2026-12-04-meta-klikken-vs-paginaweergaven-cookiebanner]
vervangt: []
bronbestand: ""
deadline: ""
---
# Funnel 90 dagen tegen branchegemiddelden

> Map: [[Waar staat wat]]

Vraag Lars (2-12-2026): zoek het GA4-rapport over waar we klanten verliezen, check of de cijfers kloppen, vergelijk met branchegemiddelden en zeg wat beter moet. Het rapport zelf stond niet als opgeslagen verkenning in GA4 (nieuwste verkenning: "Trechter", 22 okt), dus de trechter is opnieuw gebouwd via de GA4-API (`476032345`), met Shopify (`_data/shopify.json`) als bron voor orders en omzet en Meta Ads (alleen lezen) voor betaald verkeer. Periode: 90 dagen (3 sep t/m 1 dec), en 30 dagen (2 nov t/m 1 dec) waar vermeld.

## In het kort
- **Kloppen de cijfers? Nee, niet helemaal.** GA4 ziet 22 van de 39 Shopify-orders (56%; in de laatste 30 dagen 10 van 22). Oorzaak staat al in [[2026-11-30-funnel-ga4-week-23-29-nov]]: GA4 meet pas na "Accepteren" in de cookiebanner. Daarnaast is circa 500 van de 2.536 sessies ruis (VS 414 sessies met 12% betrokkenheid, vooral datacenter Boardman; Singapore; land onbekend). Desktop lijkt daardoor slechter dan het is (952 sessies, 1 aankoop).
- **Echte conversie:** 39 orders op 2.536 sessies = **1,5%** (Shopify-gemiddelde 1,4%). Zonder Paid Social in de laatste 30 dagen: 16 orders op 818 sessies = **2,0%**. Paid Social: 6 aankopen (Meta) op 864 landingen = **0,7%**.
- **Waar we in aantallen de meeste mensen verliezen:** (1) advertentieklik naar geladen pagina: 705 van 1.569 klikken komen nooit aan; (2) productpagina naar winkelwagen: 91% van de productbekijkers stopt; (3) Paid Social-bezoekers die binnen vijf seconden weg zijn. De checkout zelf kost in aantallen weinig (31 mensen in 90 dagen).
- **Gemiddelde orderwaarde €28 tot €33**, net onder de gratis-verzendgrens van €35: de meeste kopers nemen één paar.

## Kerncijfers
- **1,5%** · conversie op sessies (Shopify-orders / GA4-sessies, 90 dagen) · Shopify-gemiddelde 1,4%
- **56%** · aandeel Shopify-orders dat GA4 ziet (22 van 39)
- **55%** · advertentieklikken die de pagina laden (864 van 1.569, Meta 30 dagen)
- **~1,0 s** · LCP productpagina mobiel bij echte bezoekers (Shopify p75, norm < 2,5 s)

## Acties
- [ ] P1 · Besluit: Meta-budget terug naar testniveau zolang de kosten per aankoop boven de orderwaarde liggen (30 dagen: €1.217 voor 6 aankopen, €203 per aankoop, ROAS 0,2)
- [ ] P1 · Per advertentie klik naar landingspaginaweergave vergelijken en advertenties met de laagste aankomst stoppen: laadtijd is niet de oorzaak van de 45% verlies
- [ ] P2 · 3-pack-afbeeldingen productpagina (hi-pdp-pack3-zwart/wit.webp, nu PNG van 578 en 760 KB) in een testthema vervangen door echte WebP via image_url met srcset (doel 40 tot 80 KB mobiel), daarna PageSpeed opnieuw meten; live alleen na go van Lars
- [ ] P3 · INP productpagina mobiel volgen: week van 30-11 op 430 ms (norm 200 ms), de weken ervoor 50 tot 120 ms
- [ ] P2 · GA4: interne en botverkeer uitsluiten (datafilter intern verkeer, vergelijking alleen NL of EU) zodat funnelcijfers niet met 20% ruis gemeten worden
- [ ] P2 · Wekelijkse funnelmeting vast tegen deze benchmarks leggen: conversie 1,4% (top 20% 3,2%), add-to-cart 4,6% tot 7%, checkout-voltooiing 45%

## Bevindingen

### 1. De trechter (GA4, gebruikers, 90 dagen)

| Stap | Gebruikers | Door naar volgende stap | Weg | Benchmark |
|---|---|---|---|---|
| Sessie | 1.922 | 48% | 991 | n.v.t. (bevat ~500 ruissessies) |
| Product bekeken | 931 | 9,1% | 846 | add-to-cart per sessie 4,6% (Littledata), kleding 6,3% tot 7,1% (Dynamic Yield) |
| In winkelwagen | 85 | 59% | 35 | winkelwagen-verlating mobiel 73% tot 75% (Triple Whale) |
| Checkout gestart | 50 | 38% | 31 | checkout-voltooiing 45% (Littledata) |
| Aankoop (GA4) | 19 | | | |

Add-to-cart per gebruiker komt uit op circa 5%: op het gemiddelde, onder kleding. Wagen naar aankoop (22%) en checkout naar aankoop (38%) lijken zwak, maar GA4 mist bijna de helft van de aankopen. Met Shopify-orders erbij ligt de checkout-voltooiing waarschijnlijk rond of boven 45%. De checkout is dus niet het probleem.

Mobiel draagt alles: 18 van de 19 GA4-aankopen, 1.521 van de 2.536 sessies.

### 2. Kanalen (90 dagen, GA4)

| Kanaal | Sessies | Betrokken | Winkelwagen | Checkout | Aankopen GA4 |
|---|---|---|---|---|---|
| Paid Social | 830 | 40% | 26 | 9 | 0 |
| Direct | 746 | 28% | 48 | 37 | 6 |
| Organic Search | 521 | 64% | 111 | 43 | 11 |
| Organic Social | 137 | 53% | 16 | 4 | 0 |
| Referral | 101 | 62% | 9 | 5 | 3 |
| E-mail | 56 | 63% | 62 | 17 | 2 |

Paid Social is een derde van het verkeer en levert in GA4 niets. Meta zelf telt 6 aankopen in 30 dagen (€241,40). Een deel daarvan staat in GA4 onder Direct, omdat de bron verloren gaat in de in-app browser of bij geweigerde cookies. Ook met Meta's eigen telling is Paid Social het zwakste kanaal: 0,7% conversie op landingen, tegen circa 2% voor de rest.

### 3. Paid Social: het lek zit vóór de site

Meta, 30 dagen: €1.217,39 uitgegeven, 112.595 vertoningen, 1.569 linkklikken, 864 landingspaginaweergaven (55%), 73 keer in de wagen, 23 checkouts, 6 aankopen. Een gezonde verhouding klik naar landing is 75% tot 85% (vuistregel, geen harde bron). Per week: 55% (2-8 nov), 51% (16-22 nov), 50% (23-29 nov), 68% (30 nov-1 dec). Het verbetert dus. Laadtijd is niet de oorzaak (zie hieronder); waarschijnlijker zijn per ongeluk geklikte advertenties en bezoekers die de in-app browser sluiten.

**Correctie (2-12, na melding van een teamlid):** de PageSpeed-labtest (gesimuleerde trage telefoon) geeft LCP 6,2 s (zwart) en 5,0 s (wit), maar echte bezoekers laden de productpagina op mobiel veel sneller. Shopify `FROM web_performance`, p75 LCP productpagina mobiel per week: 1,02 s (19-10), 1,03 s (26-10), 0,92 s (2-11), 1,03 s (9-11), 0,92 s (16-11), 1,09 s (23-11), 1,82 s (30-11, deelweek). Ruim onder de norm van 2,5 s. INP mobiel liep in de week van 30-11 op naar 430 ms; de weken ervoor 32 tot 116 ms.

**Nieuwe labtest (3-12, PageSpeed mobiel):** zwart score 75, LCP 6,2 s, FCP 2,1 s, Speed Index 3,4 s, TBT 0, CLS 0,004 (desktop 99). Wit: LCP 3,8 s (gisteren 5,0 s), FCP 1,2 s, Speed Index 1,2 s. Het LCP-element is op beide pagina's de 3-pack-afbeelding (`hi-pdp-pack3-zwart.webp` en `hi-pdp-pack3-wit.webp` in de thema-assets). Die bestanden heten .webp maar zijn PNG (Content-Type image/png): zwart 578 KB, wit 760 KB, 1200x1200, zonder srcset, dus elke telefoon laadt het volle bestand. PageSpeed schat 422 KiB besparing op afbeeldingen; daarnaast kost render-blokkerende CSS circa 230 ms en is 65 KiB CSS ongebruikt. Echte bezoekers merken dit minder (snelle verbinding, cache), maar op trage mobiele verbindingen telt het wel.

Wie wel landt, blijft kort: de wit-productpagina krijgt uit Paid Social 235 sessies met gemiddeld 55 seconden en 9 keer in de wagen; zwart 344 sessies en 8 keer in de wagen. Losse advertentielandingen staan op 5 seconden.

### 4. Orderwaarde tegenover de verzendgrens

Shopify: 90 dagen €1.275,15 over 39 orders = €32,70; laatste 30 dagen €618,38 over 22 orders = €28,11. Eén paar 2.0 kost €17,95 plus €4,50 verzending; gratis verzending begint bij €35. De meeste kopers blijven dus net onder de grens. Het 3-pack (€44,95, gratis verzending, nu met x2-aanbod) is de hefboom om de orderwaarde op te tillen; de lopende pack-prijs- en verzenddrempeltest in de backlog dekt dit al.

### 5. Hoe HÏ Grip zich verhoudt tot vergelijkbare winkels

De beschikbare benchmarks zijn niet gesplitst naar prijsklasse; er bestaat geen betrouwbaar gemiddelde voor producten van €15 tot €45. Producten in die prijsklasse zijn impulsaankopen met weinig twijfel en horen eerder boven dan onder het gemiddelde te zitten.

| KPI | HÏ Grip | Gemiddelde | Oordeel |
|---|---|---|---|
| Conversie op sessies | 1,5% (zonder Paid Social ~2,0%) | 1,4% Shopify, top 20% 3,2% | gemiddeld, ver van top |
| Add-to-cart | ~5% van de gebruikers, 9,1% van de productbekijkers | 4,6% tot 7% | gemiddeld |
| Checkout-voltooiing | 38% in GA4, echt waarschijnlijk ≥45% | 45% | waarschijnlijk in orde |
| Orderwaarde | €28 tot €33 | | onder eigen verzendgrens |
| ROAS Meta | 0,20 (30 dagen) | mediaan 1,03 bij orderwaarde onder $60 (zie [[2026-11-29-roas-benchmarks-gripsokken]]) | ver onder |
| Kosten per aankoop Meta | €203 | moet onder orderwaarde (€28 tot €40) | ver boven |

## Wat niet lukte
- Het GA4-rapport dat Lars via Claude in Chrome maakte, staat niet als opgeslagen verkenning en de tabbladen van die sessie zijn niet zichtbaar. De trechter is daarom opnieuw opgebouwd met de API.
- PageSpeed-API: dagquotum op; gemeten via pagespeed.web.dev in de browser. Die labwaarde bleek niet representatief; velddata komt uit Shopify `web_performance`.

## Bronnen
- GA4 property 476032345 via analytics-mcp: trechterrapport, kanaal-, apparaat-, land- en landingspaginarapporten (2-12-2026)
- Shopify-snapshot `02_Dashboard/_data/shopify.json` (bijgewerkt 2-12-2026 03:16)
- Meta Ads insights, accountniveau, laatste 30 dagen (alleen lezen)
- PageSpeed Insights, mobiel, productpagina 2.0 zwart en wit (2-12-2026 en 3-12-2026, labtest)
- Shopify web_performance, LCP en INP p75 per paginatype en apparaat, laatste 6 weken (2-12-2026)
- Littledata Shopify-benchmarks via [Red Stag](https://redstagfulfillment.com/average-conversion-rate-for-shopify-stores/) en [Blend Commerce](https://blendcommerce.com/en-gb/blogs/shopify/ecommerce-conversion-rate-benchmarks-2025)
- Add-to-cart per branche: [ClickPost (Dynamic Yield-cijfers)](https://www.clickpost.ai/blog/add-to-cart-conversion-rates-by-industry)
- Winkelwagen-verlating per apparaat: [Triple Whale](https://www.triplewhale.com/blog/ecommerce-benchmarks)

## Aantekeningen
