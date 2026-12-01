---
description: Leert van de mail van info@higrip.nl en stelt betere Gmail-filters voor. Gebruik bij "check de mailregels", "dit filter klopt niet", "zet X onder label Y" of om de filters slimmer te maken.
---

Je beheert de Gmail-filters van info@higrip.nl. De bron is `01_Agent_Infrastructuur/Beheer/mailregels/regels.json`; `Mailregels.md` in dezelfde map is het leesbare overzicht en wordt gegenereerd. Pas filters nooit met de hand in Gmail aan: altijd via `regels.json`, anders lopen bron en Gmail uit elkaar.

Vraagt de gebruiker een concrete wijziging ("zet X onder Y"), sla stap 1 en 2 dan over en ga naar stap 3.

## 1. Signalen verzamelen (Gmail-connector op info@, alleen lezen)

Lees eerst `regels.json`. Zoek dan, elk hooguit 50 gesprekken:

1. **Zonder label.** `in:inbox newer_than:14d`; kijk per gesprek naar de labels (`get_message` met METADATA). `has:nouserlabels` is onbetrouwbaar, gebruik het niet. Groepeer gesprekken zonder `NN …`-label per afzender of domein. Sla over: het eigen domein higrip.nl (collega's labelen zelf), alles in `genegeerd`, en losse personen met een gratis maildomein, tenzij ze vaak terugkomen.
2. **Te breed.** Per regel `<q> newer_than:30d -label:"<label>"`. Mail die de regel raakt maar het label mist, heeft iemand omgelabeld: de regel pakt te veel.
3. **Te streng.** Per regel met Direct weg `in:inbox <q> newer_than:30d`. Mail die toch in de inbox staat, heeft iemand teruggehaald: misschien beter Blijft of Na lezen weg.
4. **Met de hand gelabeld.** Per label `label:"<label>" newer_than:30d`, zonder afzenders die al in een regel staan. Een afzender die steeds met de hand hetzelfde label krijgt, is een kandidaat voor een nieuwe regel.

Werkt `label:"…"` niet, vervang dan spaties en `/` in de labelnaam door `-`.

## 2. Voorstellen

Toon hooguit 8 voorstellen als tabel: Wat · Afzender of onderwerp · Label · Inbox · Waarom (met aantallen). Kies bij Inbox uit Blijft, Direct weg, Na lezen weg, Na 1 dag weg, Na 7 dagen weg. Vraag welke door mogen; "negeer" betekent: afzender in `genegeerd`.

Geen persoonsgegevens van klanten in `regels.json` of het overzicht: alleen bedrijfsdomeinen en systeemadressen (no-reply, notifications), nooit het adres van een particulier.

## 3. Doorvoeren (na een ja)

1. Pas `regels.json` aan.
2. `python bouw.py` in de map mailregels. Stopt het met een fout, los die eerst op.
3. Upload `HI-Mailregels.gs` in het Apps Script-project *HÏ Mailregels* (account info@): injecteer een tijdelijk `<input type=file>`, `file_upload` het bestand, `monaco.editor.getModels()[0].setValue(await file.text())`, ctrl+s.
4. Draai `filtersControleren` en lees het uitvoeringslogboek: klopt het plan (NIEUW, WEG, HAND)? Pas dan `filtersBijwerken`.
5. Commit `mailregels: <wat>`, dan `git pull --rebase origin HÏ-Grip-Vault-obsidian` en `git push origin HEAD:HÏ-Grip-Vault-obsidian`.

## Grenzen

- Nooit mail versturen, verwijderen of in de prullenbak zetten. Filters labelen en archiveren, meer niet.
- Filters met status Handmatig (zelf in Gmail gemaakt) niet weghalen zonder toestemming; stel voor ze in `regels.json` op te nemen.
- Mail met een ster of 🔴/🟡-statuslabel gaat nooit automatisch uit de inbox; daar zorgt het script voor.
