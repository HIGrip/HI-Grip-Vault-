---
id: 2026-12-04-meta-klikken-vs-paginaweergaven-cookiebanner
titel: "Te weinig landingspaginaweergaven per klik: ligt het aan de cookiebanner? (Meta, Shopify, GA4, 20-11 t/m 02-12)"
kerntitel: "Banner werkt; Meta telt alleen wie Accepteren tikt en zocht daarom het buitenland op"
datum: 2026-12-04
bron: los
routine: ""
categorie: Social
status: nieuw
prioriteit: P1
samenvatting: "De cookiebanner verschijnt gewoon, ook met de user-agent van de Facebook- en Instagram-app, maar hij is wel de hoofdoorzaak van het gat: in Nederland ziet Meta een bezoek pas na Accepteren, en Meta, GA4 en Shopify missen dezelfde bezoekers (827 paginaweergaven, 866 Shopify-sessies op 1.500 linkklikken). Optimaliseren op paginaweergaven is daardoor gevaarlijk: de Black Friday-campagne kreeg zo vooral meetbare bezoekers buiten de toestemmingslanden (18 van ruim 380 sessies uit Nederland, 0 winkelwagens)."
gerelateerd: [2026-11-27-meta-black-friday-klikken-vs-paginaweergaven, 2026-11-27-meta-campagne-diagnose-rugby-voetbal-product, 2026-12-01-meta-rugby-voetbal-na-performance-days, 2026-12-02-funnel-90-dagen-tegen-benchmark, 2026-12-04-teamorder-ads-voorstel-meta-inrichting, 2026-11-29-meta-roas-3-plan, 2026-12-11-niche-ads-plan-positieve-roas]
vervangt: []
bronbestand: ""
deadline: ""
---
# Te weinig landingspaginaweergaven per klik: ligt het aan de cookiebanner?

> Map: [[Waar staat wat]]

## In het kort
Vraag van Timo (04-12): we krijgen te weinig landingspaginaweergaven ten opzichte van linkklikken; komt dat doordat de cookiebanner niet goed verschijnt? Antwoord in twee delen.

1. **De banner verschijnt goed.** In een schoon profiel (zonder eerdere keuze) met de user-agent van de Facebook-app (Android) en van de Instagram-app (iPhone) staat "COOKIETOESTEMMING" direct in beeld, met Accepteren en Afwijzen. Ook de cijfers bewijzen het: Rugby/Voetbal kreeg 219 gemeten sessies uit Nederland, bijna allemaal uit de in-app browser, en meten kan pas na Accepteren. Zonder banner in de app was dat 0 geweest.
2. **De banner is wel de grootste oorzaak van het gat, juist omdat hij werkt.** In Nederland telt Meta een landingspaginaweergave pas als de bezoeker Accepteren tikt. Wie niets kiest of afwijst, komt wel op de site maar is onzichtbaar voor Meta. GA4 en de bronrapporten van Shopify hangen aan dezelfde keuze, en daarom geven ze bijna precies hetzelfde getal als Meta. Ongeveer 55% van de klikken wordt zichtbaar. Dat past bij het deel van de kopers dat GA4 ziet (8 van 14 orders, 57%).

Kleinere oorzaken: Audience Network (79 klikken, 12 paginaweergaven) en tikken op Reels-plaatsingen. Laadtijd is het niet (zie [[2026-12-02-funnel-90-dagen-tegen-benchmark]]).

Het belangrijkste gevolg zit in de sturing. De Black Friday-campagne optimaliseerde op landingspaginaweergaven. Meta zocht daarna mensen bij wie dat signaal wel binnenkomt: mensen met Nederland als woonplaats die in Suriname, Curaçao, Thailand of Spanje zitten, waar de banner niet verschijnt. De verhouding klik naar paginaweergave sprong van 15% op dag 1 naar 67 tot 77%, maar van de ruim 380 gemeten sessies kwamen er 18 uit Nederland en er was geen enkele winkelwagen. De "verbetering naar 68%" uit [[2026-12-02-funnel-90-dagen-tegen-benchmark]] is dus geen verbetering.

