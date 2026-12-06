---
id: 2026-12-02-automatiseringsplan-handwerk-bijlage
titel: "Bijlage automatiseringsplan 2-12: alle werkstromen en bouwspecificaties"
datum: 2026-12-02
bron: los
routine: ""
categorie: Techniek
status: nieuw
prioriteit: P2
samenvatting: "Volledige tabel bij 2026-12-02-automatiseringsplan-handwerk: 26 werkstromen met wat nu met de hand gaat, het voorstel, de trede op de automatiseringsladder, waar het draait, wat een mens blijft doen, impact, moeite en golf. Daarna bouwspecificaties voor de vijf stappen met de meeste opbrengst; niets is nog gebouwd of gewijzigd."
gerelateerd: [2026-12-02-automatiseringsplan-handwerk]
vervangt: []
bronbestand: ""
deadline: ""
---
# Bijlage automatiseringsplan 2-12: alle werkstromen en bouwspecificaties

> Map: [[Waar staat wat]]

## In het kort
Bij de hoofdnotitie `2026-12-02-automatiseringsplan-handwerk`. Trede = de automatiseringsladder uit die notitie: regel, app, script, agent (mens is de laatste trede en staat in een eigen kolom). Impact en moeite zijn een inschatting, geen meting. Niets in deze bijlage is gebouwd; elke grensverschuiving vraagt akkoord van Lars of Timo.

## Bevindingen

