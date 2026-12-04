---
id: 2026-12-04-ads-teamorder-klikvraagtest-opzet
titel: "Opzet klik-vraagtest teamorders met Meta-ads (8 t/m 20 december, vóór de campagne)"
kerntitel: "€156 voor 13 dagen, voetbal tegen rugby, gemeten op klik en bezoek, niet op bestelling"
datum: 2026-12-04
bron: los
routine: ""
categorie: Social
status: nieuw
prioriteit: P1
samenvatting: "Voorstel voor een kleine klik-vraagtest: 2 advertentiesets (voetbal, rugby) met bestaande beelden en nieuwe tekst naar /pages/teamorder, 13 dagen, €156 uit de €450 (€294 blijft voor januari). Meet interesse (link-CTR, kosten per bezoek), geen bestellingen. Go/no-go-lat op CTR en kosten per bezoek (gepoold over beide sets); sportverschil is richting, geen bewijs. 'Stel samen' en 5+ paar zijn alleen in Meta meetbaar als een mens de aangepaste pixel in Shopify Admin plakt, en tellen bij deze omvang alleen beschrijvend. Een mens zet alles klaar en aan; niets is gedaan."
gerelateerd: [2026-12-04 Teamorder-campagne januari 2027 v2, 2026-12-02-meta-ads-winnaars-en-video-opzet, 2026-11-29-meta-roas-3-plan, 2026-12-04-teamorder-ads-voorstel-meta-inrichting]
vervangt: []
bronbestand: ""
deadline: "2026-12-07"
---
# Opzet klik-vraagtest teamorders met Meta-ads

> Map: [[Waar staat wat]]

Opdracht (Lars, 04-12-2026): "we gaan daarnaast nu ook eerst ads runnen om de vraag te meten met kliks". Plan waar dit vóór valt: [[2026-12-04 Teamorder-campagne januari 2027 v2]] (campagne 1 jan t/m 5 feb 2027, ads €450 vanaf ongeveer 11 jan). Dit is een voorstel en een checklist voor een mens. De Ads Agent heeft niets aangezet, gewijzigd of klaargezet. Meta is alleen gelezen, periode 26-10 t/m 04-12-2026 (vandaag).

## In het kort
1. **Wat de test wel zegt:** trekt een teamordertekst bij koude sporters in voetbal en rugby kliks en bezoeken, tegen welke prijs, en welke van de twee sporten en welke van twee hoeken (gemak of prijs) het beter doet.
2. **Wat de test niet zegt:** of een team bestelt. Een klik is één persoon; een teamorder is een groepsbeslissing van een regelaar met zijn team. Een goede uitslag is dus "er is interesse tegen X euro per bezoek", nooit "er is vraag naar N teamorders".
3. **Omvang:** 2 sets × €6 per dag × 13 dagen = **€156** (uitgavenplafond €160). Verwacht ongeveer 70 tot 150 bezoekers in totaal. Dat is genoeg voor CTR en kosten per bezoek, te weinig voor een harde lat op "Stel samen" of 5+ paar.
4. **Budget:** binnen de €450 van januari. Er blijft **€294** over (ongeveer €11 per dag in plaats van €17). Of dat acceptabel is, is een open besluit (sectie 6).
5. **Start di 8 dec, stop zo 20 dec, beoordeling ma 21 dec** (zelfde dag als de beoordeling van de DM-test).

## 1. Wat de test meet en wat niet

| Signaal | Wat het zegt | Wat het niet zegt |
|---|---|---|
| Link-CTR | De boodschap "teamorder" valt op bij een koude sporter in die sport | Dat die persoon een team regelt of wil bestellen |
| Kosten per bezoek (Meta-landingspaginaweergave, gecheckt met GA4-sessies op UTM) | Wat het kost om iemand op /pages/teamorder te krijgen; maatstaf voor wat januari aan bereik kan opleveren | Dat het bezoek serieus was |
| Voetbal tegen rugby (CTR, kosten per bezoek) | Welke sportdoelgroep sneller reageert op dezelfde boodschap | Welke sport meer teamorders geeft. Doelgroepen en beelden verschillen ook, dus ook een deel van het verschil is doelgroep of beeld |
| Hoek gemak ("Wie doet er mee?") tegen prijs (staffel) | Welke eerste zin meer kliks trekt; voedt de DM-tekst | Welke tekst bestelt |
| 'Stel samen' gebruikt / 5+ paar in winkelwagen (als de events er zijn) | Dat een bezoeker begint met een groepsorder | Dat die order wordt afgerond of dat de rest van het team meedoet |
| Wat ontbreekt altijd | Antwoord van de groepsapp, aantal teams, bestellingen. Die ziet geen advertentie; die zien we in Shopify en in de DM-test |  |

