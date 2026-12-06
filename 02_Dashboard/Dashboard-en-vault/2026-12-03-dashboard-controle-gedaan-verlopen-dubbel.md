---
id: 2026-12-03-dashboard-controle-gedaan-verlopen-dubbel
titel: "Controle Research Dashboard 3-12: wat is al gedaan, verlopen, dubbel of nooit aangekomen"
kerntitel: "Van 540 open acties staan er 259 echt open; de rest is gedaan, verlopen of dubbel"
datum: 2026-12-03
bron: los
routine: ""
categorie: Techniek
status: nieuw
prioriteit: P1
samenvatting: "Alle 540 open acties op het dashboard nagelopen tegen de vault, de losse cloud-branches, de live site en Meta. 25 zijn al gedaan, 164 verlopen, 70 dubbel en 17 vragen een antwoord van Timo; 259 staan echt open. Werk van routines op 11 losse branches kwam nooit in de vault (5 notities, 6 vinkjes met bewijs). Timo kan niet publiceren omdat het dashboard van de organisatie van info@ is en hij daar alleen commentaar mag geven; sinds 20 oktober kwam er maar één keer iets uit het dashboard binnen."
gerelateerd: [2026-12-02-automatiseringsplan-handwerk, 2026-12-03-dashboard-controle-gedaan-verlopen-dubbel-bijlage, 2026-11-30-vault-review-opruimronde, 2026-12-02-vault-review-onderhoudsbeurt]
vervangt: []
bronbestand: ""
deadline: 2026-12-10
---
# Controle Research Dashboard 3-12: wat is al gedaan, verlopen, dubbel of nooit aangekomen

> Map: [[Waar staat wat]]

## In het kort
Timo vroeg om vóór het automatiseringsplan eerst te controleren wat op het dashboard al gedaan is, wat niet klopt en wat er mist. Uitkomst: het dashboard toont 540 open acties, maar maar 259 daarvan zijn echt nog werk. De rest is al gedaan (25), verlopen doordat een campagne, actie of datum voorbij is (164), of staat er meerdere keren (70). Er mist ook werk: routines in de cloud zetten hun werk soms op een eigen `claude/...`-branch die nooit werd samengevoegd. Daardoor ontbreken 5 notities en 6 vinkjes die de Actiecontrole op 16 en 17 november met bewijs had gezet.

Timo kan niet naar het dashboard publiceren omdat het artifact van de organisatie van info@ is. Zijn account staat daarbuiten met alleen commentaarrecht. Wat hij daar aanvinkt of noteert, komt vrijwel zeker niet in de database: de dashboard-sync vond sinds 20 oktober bij elke run 0 wijzigingen, op één keer na (10-11).

Niets is afgevinkt of gesloten: dat doet volgens de regels alleen de Actiecontrole (met bewijs) of een mens. Het voorstel per actie staat in de bijlage, klaar om uit te voeren na akkoord.

## Kerncijfers
- **259 van 540** · open acties die echt nog werk zijn (3-12-2026)
- **234** · verlopen (164) of dubbel (70): voorstel sluiten met reden
- **25** · al gedaan met bewijs maar nog open; 5 daarvan staan wel afgevinkt op een nooit samengevoegde branch
- **1** · keer sinds 20 oktober dat de dashboard-sync een wijziging van een mens binnenkreeg

## Acties
- [ ] P1 · Besluit: opruimvoorstel uit de bijlage uitvoeren: 25 acties afvinken met het genoemde bewijs en 234 sluiten als "niet doen" met reden (verlopen of dubbel) via `acties.py beheer --niet-doen`, door Timo
- [ ] P1 · Besluit: info@ maakt Timo, Lars en Tigo bewerker van het Research Dashboard (of lid van de organisatie), zodat vinkjes, aantekeningen en publicaties van hun eigen account blijven staan
- [ ] P2 · Besluit: de 5 notities en 6 vinkjes van de losse branches (bevinding 2) alsnog in de vault zetten
- [ ] P2 · Actiecontrole: acties met uitkomst "handmatig" elke week opnieuw toetsen op verlopen (deadline voorbij, notitie vervangen, campagne gepauzeerd) en dubbel; nu worden 411 van de 540 nooit meer bekeken
- [ ] P2 · Elke cloudroutine controleert aan het eind dat de commit op `HÏ-Grip-Vault-obsidian` staat en meldt anders de branchnaam in de notitie; nu staan 11 branches met werk los (laatste van 2-12)
- [ ] P2 · Timo beantwoordt de 17 vragen uit de bijlage (vooral: is de rugbyshoot van 17-11 doorgegaan?)

## Bevindingen