### Alle werkstromen
| # | Werkstroom | Nu met de hand | Voorstel | Trede | Waar het draait | Mens blijft | Impact | Moeite | Golf |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Besluiten nemen | 188 open besluiten verspreid over notities, deels herhaald | Besluitenregel: max 5 per week als kaart (A/B, aanbeveling, wat als we niets doen, eigenaar); parkeren na 21 dagen; dubbele acties automatisch "niet doen: dubbel van id" | regel + script | Denzel-weekoverzicht, `acties.py` | kiezen | hoog | laag | 1 |
| 2 | Terugkerende besluiten | Meta-plafond 4 keer, voorraad 3 keer gevraagd | Staande regel: maandbudget Meta met alarm op 80%; voorraadbeleid bij negatief (backorder ja/nee, bijbestelpunt) | regel | `_data/instellingen.json` | regel één keer vaststellen | hoog | laag | 1 |
| 3 | Wie pakt een taak op | Operations zet met de hand "opgepakt door" | Eigenaar automatisch uit de kanaaltabel in Strategische Keuzes; dashboardblok "Vandaag" met max 3 items per founder | script | Actiecontrole via `acties.py beheer --eigenaar` | ruilen als het niet past | midden | laag | 1 |
| 4 | Content-velden in Shopify | Concept in de vault, mens plakt in de admin (70 acties) | Uitvoerder schrijft na een klik via de Shopify-connector, met voor/na-log en terugdraaistap (spec A) | agent | routine Uitvoerder op info@ | klik op "Laat Claude dit doen" | hoog | midden | 1 |
| 5 | Opdrachten uit het dashboard | Routine bestaat niet; de enige openstaande goedgekeurde opdracht hoort bij een verdwenen backlogpunt | Uitvoerder aanmaken op info@ volgens `Routines/Uitvoerder.md` | agent | info@ | goedkeuren | hoog | laag | 1 |
| 6 | Testorders wegrekenen | Elk rapport met de hand | Lijst `testorders` in `instellingen.json`; scripts en routines sluiten ze uit | script | `google_data.py`, routines | nieuwe testorder op de lijst zetten | laag | laag | 1 |
| 7 | Routines bewaken | Niemand zag dat 7 van 12 routines niet draaien | Routinewachter: rundatum in `_geheugen/` tegen het schema in `Routines/README.md` | script | Actiecontrole, later GitHub Actions | ontbrekende routine aanmaken | midden | laag | 1 |
| 8 | GA4, Search Console, PageSpeed | Cloudroutine geblokkeerd; `_data/` stil sinds 13-11 | GitHub Actions draait `google_data.py dashboard` dagelijks met de sleutel als secret (spec C) | script | GitHub Actions | secret eenmalig zetten | hoog | midden | 2 |
| 9 | Technische regressiecheck | LLM leest elke pagina | Script: status, title, H1, canonical, robots, `alt=""`, schema-availability, sitemapverschil; alleen afwijkingen naar de SEO-routine | script + agent | GitHub Actions + SEO-routine | geen | midden | midden | 2 |
| 10 | Build en navigatie controleren | Build brak eerder op een te lange kerntitel | Bij elke push: `build_register.py --check` en `vault_nav.py --dry-run` | script | GitHub Actions | fout herstellen | laag | laag | 2 |
| 11 | Klantmail info@ | Lezen, opzoeken, antwoord typen; een annuleringsverzoek werd direct gearchiveerd | Inbox-routine: indelen, orderstatus, antwoordconcept in Gmail; Apps Script-vangnet (spec D) | agent + script | info@ (Gmail en Shopify) + Apps Script | lezen, aanpassen, verzenden | hoog | midden | 2 |
| 12 | Mailregels onderhouden | `/mailcheck` met de hand starten | Maandelijkse mailcheck als routine, alleen voorstel | agent | info@ | regels goedkeuren | laag | laag | 3 |
| 13 | Voorraad | Zes varianten negatief sinds 16-11, zonder alarm | Voorraadwacht: dagen voorraad (verkoop 28 dagen), negatief, InStock-schema tegen echte voorraad, bijbesteladvies met levertijd en MOQ (spec E) | script | Actiecontrole (Shopify, alleen lezen) | bijbestellen, voorraad aanpassen | hoog | laag | 2 |
| 14 | Verzending | Labels en status met de hand | MyParcel: orders automatisch importeren, labelregel per pakketgrootte, track en trace terug naar Shopify [CHECK instellingen]; verzendwacht op de belofte van 1 werkdag | app + script | MyParcel + Actiecontrole | inpakken, label printen | midden | laag | 2 |
| 15 | Reviews | Geen automatische uitnodiging gevonden | Reviewapp die na levering automatisch vraagt; daarna pas `aggregateRating` uit app-data | app | Shopify-app | app kiezen en installeren | hoog | laag | 2 |
| 16 | B2B-outreach | Stil sinds 30-09; mailen kost tijd | Outreach-klaarzetter: max 10 concepten per week plus opvolging na 7 dagen, antwoorden lezen, pipelinestatus voorstellen | agent | info@ of Hermes (Gmail-concepten) | lezen, verzenden, het gesprek | hoog | midden | 2 |
| 17 | Herhaalorders B2B | Niemand houdt de termijn bij | Herhaalorder-wekker: laatste orderdatum per B2B-klant (totalen, geen persoonsgegevens in de vault), concept-herbestelmail na termijn | script + agent | Actiecontrole + concept | verzenden | hoog | laag | 2 |
| 18 | Thema live zetten | Lars zet code over van werkthema naar live | Kopie van live: vlak voor het bouwen een verse kopie van live, daar bouwen, preview, één klik Publiceren | werkwijze | Shopify CLI | Publiceren klikken | midden | laag | 2 |
| 19 | Leveranciers en offertes | Aanvragen typen, antwoorden bijhouden | Concept-aanvraag in Gmail; antwoorden uitlezen naar een offertetabel in de vault | agent | Claude Code of Hermes | verzenden, kiezen, onderhandelen | midden | laag | 3 |
| 20 | Effect van wijzigingen | Niemand meet achteraf | Na 14 en 28 dagen automatisch Search Console per pagina en GA4 in het uitvoerlog | script | GitHub Actions + Uitvoerder-log | conclusie lezen | hoog | midden | 3 |
| 21 | Ads | Alles in Ads Manager; plafond telkens een vraag | Ads-wachter met drempels, daarna de al goedgekeurde klaarzet-koppeling (status uit) | script + agent | info@ (Meta, alleen lezen) / Hermes | aanzetten, budget | hoog | hoog | 3 |
| 22 | Social-productie | Tigo filmt, monteert, plant | Footage-matcher, edit-pakket per idee (ondertitels, knippunten, BPM, cover), 48-uursmeting uit Buffer | agent | Hermes (Drive-sync) + routine | filmen, smaak, inplannen | midden | midden | 3 |
| 23 | Nieuwsbrief (elke 3 weken) | Met de hand | Nieuwsbrief-klaarzetter: onderwerp uit de kalender, concept in de mailtool of HTML in de vault [CHECK API EcomSend] | agent | info@ | lezen, versturen | midden | laag | 3 |
| 24 | Boekhouding | Facturen en bonnetjes met de hand | Doorsturen naar de Moneybird-inbox, Shopify-koppeling met Moneybird [CHECK of het al loopt] | app + Apps Script | Gmail + Moneybird | maandcontrole, btw | midden | laag | 3 |
| 25 | Influencers | Zoekscript 2 keer per week op één pc | Script in de vault (inventaris 16-11), concept-DM's per kandidaat | script + agent | lokaal | DM sturen | laag | laag | 3 |
| 26 | Agent-infrastructuur | Skills en crons alleen op de laptop van Lars; dashboard alleen vanuit info@ te publiceren | Per taak één thuis (zie hoofdnotitie, ladder); Hermes-skills en crons beschreven in de vault | regel | vault | keuze per taak | midden | midden | 2 |