**Nieuw feit (Lars, 04-12):** er zijn al 2 teamorders geweest, via het netwerk en niet via de website. Dat laat zien dat een groepsbestelling zonder advertentie gebeurt, maar het is n=2 en geen meting van koude vraag. Gevolg voor het plan: de zin "nul teamorders" in v2 (Verwachting, copy-regels) is verouderd; Social past dat aan. In een advertentie mag het niet als claim ("al teams bestelden") zonder bevestiging in Feiten en toestemming van die teams.

## 2. KPI's en go/no-go

**Meetbronnen.** Meta (kosten, vertoningen, link-clicks, LPV), per UTM-link GA4-sessies en actieve tijd, Shopify voor eventuele bestellingen met TEAM-code. Peildatum van de beoordeling: ma 21-12-2026 met data t/m 20-12.

**Welke events zijn er nu, gelezen via Meta (26-10 t/m 04-12, account totaal):** de standaardevents ViewContent (1.188), AddToCart (80), InitiateCheckout (25), AddPaymentInfo (7), Purchase (6) en Search (3). Pixel 'HÏ Grip' vuurde voor het laatst op 03-12 23:52 UTC. **Geen aangepast event** voor 'Stel samen' of een groepsorder zichtbaar. AddToCart geeft in Meta geen aantal paar, dus "5+ paar in winkelwagen" is via Meta niet af te leiden; dat kan alleen via GA4 (items en aantal) of Shopify als Website het bouwt. Stand Website (4-12): de events `StelSamenGebruikt` en `Winkelwagen5PlusPaar` (en `TeamlinkGemaakt`) bestaan alleen in werkthema 206109671751 (preview, niet live). Ze komen pas bij Meta binnen als een mens de aangepaste pixel plakt in Shopify Admin > Instellingen > Klantevents en test in Events Manager > Test Events; dat is **randvoorwaarde** en een voorwaarde voor elke Meta-telling van deze events. Zonder die stap blijft de test gewoon draaien op CTR en bezoek. De prototypebestanden bevatten 'Stel samen'-tekst, maar dat bewijst niets over de live site.

| KPI | Per sport | Go | Twijfel | No-go |
|---|---|---|---|---|
| Link-CTR | voetbal, rugby apart | ≥ 1,5% | 1,0 tot 1,5% | < 1,0% |
| Kosten per bezoek (Meta LPV), **beide sets samen** voor go/no-go | gepoold, ≥ 30 bezoeken totaal | ≤ €2,00 | €2,00 tot €3,50 | > €3,50 |
| Kosten per bezoek per sport | voetbal, rugby apart | alleen beschrijvend (richting), geen lat | | |
| 'Stel samen' en 5+ paar | idem, alleen als event in Meta binnenkomt | alleen tellen, geen lat | | |

Onderbouwing van de lat (aannames, geen benchmark): account-CTR 26-10 t/m 04-12 is 1,63%; de sporter-ads uit de Kick-off haalden 3,1 tot 3,3% (12-02-notitie), de rest 1,1 tot 1,9%. Kosten per bezoek: €0,99 gemiddeld (€1.450,52 / 1.469 LPV), sporter-ads €1,55 tot €1,62, Nooit meer €2,65. De lat ligt dus op het niveau van wat het account al haalt; hij moet worden gelezen als "niet slechter dan wat we kennen". Voor 'Stel samen' en 5+ paar is er geen lat (geen eigen basis; AddToCart per LPV in het account is 5,4%, bij één product). Die cijfers zijn alleen beschrijvend, zie sectie 3.

