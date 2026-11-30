---
type: briefing
datum: 2026-11-25
eigenaar: Denzel naar Website Agent
---

# Briefing klantmails V4: alles gebouwd zoals de orderbevestiging

Opdracht van Lars, 25-11-2026: "Bouw alle mails op zoals deze orderbevestiging. Veel moet als afbeelding vanwege de Google-donkere modus." Inhoud, keuzes en teksten uit V3 en uit de onderwerpen-kaart blijven staan. Alleen de BOUW verandert. Deze briefing geldt naast de eerdere briefings (`_BRIEFING.md`, `_BRIEFING-V2.md`, `_BRIEFING-V3.md`). Bij twijfel geldt deze.

## Mal
`06_Website_Agent/E-mail Marketing/orderbevestiging/optie-d-statusbalk.html`. Neem de structuur letterlijk over:
- Dezelfde `<head>`: `color-scheme: light`, de dark-mode-klassen `bg-ink`, `bg-panel`, `keep-white` en `keep-volt` met `[data-ogsc]`/`[data-ogsb]`, en dezelfde media queries.
- Body en buitentabel met `background=` + `background-image` (higrip-orderbev-achtergrond.jpg) en `bgcolor="#0A0A0A"`.
- Logo-afbeelding, daarna de titel als afbeelding, de intro als afbeelding, de statusbalk als afbeelding en de hoofdknop als afbeelding met een link.
- Dynamische gegevens (naam, artikelen, bedragen, adressen, code, datum) in een `bg-panel`-kaart als live tekst met `keep-white`. Alleen die gegevens blijven live tekst.
- Persoonlijke notitie van Lars als afbeelding, de USP-strip (3 afbeeldingen), de footerlinks als afbeeldingen en de voet als afbeelding. De footer volgt V3 (`_referentie/footer-lars-2026-11-25.png`), ook als afbeeldingen.

## Regel: wat wordt een afbeelding?
Alle VASTE tekst wordt een afbeelding: koppen, intro, uitleg, stappen, knoppen, notitie, USP's, footer en voet. Alleen tekst met Liquid- of merge-variabelen blijft live. Elke afbeelding krijgt een alt met precies de tekst die in beeld staat. Een korte vaste zin naast een variabele (bv. "Hoi {{ voornaam }}") mag live blijven in een `keep-white`-kaart.
Waarom: in de donkere modus van Gmail worden live kleuren omgedraaid, afbeeldingen niet.

## Meetbare eis (check.py uitbreiden)
- `color-scheme" content="light` aanwezig, `bg-ink` op de buitentabel en de achtergrondafbeelding aanwezig.
- Live tekst buiten `{{ }}`- of `{% %}`-blokken: maximaal ~60 woorden per mail (de orderbevestiging is de maatstaf; meet die en noteer de waarde). Meer is alleen toegestaan met een reden in rapport.md.
- Elke img heeft een alt, width en height, en de afmetingen komen uit het manifest.

## Afbeeldingen voor Shopify
- Naam: `higrip-<mail>-<onderdeel>.jpg`. Gedeelde onderdelen (achtergrond, logo, USP's, footerlinks, voet, footer-iconen) maak je één keer en hergebruik je.
- URL in de HTML: `https://cdn.shopify.com/s/files/1/0935/0918/9959/files/<bestandsnaam>`. Dat is dezelfde map als de orderbevestiging, dus de URL klopt zodra de afbeelding onder precies die naam geüpload is.
- Zet ALLE nieuwe bestanden ook in één map `emails/_upload/` met `UPLOADLIJST.md` (bestandsnaam, mail, grootte, en of het nieuw is of een vervanging). Maximaal ~200 KB per bestand. Overschrijf of hernoem nooit een bestaand `higrip-orderbev-*`-bestand: die zijn live in gebruik.
- Uploaden naar Shopify doet Denzel na QA, met toestemming van Lars van 25-11-2026. De bouwer uploadt niet.

## Mails
Bouw alle mails opnieuw als FINAL.html (de vorige versie blijft bewaard als `FINAL-v3.html`): account-bevestigd, accountuitnodiging, afhaalklaar, bestelling-geannuleerd, besteloverzicht, betaling-mislukt, betaling-vereist, bezorgd, bezorging-mislukt, contactformulier-bevestiging, kortingscode-verloopt (met de timer uit `_timer-worker`), retour-aangevraagd, retour-ontvangen, terugbetaling, verlaten-checkout, verzendupdate en wachtwoord-resetten.
Geparkeerd, niet aanraken: nieuwsbrief-bedankt, onderweg. Klaar, niet aanraken: orderbevestiging, verzendbevestiging. Vervallen: cadeaubon, retourlabel.

## Verificatie
Render elke mail op 390 en 800 px, ook in een gesimuleerde Gmail-donkere modus (kleuren omdraaien op live tekst en achtergrondkleuren, afbeeldingen ongemoeid laten). Bekijk de beelden zelf. Draai `_build/maak_preview.py`.

> Map: [[06 Website Agent — Index]]
