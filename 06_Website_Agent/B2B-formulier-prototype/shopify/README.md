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
| Live website 23-11-2026 | 204874187079 | ongepubliceerd; zelfde versie als live |

Sinds 01-12-2026 (avond) staat in beide thema's de versie met agendakoppeling, Aan clubs, staffel-aantallen en de videocall-keuze (Google Meet). Terugdraaien: `backup-2026-12-01-voor-videocall/` (zonder videocall) of `backup-2026-12-01-voor-agenda/` (zonder agenda).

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
- **Belmoment en agenda** (sinds 01-12-2026): met de instelling *Agendakoppeling* (web-app-URL) toont het formulier alleen de vrije halve uren uit de agenda van info@. Bron en uitleg: `../apps-script/` (Apps Script *HÏ Belmomenten* op info@). Monday meeting, B2B meeting en alles wat wekelijks herhaalt blokkeren niet; afspraken die op "vrij" staan of die info@ afwees ook niet. Het verborgen veld `Belmoment` (`2026-12-02 10:30 · naam · organisatie`) komt mee in de mail; het script zet daarmee elke 5 minuten een afspraak van 30 minuten in de agenda van info@, met alle velden en een link naar de mail. Botst het tijdstip toch, dan begint de titel met `DUBBEL ·`. Is de koppeling leeg of reageert ze niet binnen 8 seconden, dan toont het formulier de vaste tijden. Sinds 01-12-2026 is er een derde keuze **Plan een videocall**: dezelfde dag- en tijdkeuze, het veld `Belmoment` krijgt `· Google Meet ·` erin en het script maakt er een Meet-afspraak met uitnodiging van.
- **Aantallen** volgen de B2B-staffels uit `00_Brand_Core/Performance Grip Socks 2.0.md`: standaard 6, 60, 120, 240, 360, 500; gepersonaliseerd (per maat en kleur) 150, 200, 300, 400, 500.
- **Terugdraaien:** de oude sectie `zk-form.liquid` staat nog in beide thema's. Zet het blok `ask` terug met `backup-2026-12-01/page.zakelijk.json`, of kies in de editor de sectie *Zakelijk: Aanvraag*.
- `page.zakelijk.json` in deze map is de template zoals gepusht op 01-12-2026. Bewerk je daarna iets in de editor, dan is die versie leidend.