**Waarom kosten per bezoek gepoold (correctie 1).** Bij €78 per set geeft een kostenprijs boven €2,60 minder dan 30 bezoeken per sport; een no-go op > €3,50 per sport (≈ 22 bezoeken) kon dus nooit aan het minimum voldoen. Beide sets samen kosten €156: bij > €3,50 per bezoek zijn dat ≤ 44 bezoeken, dus boven het minimum van 30 en de no-go is bereikbaar. Het verschil tussen de sporten blijft zichtbaar als richting (kosten per bezoek per sport), maar beslist niet.

**Beslisregel.**
- **Go voor het januari-plan met ads:** minstens één sport in Go op CTR, én kosten per bezoek (gepoold) ≤ €2,00, en de andere sport niet in No-go op CTR.
- **Twijfel:** CTR van de beste sport in Twijfel, of kosten per bezoek (gepoold) €2,00 tot €3,50. Dan de eerste twee weken januari ads alleen op de warme doelgroep (bezoekers en videokijkers) en pas in week 3 koud erbij als de eerste cijfers dat dragen.
- **No-go:** beide sporten No-go op CTR, of kosten per bezoek (gepoold) > €3,50. Dan geen koude teamorder-ads in januari; de €294 gaat naar herhaling bij warm publiek (volgers, videokijkers, bezoekers), de DM blijft de motor. Een No-go betekent niet "geen vraag" (er waren 2 netwerkorders), alleen "koud verkeer via ads is niet goedkoop of interessant genoeg".
- **Onbeslist** in elke cel waar de minimale waarnemingen (sectie 3) niet zijn gehaald. Dan niet uitbreiden met extra budget; dat is een besluit voor Team HÏ Grip.

**Let op, kloof tussen klik en bezoek.** Uit de sporter-ads van oktober/november volgt (afgeleid uit uitgaven en kosten per LPV, afgerond): ongeveer 22 LPV bij 83 tot 91 link-clicks, dus ruim 70% van de kliks leverde geen geladen pagina. Account totaal: 1.469 LPV bij 2.562 link-clicks (57%). Die kloof maakt kosten per bezoek 2 tot 4 keer zo hoog als kosten per klik. Reden voor het vergelijken met GA4-sessies op UTM, en voor de vraag aan Website of de pagina op mobiel snel genoeg laadt (sectie 8).

## 3. Opzet

**Campagne** `HG_NL_Teamorder_Vraagtest_2026-12-08`, doel Verkeer (OUTCOME_TRAFFIC), conversielocatie website, optimalisatie op **landingspaginaweergaven**, bestemming `/pages/teamorder` met UTM `utm_source=meta&utm_medium=paid&utm_campaign=teamorder-vraagtest&utm_content=<sport>-<hoek>`. Budget per advertentieset (niet CBO), zodat elke sport zijn eigen budget en meetdoel heeft. Biedstrategie laagste kosten. Attributie standaard.

| Set | Sport | Budget | Doelgroep | Advertenties |
|---|---|---|---|---|
| 1 | Voetbal | €6/dag, 13 dagen = €78 | NL, 18 tot 50, alle geslachten, interesses rond amateurvoetbal (mens kiest bestaande interesses in Ads Manager en noteert de geschatte grootte) | 2: gemak, prijs |
| 2 | Rugby | €6/dag, 13 dagen = €78 | NL, 18 tot 50, alle geslachten, interesses rond rugby | 2: gemak, prijs |

- **Waarom deze doelgroep en niet warm of breed:** het warme publiek (volgers, videokijkers, bezoekers) is klein en is in het januari-plan gereserveerd voor herhaling; verbranden we het nu, dan is het in januari uitgeput. Breed zonder sportinteresse kan niet in voetbal en rugby worden gesplitst. Leeftijd 18 tot 50 en plaatsingen alleen Instagram- en Facebook-feed, Reels en Stories (Audience Network uit), omdat de Black Friday-campagne zonder die grenzen goedkoop verkeer van 65-plussers op Facebook kreeg dat niet koopt.
- **Uitsluiten:** Pixel-doelgroep kopers laatste 180 dagen. Geen klantlijsten (persoonsgegevens).
- **Geen derde set of extra doelgroep.** De twee sporten zijn de verplichte segmenten uit het plan. Ik heb één set voor beide sporten overwogen (goedkoper in beheer), maar Meta verdeelt het budget dan algoritmisch en kan één sport vrijwel overslaan; dat maakt voetbal tegen rugby onbeslist. Daarom twee sets.
- **Hoek (gemak/prijs) is secundair.** Binnen een set verdeelt Meta het budget zelf ongelijk. De hoekvergelijking telt alleen als elke advertentie ≥ 2.000 vertoningen haalt; anders onbeslist.