Nevenvondst: de banner staat maar in 11 landen aan. In Spanje, Ierland, Scandinavië en de rest van de EU vuren de Meta-pixel en GA4 zonder toestemming.

## Kerncijfers
- **1.500 / 827 / 866** · Linkklikken / landingspaginaweergaven (55%) / Shopify-sessies met betaalde UTM, 20-11 t/m 02-12
- **8 / 14** · Aankopen in GA4 / orders in Shopify, 20-11 t/m 03-12 (57% van de kopers accepteert analytics)
- **18 van ruim 380** · Gemeten Black Friday-sessies uit Nederland (Shopify); Meta zet alle 630 klikken in Nederlandse provincies
- **11** · Landen waar de cookiebanner aan staat (geen Spanje, Ierland, Denemarken, Zweden, Finland, Griekenland en andere)

## Acties
- [ ] P1 · Besluit: landingspaginaweergaven niet meer gebruiken als maat voor aangekomen bezoekers en geen campagne meer laten optimaliseren op landingspaginaweergaven; in Nederland ziet Meta alleen wie Accepteren tikt (circa 55%) en bij optimalisatie op dat signaal schuift het budget naar mensen buiten de toestemmingslanden
- [ ] P1 · Besluit: de actie "advertenties met de laagste aankomst stoppen" uit 2026-12-02-funnel-90-dagen-tegen-benchmark niet uitvoeren op basis van landingspaginaweergaven; een lage verhouding betekent vooral Nederlandse bezoekers die geen cookies accepteren, en een hoge verhouding vaak bezoekers in het buitenland
- [ ] P1 · Besluit: de teamorder-campagne (doel Verkeer) laten optimaliseren op linkklikken in plaats van landingspaginaweergaven, en na dag 1 in Shopify de sessies per land naast de linkklikken zetten; GA4 en Shopify met UTM zijn geen onafhankelijke terugvaloptie, ze hangen aan dezelfde cookiekeuze
- [x] P1 · Besluit: in Shopify (Instellingen, Klantprivacy, Cookiebanner) de regio's uitbreiden naar de hele EER plus het VK en Zwitserland; nu staat de banner alleen aan in NL, BE, DE, FR, AT, IT, LU, PL, PT, RO en GB, en vuren pixel en GA4 elders in de EU zonder toestemming (AVG-risico)
- [ ] P2 · Audience Network uitzetten in alle advertentiesets: 79 linkklikken gaven 12 landingspaginaweergaven, vooral in de BE-campagne (75 klikken, 11 weergaven)
- [ ] P2 · Website Agent: een kortere bannertekst in de HÏ Grip-stem voorstellen, met Accepteren en Afwijzen even groot en in zwart/wit in plaats van limoen (huisstijl: geen knop gevuld met accentkleur); effect meten als GA4-aankopen gedeeld door Shopify-orders (nu 57%)
- [ ] P2 · Vanaf 15-12 het effect van de nieuwe cookiebanner (live 07-12) meten, alleen Nederland, 30-11 t/m 06-12 tegen 08-12 t/m 14-12: Meta landingspaginaweergaven per linkklik (was circa 55%) en GA4-aankopen gedeeld door Shopify-orders (was 57%)

## Bevindingen

### 1. Het gat in cijfers (Meta, 20-11 t/m 02-12)
Vanaf 03-12 staan alle campagnes op pauze; deze periode dekt alles wat recent liep.

| Campagne | Linkklikken | Paginaweergaven | Verhouding | Shopify-sessies (UTM) | GA4-sessies |
|---|---|---|---|---|---|
| Rugby/Voetbal | 489 | 289 | 59% | 291 | 280 |
| 3-pack (Kopie) | 211 | 111 | 53% | 112 | 109 |
| Black Friday | 630 | 392 | 62% | 404 | 248 |
| BE Gripsok vs Sportsok | 148 | 31 | 21% | 30 | 26 |
| Early Access | 22 | 4 | 18% | 5 | 4 |
| **Totaal** | **1.500** | **827** | **55%** | **866** (per dag opgeteld) | |

