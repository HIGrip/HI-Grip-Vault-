---
id: 2026-11-30-funnel-ga4-week-23-29-nov
titel: "Funnel en verkeersbronnen week 23-29 november (Performance Days)"
kerntitel: "Verkeer x2 door Paid Social, maar 0 aankopen; e-mail en zoeken verdienen"
datum: 2026-11-30
bron: los
routine: ""
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "In de Performance Days-week verdubbelde het verkeer naar 617 sessies, vooral door Paid Social (377), maar dat kanaal leverde weer 0 aankopen op. De aankopen kwamen uit e-mail, zoeken en direct. De grootste lek blijft productpagina naar winkelwagen: 329 mensen zien een product, 26 leggen iets in de wagen."
gerelateerd: [2026-11-23-funnel-ga4-verkeersbronnen, 2026-11-30-weekoverzicht, 2026-12-01-meta-rugby-voetbal-na-performance-days, 2026-12-02-funnel-90-dagen-tegen-benchmark]
vervangt: []
bronbestand: ""
deadline: ""
---
# Funnel en verkeersbronnen week 23-29 november

> Map: [[Waar staat wat]]

GA4 `476032345` (lokaal via analytics-mcp), week 23-29 november tegen 16-22 november. Shopify als controle: 11 echte bestellingen en €348,72 (testorders #1062, #1063, #1068 t/m #1071 eruit). GA4 telt 7 aankopen en €213,76: allemaal echte orders, geen testorders (zie "Datakwaliteit"). GA4 mist 4 van de 11 orders. Kleine aantallen: lees het als richting, niet als bewijs.

## In het kort
- Het verkeer verdubbelde: 617 sessies tegen 307 vorige week. Bijna alle groei komt uit Paid Social (377 tegen 100).
- Paid Social leverde opnieuw 0 aankopen op: 16 keer in de wagen, 5 checkouts, 0 kopers.
- De omzet kwam uit e-mail (2 aankopen, 57 keer in de wagen op 29 sessies), zoeken (2 aankopen, €89,90) en direct, referral en cross-network (elk 1).
- De grootste lek is nu productpagina naar winkelwagen: van 329 gebruikers met een productweergave legt 7,9% iets in de wagen.
- Na de checkout gaat het beter dan vorige meting: van 6 met verzendgegevens kopen er 4.

## Kerncijfers
- **617** · sessies GA4 · vorige week 307
- **377** · sessies Paid Social, 0 aankopen · vorige week 100
- **7,9%** · productpagina naar winkelwagen (26 van 329)
- **€348,72** · omzet Shopify zonder testorders · vorige week €0

## Waar komt het verkeer vandaan

| Kanaal | Sessies | Vorige week | Betrokken | Cart | Checkout | Aankopen GA4 | Omzet GA4 |
|---|---|---|---|---|---|---|---|
| Paid Social | 377 | 100 | 43% | 16 | 5 | 0 | €0 |
| Direct | 81 | 87 | 25% | 14 | 9 | 1 | €17,95 |
| Organic Search | 53 | 40 | 55% | 30 | 5 | 2 | €89,90 |
| Organic Social | 38 | 10 | 45% | 11 | 3 | 0 | €0 |
| E-mail | 29 | 18 | 62% | 57 | 16 | 2 | €53,85 |
| Referral | 14 | 11 | 79% | 1 | 1 | 1 | €16,16 |
| Paid Other | 9 | 0 | 56% | 1 | 0 | 0 | €0 |
| Cross-network | 8 | 0 | 63% | 2 | 1 | 1 | €35,90 |
| Niet toegewezen | 6 | 40 | 17% | 0 | 0 | 0 | €0 |
| AI Assistant | 2 | 1 | 100% | 0 | 0 | 0 | €0 |

- **Paid Social** bracht het volume, niet de kopers. 43% betrokken is gelijk aan vorige week; het extra budget kocht dus vooral meer van hetzelfde verkeer.
- **E-mail** is het sterkste kanaal per sessie: 16 checkouts op 29 sessies. De Performance Days-mailing werkte.
- **Direct** (#1072) en **cross-network** (#1067) zijn echte orders. Shopify noemt #1067 Google en #1061 direct; GA4 noemt ze cross-network en organic search.

## Datakwaliteit: waarom GA4 en Meta afwijken van Shopify

Gecontroleerd op 30 november door elke GA4-aankoop op tijd en bedrag aan een Shopify-order te koppelen.

| GA4 | Shopify | Kanaal GA4 | Kanaal Shopify |
|---|---|---|---|
| 23 nov 12u, €17,95 | #1056 (€22,95) | E-mail | E-mail |
| 23 nov 15u, €35,90 | #1059 | E-mail | E-mail |
| 24 nov 09u, €44,95 | #1060 | Organic Search | Google |
| 24 nov 14u, €44,95 | #1061 | Organic Search | Direct |
| 25 nov 17u, €16,16 | #1065 (€21,16) | Referral | Linktree |
| 29 nov 00u, €35,90 | #1067 | Cross-network | Google |
| 29 nov 23u, €17,95 | #1072 (€22,95) | Direct | Direct |

1. **Testorders zitten niet in GA4.** De testorders zijn conceptorders uit de admin; die sturen geen aankoop naar GA4. Alleen Shopify-rapporten moeten ze eruit filteren.
2. **GA4 mist 4 van de 11 orders (36%):** #1057 en #1058 (e-mail), #1064 en #1066 (ook in Shopify zonder bezoekbron). Oorzaak: GA4 draait via de Shopify-pixel van de Google-app en meet pas na "Accepteren" in de cookiebanner. Vóór toestemming gaat er niets naar Google (gecontroleerd op de live site). Wie weigert of een adblocker heeft, bestaat niet voor GA4.
3. **GA4-omzet is zonder verzendkosten.** Het verschil van €5 per order (#1056, #1065, #1072) is verzending.
4. **Meta claimt omzet die via e-mail binnenkwam.** Geen van de 11 orders had een Meta-advertentie als laatste bezoek. Meta telt toch 5 aankopen, waarvan 2 via de *Early Access AD*: dat zijn e-mailkopers die de advertentie eerder zagen. Op laatste klik leverde Paid Social deze week 0 orders.

**Werkregel:** Shopify (zonder conceptorders) is de bron voor omzet en kanaal. GA4 alleen voor de funnel, als ondergrens (ongeveer twee derde van de werkelijkheid). Meta-aankopen nooit optellen bij Shopify.

## Waar lopen we klanten mis

| Stap | Gebruikers | Doorstroom | Verlies |
|---|---|---|---|
| Sessie | 497 | | |
| Productpagina bekeken | 329 | 66% | 168 |
| In winkelwagen | 26 | 7,9% | 303 |
| Checkout gestart | 12 | 46% | 14 |
| Verzendgegevens | 6 | 50% | 6 |
| Betaalgegevens | 5 | 83% | 1 |
| Aankoop | 4 | 80% | 1 |

1. **Productpagina naar winkelwagen (303 weg).** Meer mensen zien nu een product (66% tegen 44% op 23-11), waarschijnlijk door de ad-landingspagina's. Maar de stap naar de wagen blijft op 8%. Vooral Paid Social-bezoekers kijken en gaan weg.
2. **Winkelwagen naar checkout (14 weg).** De helft haakt af in de wagen. Hypothese: het x2-aanbod is in de wagen niet duidelijk genoeg, of de totaalprijs valt tegen.
3. **Checkout naar verzendgegevens (6 weg).** Wie gegevens invult, koopt bijna altijd. Het lek na de verzendgegevens van vorige meting is deze week kleiner.

## Paid Social per advertentie (Meta Ads)

Bron: Meta Ads, 23-29 november, alleen lezen. Meta telt aankopen met eigen attributie (ook na kijken of later terugkomen), GA4 last click. Daarom ziet Meta 5 aankopen waar GA4 er 0 aan Paid Social toekent. Beide zijn geen harde waarheid.

**Totaal:** €730,94 uitgegeven, 5 aankopen volgens Meta (€193,55), Meta-ROAS ongeveer 0,26.

| Campagne | Uitgaven | Linkklikken | In wagen | Checkout | Aankopen (Meta) |
|---|---|---|---|---|---|
| Black Friday campagne (5 advertenties) | €153,32 | 369 | 0 | 0 | 0 |
| NL Rugby, Voetbal, Product (9 advertenties) | €317,45 | 246 | 35 | 5 | 2 |
| NL gewone sok vs HÏ Grip, 3-pack (5 advertenties) | €184,52 | 166 | 11 | 3 | 1 |
| BE Gripsok vs Sportsok (2 advertenties) | €46,56 | 120 | 1 | 0 | 0 |
| NL Early Access (1 advertentie) | €29,09 | 6 | 18 | 12 | 2 |

**Advertenties die kopers opleverden:**
- *Wat houd je tegen AD product*: €37,24, 19 klikken, 5 in de wagen, 2 aankopen (€89,75).
- *Early Access AD*: €29,09, maar maar 6 klikken en wel 18 keer in de wagen en 2 aankopen (€58,85). Waarschijnlijk mensen die via de early-access-mail kwamen en eerder de advertentie zagen.
- *More Grip, Better Performance AD*: €37,07, 30 klikken, 1 aankoop (€44,95).

**Advertenties met veel klikken en niets erna:**
- *Black Friday campagne*: €153,32 en 369 klikken, maar 0 keer in de wagen. Goedkope klikken (€0,28 tot €0,54), geen kopers. *Stuur dit naar je moeder* (134 klikken) en *Wasmachine AD* (83 klikken) trekken het meeste verkeer.
- *3 pack korting*: grootste uitgave (€106,06), 108 klikken, 7 in de wagen, 0 aankopen.
- *Founders AD rugby*: €82,14, 75 klikken, 7 in de wagen, 0 aankopen.
- *Sportsokken* (België): 111 klikken voor €36,95, 1 in de wagen, 0 aankopen.

**Conclusie:** het Paid Social-volume komt vooral uit advertenties die klikken trekken maar geen kopers. De Black Friday-campagne levert verkeer zonder koopintentie. De advertenties die wel verkopen (*Wat houd je tegen*, *More Grip*) kregen samen maar €74 van de €731.

## Acties
- [ ] P1 · Besluit: budget na de Performance Days verschuiven naar de advertenties die kopers leverden (*Wat houd je tegen AD product*, *More Grip, Better Performance AD*) en de Black Friday-campagne niet verlengen (€153 voor 369 klikken en 0 keer in de wagen)
- [ ] P2 · *3 pack korting* (€106, 0 aankopen) en *Founders AD rugby* (€82, 0 aankopen) beoordelen: landingspagina en aanbod laten aansluiten, of pauzeren
- [ ] P2 · E-mail als hoofdkanaal voor de volgende actie inplannen: 16 checkouts op 29 sessies, het sterkste kanaal per bezoeker
- [ ] P2 · In de Google & YouTube-app nagaan of Consent Mode v2 (cookieloze pings) aan staat, zodat GA4 geweigerde bezoekers modelleert in plaats van mist
- [ ] P2 · Routines en weekoverzicht: omzet en kanaal uit Shopify halen en `sourceName: shopify_draft_order` uitsluiten, GA4 alleen voor de funnel
- [ ] P2 · Productpagina en ad-landingspagina's toetsen op de stap naar de winkelwagen (7,9%): x2-aanbod, prijs per paar en knop boven de vouw op mobiel