**Creatives uit bestaand materiaal.** Er zijn nog geen teamordervideo's (V01 volgt pas in week 50) en Design maakt voor deze test niets nieuws. Per sport één bestaand beeld, bij voorkeur uit de sporter-ads die het best klikten (Timo Rugby, 3,33%, voor rugby; voor voetbal een sporter- of productbeeld uit de 'zes foto-ads' of de 'tien losse ads', 2026-11-15). **Social/Design wijst per sport het beeld aan en bevestigt dat er rechten voor betaald gebruik zijn** (vooraf nodig voor shootfoto's, zie 2026-11-15). Het beeld blijft ongewijzigd; alleen de tekst, kop en link veranderen. Is een bestaand beeld te veel gekoppeld aan een andere boodschap (bijvoorbeeld 3-pack-prijs in het beeld), dan een ander beeld kiezen; niet laten aanpassen. Geen video's in deze test.

**Advertentietekst** (door mens te controleren tegen [[Feiten & Actuele Staat]] van de dag van live zetten; prijzen staan van 04-12-2026):

| Advertentie | Kop | Primaire tekst | CTA |
|---|---|---|---|
| Voetbal gemak | Wie doet er mee? | Eén bericht in de groepsapp en je team is geregeld. Teamorder vanaf 5 paar: alle maten in één bestelling, één iemand rekent af. Gratis verzonden binnen 1 werkdag. | Meer informatie |
| Voetbal prijs | Hoe meer paar, hoe goedkoper | Bij een teamorder tellen alle paar in je order samen. Vanaf 5 paar €13,95 per paar, bij 50 paar €11,95. Gratis verzonden, 30 dagen retour. | Meer informatie |
| Rugby gemak | Wie doet er mee? | Eén bericht naar het team en de clubsokken zijn geregeld. Teamorder vanaf 5 paar: alle maten in één bestelling, één iemand rekent af. Gratis verzonden binnen 1 werkdag. | Meer informatie |
| Rugby prijs | Hoe meer paar, hoe goedkoper | Bij een teamorder tellen alle paar in je order samen. Vanaf 5 paar €13,95 per paar, bij 50 paar €11,95. Gratis verzonden, 30 dagen retour. | Meer informatie |

Gebruikte feiten: teamorder vanaf 5 paar, alle paren tellen samen, 2.0-staffel €13,95 (5+) tot €11,95 (50+), gratis verzonden binnen 1 werkdag, 30 dagen retour (Feiten, 04-12 / live site 30-11). "Alle maten in één bestelling" volgt Feiten (combineren in elke maat in één bestelling, live gecontroleerd 30-11). De eerdere zin "iedereen kiest zijn eigen maat" is geschrapt: dat is de teamlink/kit, en die staat volgens de Website-notitie (4-12) alleen in werkthema 206109671751 (preview, niet live); in Feiten staat de teamlink niet als live. Pas terugzetten als Website live bevestigt en Feiten is bijgewerkt. Bewust niet gebruikt: "veel teams bestellen", "2 teams bestelden al", reviewclaims, claims over uitglijden of blessures. Regel voor Design/Social: dit is tekst, geen nieuw beeld; de test vraagt Design niets.