- Per dag volgen Meta-paginaweergaven en Shopify-sessies elkaar op een paar na (bijvoorbeeld 28-11: 113 en 114; 30-11: 139 en 148).
- Unieke linkklikken: 1.394. Herhaalde klikken verklaren dus maar een klein deel.
- iPhone en Android verschillen nauwelijks: 58% en 56%. Een iOS-probleem is het dus niet.
- Per plaatsing: Facebook Stories 67%, Instagram-feed 64%, Facebook Reels 58%, Facebook-feed 55%, Instagram Reels 46%, overlay Facebook Reels 46%, Audience Network 15%.
- GA4 telt bij Black Friday minder dan Shopify (248 tegen 404). Vermoedelijk laadt GA4 later dan Shopify en waren deze bezoekers snel weg. Niet verder uitgezocht.

### 2. Test cookiebanner (04-12, rond 16:07)
- **Opzet:** Chrome headless met een nieuw, leeg profiel per run, zodat er geen bewaarde keuze is. De productpagina zwart geopend met de user-agent van de Facebook-app (Android) en van de Instagram-app (iPhone). Alle netwerkverzoeken gelogd. Er is niets aangeklikt en niets geaccepteerd.
- **Uitkomst:**
  - Er kwam geen Cloudflare-controlepagina; de pagina laadde gewoon.
  - De banner "COOKIETOESTEMMING" stond direct in beeld (`#shopify-pc__banner`, `display: block`), met Voorkeuren beheren, Accepteren en Afwijzen.
  - Zonder keuze ging er geen enkel verzoek naar Facebook en geen GA4-hit uit. Alleen de eigen basisverzoeken van Shopify gingen uit (`monorail/produce_batch`, `/api/collect`).
- **In de app zelf werkt de banner ook.** Rugby/Voetbal kreeg 219 gemeten sessies uit Nederland. Bijna al dat advertentieverkeer opent in de in-app browser, en gemeten wordt pas na Accepteren. Zonder banner in de app hadden die sessies er niet kunnen zijn. Dat is bewijs voor de open acties over de banner in de app in [[2026-11-27-meta-black-friday-klikken-vs-paginaweergaven]] en [[2026-12-04-teamorder-ads-voorstel-meta-inrichting]]; afvinken laat ik aan de actiecontrole.

### 3. Waarom Shopify en GA4 geen onafhankelijke controle zijn
- Shopify schrijft dat het niet-essentiële gegevens pas na toestemming verzamelt, en dat je dat ziet aan lagere sessieaantallen.
- In Nederland telt Shopify 651 sessies en GA4 630 (20-11 t/m 03-12). GA4 meet aantoonbaar pas na Accepteren (test hierboven). Telde Shopify ook bezoekers zonder keuze, dan lag dat getal duidelijk hoger.
- Gevolg: Meta-paginaweergaven, GA4-sessies en Shopify-sessies met UTM missen dezelfde mensen. Dat ze gelijk zijn, bewijst niet dat de rest niet aankwam.
- De omvang past bij toestemming. GA4 ziet 8 van de 14 orders (57%). Als ongeveer 55 tot 60% van de advertentiebezoekers accepteert en bijna iedereen de pagina laadt, kom je uit op de 53 tot 59% van de Nederlandse campagnes.

### 4. Black Friday: Meta zocht het signaal buiten Nederland
- **Instelling:** doel leads, optimalisatie op landingspaginaweergaven, locatie Nederland. Volgens Meta kwamen alle 630 linkklikken uit Nederlandse provincies: Zuid-Holland 176, Noord-Holland 110, Noord-Brabant 78 enzovoort.
- **Gemeten sessies per land:** Shopify telt er ruim 380 met deze campagne. Suriname 63, Curaçao 36, Thailand 34, Spanje 31, Indonesië 27, Egypte 18, Nederland 18, Turkije 17, Filipijnen 15, Marokko 14. GA4 geeft hetzelfde beeld (Suriname 28, Spanje 24, Curaçao 22, Nederland 16).
- **Verloop per dag (klikken / paginaweergaven):**
  - 27-11: 105 / 16 (15%). In Shopify waren 5 van de 18 sessies uit Nederland.
  - 28-11: 123 / 85 (69%). Nog 5 van de 86 uit Nederland.
  - 29-11 tot en met 01-12: 67 tot 77%.
