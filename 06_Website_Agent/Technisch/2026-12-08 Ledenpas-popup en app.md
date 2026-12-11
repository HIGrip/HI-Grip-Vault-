---
status: live sinds 2026-12-11
datum: 2026-12-08
eigenaar: Website Agent + Design Agent
---

# Ledenpas-popup en app

De nieuwe nieuwsbriefpopup: een ledenpas die 15% korting op de hele bestelling geeft. Vervangt op termijn de popup van SendWILL. Ontwerp: 12.2 "Omdraaien" uit het artifact *Ledenpas op homepagina* (https://claude.ai/artifact/JHxP29WQMQarcFEvtexc3E), gekozen door Timo op 8-12-2026.

## Stand op 8-12-2026

| Onderdeel | Stand |
|---|---|
| Popup in het werkthema | Staat erin, standaard uit en in testmodus |
| App (Cloudflare Worker) | Code geschreven, nog niet uitgerold en nog niet uitgevoerd |
| Shopify-app in het Dev Dashboard | Nog niet aangemaakt |
| Welkomstmail met de code | Nog niet geregeld |
| Live | Niets |

## Popup

- Sectie `sections/hi-ledenpas.liquid` in werkthema `205342998855`, toegevoegd aan de footergroep (`sections/footer-group.json`, sleutel `hi_ledenpas`).
- Bekijken: `https://hi-grip.myshopify.com/?preview_theme_id=205342998855&ledenpas=1`. Ook te openen via een link naar `#ledenpas` en in de thema-editor door de sectie aan te klikken.
- De popup zit in een `<template>` en wordt bij openen aan de `<body>` gehangen. Reden: de footergroep heeft `content-visibility`, daarbinnen blijft een vast element onzichtbaar.
- Testmodus (instelling "Koppeling"): aan = er wordt niets verstuurd en de voorbeeldcode verschijnt. Uit = POST naar `/apps/ledenpas` met `{ "email": "..." }`; antwoord `{ "code": "..." }` of `{ "melding": "..." }`.
- Na inschrijven brengt de knop je naar `/discount/CODE?redirect=...`, waardoor de korting bij het afrekenen klaarstaat.
- De popup wacht tot de cookiebanner weg is en onthoudt 14 dagen dat iemand hem wegklikte (instelbaar).
- Afwijkingen van [[Sectieformat — standaard instellingen]]: kleuren en knopstijl zijn niet instelbaar (de witte kaart met zwarte pas is het ontwerp) en niet elke instelling bestaat dubbel voor telefoon en laptop. De 15% op de pas en de knoptekst "Activeer mijn pas" zijn geel `#CCFF00` op verzoek van Timo; dat wijkt af van de CTA-regel zwart op wit of wit op zwart.

## App

Bestanden in `06_Website_Agent/Technisch/ledenpas-app/`: `worker.js`, `wrangler.toml`, `shopify.app.toml`.

Wat de Worker per inschrijving doet:
1. Controleert de handtekening van de app proxy en het winkeldomein.
2. Zoekt de klant op mailadres. Heeft die al een code, dan komt dezelfde code terug.
3. Maakt de klant aan of zet de marketingtoestemming op ingeschreven (enkele opt-in).
4. Maakt één korting met één code: 15% op alles, één keer te gebruiken, geen minimum, geen einddatum, op naam van de klant en te combineren met bundels en andere kortingen (in de code sinds 10-12, nog niet uitgerold).
5. Bewaart de code in het klant-metafield `higrip.ledenpas_code`. Er is geen eigen database.

Keuzes en waarom:
- **Eén korting per inschrijver** in plaats van codes toevoegen aan één korting. Toevoegen (`discountRedeemCodeBulkAdd`) verwerkt Shopify op de achtergrond; dan is niet zeker dat de code al werkt als de bezoeker doorklikt. Gevolg: de kortingenlijst in Shopify groeit met één regel per inschrijver, elk met de titel "Ledenpas CODE".
- **Rechten:** alleen `read_customers`, `write_customers`, `write_discounts`.
- **AVG:** de Worker logt geen mailadressen. De toestemming volgt uit het versturen van het formulier, met de link naar het privacybeleid erbij.

Gecontroleerd: de handtekeningberekening geeft dezelfde uitkomst als het voorbeeld in de Shopify-documentatie; de gebruikte velden bestaan in het Admin-schema (API 2026-10). Niet gecontroleerd: de Worker zelf is nog nooit uitgevoerd.

## Installatie (door een mens)

Geheimen, accounts en toestemmingen zet een mens. Een agent typt geen sleutels in.

1. **Cloudflare:** maak een Worker `higrip-ledenpas` aan en plak `worker.js` erin (dashboard, Workers & Pages). Noteer het adres `https://higrip-ledenpas.<account>.workers.dev`.
2. **Shopify Dev Dashboard:** maak een app "HI Grip Ledenpas" aan voor de eigen organisatie. Zet in een nieuwe versie de rechten en de app proxy uit `shopify.app.toml` (prefix `apps`, subpad `ledenpas`, adres van de Worker). Vraag toegang tot beschermde klantgegevens aan voor het mailadres. Installeer de app op de winkel.
3. **Cloudflare, Variables and Secrets:** zet `SHOPIFY_CLIENT_ID` en `SHOPIFY_CLIENT_SECRET` als Secret en de overige waarden uit `wrangler.toml` als tekst.
4. **Testen op het werkthema:** zet in de sectie Testmodus uit en loop de testlijst hieronder door.
5. **Live:** alleen op opdracht van wie daarover beslist. Eerst de SendWILL-popup uit, dan deze aan.

## Testlijst

- [ ] Nieuw adres: code verschijnt, klant staat in Shopify als ingeschreven met tag `ledenpas`.
- [ ] Zelfde adres opnieuw: dezelfde code komt terug, geen tweede korting.
- [ ] Bestaande klant zonder code: krijgt een code.
- [ ] Knop "Shop met 15% korting": korting staat in de winkelwagen en bij het afrekenen, ook met de Section Store-winkelwagen.
- [ ] Code werkt één keer.
- [ ] Zes keer snel achter elkaar inschrijven: de zesde wordt geweigerd.
- [ ] Worker uit: de popup toont de foutmelding en blijft bruikbaar.
- [ ] Telefoon stap 2 en 3, toetsenbordbediening en de `/en`-versie.

## Open besluiten

- [ ] P2 · Codeformaat bevestigen (nu `HIGRIP-` plus 4 tekens)
- [ ] P2 · Bestaande klanten ook 15% of alleen nieuwe inschrijvers (nu: iedereen één keer)
- [x] P2 · Combineren met bundels: ja (besluit Timo 10-12-2026)
- [ ] P2 · Welkomstmail met de code: pakt SendWILL nieuwe Shopify-inschrijvers op, of via Shopify Email
- [ ] P3 · Klopt "elke drie weken een mail met tips" en krijgen leden echt early access (staat in de popuptekst)

## Bevindingen SendWILL (8-12-2026, alleen gelezen)

- De editor heeft eigen CSS maar geen eigen HTML of JavaScript; de pas met omdraaien is daar niet te bouwen. De knop na inschrijven kan alleen sluiten of naar een vaste link.
- Plan & Quota toont "popup subscription 10/30"; dat lijkt een maximum van 30 inschrijvingen per maand.
- De huidige popup: 45 inschrijvers bij ruim 4.900 weergaven, 0 gebruikte codes.

## Test 2026-12-09 (werkthema, niet live)

App `HI Grip Ledenpas` staat in het Dev Dashboard en is geïnstalleerd; Worker `higrip-ledenpas` draait op Cloudflare (account HÏ Grip) met app proxy `/apps/ledenpas`. Testmodus in het werkthema `205342998855` staat uit (themacommit 75f83f66); de popup zelf staat nog uit.

- Route winkel naar Worker werkt; een verzoek zonder handtekening rechtstreeks op de Worker wordt geweigerd (401).
- Fout mailadres geeft de juiste melding (400).
- Nieuwe inschrijving maakt een klant (tag `ledenpas`, ingeschreven, single opt-in), een kortingscode (15%, 1 keer, alle producten, combineert met niets, geen einddatum) en het metafield `higrip.ledenpas_code`.
- Hetzelfde adres opnieuw geeft dezelfde code terug.
- Popup op laptop: stap 1, 2 en 3 doorlopen met echte code; de shopknop zet de code in de winkelwagen.
- De toegang tot beschermde klantgegevens bleek geen blokkade: klant opzoeken en aanmaken werkt.

Niet getest: telefoon stap 2 en 3, toetsenbord, `/en`, afrekenen met de code, de limiet van 5 per minuut, samenloop met de SendWILL-popup.

Opruimen: één proefklant (tag `ledenpas`) en kortingscode `HIGRIP-NZ6G` staan in de winkel. Het lokveld tegen bots zit alleen in de popup, niet in de Worker.

### Telefoon en toetsenbord (2026-12-09, 375x812)

- Stap 1, 2 en 3 werken; alles past binnen het scherm, geen zijwaarts scrollen.
- Leeg versturen toont "Vul je mailadres in."; versturen met Enter werkt; Escape sluit de popup.
- Na inschrijven staat `hlp-lid` in de browser, zodat de popup niet vanzelf terugkomt.
- `/en`: de popup opent, maar alle tekst is Nederlands. Vertalen moet nog, of de popup op `/en` uitzetten.
- Het kopieericoon op de pas is 23 px; te klein om makkelijk te raken. De tekstlink "Kopieer code" eronder is wel groot genoeg.
- Na stap 3 ging de focus naar de cookiemelding. Dat speelde met `?ledenpas=1`, waarbij de popup over de melding heen ligt; opnieuw bekijken zonder melding.
- In de preview dekt de Shopify-previewbalk de onderste 68 px af; dat is er voor bezoekers niet.

Niet getest: echt toestel, schermlezer, afrekenen met de code, de limiet van 5 per minuut, samenloop met de SendWILL-popup.

### Talen (2026-12-09)

De winkel biedt twee talen: Nederlands (hoofdtaal) en Engels. Live thema is op deze datum `206420508999`; werkthema blijft `205342998855`.

- **Ledenpas-popup:** tweetalig in het werkthema (themacommit 4419af36). Nederlands komt uit de sectie-instellingen en blijft in de editor aanpasbaar. Elke andere taal komt uit `locales/en.default.json`, sleutel `hi_ledenpas` (30 teksten, ook foutmeldingen en schermlezerlabels). Een Nederlandse tekst wijzigen in de editor wijzigt de Engelse dus niet mee.
- Buiten het Nederlands toont de popup zijn eigen vertaalde foutmelding in plaats van de Nederlandse melding van de Worker.
- De link naar het privacybeleid volgt nu de taal (`/en/policies/privacy-policy`).
- Gecontroleerd in de preview: `/en` volledig Engels, geen ontbrekende vertalingen; `/` ongewijzigd Nederlands. Inschrijven op `/en` is niet opnieuw doorlopen.
- **Cookiebanner:** is van Shopify zelf en staat al in beide talen. Nederlands heeft de eigen tekst ("Cookies voor een betere ervaring"), Engels de standaardtekst van Shopify ("Cookie consent"). Een eigen Engelse tekst zet je in de admin bij Instellingen, Klantprivacy, Cookiebanner; dat kan niet via het thema.

## Combineren met bundels en vervolg (2026-12-10)

Besluiten Timo: de 15% combineert met de bundels; de popup gaat na de nieuwe homepage naar een verse kopie van live (nooit `205342998855` publiceren); daarna SendWILL-popup uit en deze aan.

Getest met `HIGRIP-NZ6G` in de live winkelwagen (2.0 zwart, 3-pack):
- Alleen combineren met productkorting is niet genoeg: de code wordt geweigerd. De Section Store-korting telt als product-, bestel- en verzendkorting, dus alle drie moeten aan.
- Met alle drie aan: €44,95 wordt €38,21.
- Gevolg: de code stapelt ook met codes die zelf mogen combineren (met `MIKE10` erbij: €33,72).
- Daarom staat de code voortaan op naam van de klant. De winkelwagen accepteert hem dan nog steeds; het afrekenen met een ander mailadres is nog niet getest.
- Bijvangst: `JAYJAY15` wordt bij een 3-pack geweigerd. Andere codes zonder combineren met bestelkortingen hebben waarschijnlijk hetzelfde.

Nog te doen: de nieuwe `worker.js` in Cloudflare plakken. Claude in Chrome was op 10-12 niet verbonden.

### Welkomstmail (2026-12-10)

Wens Timo: code én knop in de mail. Alleen als dat niet kan: knop "Bekijk mijn pas" die de popup opent. SendWILL blijft voor de nieuwsbrieven; geen extra maildienst.

Opzet: de Worker zet de code als klanttag `ledenpas-code:HIGRIP-XXXX` (in `worker.js` sinds 10-12, nog niet uitgerold). Een Shopify-automatisering stuurt daarna de mail en leest de code uit `customer.tags`. Die variabele staat in de lijst van Shopify Messaging; `customer.metafields` niet. Knop: `/discount/CODE?redirect=/collections/gripsokken`.

Nog testen: of de automatisering op de tag kan starten, of de tag er bij verzenden al staat, en of SendWILL niet ook een welkomstmail met eigen code stuurt. Bestaande ontwerpen: `E-mail Marketing/emails/nieuwsbrief-bedankt/`.

### Uitgerold en gecontroleerd (2026-12-10, avond)

- De nieuwe `worker.js` draait in Cloudflare (versie `fd3ebe39`). Dit vervangt de eerdere opmerkingen "nog niet uitgerold". Getest met een proefadres van HÏ Grip: code `HIGRIP-J8U2`, opnieuw inschrijven geeft dezelfde code.
- Cloudflare heeft geen `RATE_LIMIT`-binding; alleen de eenvoudige rem in de code werkt.
- **SendWILL** kan de welkomstmail niet sturen: de welkomstflows starten alleen bij "Email subscription via popup" van SendWILL zelf en bij eigen flows kies je uit sjablonen. Actief zijn Welcome New Subscribers en Bedankt voor het aanmelden; die raken inschrijvers van de ledenpas dus niet.
- **Shopify Messaging is niet geïnstalleerd.** Nodig voor de welkomstmail; installeren op akkoord van Timo.
- **Afzender:** de drie DNS-records voor `mailert39` in Shopify kloppen. Twee records voor het reservedomein (`pdk1` en `pdk2` onder `_domainkey.mailery4p`) ontbreken; Shopify noemt dit "update aanbevolen".
- DMARC staat op `p=reject`. Op het hoofddomein staat een los DKIM-record, vermoedelijk van Google en op de verkeerde plek; `google._domainkey` is leeg. Nog na te kijken in Google Admin.
- **Shopify Messaging geïnstalleerd** op 10-12, akkoord Timo. Een eigen automatisering op een klanttag vraagt ook de app **Shopify Flow**; die is nog niet geïnstalleerd.
- Let op: na de installatie staat de oude automatisering "Bedankmail bij klanttag early-access" op Actief ("laatst geactiveerd 2 minuten geleden"). De mail erin staat op Concept.
- **Shopify Flow geïnstalleerd** (akkoord Timo) en de oude "Bedankmail bij klanttag early-access" uitgezet. Alle oude workflows staan op Inactief. Dit vervangt de twee punten hierboven.
- **Workflow "Welkomstmail ledenpas"** staat klaar en is **niet ingeschakeld**: klanttag toegevoegd, tag begint met `ledenpas-code:`, dan de mail "Je code van HÏ Grip". Bron van de mail: `E-mail Marketing/emails/ledenpas-welkom/mail.liquid`. Zonder code in de tag valt de mail terug op de knop "Bekijk mijn pas" (`?ledenpas=1`); die werkt pas als de popup in het live thema staat.
- Nog testen: de workflow kort aanzetten en een proefinschrijving doen met een eigen adres. Nog niet gezien: de mail met echte code, aankomsttijd en map in Gmail.
- **Mailtest geslaagd (10-12, 17:04):** proefadres van HÏ Grip, code `HIGRIP-9V9H` in de mail, binnen circa 3 seconden in de inbox, Gmail-categorie Updates. De kortingslink komt uit op de collectie en zet de code klaar. Let op: verzonden van en naar info@higrip.nl, dus de Gmail-map zegt nog weinig over klanten. Daarna de afmeldlink vertaald; die versie is niet opnieuw verstuurd.
- Workflow weer **uit**; de mail staat op Actief. Bij live gaan alleen de workflow inschakelen.
- Op te ruimen: codes `HIGRIP-NZ6G`, `HIGRIP-J8U2`, `HIGRIP-9V9H` en drie proefklanten.

### Testronde (2026-12-10, avond)

Volgens Timo gaat de nieuwe homepage niet live; daarom wacht de popup daar niet meer op. Testthema: **`206497972551` "Ledenpas test 10-12-2026"**, kopie van live `206448394567`, popup erin en uit. Testlink: `https://www.higrip.nl/?preview_theme_id=206497972551&ledenpas=1`.

| Test | Uitkomst |
|---|---|
| Drie stappen, laptop 1280 en telefoon 375 | Goed, geen zijwaarts scrollen |
| `/en` met inschrijving | Goed, Engels |
| Vanzelf verschijnen | Na 8,5 seconden; blijft weg na sluiten op de volgende pagina |
| Foutmeldingen en storing van de app | Goed, daarna opnieuw inschrijven lukt |
| Rem op misbruik | Zesde poging binnen een minuut geweigerd (429) |
| Korting 2.0 zwart | 1 paar €15,26, 3-pack €38,21, 5-pack €59,46 |
| Checkout 1.0 3-pack tot het betaalscherm | €30,56, verzending gratis via de bundel, niet betaald |
| Twee passen in één bestelling | Winkelwagen accepteert beide, checkout weigert de pas van het andere mailadres |
| Ander mailadres bij de checkout | Code vervalt; met het juiste adres komt hij terug |

Hersteld in de sectie (in `205342998855` en `206497972551`): pas viel bij 800 tot 1060 px deels buiten beeld; kruisje viel onder 375 px over de zwarte pas.

Niet getest: eenmalig gebruik (vraagt een echte bestelling), echt toestel, snelle betaalknoppen, samenloop met SendWILL, mail naar een gewoon Gmail-adres.

Bijvangst: de 2.0-productpagina noemt €4,50 verzending, de checkout rekende €5,00 als basistarief voor Nederland (gezien bij 1.0; de verzendberekening gaf voor 2.0 hetzelfde).

Restje: `assets/hi-ledenpas-src.txt` staat nog in `205342998855` (hulpbestand, mag weg).

### Knop aan de zijkant (2026-12-10)

Op verzoek van Timo, in plaats van een footerlink. Wie de popup wegklikt, ziet links een zwarte knop "15% korting" (Engels: "15% off") die de popup opnieuw opent. Blijft op volgende pagina's staan en verdwijnt na inschrijven. Op telefoon 24 px breed, zodat hij niet over de maatkeuze op de productpagina valt; op laptop 44 px. Instellingen: aan of uit, kant en tekst. Engelse tekst: `hi_ledenpas.lip_tekst`, alleen in thema `206497972551`. Getest in dat thema op telefoon en laptop.

### Snelheid en SEO (2026-12-10)

PageSpeed Insights (Lighthouse 13.7), beide thema's via preview, popup in `206497972551` aanwezig maar automatisch tonen uit.

| Pagina | Live `206448394567` | Met ledenpas `206497972551` |
|---|---|---|
| Home mobiel, twee metingen | 97 en 97, LCP 2,6 s | 94 en 95, LCP 3,0 en 2,9 s |
| Product 2.0 mobiel, één meting | 96, LCP 2,8 s | 99, LCP 2,2 s |
| Home en product laptop | 100 | 100 |
| SEO | 100 | 100 |
| Toegankelijkheid mobiel | 100 | 100 |

- Gewicht: 6,5 kB extra per pagina (gecomprimeerd), ongeveer 9% meer HTML op home. Geen los script of stylesheet.
- Popup automatisch open: één lokale meting op mobiel. Geen lange taken rond het openen, LCP bleef de hero-foto, CLS 0,0002.
- SendWILL in diezelfde lokale metingen: 174 tot 240 kB. Alleen de popup uitzetten haalt dat mogelijk niet weg; de app embed wordt misschien ook door de mails bij verlaten winkelwagens gebruikt. Niet uitgezocht.
- SEO: canonical van `?ledenpas=1` wijst naar de schone URL, titel en H1 ongewijzigd, popuptekst staat in een `<template>`. Op telefoon beslaat de popup 41% van het scherm, met de pas erbij 50%.
- Toegankelijkheid laptop wisselde: 96 bij home met ledenpas en 97 bij product live. Bij home kwam het door de aankondigingsbalk, niet door de popup.
- De eigen metingen zijn afgebroken: Cloudflare gaf het meetprogramma een controlepagina (403). Een gewone browser had er geen last van.

### Maar één pas per bestelling (2026-12-11)

Timo merkte dat passen van meerdere mailadressen in de winkelwagen stapelden. Besluit: mag niet.

- Oorzaak: passen moeten met bestelkortingen mogen combineren, anders werken ze niet met de bundels van Section Store. Daardoor combineren ze ook met elkaar.
- Geprobeerd en afgevallen: alle passen als losse codes onder één korting. Die stapelen ook. De proefkorting "Ledenpas 15%" (`1946837090631`) is uitgezet.
- Oplossing: het script in de sectie houdt alleen de laatste `HIGRIP-`code in de winkelwagen, ook bij een ingetypte code. Getest in `206497972551` op de winkelwagenpagina: 3-pack 2.0 blijft €38,21.
- De echte grens zit in de checkout: een pas werkt alleen op het mailadres waarop hij staat (getest 10-12). Tot dat adres is ingevuld kan de checkout twee ingetypte passen nog tonen. Snelle betaalknoppen zijn niet getest.
- Blijft stapelen: een pas met influencercodes die zelf mogen combineren, zoals `MIKE10`.

## Live sinds 2026-12-11, 13:18

Op akkoord van Timo. Live thema is **`206497972551` "Ledenpas test 10-12-2026"**; het vorige live thema `206448394567` is bewaard. Vooraf vergeleken: alle themabestanden en Engelse vertalingen gelijk, op de ledenpas na.

- Workflow "Welkomstmail ledenpas" staat aan. De SendWILL-popup staat uit; de SendWILL-automatiseringen zijn niet aangepast.
- Getest op live: popup verschijnt vanzelf op telefoon en laptop, inschrijving met een eigen adres gaf `HIGRIP-RM2V`, mail met dezelfde code in de inbox, 3-pack 2.0 €38,21, twaalf pagina's zonder fouten.
- Terugdraaien: `206448394567` publiceren, SendWILL-popup aan, workflow uit.
- Opgeruimd op 11-12: vier proefcodes uitgezet (`NZ6G`, `J8U2`, `9V9H`, `RM2V`) en vier proefklanten verwijderd, op akkoord van Timo.

### Engelse welkomstmail (2026-12-11, klaargezet, nog uit)

- Workflow "Welkomstmail ledenpas Engels" staat uit, mail "Your HÏ Grip code" op concept. Bron: `E-mail Marketing/emails/ledenpas-welkom/mail-en.liquid`.
- Start op de tag `ledenpas-code-en:`. De Nederlandse workflow reageert alleen op `ledenpas-code:` en krijgt die dus niet.
- `worker.js` zet die tag bij een inschrijving vanaf `/en` (via de Referer, of `taal` in het verzoek). **Nog niet uitgerold:** eerst de Engelse workflow aan, anders krijgen Engelse inschrijvers geen mail. Of Shopify de Referer doorgeeft is nog niet getest.

> Map: [[06 Website Agent — Index]]