**Minimum aantal waarnemingen** (per sport, voor een uitspraak):
- ≥ **4.000 vertoningen** en ≥ **50 link-clicks** voor de CTR-lat. Met 4.000 vertoningen en een CTR rond 1,6% is de onzekerheid ongeveer ±0,4 procentpunt; een verschil van ongeveer 0,9 procentpunt tussen voetbal en rugby is dan met redelijke kans te zien (twee-steekproeven, 80% power; eigen berekening, aannames).
- Voor een **No-go op CTR** (< 1,0%) zijn minstens **5.000 vertoningen** nodig, anders zijn het minder dan 50 link-clicks bij precies 1,0% en kan de no-go het minimum niet halen (zelfde fout als bij kosten, gevonden bij nacontrole). Tussen 4.000 en 5.000 vertoningen kan een sport wel Go of Twijfel zijn, geen No-go.
- ≥ **30 bezoeken** voor de kostenlat per bezoek, **gepoold over beide sets** (≥ 30 bezoeken totaal; bij €156 en een no-go-grens van €3,50 zijn dat ≤ 44). Per sport is kosten per bezoek alleen beschrijvend. Daaronder: onbeslist.
- **'Stel samen' / 5+ paar:** voor een uitspraak met ±3 procentpunt bij ongeveer 5% heb je ongeveer **200 bezoekers per sport** nodig (≈ €320 tot €540 per sport bij €1,60 tot €2,70 per bezoek). Dat past niet in €156. Daarom alleen beschrijven, nergens een lat of drempel in de beslisregel: 3 van 3 bezoekers is nog steeds 3 mensen. **Randvoorwaarde:** deze events komen in Meta alleen binnen als een mens eerst de aangepaste pixel plakt in Shopify Admin > Instellingen > Klantevents (concept in de Website-notitie); zonder die stap zijn ze alleen in GA4/dataLayer te zien. Zie sectie 7.
- Verwacht bij €78 per sport en een CPM van €9 (accountgemiddelde; plan noemt €6 tot €16): ongeveer 8.500 vertoningen, 135 link-clicks, 35 tot 75 bezoeken. Bij een CPM boven ongeveer €19 komt een sport onder de 4.000 vertoningen uit (€78 / 4.000); dan onbeslist, niet bijkopen.

## 4. Looptijd en rooster

| Wanneer | Wat | Wie |
|---|---|---|
| vr 4 dec | Opzet klaar, QA | Ads, Ads-QA |
| ma 7 dec | Besluiten (sectie 6); Website bevestigt events, UTM en laadsnelheid; Social/Design bevestigt beelden en rechten; mens zet klaar in status uit en dient in voor beoordeling door Meta | Team HÏ Grip, Website, Social/Design, mens |
| di 8 dec | Mens zet aan (alleen als de checklist is afgevinkt) | mens |
| do 10 dec | Levercheck, geen oordeel: krijgt elke set vertoningen? | Ads Agent leest, mens past aan indien nodig |
| do 17 dec | Tussencheck: frequentie, plaatsingen, leeftijd; stop-regels | Ads Agent leest |
| zo 20 dec | Mens zet beide sets uit | mens |
| ma 21 dec | Beoordeling met data t/m 20 dec, samen met de DM-test | Ads Agent, Social |

Waarom 13 dagen en stoppen vóór kerst: bij €6 per dag levert een set ongeveer 650 vertoningen per dag, dus je hebt ruim twee weken nodig voor 8.500; en de kerstweek vertekent het gedrag. De DM-test (9 tot 18 dec) stuurt eigen verkeer naar dezelfde pagina; DM-links hebben eigen UTM, dus aparte tellingen. Overlap van mensen die zowel DM als ad kregen is klein en niet te meten.

**Stop-regels (door mens uit te voeren na melding):** een set 3 dagen zonder levering; frequentie > 3 in een set (rugby is de kleinste doelgroep: dan doelgroep breder, niet budget omhoog); uitgaven > €160 totaal; afkeuring van een advertentie; een set waar > 30% van de uitgaven naar 55+ gaat. Een stop-regel valt nooit zonder mens.

## 5. Wat er met de uitkomst gebeurt