- **Verklaring:** Meta kent alleen nog de locatie "woont in of was onlangs in" (de andere keuzes verdwenen in 2023). Mensen met Nederland als woonplaats die in het buitenland zitten, horen dus bij de doelgroep. Buiten de 11 toestemmingslanden laadt de pixel zonder banner, dus daar komt het signaal paginaweergave altijd binnen. Een campagne die op dat signaal optimaliseert, schuift daarom naar die mensen.
- **Resultaat:** €263,82 uitgegeven, 0 sessies met een winkelwagen.
- **Correctie op [[2026-12-02-funnel-90-dagen-tegen-benchmark]]:** de stijging naar 68% in de week van 30-11 kwam door deze verschuiving, niet doordat er meer bezoekers aankwamen.

### 5. België en Audience Network
- De BE-campagne zit op 21%. De helft van de klikken (75) kwam uit Audience Network en gaf 11 paginaweergaven; buiten Audience Network was het 27%.
- België is een toestemmingsland, dus ook daar ziet Meta alleen wie accepteert. Er waren ook veel herhaalde klikken: 148 klikken van 108 unieke mensen.

### 6. Toestemmingslanden van de winkel
- Gelezen via de Admin API (`consentPolicy`): toestemming vereist in AT, BE, DE, FR, GB, IT, LU, NL, PL, PT en RO.
- Niet vereist in onder meer ES, IE, DK, SE, FI, GR, CZ, HU, BG, HR, SI, SK, EE, LV, LT, CY, MT, NO, IS, LI en CH.
- De AVG en de cookieregels gelden in de hele EER. Bezoekers uit die landen krijgen nu geen banner, en de pixel en GA4 vuren meteen.
- Uitbreiden verlaagt de meetbare paginaweergaven uit die landen ook. Dat is juist, want dan meet de winkel daar niet meer zonder toestemming.
- **Update 04-12, 16:40:** Timo heeft de banner voor heel Europa aangezet. `consentPolicy` geeft nu 53 landen met toestemming vereist: de hele EER, het VK, Zwitserland, Noorwegen, IJsland en Liechtenstein, plus onder meer de Balkanlanden, Oekraïne en de microstaten. Gevolg: ook bezoekers uit bijvoorbeeld Spanje en Ierland tellen nu pas na Accepteren. De verhouding tussen paginaweergaven en linkklikken wordt dus nog lager. Dat is geen nieuwe fout.

### 7. Wat helpt en wat niet
- **Niet doen:** de banner verbergen, later tonen of standaard op Accepteren zetten. Dat is in strijd met de AVG en de cookieregels. Afwijzen moet even makkelijk blijven als Accepteren.
- **Wel doen:**
  - Lees linkklikken als het echte aantal bezoekers, met een kleine aftrek voor Audience Network en Reels.
  - Beoordeel campagnes op Shopify-orders en winkelwagens, niet op paginaweergaven.
  - Optimaliseer nooit op paginaweergaven.
  - Verhoog het aandeel dat accepteert op een eerlijke manier: een kortere, duidelijke tekst en een compactere banner (die bedekt nu 410 van 812 px, zie de P3-actie in [[2026-12-01-meta-rugby-voetbal-na-performance-days]]).
  - De Conversions API via Shopify staat al aan. Die levert voor bezoekers zonder toestemming geen extra gegevens op, en dat hoort ook zo.