### 1. Waarom Timo niet kan publiceren en zijn vinkjes niet aankomen
- Het dashboard (`8b97bc04-…`) is eigendom van de organisatie van info@. Vanaf Timo's account geeft de database-tool: gedeeld vanuit een andere organisatie, alleen bewerkers mogen lezen of schrijven. Timo's rol is commentaar.
- Publiceren (stap A5 van PROCEDURE) en de dashboard-sync (B) kunnen daarom alleen vanaf info@. De laatste publicatie was 3-12 om 09:58 UTC (versie `1796291938-04ae`) door een routine op info@.
- In `_geheugen/actiecontrole.md` staat sinds 20-10 bij elke run "dashboard-sync leeg (7/7 collecties 0 docs)", behalve op 10-11 (1 document). Klikken van mensen op het dashboard komen dus vrijwel niet binnen. Wat Timo, Lars of Tigo daar sinds eind oktober hebben afgevinkt, is niet te herstellen. Zeg het opnieuw, dan zet een routine of mens het in de vault.
- Oplossing: info@ maakt de drie accounts bewerker van het artifact, of zet ze in de organisatie. Tot dan: vinken in de vault, of in een chat met Claude.

### 2. Werk dat nooit in de vault kwam
Cloudroutines starten op een eigen `claude/...`-branch. Lukt de push naar `HÏ-Grip-Vault-obsidian` niet, dan blijft het werk daar staan. Op 1-12 is dat al eens met de hand rechtgezet (`claude/tender-sagan-ksf871`). Nu staan er nog 11 branches los.

**Vinkjes met bewijs die nooit aankwamen** (Actiecontrole 16 en 17-11, branches `tender-sagan-klfodg` en `tender-sagan-p9u4sw`): 8 vinkjes, waarvan 2 later alsnog in de vault kwamen. Van de andere 6 staan er 5 in de bijlage onder "Al gedaan". De zesde hoort bij een vervangen notitie en staat onder "Vervallen".

**Notities die alleen op een branch staan:**

| Notitie | Branch | Inhoud | Gemist? |
|---|---|---|---|
| 2026-11-12-growth-radar-cro | keen-dirac-ag6hws | Baymard herbeoordeelt checkout-onderzoek tot Q2 2027 | Nee, geen acties |
| 2026-11-13-growth-radar-social | keen-dirac-yzjxfq | Nieuwe Meta-conversiemeting bestaat, EU-uitsluiting onbevestigd | Nee, geen acties |
| 2026-11-16-regressiecheck | seo-routine-no71gw | Geen nieuwe technische afwijkingen | Nee, geen acties |
| 2026-11-16-seo-conversietest-run-8 | seo-routine-no71gw | Collectiebeschrijving weg na thema-wissel, negatieve voorraad 2.0 | Nee, run 9 en 10 en de backlog namen de 3 acties over |
| 2026-12-02-growth-radar-ai-search | keen-dirac-j1uuwg | Geen nieuwe AI-search-ontwikkeling met NL/EU-koppeling | Nee, geen acties |

Inhoudelijk is er dus niets belangrijks verloren, maar de notities ontbreken in het archief en de routinegeheugens tellen die runs wel mee. De growth-radar-cro van 15, 22 en 29 oktober zijn er niet meer, waarschijnlijk door de bewaartermijn van 30 dagen.

### 3. Waarom het dashboard niet klopt
- **"Handmatig" betekent nooit meer kijken.** 411 van de 540 open acties hebben bij de Actiecontrole de uitkomst handmatig (besluit of mensenwerk). Die worden elke dag overgeslagen. Ook als het besluit al genomen is, de campagne voorbij is of de notitie vervangen is.
- **Vervangen notities tonen hun acties nog.** Vier notities zijn officieel vervangen (`vervangt:`), maar hun 25 acties staan nog open.
- **Campagne-acties blijven staan.** Alle 7 Meta-campagnes staan sinds 2-12 op gepauzeerd (Meta, 3-12). Toch staan er ruim 100 acties open over budgetten, plafonds, sets en ads van november.
- **Dezelfde vraag staat er tot 20 keer.** Negatieve voorraad 2.0: 8 keer. Meetpoorten (CAPI, toestemming, UTM, Events Manager): 20 keer, terwijl het ROAS 3-plan ze bundelt in `2026-11-29-meta-roas-3-plan#6bf383e0`. Collectiebeschrijving: 4 keer. Beleidspagina's: 4 keer.

### 4. Live nagekeken op 3-12: al gedaan
Bewijs per actie staat in de bijlage. De belangrijkste:
- De cookiebanner verschijnt nu (Accepteren, Afwijzen, Voorkeuren). Het consentbesluit uit november stond nog 3 keer open.
- De nieuwe 2.0-productpagina staat live: prijs per paar, "Bespaar €8,90", "+ €4,50 verzending", Trustpilot 4,6, 3500+, geen "geen blaren".
- De ad-landingspagina's per sport staan sinds 26-11 live (Feiten).
- Alle Meta-campagnes zijn gepauzeerd en Verdubbel staat uit.
- De 3-pack 2.0-prijzen staan in Feiten (sinds 10-11), maar 3 acties vroegen daar nog om.
- `/collections/all` stuurt door naar `/pages/collection`, die een meta description heeft.

