---
status: concept, niet live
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
4. Maakt één korting met één code: 15% op alles, één keer te gebruiken, geen minimum, geen einddatum.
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
- [ ] P2 · Combineren met 2+1 gratis en andere productkortingen (nu: niet)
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

> Map: [[06 Website Agent — Index]]
