---
id: 2026-12-02-mailregels-info-kritisch-gecontroleerd
titel: "Mailregels info@ kritisch gecontroleerd"
kerntitel: "Klantmail en verificatiecodes verdwijnen direct uit de inbox van info@"
datum: 2026-12-02
bron: los
routine: ""
categorie: Techniek
status: nieuw
prioriteit: P1
samenvatting: "Vijf van de vijftien Direct weg-regels halen mail uit de inbox die iemand moet zien: een klantverzoek om annulering, verificatiecodes, een Google-beheerdersmelding, Shopify-meldingen over uitbetalingen en beveiliging, en Meta-meldingen. De labelindeling zelf is logisch, maar Direct weg moet alleen nog gelden voor bekende ruis van no-reply-adressen, en geld- en beveiligingsmail moet minstens Na lezen weg worden."
gerelateerd: [2026-12-02-automatiseringsplan-handwerk]
vervangt: []
bronbestand: "01_Agent_Infrastructuur/Beheer/mailregels/regels.json"
deadline: ""
---
# Mailregels info@ kritisch gecontroleerd

> Map: [[Waar staat wat]]

## In het kort
Controle van alle 33 Gmail-regels van info@higrip.nl (versie 6f4ac23) tegen echte mail van de afgelopen 120 tot 365 dagen, plus een vergelijking met hoe kleine teams en webshops hun gedeelde inbox inrichten. De labelstructuur (genummerde vakken plus aparte statuslabels) klopt met wat andere teams aanraden. Het probleem zit in de keuze Direct weg: die regels zijn te breed en pakken ook mail waar iemand iets mee moet. De bescherming met ster en 🔴/🟡 werkt alleen voor het vangnet, niet voor Direct weg: die mail is al weg voordat iemand hem kan markeren.

## Kerncijfers
- **1** · Klantmail met verzoek om annulering en terugbetaling direct gearchiveerd (23-11)
- **11** · Shopify-meldingen over geld of beveiliging die onder Direct weg vallen (afgelopen jaar)
- **4** · TikTok-verificatiecodes direct uit de inbox (120 dagen)
- **0** · Regels die mail missen: elk filter plakt zijn label goed (30 dagen)

## Acties
- [ ] P1 · Nagaan of het klantverzoek om annulering en terugbetaling van 23-11 (label Webshop-bestellingen, direct gearchiveerd) is afgehandeld
- [ ] P1 · Regel Bevestigingen Team HÏ Grip beperken tot afzender store@t.shopifyemail.com of info@higrip.nl, zodat klantantwoorden in de inbox blijven
- [ ] P1 · Shopify-systeemmeldingen van Direct weg naar Na lezen weg en weekoverzicht op "deze week" laten matchen
- [ ] P1 · Verificatiecodes en beveiligingsmeldingen (TikTok-register, Google Workspace-alerts, Google-account, Hetzner, Coolblue-logincode) naar Inlogcodes en beveiliging met Na lezen weg
- [ ] P2 · Meta-meldingen splitsen: alleen goedgekeurd en rapport Direct weg, de rest Na lezen weg
- [ ] P2 · Coolblue uit Bonnetjes halen: alleen factuur naar Facturen in, de rest naar Leveringen in met Na lezen weg
- [ ] P2 · Nieuwe regels voor geldmail zonder label: Mollie, Qeld-creditcardfactuur via paybylink.com en UPV Textiel
- [ ] P3 · bol-facturen naar Facturen in en DPD-bezorgmeldingen naar Leveringen in met Na lezen weg

## Bevindingen

### 1. Een klantmail verdween direct uit de inbox
De regel Bevestigingen Team HÏ Grip kijkt alleen naar het onderwerp "is bevestigd bij Team HÏ Grip", niet naar de afzender. Een klant antwoordde op de orderbevestiging met een verzoek om annulering en terugbetaling. Het antwoord kreeg hetzelfde onderwerp (met "Re:") en ging direct naar het archief. In 120 dagen was dit de enige echte mail die deze regel pakte; de kopieën van Shopify vangt de regel Shopify-bestelmeldingen al. Een regel zonder afzender met Direct weg is het grootste risico in de set.

### 2. Shopify-systeemmeldingen zijn te breed voor Direct weg
Alles van mailer@shopify.com behalve drie woorden gaat direct weg. Het afgelopen jaar viel daaronder: een waarschuwing om bedrijfsgegevens bij te werken om uitbetalingen te blijven ontvangen (19 dagen termijn), een gewijzigde bankrekening voor uitbetalingen, gewijzigde betaalinstellingen, een klantenexport, tweestapsverificatie, een nieuwe passkey, vier keer "nieuw apparaat ingelogd" en een wijziging in Shopify Tax-kosten. Ook mist het weekoverzicht de enkelvoudsvorm "Binnen: 1 bestelling deze week" (2 keer), die daardoor onder Tools & accounts valt.

### 3. Codes en beveiligingsmeldingen staan bij de verkeerde regel
register@account.tiktok.com (4 verificatiecodes) en google-workspace-alerts-noreply@google.com (melding dat de primaire beheerder is gewijzigd) staan in Systeemmeldingen met Direct weg. Een code die direct verdwijnt, is onbruikbaar en een beheerderswissel is precies wat je wilt zien. Coolblue-logincodes vallen onder Bonnetjes (Direct weg). Google-accountmeldingen ("Kritieke beveiligingsmelding") en Hetzner-codes hebben geen regel en worden met de hand gelabeld.