### 5. Live nagekeken op 3-12: nog steeds open
Deze acties blijven open. Ze zijn nu bevestigd met een live controle:
- Footer: het telefoonnummer staat nog als `mailto:`-link (`2026-10-30-snelheid-code-audit-homepage#0d3f9d8c`).
- Homepage: nog 13 keer `alt=""` (`backlog#2e5c5044`).
- `/blogs/intern`: nog publiek, zonder noindex en in de sitemap (`backlog#32925dba`).
- `/pages/gripsokken-2-0`, `-2-1` en `/pages/teamorder`: geen meta description. `-2-0` en `-2-1` noemen nog 5 keer "geen blaren" (`backlog#072e2482`, `backlog#d6d843f3`, besluit `2026-12-01-voetproblemen-sporters-explainers#c3efc61b`).
- `/pages/terugbetalingsbeleid`: titel is nu "Betalingsbeleid", nog steeds verkeerd en zonder meta description (`backlog#c51a9579`).
- `/policies/refund-policy`: noemt nog 14 dagen en 25%, Feiten zegt 30 dagen retour (`backlog#246c61d9`).
- `/collections/gripsokken`: nog "3000+ sporters" en geen links naar de sportpagina's (`backlog#c49417a5`).
- Cookiebanner: knoppen nog volt gevuld (`2026-11-05-winkelwagen-section-store-weer-actief#7deeb4bb`).
- `/pages/gripsokken-voor-voetbal` en `-voor-rugby`: nog "Geen doorglijden", "Je voet staat vast" en een doorgestreepte €19,95 (`2026-11-09-ads-live-check-website#5ce01a10`).
- `/pages/early-access`: nog live zonder noindex (`2026-11-30-weekoverzicht#70bf4114`).
- `/en/blogs/hi-grip/welke-maat-gripsokken`: titel en kop nog Nederlands (`2026-11-30-seo-geo-sitemap-audit#87e915f6`).
- 1.0-productpagina: nog geen prijs per paar (`backlog#a2e3406d`, deels).
- Vault-repo op GitHub: op 3-12 nog publiek (`2026-11-10-ads-plan-bereik-conversie-sales#8a660c98`). Voorstel: prioriteit naar P1.
- Feitenbestand: de sectie Lopende actie beschrijft nog de HÏ Performance Days, die op 30-11 eindigden. De december sale (2+1) staat eronder als "nog niet live" (`2026-11-30-vault-review-opruimronde#84a6aedd`). Brand Core pas ik niet aan zonder akkoord van Timo of Lars.

### 6. Wat ik niet kon nakijken
- Shopify Admin (voorraad, testthema's, popup-instellingen). De Shopify-koppeling moet opnieuw worden aangemeld.
- Events Manager, Ads Manager-instellingen en de Gmail-filters van info@. Daar was geen alleen-lezen toegang voor.
- Het gepubliceerde `register.js` zelf: de privacy-plugin blokkeert het lezen, omdat er e-mailadressen in staan. Dezelfde plugin blokkeert `google_data.py`. Lokaal is dat de echte oorzaak van "GA4 geblokkeerd" (`2026-11-30-weekoverzicht#5a5f008c`).
- Shopify gaf bij de controle met curl vaak "Too many requests". De productpagina's en collecties heb ik daarom in de browser nagekeken.

## Wat niet lukte
- Het dashboard zelf uitlezen of bijwerken. Vanaf dit account mag dat niet (zie bevinding 1).
- Wat mensen sinds 20 oktober op het dashboard hebben aangeklikt: dat is niet opgeslagen en niet te herstellen.

## Bronnen
- `python3 02_Dashboard/_tools/acties.py open` (540 acties, 3-12-2026) en `02_Dashboard/_backlog/CONTROLE.json`
- Git: alle niet-samengevoegde `origin/claude/*`-branches, met `CONTROLE.json` van `tender-sagan-klfodg` (17-11) en `tender-sagan-p9u4sw` (16-11)
- Meta Ads (alleen lezen): campagnelijst op 3-12-2026
- Live site higrip.nl op 3-12-2026 (curl en browser): homepage, collecties, 1.0- en 2.0-productpagina, sport- en ad-landingspagina's, beleids- en blogpagina's, sitemap
- `00_Brand_Core/Feiten & Actuele Staat.md` (prijzen, Lopende actie, claims, wijzigingslog)
- Bijlage met het voorstel per actie: `2026-12-03-dashboard-controle-gedaan-verlopen-dubbel-bijlage`
