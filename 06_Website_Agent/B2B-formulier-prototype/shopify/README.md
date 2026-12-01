---
type: kennis
gebied: website-agent
bijgewerkt: 2026-12-01
---

# B2B-aanvraagformulier in Shopify (zk-ask)

Shopify-versie van prototype v1.3 (artifact Hj5kHP8N7E7mNbNJcTcoYG). De bestanden in deze map zijn de bron. Na de push is de **theme-editor** de bron van de teksten.

## Waar het staat

| Thema | ID | Status 01-12-2026 |
|---|---|---|
| Live Website 1-12-26 (was PDP 2.8 test) | 205814956359 | **live** sinds 01-12-2026, getest op higrip.nl |
| Live website 23-11-2026 | 204874187079 | ongepubliceerd, gepusht en getest (375 + 1440) |

Thema-ID's wisselen, dus draai eerst `shopify theme list`.

Op 01-12-2026 is ook `assets/hg-zakelijk.js` in het live thema gerepareerd: de controle van de oude `zk-form` werkt nu ook in de capture-fase. Terugzetten naar de oude sectie brengt het probleem dus niet terug. De versie van vóór die reparatie staat in `backup-2026-12-01/hg-zakelijk.js`.

## Hoe het in elkaar zit

- **Sectie** `sections/zk-ask.liquid` ("Zakelijk: Aanvraag 2.0") vervangt in `templates/page.zakelijk.json` het blok `ask` (was `zk-form`). Het anker blijft `aanvragen`, dus alle knoppen naar `#aanvragen` werken nog.
- **Snippets** `zka-text` (verplicht tekstveld) en `zka-choice` (keuzechips; een keuze die begint met *Anders* of *Andere* opent een verplicht typveld).
- **Stijl** `assets/hg-zakelijk-ask.css` bouwt voort op `hg-zakelijk*.css`. **Gedrag** `assets/hg-zakelijk-ask.js`.
- **Verzenden** gaat via het gewone Shopify-contactformulier (`{% form 'contact' %}`). In de mail staan: Doelgroep, naam organisatie, de keuzes per doelgroep, Gepersonaliseerd Ja/Nee, aantal, Contact (mail of belmoment), Dag en Tijd, naam, e-mail, telefoon en opmerking. Velden van de niet gekozen doelgroep gaan niet mee.
- **Knoppen elders op de pagina** met `data-zk-segment="club"` of `"retailer"` kiezen alvast Club of Winkel.
- **Bevestiging** komt uit `form.posted_successfully?`. Testen zonder te versturen: `/pages/zakelijk?preview_theme_id=<ID>&contact_posted=true`.

## Let op

- **Botcheck van Shopify.** Het hCaptcha-script van Shopify roept zelf `form.submit()` aan en negeert een gewone controle. Daarom controleert `hg-zakelijk-ask.js` in de capture-fase op `window` en stopt het event bij een fout. De oude `zk-form` heeft die bescherming niet: daar kan een onvolledig formulier door de controle heen.
- **Belmoment** is een voorkeursmoment en zit niet aan een agenda vast. De bevestiging zegt daarom: "Lukt dat ons niet, dan mailen we je een ander moment." Wie de aanvraag oppakt, moet op dat tijdstip bellen of een ander moment mailen.
- **Terugdraaien:** de oude sectie `zk-form.liquid` staat nog in beide thema's. Zet het blok `ask` terug met `backup-2026-12-01/page.zakelijk.json`, of kies in de editor de sectie *Zakelijk: Aanvraag*.
- `page.zakelijk.json` in deze map is de template zoals gepusht op 01-12-2026. Bewerk je daarna iets in de editor, dan is die versie leidend.