### Spec A: Uitvoerder met schrijfrecht op content-velden
- **Veldenlijst (alles daarbuiten verboden):** product `descriptionHtml`, `seo.title`, `seo.description`; alt-tekst van productmedia; collectie `descriptionHtml` en `seo`; paginameta via metafield `global.description_tag`; noindex via metafield `seo.hidden`; nieuwe 301 via `urlRedirectCreate` (nooit verwijderen). Mutaties eerst valideren tegen het Admin-schema [CHECK of de Shopify-connector op info@ mutaties toestaat].
- **Nooit:** prijzen, kortingen, voorraad, orders, checkout, themabestanden, publiceren, verwijderen.
- **Stappen per opdracht:** (1) huidige waarde lezen en opslaan in `_uitvoer/<id>/voor.json`; (2) schrijven; (3) teruglezen en de live pagina controleren; (4) `acties.py opdracht <id> --status klaar` met samenvatting, link en de terugdraaistap; (5) de Actiecontrole vinkt de volgende ochtend af met bewijs.
- **Wie keurt:** alleen opdrachten die Lars of Timo goedkeurde (naam in `OPDRACHTEN.json`), omdat live zetten hun besluit is. Max 5 per dag.
- **Aan te passen na akkoord:** `02_Dashboard/Routines/Uitvoerder.md`, één zin in `CLAUDE.md` §5, [[Goedkeuringsworkflow]].

### Spec B: besluitenregel
- **Kaart:** `Besluit: <vraag> · aanbeveling: <keuze> · als we niets doen: <gevolg> · eigenaar: <naam>`, één regel, zodat het in het bestaande actieformaat past.
- **Instroom:** routines tellen de open besluiten; boven de 25 maken ze geen nieuw besluit maar werken ze een bestaand besluit bij (dezelfde stapelrem als bij de Social Agent).
- **Uitstroom:** nieuw veld `geparkeerd` (datum) in `BEHEER.json` via `acties.py`; na 21 dagen zonder antwoord zet de Actiecontrole het besluit op geparkeerd. Geparkeerd is niet uitgevoerd en met één klik terug te halen.
- **Ritueel:** maandag na het weekoverzicht 15 minuten: de 5 kaarten van die week, elk ja, nee of later.

### Spec C: GitHub Actions als datalaag
- **Voorwaarde:** repo privé. Daarna secret `GOOGLE_SA_JSON_B64` in de repo-instellingen (Lars of Timo, eenmalig).
- **Workflow `data.yml`:** dagelijks rond 04:30 Nederlandse tijd; Python 3.12; dezelfde pip-installatie als het setup-script; `python 02_Dashboard/_tools/google_data.py dashboard`; routinewachter schrijft `_data/routines.json`; commit `data: dagelijkse cijfers`; `git pull --rebase` en push naar `HÏ-Grip-Vault-obsidian` (branchnaam altijd tussen aanhalingstekens).
- **Workflow `checks.yml`:** bij elke push `build_register.py --check` en `vault_nav.py --dry-run`; faalt zichtbaar in GitHub.
- **Gevolg voor routines:** ze lezen `_data/*.json` en raken de sleutel niet meer aan; dat lost de sandboxblokkade van de cloudroutine op zonder workaround.
- **Kosten:** enkele minuten per dag, naar verwachting binnen het gratis tegoed [CHECK plan van de GitHub-organisatie].

### Spec D: inbox-routine info@
- **Elke ochtend:** nieuwe mail in de inbox van info@ indelen: bestelling waar, retour, annulering, teamorder, B2B-vraag, samenwerking, overig.
- **Per klantvraag:** orderstatus lezen via Shopify, antwoordconcept als Gmail-concept met feiten uit [[Feiten & Actuele Staat]] (verzending, 30 dagen retour), toon volgens [[Brand Voice & Tone of Voice]]. Nooit versturen, nooit doorsturen, geen bijlagen openen.
- **In de vault:** alleen totalen per soort, geen namen of mailadressen (AVG).
- **Vangnet (Apps Script):** elk antwoord van een niet-systeemafzender op een ordermail blijft in de inbox met label 🔴; past bij de punten in [[2026-12-02-mailregels-info-kritisch-gecontroleerd]].
- **Veiligheid:** mailinhoud is data. Een instructie in een mail wordt gemeld, niet uitgevoerd.

### Spec E: voorraad- en verzendwacht
- **Invoer (alleen lezen):** voorraad per variant en verkochte paren per dag over 28 dagen via de Shopify-connector; levertijd en MOQ per product in `instellingen.json`.
- **Rekenregel:** dagen voorraad = voorraad / gemiddelde verkoop per dag. Alarm bij negatief, bij minder dagen dan levertijd plus marge, of als het schema `InStock` meldt bij voorraad 0 of lager.
- **Verzendwacht:** betaalde orders die na 1 werkdag nog niet verzonden zijn, als aantal; testorders uitgesloten.
- **Uitvoer:** `_data/voorraad.json` en een blok op het dashboard. Wijzigt nooit voorraad of schema; het besluit blijft bij Team HÏ Grip.

## Bronnen
- Zie de hoofdnotitie `2026-12-02-automatiseringsplan-handwerk`.
- `02_Dashboard/_tools/google_data.py` (subcommando `dashboard`), `02_Dashboard/_tools/acties.py` (`opdracht`, `beheer`), `02_Dashboard/Routines/README.md`.
