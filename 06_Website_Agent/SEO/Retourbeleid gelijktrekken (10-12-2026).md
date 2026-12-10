---
titel: "Retourbeleid gelijktrekken: concepttekst voor /policies/refund-policy"
datum: 2026-12-10
status: Concept, niet geplakt, niets live
onderzoek: 2026-12-10-seo-check-concept-2-0-vs-1-0
besluit: "Lars 10-12-2026: 'dit moet inderdaad gelijk worden getrokken dat mag jij doen'"
---
# Retourbeleid gelijktrekken (10-12-2026)

> [!summary] Kern
> `/policies/refund-policy` zegt nog 14 dagen, "ongeopend" en 25% herbevoorradingskosten. `/pages/retourbeleid` en [[Feiten & Actuele Staat]] (besluit Lars 25-09-2026) zeggen 30 dagen, zonder ongeopend-eis en zonder herbevoorradingskosten. Hieronder staat de plakklare tekst voor de policy, met een diff per alinea. Ik pas niets aan in Admin: plakken doet een mens (Lars of Timo). Let op: een policy in Shopify Admin heeft geen concept, plakken is direct live.

## 1. Stand (live gelezen op 10-12-2026)

| Punt | `/pages/retourbeleid` (doel) | `/policies/refund-policy` (nu) |
|---|---|---|
| Termijn | 30 dagen na ontvangst | 14 dagen na ontvangst |
| Staat product | Uitpakken en bekijken mag; bij meer gebruik dan nodig mag waardevermindering verrekend worden | "Originele staat en verpakking (ongeopend)" en "geen sporen van gebruik" |
| Kosten | Terugsturen voor de klant; geen herbevoorradingskosten | 25% herbevoorradingskosten van het aankoopbedrag |
| Terugbetaling | Binnen 14 dagen na je retourmelding, inclusief de verzendkosten van je bestelling | Binnen 14 dagen na ontvangst en controle van het product; verzendkosten niet genoemd |
| Aanspreekvorm | je | u |
| Gepersonaliseerd | Niet retourneerbaar | Niet genoemd |
| MyParcel | Genoemd, met link | Niet genoemd |

## 2. Plakklare tekst (vervangt het blok "Retourbeleid"; "Betalingsbeleid" eronder blijft ongewijzigd)

Plakken in Shopify Admin, Instellingen, Beleidsregels, Terugbetalingsbeleid. De kop "Terugbetalingsbeleid" boven de tekst maakt Shopify zelf. De link in stap 1 is `/pages/contact` (zo staat hij op de retourpagina).

```html
<h2>Retourbeleid</h2>
<p>Zit het product toch niet helemaal zoals je had verwacht? Geen probleem. Je kunt je bestelling binnen 30 dagen na ontvangst retourneren.</p>
<h3>Retour aanvragen</h3>
<ol>
<li>Vraag je retour aan binnen 30 dagen na ontvangst, via ons <a href="/pages/contact">contactformulier</a>.</li>
<li>Je krijgt een retourlabel, met instructies over hoe en waar je het pakket naartoe stuurt.</li>
<li>Stuur het pakket terug en bewaar het verzendbewijs van je retourzending.</li>
<li>Je krijgt je geld terug binnen 14 dagen na je retourmelding, inclusief de verzendkosten van je bestelling.</li>
</ol>
<p>Artikelen die we terugkrijgen zonder dat er een retour is aangevraagd, nemen we niet aan. Retourneren via MyParcel kan ook: <a href="https://myparcel.me/returns/create" target="_blank" rel="noopener">myparcel.me/returns/create</a>.</p>
<h3>Voorwaarden</h3>
<ul>
<li>Je mag het product uitpakken en bekijken zoals je dat in een winkel zou doen. Is het meer gebruikt dan nodig was om het te beoordelen, dan mogen we de waardevermindering verrekenen.</li>
<li>Gepersonaliseerde producten (zoals bedrukkingen) kun je niet retourneren.</li>
<li>De kosten van het terugsturen zijn voor jou.</li>
</ul>
<h3>Schade of verkeerd artikel</h3>
<p>Controleer je bestelling direct bij ontvangst. Is het product beschadigd of heb je het verkeerde artikel gekregen? Neem dan meteen contact met ons op. We lossen het voor je op.</p>
```

