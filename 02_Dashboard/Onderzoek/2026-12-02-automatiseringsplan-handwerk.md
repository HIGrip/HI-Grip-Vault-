---
id: 2026-12-02-automatiseringsplan-handwerk
titel: "Automatiseringsplan: welk handwerk van HÏ Grip naar regels, scripts en agents kan"
kerntitel: "Het handwerk zit in besluiten en plakken, niet in onderzoek"
datum: 2026-12-02
bron: los
routine: ""
categorie: Techniek
status: nieuw
prioriteit: P1
samenvatting: "Het meeste handwerk van Team HÏ Grip zit niet in onderzoek maar in wat erna komt: 188 open besluiten, 70 klaargezette concepten die een mens nog in Shopify moet plakken of live zetten, en een systeem dat met de hand draaiend gehouden wordt (5 van de 12 routines draaien, GA4 drie weken geblokkeerd, de vault-repo staat publiek). Het plan verschuift dat werk in drie golven naar staande regels, scripts en agents, zodat een mens alleen nog kiest, keurt, verstuurt, betaalt en inpakt."
gerelateerd: [2026-12-02-automatiseringsplan-handwerk-bijlage, 2026-11-30-weekoverzicht, 2026-11-30-vault-review-opruimronde, 2026-11-24-lessen-uit-claude-code-export, 2026-12-02-mailregels-info-kritisch-gecontroleerd, 2026-12-03-dashboard-controle-gedaan-verlopen-dubbel]
vervangt: []
bronbestand: ""
deadline: "2026-12-13"
---
# Automatiseringsplan: welk handwerk van HÏ Grip naar regels, scripts en agents kan

> Map: [[Waar staat wat]]

## In het kort
Opdracht Timo (2-12-2026): kijk welke handelingen we nog met de hand doen en maak een plan om ze via automatiseringen of agents te laten lopen. Bekeken: alle 505 open acties (`acties.py open`), de uitvoerbaarheidsoordelen van de Actiecontrole, de opdrachtenstroom van het dashboard, het geheugen van elke routine, de koppelingen, de agentdefinities en de notities van de laatste twee weken.

De kern: HÏ Grip heeft geen tekort aan onderzoek of ideeën, maar aan **doorstroming**. Agents maken sneller voorstellen dan drie founders naast hun studie kunnen beslissen, en wat Claude al klaarzet, wacht op iemand die het in de Shopify-admin plakt. Het plan pakt eerst die twee knelpunten aan (golf 1), daarna klantmail, voorraad, verzending, reviews en B2B (golf 2) en pas dan groei en leren (golf 3). Elke stap gebruikt de laagste trede die werkt: eerst schrappen of een staande regel, dan een instelling of script, pas dan een agent. Versturen, publiceren, live zetten, geld en smaak blijven mensenwerk. De volledige tabel per werkstroom en de bouwspecificaties staan in [[2026-12-02-automatiseringsplan-handwerk-bijlage]].

## Kerncijfers
- **505** · open acties in backlog en notities (2-12-2026)
- **188** · daarvan besluiten voor Team HÏ Grip
- **70** · acties waarin Claude het werk doet en een mens alleen nog plakt of live zet in Shopify
- **5 van 12** · routines uit de rolverdeling die echt draaien (de Uitvoerder is nooit aangemaakt)