| Uitkomst | Gevolg |
|---|---|
| Eén sport hoger op CTR (verschil ≥ 30% relatief, beide ≥ 4.000 vertoningen). **Alleen richting, geen bewijs:** bij ≈ 4.000 vertoningen per sport is pas ≈ 0,9 procentpunt verschil (ruim 50% relatief) aan te tonen; bij de verwachte ≈ 8.500 ongeveer 0,5 procentpunt (ruim 30% relatief) | Lichte voorkeur: in januari 55/45 naar die sport, als start en bij te stellen. Geen schrappen van de andere. Alleen bij een verschil ≥ 0,9 procentpunt met ≥ 4.000 vertoningen per sport (aanwijzing) 60/40 |
| Verschil kleiner dan 30% of niet gehaald | 50/50; sport niet beslissen op ads. Combineren met antwoordpercentage uit de DM-test (21 dec) |
| Hoek gemak ≥ 30% meer CTR dan prijs, in beide sets en ≥ 2.000 vertoningen per advertentie. **Alleen richting:** bij 2.000 vertoningen is het verschil niet aan te tonen | De eerste zin van de DM (4 jan) mag met de winnende hoek beginnen als proef; de DM-test van 100 DM's in week 1 januari is de toets, niet deze uitslag |
| Beide hoeken gelijk of te weinig vertoningen | DM-tekst blijft zoals in v2; geen conclusie over hoek |
| Go (sectie 2) | Het januari-plan met ads (€250 herhaling + €200 bezoekers) kan door, met de twee beelden en teksten van de winnaar als start; de bezoekersgroep van deze test (ongeveer 70 tot 150 mensen) komt in de warme doelgroep |
| Twijfel of No-go | Zie beslisregel sectie 2 |
| 'Stel samen'-cijfers (alleen als event bestaat en ≥ 100 bezoekers) | Beschrijvend in de evaluatie van 8 feb; geen go/no-go-lat |

Een bestelling uit de test telt als bonus, niet als maat. Komt er een, dan vraagt Social om schriftelijke toestemming voor 'Team van de week'.

## 6. Budget

Aanname van Denzel: de test valt binnen de €450. Dat houdt, mits de test klein blijft.

| | Bedrag | Bron |
|---|---|---|
| Ads-budget campagne (Lars) | €450 | Plan v2, besluit Lars |
| Vraagtest 8 t/m 20 dec | €156 (plafond €160) | Dit voorstel: 2 × €6 × 13 |
| Over voor januari | **€294** (±€11 per dag over 26 dagen, tegen €17 in het plan) | €450 − €156 |

Wat €294 koopt: bij een CPM van €6 tot €16 ongeveer 18.400 tot 49.000 vertoningen; bij 6 keer per persoon 3.100 tot 8.200 mensen, tegen 4.700 tot 12.500 bij €450. Het plan wil 5 tot 7 keer zien; dat vraagt dus een kleinere warme doelgroep, of een kortere looptijd. Tegelijk levert de test cijfers (CTR, kosten per bezoek, beste beeld en hoek) die januari beter richten, en voedt hij de bezoekersgroep voor het deel van €200 dat het plan voor bezoekers van /pages/teamorder wilde inzetten (v2 vreest een bezoekersgroep van honderden; deze test maakt hem niet groter dan ongeveer 150).

**Waarom ik geen apart budget voorstel:** voor een betrouwbare lat op 'Stel samen' zou je ongeveer €640 tot €1.080 extra nodig hebben; dat staat niet in verhouding tot de vraag (kliks meten). €156 is genoeg voor CTR en kosten per bezoek. Apart budget vraag ik niet.

**Open besluit voor Team HÏ Grip (Lars):**
- A (mijn voorstel): test uit de €450, €294 voor januari.
- B: test erbij, januari houdt €450, totaal €606. Dat valt boven het genoemde plafond van €450 en vraagt een besluit.
- C: kleiner, €100 (2 × €4 × 13), januari €350. Dan halen sporten waarschijnlijk niet de 4.000 vertoningen bij een CPM boven €12; meer 'onbeslist'.

## 7. Checklist voor de mens die het zet (niets hiervan is gedaan)