De tekst is woord voor woord afgeleid van `/pages/retourbeleid`; alleen de intro en de koppen zijn aangepast aan de plek (een beleidspagina). Er staat niets in wat niet op de retourpagina of in Feiten staat. Geen gedachtestreepjes.

## 3. Diff oud naar nieuw, per alinea

| # | Nu op `/policies/refund-policy` | Wordt | Reden |
|---|---|---|---|
| 1 | "We hopen dat uw performance naar het hoogste niveau gaan met uw aankoop bij HÏ Grip. Is het product toch niet helemaal wat u had verwacht?" | "Zit het product toch niet helemaal zoals je had verwacht? Geen probleem." | je-vorm; foute zin ("performance ... gaan") weg |
| 2 | "Geen probleem, u kunt uw bestelling binnen 14 dagen na ontvangst retourneren." | "Je kunt je bestelling binnen 30 dagen na ontvangst retourneren." | 30 dagen (Feiten) |
| 3 | "We hanteren een retourbeleid van 14 dagen. Dit betekent dat u na ontvangst ... 14 dagen de tijd heeft om een retour aan te vragen." | Vervalt; staat in stap 1 ("binnen 30 dagen na ontvangst") | Dubbel met alinea 2 |
| 4 | Voorwaarden: "originele staat en verpakking (ongeopend)" | "Je mag het product uitpakken en bekijken ... waardevermindering verrekenen" | Gelijk aan retourpagina; geen ongeopend-eis |
| 5 | Voorwaarden: "geen sporen van gebruik (indien redelijkerwijs mogelijk)" | Valt weg (gedekt door de waardevermindering-zin) | Gelijk aan retourpagina |
| 6 | Voorwaarden: "Bewaar altijd het verzendbewijs" | Stap 3 | Gelijk aan retourpagina |
| 7 | Voorwaarden: "herbevoorradingskosten ... 25% van het aankoopbedrag" | Vervalt. Nieuw: "De kosten van het terugsturen zijn voor jou." | Feiten: geen herbevoorradingskosten |
| 8 | "Klik hier om uw retour te starten" | Stap 1 met link naar `/pages/contact` | Gelijk aan retourpagina |
| 9 | "Als uw retour is geaccepteerd, krijgt u een retour verzendlabel ... Artikelen ... niet geaccepteerd." | Stap 2 en de alinea "Artikelen die we terugkrijgen zonder dat er een retour is aangevraagd, nemen we niet aan." | Gelijk aan retourpagina |
| 10 | "Schade en problemen: Inspecteer uw bestelling ..." | "Schade of verkeerd artikel: Controleer je bestelling direct ..." | Gelijk aan retourpagina |
| 11 | "Wanneer krijg ik mijn geld terug? Zodra HÏ Grip uw geretourneerde product heeft ontvangen en gecontroleerd, ... binnen 14 dagen" | Stap 4: "binnen 14 dagen na je retourmelding, inclusief de verzendkosten van je bestelling" | Gelijk aan retourpagina; zie risico 2 |
| 12 | Niet aanwezig | Gepersonaliseerde producten niet retourneerbaar; MyParcel-optie | Staat op de retourpagina |
| 13 | Betalingsbeleid (Mollie, iDEAL, creditcard, Klarna, Bancontact, Apple Pay) | Ongewijzigd | Buiten de vraag. Wel zichtbaar: de lijst gebruikt "–" en de u-vorm; niet aangepast |

## 4. Juridische aandachtspunten (risico, geen advies en geen oplossing)

Bron: [[Compliance To-Do Lijst]] §4.2 (open, nog niet afgevinkt). Ik geef geen juridisch advies; dit zijn punten waar iemand met verstand van zaken naar moet kijken.

