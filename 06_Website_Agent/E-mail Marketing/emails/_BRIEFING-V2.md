---
type: briefing
datum: 2026-11-25
eigenaar: Denzel naar Website Agent
---

# Briefing klantmails ronde 2 (V2)

Opdracht van Lars, 25-11-2026: "Allemaal kunnen ze echt 2-3 stappen beter. Nu niet slecht, maar kan beter." Geldt naast `_BRIEFING.md`. Harde grenzen, feitenbron en dronken-oma-test blijven ongewijzigd en gaan voor.

## Nieuwe gouden standaard
`06_Website_Agent/E-mail Marketing/orderbevestiging/optie-d-statusbalk.html` (versie 25-11-2026 11:51). Lars bevestigt dat dit de definitieve orderbevestiging is. Iedere V2-mail hoort tot dezelfde familie:
- `color-scheme: light` met een vaste donkere basis (#0A0A0A en een achtergrondafbeelding), kaarten in #1A1A1A en volt #CCFF00 alleen als accent.
- Koppen, intro, statusbalk, knoppen, persoonlijke notitie, USP's, footerlinks en voet zijn afbeeldingen (jpg). Elke afbeelding heeft een volledige alt-tekst, zodat de mail ook leesbaar is als afbeeldingen uit staan.
- Dynamische gegevens staan in live tekst: naam, bedragen, adressen, artikelen.
- Persoonlijke notitie van Lars Cretz (co-founder), een USP-strip met drie vakken, footerlinks en de voet met "Ga door waar anderen stoppen."

## Wat V2 beter moet doen
1. Doel voorop. De opbouw, de toon en het beeld volgen het doel van de mail. Een verlaten winkelwagen mag verleiden. Annulering, terugbetaling en wachtwoord blijven zakelijk en geruststellend, zonder promo.
2. Foto of atleet af en toe, als het doel dat vraagt. Dat kan bij een verlaten winkelwagen, bezorgd, account bevestigd of nieuwsbrief bedankt. Bij een wachtwoord-reset of betaling mislukt past het niet. Gebruik alleen eigen beelden uit de Drive-sync `C:\Users\lars\HiGripMedia\Content - HÏ Grip\` (Productfoto's, Campagnes _ Events). Geen stockfoto's en geen herkenbare derden zonder toestemming: zet dan [CHECK: toestemming beeld].
3. Kijk goed naar de voorbeelden in de Drive: `C:\Users\lars\HiGripMedia\Content - HÏ Grip\Emailmarketing\*.png`, vooral `VERLATEN WINKELWAGEN #1.png`, `NEW SUBSCRIBERS #1-4`, `DISCOUNT REMINDER #1` en `RESULTAAT TELT..png`. Neem hun beeldtaal en energie over, maar geen feiten of kortingen die niet in het feitenbestand staan.
4. Twee tot drie echte verbeteringen per mail ten opzichte van de gekozen of aanbevolen versie. Benoem ze in rapport.md.

## Uitgangsversie per mail
- Keuze van Lars: account-bevestigd = C (de sportieve versie van 25-11), afhaalklaar = A, bestelling-geannuleerd = A.
- Overige mails: de versie die rapport.md aanbeveelt.
- Lever per mail één `V2.html`. Overschrijf A, B en C niet.

## Afbeeldingen
Nieuwe jpg's komen in `<mail>/assets/` met dezelfde naamgeving (`higrip-<mail>-<onderdeel>.jpg`). In de HTML staat een placeholder-URL in het bestaande CDN-patroon, met [CHECK: uploaden naar Shopify Files]. Uploaden doet een mens, nooit een agent. Maak per mail een lijst met de te uploaden bestanden in rapport.md.

## Previews
Lars wil beelden, geen code. Render elke V2 op 390 px en op 800 px als `<mail>/screenshots/V2--*.png` en bekijk ze zelf. Denzel verwerkt ze in `_PREVIEW.html`.

> Map: [[06 Website Agent — Index]]