- [ ] P1 · Lars: besluit budgetoptie A/B/C en akkoord op start di 8 dec. Akkoord geldt alleen voor klaarzetten van precies dit voorstel, aanzetten blijft een handeling van een mens in Ads Manager
- [ ] P1 · Mens (Timo of Lars): als 'Stel samen' en 5+ paar in Meta geteld moeten worden: werkthema 206109671751 live (besluit wie volgens user.md over live zetten beslist) én de aangepaste pixel plakken in Shopify Admin > Instellingen > Klantevents, testen in Events Manager > Test Events, vóór di 8 dec. Anders blijft het bij kliks en bezoek (GA4); de test kan daarmee wel doorgaan
- [ ] P1 · Website: bevestig vóór ma 7 dec de naam van de events in GA4 en Meta (StelSamenGebruikt, Winkelwagen5PlusPaar) en of/wanneer het thema live gaat
- [ ] P1 · Website: bevestig dat de UTM-opbouw hierboven zichtbaar is in GA4 en dat de pagina op mobiel snel laadt (kloof klik tegen LPV, sectie 2)
- [ ] P1 · Social/Design: wijs per sport één bestaand beeld aan en bevestig rechten voor betaald gebruik; geen nieuw beeld
- [ ] P2 · Mens: controleer in Ads Manager vooraf de geschatte doelgroepgrootte van beide sets en noteer die; rugby kleiner dan ongeveer 15.000 is een signaal om breder te gaan
- [ ] P2 · Mens: zet klaar in status uit: campagne, 2 sets, 4 advertenties, uitgavenplafond €160, 8 dec t/m 20 dec; controleer plaatsingen (Audience Network uit) en uitsluiting kopers; zet pas aan na afvinken van alle P1's
- [ ] P2 · Social: pas "nul teamorders" in het plan v2 aan naar de 2 netwerkorders (feit, niet als claim in ads)
- [ ] P2 · Ads Agent: do 10 en do 17 dec levercheck en tussencheck (lezen), ma 21 dec rapport met Meta- en GA4-cijfers
- [ ] P3 · Mens: zet beide sets op zo 20 dec uit, bevestig dat niets doorloopt

## RESULTAAT · GECONTROLEERD · NIET GECONTROLEERD · WAT IK MIS · BESLISSING

**Gecontroleerd (Ads Agent, alleen-lezen Meta, t/m 04-12-2026):** alle 7 campagnes staan op gepauzeerd (geen overlap met de test); pixel 'HÏ Grip' actief (laatste vuur 03-12); accounttotalen 26-10 t/m 04-12: €1.450,52, 157.405 vertoningen, 2.562 link-clicks, CTR 1,63%, 1.469 LPV; events zoals genoemd; plantekst v2 (Kern, Stap 3); Feiten teamorderrij en staffel; notitie 02-12 (sporter-ads, kosten per LPV). Berekeningen (bereik, budget, steekproef) zelf gemaakt uit deze cijfers.

**Niet gecontroleerd / aangenomen:** live staat van events en pagina (niet gelezen); sportdoelgroepgrootte en CPM voor voetbal en rugby (geen data, accountgemiddelde gebruikt); welk beeld bij welke sport hoort, welk bestaand beeld rechten voor betaald gebruik heeft; het kloofpercentage klik tegen LPV is afgeleid, niet gemeten; de latwaarden zijn aannames; de kans dat een deel van het verschil sport doelgroep is; het aantal bezoekers (35 tot 75 per sport) is een schatting.

**Wat ik mis of kan beter:** een Ads Manager-export met creative-type per advertentie; zicht op 'Stel samen'-events; een lat uit eerdere teamordercijfers (er zijn er geen). De 2 netwerkorders zouden helpen om te weten wat voor teams het waren (sport, grootte), alleen als samenvatting, geen persoonsgegevens.

**Beslissing voor jou (Lars):** budgetoptie A, B of C; akkoord om te starten di 8 dec of liever na de DM-test (dan geen overlap, maar start uiterlijk ma 11 jan, zonder bruikbare cijfers vóór de campagne).

Bron: Meta alleen-lezen koppeling (account, campagnes, pixels, insights account en leeftijd/geslacht), peildatum 04-12-2026; [[2026-12-04 Teamorder-campagne januari 2027 v2]]; [[Feiten & Actuele Staat]]; [[2026-12-02-meta-ads-winnaars-en-video-opzet]].