### 4. Meta-meldingen verbergen de verzamelmelding
Van 20 Meta-meldingen in 120 dagen waren er 12 "goedgekeurd" (ruis), maar 5 keer "Je advertentieaccounts hebben 10+ nieuwe meldingen". Daarin zitten afkeuringen en betaalproblemen. Die gaan nu direct weg.

### 5. Bonnetjes en bol mengen soorten mail
no-reply@coolblue.nl stuurt facturen, maar ook logincodes, bezorgmeldingen en reclame; alles komt nu in Facturen in. automail@bol.com stuurt naast nieuwe bestellingen ook "Factuur voor verkopen via bol.com" (3 keer in 60 dagen), die nu bij Marketplace-bestellingen staat in plaats van bij Facturen in.

### 6. Geldmail zonder regel
Mollie (factuur, uitbetaling, betaallink betaald, aan sales@), de Qeld-creditcardfactuur via noreply@paybylink.com ("Betaal vandaag uw Qeld creditcardfactuur") en UPV Textiel ("Unpaid invoice" voor de textielbijdrage) hebben geen regel. Ze blijven in de inbox, maar zonder label, of worden met de hand gelabeld. DPD-bezorgmeldingen (4 keer) worden met de hand onder Leveringen in gezet.

### 7. Wat goed is
- Elk filter plakt zijn label: geen enkele regel miste mail in 30 dagen.
- De indeling in genummerde vakken plus aparte statuslabels volgt wat gidsen voor gedeelde inboxen aanraden: één onderwerpslabel en één status, nooit statussen als onderwerp.
- Supabase op Blijft bleek terecht: "Your Supabase Project HIGRIPDASHBOARD has been paused".
- Search Console splitst goed nieuws (weg) van problemen (blijft).

### 8. Wat andere teams doen
- Direct archiveren alleen bij smalle criteria (exact afzenderadres) en altijd met een label; brede regels zijn de bekende oorzaak van gemiste mail.
- Mail van mensen die je niet wilt missen krijgt een label, maar blijft in de inbox.
- Risicomail (chargebacks, annuleringen, voorraad) juist zichtbaar maken; ontvangstbewijzen, track-en-trace en rapporten bundelen.
- Statussen los van onderwerpen, met een vaste eigenaar per mail; "gelezen" is niet "afgehandeld".
- Na een regelwijziging na ongeveer twee weken controleren of het werkt; daarna vaste momenten voor de inbox.
- Geen automatische acties op financiële of juridische mail tot bewezen is dat het veilig gaat.

Les voor info@: Direct weg alleen voor bekende ruis van no-reply-adressen, nooit op alleen een onderwerp, en geld-, beveiligings- en accountmail minstens Na lezen weg.

### 9. Kleinere punten
- info@myparcel.nl staat in Track-en-trace met Direct weg. Het is ook het supportadres van MyParcel: een antwoord van support zou direct verdwijnen.
- MyParcel-mededelingen staan in het hoofdlabel 04 Logistiek terwijl 04 Logistiek/Vervoerders & offertes leeg is; Meta staat in het hoofdlabel 05 Marketing.
- 06 Financiën/Facturen in/Orderbevestiging (5 gesprekken), 🟢 3. Archief (1) en Sent Items (oud) worden nauwelijks gebruikt.
- Bounces (mailer-daemon), "Verifieer je zakelijke e-mailadres" van Facebook en de Shopify Payments-voorwaarden (email@email.shopify.com) hebben geen regel; in de inbox laten is hier juist goed.

## Wat niet lukte
Het Research Dashboard hoort bij info@ en is vanaf dit account niet te lezen of te publiceren: sync (B) en publicatie overgeslagen, de notitie komt bij de volgende routine-run op het dashboard. Het signaal "door een mens teruggehaald" zegt nog weinig: de filters draaien pas sinds 30-11. Gmail gaf bij zoeken geen labels per gesprek terug; labels zijn bepaald met label-zoekopdrachten. De webbronnen zijn vooral blogs van leveranciers van inbox-tools.

## Bronnen
- Gmail info@higrip.nl (alleen lezen), zoekopdrachten per regel over 30 tot 365 dagen
- `01_Agent_Infrastructuur/Beheer/mailregels/regels.json` (33 regels, versie 6f4ac23)
- [Inbox Zero: shared mailbox management best practices](https://www.getinboxzero.com/blog/post/shared-mailbox-management-best-practices)
- [Shopify Community: important customer emails buried](https://community.shopify.com/t/how-do-growing-shopify-stores-keep-important-customer-emails-from-getting-buried/654099)
- [Canary Mail: shared inbox best practices](https://canarymail.io/blog/shared-inbox-best-practices)
- [Drag: shared mailbox best practices](https://www.dragapp.com/blog/shared-mailbox-best-practices/)
- [Notion: Gmail filters](https://www.notion.com/es-es/blog/gmail-filters)
- [Google Workspace: filters voor werk](https://support.google.com/a/users/answer/9300019)

## Aantekeningen