- **Update 04-12, 17:00: wat Shopify laat aanpassen** (Instellingen, Privacy van klanten, Cookiebanner):
  - Instelbaar: titel, hoofdtekst (max. 1000 tekens), labels van de drie knoppen, teksten van het voorkeurenscherm, kleuren (achtergrond, tekst, één knopkleur voor Accepteren en Weigeren samen), positie (Midden, Volledige breedte onderaan, Onderkant midden, Linksonder, Rechtsonder) en de banner in de checkout (staat uit).
  - Nu: positie Midden, zwart met limoen knoppen, standaardtekst van Shopify. Op een iPhone (390 x 844, schone browser) is de banner 410 px hoog, bijna de helft van het scherm, zonder donkere laag erachter. Accepteren en Weigeren zijn even groot.
  - Een aparte kleur voor Weigeren kan niet via de instellingen, alleen met CSS in het thema: de banner staat in de gewone pagina (`#shopify-pc__banner`).
  - De positie Midden dwingt meer bezoekers tot een keuze dan een balk onderaan. Wie niets kiest, wordt ook niet gemeten. Een compacte balk is prettiger, maar verlaagt waarschijnlijk het gemeten aandeel. Daarom: Midden houden en de tekst inkorten.
- **Update 04-12, 17:30: nieuw ontwerp.** Op verzoek van Timo een nieuwe banner ontworpen die meer bezoekers op Akkoord laat tikken, tot het randje van de regels: korte tekst (kop later vervangen; zie de ontwerpnotitie voor de actuele versie), Akkoord in volt naast een even grote omlijnde Weigeren-knop, Zelf kiezen klein bovenin, donkere laag over de pagina zolang er geen keuze is. Met CSS op de echte pagina getest: 221 px hoog op een iPhone in plaats van 410 px (versie 7-12). Ontwerp: https://claude.ai/artifact/VMeBiRrfJKMYc9Y5TXqsFz. Instellingen, CSS en stappen naar live: [[2026-12-04 Cookiebanner ontwerp en CSS]]. Nog niet live.
- **Update 04-12, 17:45: QA en controle zonder keuze.** In een schone browser zonder keuze in de banner zet higrip.nl alleen noodzakelijke cookies; geen Meta-pixel en geen GA4-hit. De zin "Ze gaan pas aan als jij akkoord geeft" klopt dus. Na QA is de adstekst preciezer gemaakt en is de rand van Weigeren beter zichtbaar. Twee besluiten liggen bij Team HÏ Grip (volt gevulde CTA, ongelijk knopgewicht); zie de ontwerpnotitie.
- **Correctie 04-12:** de limoen knoppen in de banner zijn geen huisstijlprobleem. Het Canva-document *MERK & STRATEGIE* zegt: primair zwart en wit, maximaal één krachtige accentkleur, en Volt (#CCFF00) is het hoofdaccent. De regel "nooit gevuld met een accentkleur" (CLAUDE.md §4 en [[Design Elementen]]) gaat over de CTA-pill met chevron, niet over de keuzeknoppen van de banner, en staat niet in het Canva-document. Het deel "in zwart/wit in plaats van limoen" van de P2-actie over de bannertekst vervalt. De actietekst blijft staan, zodat het id gelijk blijft. Wat wel telt: Accepteren en Afwijzen even groot en in dezelfde kleur, zoals nu al het geval is.
- **Update 07-12: page speed van het nieuwe ontwerp.** Vraag van Timo: is de nieuwe banner goed voor de laadsnelheid, en sneller of zuiniger dan de standaardbanner van Shopify? Gemeten op de live homepage: dezelfde pagina met en zonder de nieuwe CSS, twee keer per variant, met vertraging zoals de mobiele PageSpeed-test (processor 4x trager, 150 ms vertraging, 1,6 Mbit/s).
  - Het blijft de banner van Shopify: hetzelfde script (`privacy-banner.js`, 22 KB) laadt in beide gevallen. De nieuwe versie voegt alleen 3,4 KB CSS in de pagina toe (1,3 KB gecomprimeerd), zonder extra bestand of verzoek. Sneller of zuiniger is hij dus niet; hij is even zwaar.
  - Geen meetbaar verschil. Eerste inhoud (FCP): standaard 1,06 tot 1,17 s, nieuw 1,03 tot 1,06 s. Grootste inhoud (LCP): standaard 3,98 tot 4,05 s, nieuw 3,92 tot 3,95 s. Dat valt binnen de ruis. CLS blijft 0,0007: de banner duwt niets opzij.
  - De LCP blijft de hero-foto. De bannertekst is in beide versies even kandidaat (rond 3,1 s), maar de foto is vijf keer groter.
  - Wel een echt effect van meer Accepteren: na Accepteren laden GA4 (Google Tag Manager, 157 KB script) en de Meta-pixel. Dat gebeurt ook bij de standaardbanner; meer akkoord betekent dat meer bezoekers dat extra script laden. Zonder keuze laadt geen van beide (opnieuw bevestigd).
- **Update 07-12, rond 13:20: nieuwe banner live** (op opdracht van Timo). CSS als snippet in het live thema, teksten en kleuren in Admin; ontwerp, terugdraaien en controle staan in [[2026-12-04 Cookiebanner ontwerp en CSS]]. Meetvenster: 30-11 t/m 06-12 tegen 08-12 t/m 14-12, alleen Nederland.

## Wat niet lukte
Een direct bewijs dat Shopify bezoekers zonder keuze niet telt, is er nog niet. Het testbezoek met utm_campaign "cookietest-claude-0412-geen-keuze" (04-12, 16:08, zonder keuze) stond na 30 minuten nog niet in ShopifyQL: de sessiedata was in die tijd niet bijgewerkt (84 sessies vandaag, steeds hetzelfde). Verschijnt het later wel, dan telt Shopify ook bezoekers zonder keuze en klopt bevinding 3 niet helemaal. Er zijn drie testbezoeken gedaan vanuit headless Chrome (16:07 en 16:08); die kunnen in de statistieken van 04-12 staan. Een test op een echte telefoon in de app is niet gedaan. De Meta-koppeling geeft geen paginaweergaven per regio en geen websitelink per advertentie. De Shopify-koppeling van de small-business-plugin vroeg om opnieuw inloggen; de andere Shopify-koppeling werkte wel. Stap B (dashboard-sync) en publicatie van het dashboard zijn overgeslagen: dit account heeft op het dashboard alleen reageerrechten (andere organisatie).

**Update 04-12, 16:40:** de sessiedata is inmiddels bijgewerkt (92 sessies vandaag), en het testbezoek staat er nog steeds niet in. Dat past bij bevinding 3, maar het is geen hard bewijs: Shopify kan headless Chrome ook als bot wegfilteren.

## Bronnen
- **Meta, alleen-lezen koppeling** (act_581294088143656): meta_insights per account, campagne en dag 20-11 t/m 03-12, met uitsplitsingen naar apparaat, plaatsing, land en regio, plus unieke linkklikken; meta_activities 27-11 en 28-11; meta_campaigns (status op 04-12).
- **Shopify, ShopifyQL:**
  - sessies per utm_campaign, utm_source/medium, land, apparaat en landingspagina, en per dag, 20-11 t/m 04-12;
  - `sales` orders;
  - `web_performance` page_loads.
- **Shopify Admin API:** `consentPolicy`, gelezen op 04-12.
- **GA4-property 476032345 (analytics-mcp):** sessies per campagne, kanaal en land; purchase, begin_checkout en add_to_cart, 20-11 t/m 03-12.
- **Live test** higrip.nl, 04-12 rond 16:07: Chrome headless, leeg profiel, user-agents Facebook-app Android en Instagram-app iPhone, netwerklog en screenshot.
- **Page-speedmeting** 07-12: Chrome headless op de live homepage, leeg profiel; de HTML onderschept en bij de nieuwe variant de snippet in de head gezet; 2 runs per variant met mobiele vertraging zoals Lighthouse; daarna Accepteren en een tweede bezoek om het extra script te meten.
- **Shopify Help Center** (gelezen 04-12):
  - [Session cookie rotation](https://help.shopify.com/en/manual/reports-and-analytics/discrepancies/session-cookie-rotation)
  - [Privacy settings](https://help.shopify.com/en/manual/privacy-and-security/privacy/customer-privacy-settings/privacy-settings)
- **Locatie-instelling Meta:** [Jon Loomer: big change to Meta ads location targeting](https://www.jonloomer.com/big-change-to-meta-ads-location-targeting/)

## Aantekeningen