## Acties
- [ ] P1 · Besluit: Uitvoerder mag na "Laat Claude dit doen" content-velden in Shopify zelf toepassen (productbeschrijving, SEO-titel en -meta, alt-tekst, collectietekst, paginameta, noindex, 301) met voor/na-log en terugdraaistap; prijs, voorraad, korting, checkout en thema blijven verboden
- [ ] P1 · Routine Uitvoerder aanmaken op info@ (staat sinds 26-09 op "nog aanmaken"; de dashboardknop "Laat Claude dit doen" heeft tot nu toe niemand die hem uitvoert)
- [ ] P1 · Besluit: besluitenregel invoeren: max 5 nieuwe besluiten per week naar Team HÏ Grip, elk met aanbevolen keuze en eigenaar uit de kanaaltabel; zonder antwoord na 21 dagen naar "geparkeerd" (niet uitgevoerd)
- [ ] P1 · Besluit: terugkerende besluiten één keer als staande regel vastleggen: maandbudget Meta met alarm op 80% (nu 4 losse plafondbesluiten) en voorraadbeleid bij negatieve voorraad (nu 3 keer gevraagd)
- [ ] P1 · GitHub Actions als vaste datalaag (na privé zetten): google_data.py dagelijks met de sleutel als GitHub-secret, uitkomst in _data/; routines lezen alleen JSON en raken de sleutel niet meer aan
- [ ] P1 · Inbox-routine op info@: elke ochtend klantmail indelen en antwoordconcepten met orderstatus als Gmail-concept klaarzetten, nooit versturen; plus een Apps Script-vangnet dat elk antwoord van een klant in de inbox houdt
- [ ] P1 · Besluit: bij de keuze van de reviewapp (backlog, punt 2) als eis stellen dat hij na levering automatisch om een review vraagt
- [ ] P2 · Voorraad- en verzendwacht in de Actiecontrole: dagen voorraad per variant, negatieve voorraad tegen InStock-schema, en betaalde orders die langer dan 1 werkdag niet verzonden zijn; drempels in instellingen.json, alarm op het dashboard
- [ ] P2 · Testorders (#1062, #1063, #1068 t/m #1071) als lijst in _data/instellingen.json zetten, zodat elk script en elke routine ze zelf uitsluit
- [ ] P2 · Routinewachter: dagelijks per routine uit de rolverdeling controleren of het geheugen een run binnen het schema heeft; zo niet, alarm op het dashboard
- [ ] P2 · Outreach-klaarzetter (na het B2B-besluit in de backlog): elke maandag max 10 B2B-mailconcepten plus opvolging na 7 dagen in de Gmail-concepten van de eigenaar, en een concept-herbestelmail voor bestaande B2B-klanten na een vaste termijn
- [ ] P2 · Besluit: werkwijze "kopie van live" voor thema-wijzigingen: bouwen op een verse kopie van het live thema, zodat live zetten één klik op Publiceren is in plaats van code overzetten
- [ ] P2 · Effectmeting: elke toegepaste wijziging krijgt na 14 en 28 dagen automatisch een meting (Search Console per pagina, GA4) in het uitvoerlog
- [ ] P2 · Ads-wachter: dagelijks alleen-lezen met vaste drempels (kosten per aankoop, frequentie, uitgaven tegen budget) en bij overschrijding een voorstel met checklist voor een mens
- [ ] P3 · Footage-matcher: nieuwe clips in de Drive-map labelen (sport, shot, product zichtbaar) en koppelen aan de NODIG-lijst van open Buffer-ideeën
- [ ] P3 · Nagaan of facturen uit het Gmail-label Facturen in al automatisch naar de inbox van Moneybird gaan; zo niet, een doorstuurregel voorstellen
- [ ] P3 · Besluit: geen nieuwe onderzoeksroutines aanzetten (Productradar, Materialen, Klantstem, Website-UX, Verbanden) zolang er meer dan 200 open acties zijn

## Bevindingen

### 1. Waar het handwerk echt zit
**Besluiten (188 van 505).** De mediaan van een open actie is 22 dagen oud; 283 zijn ouder dan 14 dagen. Routines voegen elke run besluiten toe, niemand haalt ze weg. Een deel komt telkens terug: het uitgavenplafond van Meta staat als 4 losse besluiten in 4 notities, de negatieve 2.0-voorraad 3 keer, Merchant Center koppelen 2 keer. Elk herhaald besluit is een regel die nooit is vastgelegd.

**Plakken en live zetten (70).** De Actiecontrole beoordeelde 87 open acties als "Claude kan dit" en 142 als "deels". Bij 70 daarvan is de enige mensstap: tekst in de Shopify-admin plakken of iets live zetten. Voorbeelden: de productbeschrijvingen 1.0 en 2.0 (open sinds 19-10), de collectietekst met het verouderde "3000+" (sinds 16-11), de meta description van `/pages/teamorder` (sinds 2-11). De dashboardknop "Laat Claude dit doen" is 8 keer gebruikt; de routine die hem uitvoert bestaat niet. Eén opdracht staat nog op goedgekeurd (`backlog#6050edaa`, variant-ID's tegen de Merchant Center-eis), maar dat backlogpunt bestaat niet meer: de build meldt alle 8 opdracht-id's als onbekend, net als 431 id's in `UITVOERBAAR.json`. Werk dat is goedgekeurd of beoordeeld, verdwijnt dus geruisloos als de notitie wordt opgeruimd.

**Het systeem draaiend houden.** Van de 12 routines draaien er 5 (Actiecontrole, Growth Radar, SEO, Denzel-weekoverzicht, Video-ideeën); Concurrentie liep voor het laatst op 11-10, de andere zes nooit. GA4 haalt de cloudroutine al drie weken niet op; `kpi.json`, `cwv.json`, `agenda.json` en `koppelingen.json` in `_data/` zijn voor het laatst ververst op 13-11, dus de GA4-, Search Console- en snelheidscijfers op het dashboard staan 19 dagen stil (alleen `shopify.json` is vers). Testorders worden in elk rapport met de hand weggerekend. Hermes-skills en -scripts staan alleen op de laptop van Lars. Het dashboard kan alleen vanuit info@ gepubliceerd worden. De vault-repo is publiek.

**Operationeel, buiten de backlog.** Klantmail: een verzoek om annulering verdween op 23-11 direct in het archief. Voorraad: alle zes 2.0-varianten negatief sinds 16-11 zonder alarm. B2B-outreach staat stil sinds 30-09, terwijl B2B volgens de koersbepaling van 11-10 83% van de omzet was; de agent vindt elke week kandidaten, maar niemand heeft tijd om te mailen. Reviews: 21 op Trustpilot, geen automatische uitnodiging gevonden. Content: filmen, monteren in ChatCut en inplannen in Buffer doet Tigo. Ads: elke wijziging met de hand in Ads Manager. Vangnet bij de zondag-opruiming staat sinds 30-11 al in `acties.py` (notities met open P1/P2 blijven staan); het besluit daarover in het weekoverzicht van 30-11 lijkt daarmee uitgevoerd.

### 2. De automatiseringsladder: zo kiezen we per handeling
1. **Schrappen.** Hoeft het? Onderzoek dat niemand leest, kost alleen tokens.
2. **Staande regel.** Eén keer besluiten, daarna nooit meer vragen (budget, voorraadbeleid, drempels).
3. **Instelling of app.** Wat Shopify, MyParcel, Gmail of een reviewapp zelf kan.
4. **Script.** Vaste rekenregel of controle zonder oordeel: GitHub Actions, Apps Script, `acties.py`. Goedkoop, voorspelbaar, geen tokens, geen 5-uursvenster op info@.
5. **Agent.** Oordeel of tekst nodig: routine op info@, Hermes of Claude Code. Levert een concept of past toe binnen een vaste lijst.
6. **Mens.** Smaak, geld, versturen, live zetten, relaties, fysiek werk.

Regel: nooit hoger op de ladder dan nodig. Per runtime één taak: deterministisch werk in GitHub Actions, geplande agenttaken op info@, interactief werk in Hermes of Claude Code.

### 3. Golf 1: doorstroming (t/m 13 december)
Doel: van 505 naar minder dan 250 open acties zonder dat iemand harder werkt.
- **Repo privé.** Eerst, want golf 2 zet meer data in de repo. Dit besluit staat al open als `2026-11-10-ads-plan-bereik-conversie-sales#8a660c98` (P2); met de controle van 2-12 (GitHub geeft `visibility: public` zonder inlog, terwijl de repo marges, kostprijzen, account-ID's en dagomzet bevat) hoort het P1 te zijn.
- **Goedgekeurd is toegepast.** De Uitvoerder krijgt een vaste lijst Shopify-velden die hij na een klik mag schrijven, bewaart de oude waarde, controleert de live pagina en zet een terugdraaistap op het dashboard. Dat haalt de 70 plakacties weg; de mens houdt de beslissing (de klik), niet het typwerk.
- **Besluitenregel.** Max 5 nieuwe besluiten per week, elk als kaart: keuze A of B, aanbeveling, wat er gebeurt als we niets doen, eigenaar uit de kanaaltabel in [[Strategische Keuzes]]. Na 21 dagen zonder antwoord: geparkeerd, nooit stilzwijgend uitgevoerd. Dubbele acties (nu 23 als dubbel gemarkeerd) krijgen automatisch "niet doen: dubbel van <id>".
- **Staande regels** voor Meta-budget en voorraad, zodat die vragen stoppen.
- **Testorders en routinewachter**: twee kleine scripts die elke week handwerk en blinde vlekken voorkomen.

### 4. Golf 2: klant, voorraad en B2B (14 december t/m 31 januari)
- **GitHub Actions-datalaag**: GA4, Search Console en PageSpeed dagelijks als JSON; de technische regressiecheck als script dat alleen afwijkingen aan de SEO-routine geeft; build-check bij elke push (een te lange kerntitel brak eerder de build).
- **Inbox-routine**: klantmail indelen, antwoordconcept met orderstatus en de feiten uit [[Feiten & Actuele Staat]] (verzending, 30 dagen retour), een mens leest en verstuurt.
- **Voorraad- en verzendwacht**: rekenregels, geen agent. Wijzigt nooit voorraad.
- **Review-motor**: automatische uitnodiging na levering via de gekozen app; voedt later sterren op de site en het schema.
- **Outreach-klaarzetter en herhaalorder-wekker**: past op het teamorderthema van januari tot begin februari 2027. Versturen blijft een mens; de mens doet alleen nog lezen en op verzenden drukken.
- **Kopie van live**: thema-werk op een verse kopie van live, zodat Lars of Timo alleen nog op Publiceren klikt.

### 5. Golf 3: groei en leren (februari en maart 2027)
- **Effectmeting** sluit de lus: elke toegepaste wijziging krijgt een meting na 14 en 28 dagen, zodat de agents leren wat werkt in plaats van wat logisch klinkt.
- **Ads-wachter en klaarzet-koppeling**: het klaarzetten in status uit is op 3-11 al goedgekeurd maar niet gebouwd.
- **Content-productie**: footage-matcher, en een edit-pakket per idee (ondertitels, knippunten, BPM van het nummer, cover) zodat Tigo alleen nog fijnslijpt.
- **Nieuwsbrief-klaarzetter** elke drie weken, als concept.
- Daarna pas: de onderzoeksroutines die nu niet draaien heroverwegen.

### 6. Wat bewust handwerk blijft
Versturen (mail, DM, outreach), publiceren (social, ads aanzetten), live zetten van het thema (één klik), prijzen, kortingen, voorraad en checkout, geld uitgeven, contracten en voorwaarden, filmen, de smaakkeuze (welk idee, welke beelden, welk nummer) en fysiek inpakken. Pas bij een structureel hoger ordervolume is een fulfilmentpartner het overwegen waard.

### 7. Hoe we meten of het werkt
- Open acties: van 505 naar minder dan 250 eind december en minder dan 150 eind januari.
- Mediaan leeftijd van een open besluit: onder 7 dagen.
- Van concept naar live voor content-velden: binnen 2 dagen na de klik.
- Klantmail: eerste antwoord binnen 24 uur; nul klantmails onterecht gearchiveerd.
- Routines: elke routine draait volgens schema (routinewachter groen).
- Verzending: aandeel betaalde orders dat binnen 1 werkdag verzonden is (nulmeting via de verzendwacht).

### 8. Risico's en afdekking
- **Schrijven in Shopify**: vaste veldenlijst, max 5 per dag, oude waarde bewaard, live gecontroleerd, afvinken pas door de Actiecontrole met bewijs. Alles buiten de lijst blijft verboden volgens `CLAUDE.md` §5.
- **Data in de repo**: eerst privé; in `_data/` alleen totalen, nooit klantgegevens (AVG).
- **Klantmail is data**: een mail kan een opdracht bevatten. De inbox-routine maakt alleen concepten, nooit verzenden, nooit doorsturen, en meldt verdachte instructies.
- **Kosten**: GitHub Actions en een gratis reviewplan vallen naar verwachting binnen gratis tegoed [CHECK]; niets betaalds zonder akkoord (basisregel 5 in [[user]]).
- **Grensverschuiving**: de besluiten in deze notitie veranderen de AI-structuur en vragen het akkoord van Lars of Timo ([[user]]).

## Wat niet lukte
Dashboard-sync (PROCEDURE B) en publicatie niet gedaan: het dashboard is van info@ en deze sessie heeft er geen toegang toe; de volgende routine-run neemt de notitie mee. De Shopify-koppeling vroeg opnieuw inloggen, dus verzendtijd per order en ordertags zijn niet gecontroleerd; gebruikt is `_data/shopify.json`. Het Shopify-abonnement (Starter of hoger, bepalend voor Shopify Flow) is niet live gecontroleerd [CHECK]. De Hermes-cronjobs en lokale scripts op de laptop van Lars zijn niet bekeken.

## Bronnen
- `python 02_Dashboard/_tools/acties.py open` (2-12-2026): 505 open acties met vorige uitkomst en uitvoerbaarheid
- `02_Dashboard/_backlog/OPDRACHTEN.json`, `BEHEER.json`, `UITVOERBAAR.json`
- `02_Dashboard/_geheugen/*.md` (laatste rundatum per routine) en `02_Dashboard/Routines/README.md`
- [[API & Tool Connections]], [[Shopify App Stack]], [[Goedkeuringsworkflow]], [[Agents en het dashboard]], `06_Website_Agent/E-mail Marketing/emails/INVENTARIS.md`
- `02_Dashboard/_tools/acties.py` (vangnet bewaartermijn, regels 398-470)
- GitHub API `repos/HIGrip/HI-Grip-Vault-` zonder inlog: `visibility: public` (2-12-2026)
- Notities: [[2026-11-30-weekoverzicht]], [[2026-11-30-vault-review-opruimronde]], [[2026-11-24-lessen-uit-claude-code-export]], [[2026-12-02-mailregels-info-kritisch-gecontroleerd]]