1. **Wettelijke bedenktijd en modelformulier.** Compliance §4.2 noemt 14 dagen bedenktijd duidelijk vermeld, en een modelformulier voor herroeping, anders loopt de termijn volgens die lijst op tot 12 maanden. Noch de retourpagina noch deze concepttekst noemt het wettelijke herroepingsrecht of een modelformulier. In `sections/legal-terms-group.json` (werkthema, blok bij de voorwaarden) staat wel dat je binnen 14 dagen kunt herroepen, en dat je bij HÏ Grip 30 dagen hebt. Of 14 dagen in de ene tekst en 30 dagen in de andere samen voldoende duidelijk is, en of het modelformulier ergens staat, is niet door mij vast te stellen.
2. **Terugbetaling.** §4.2 punt 3: terugbetaling binnen 14 dagen, inclusief de goedkoopste standaard verzendkosten heen. De retourpagina zegt "binnen 14 dagen na je retourmelding, inclusief de verzendkosten van je bestelling". De oude policy koppelde het aan ontvangst en controle. Deze twee formuleringen verschillen en kunnen verschillend uitpakken; de concepttekst volgt de retourpagina.
3. **Waardevermindering.** De zin over verrekenen bij meer gebruik dan nodig staat zo op de retourpagina. Of die formulering aansluit bij de regels over waardevermindering is niet getoetst.
4. **Retourkosten voor de klant.** §4.2 punt 4: toegestaan als vooraf duidelijk vermeld. Dat is het hier (voorwaarden). Alleen vermeld, niet beoordeeld.
5. **Andere plekken met de oude tekst (gevonden in een verse pull van werkthema 205342998855).** `templates/page.json` bevat de volledige oude policytekst (14 dagen, ongeopend, 25%, u-vorm) en `templates/product.product-gratis-verzending.json` zegt "U kunt uw bestelling binnen 14 dagen na ontvangst retourneren". Op welke live pagina of welk product die templates gebruikt worden, heb ik niet vastgesteld: **[HÏ GRIP]**. De "14 dagen" in `templates/page.retourbeleid.json` en `sections/legal-terms-group.json` zijn de terugbetaaltermijn en het wettelijke herroepingsrecht, geen conflict. Daarnaast loopt het "vóór 16:00"-conflict op `/policies/shipping-policy` nog (Feiten r.91). Niet in deze opdracht aangepast.

## 5. Voor wie plakt

- Wie en wanneer: Lars of Timo, in Admin. Het is direct live; de wisseldag-lijst zet dit als voorwaarde vóór het plakken van de productbeschrijving met "30 dagen retour".
- Controle na plakken (10 seconden): `/policies/refund-policy` toont 30 dagen, geen "ongeopend", geen 25%; links naar `/pages/contact` en MyParcel werken; Betalingsbeleid staat er nog onder.
- Daarna mag in de productbeschrijving de zin met "30 dagen retour" ([[SEO-pakket concept 2.0 (10-12-2026)]] §3).
- Wat een expert zou toevoegen: een jurist die de punten in sectie 4 bekijkt, en een check van de algemene voorwaarden op dezelfde termijn.

## 6. Wat gecontroleerd is en wat niet

| Criterium | Status | Bewijs |
|---|---|---|
| Beide pagina's live gelezen | ✅ | `web_extract` van beide URL's op 10-12-2026 |
| Concepttekst gelijk aan retourpagina | ✅ | Diff per alinea in sectie 3; tekst uit de retourpagina overgenomen |
| Gelijk aan Feiten (30 dagen) | ✅ | Feiten r.84 tot 96 |
| Links in de tekst | ⚠️ | `/pages/contact` en MyParcel-URL uit de HTML van de retourpagina gelezen; niet aangeklikt |
| Juridische toets | ❌ | Niet gedaan en niet mijn rol; sectie 4 noemt alleen punten |
| Onafhankelijke toets | ❌ | Website-QA en Website Copy niet ingezet |
| Render van de policy in Admin | ❌ | Geen Admin-toegang; het veld accepteert HTML, maar hoe Shopify de koppen en lijst toont is niet gezien |

> Map: [[06 Website Agent — Index]]
