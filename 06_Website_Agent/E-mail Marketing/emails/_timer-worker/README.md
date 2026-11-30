# Timer-worker kortingscode-verloopt

Een Cloudflare Worker die een **aftellende GIF** maakt voor de mail `kortingscode-verloopt`: "Je code is nog geldig tot <datum>" met vakken DAGEN, UREN, MIN en SEC. Elke keer dat iemand de mail opent, rekent de worker opnieuw en telt hij 60 seconden af. Daarna blijft het beeld stilstaan. Na de einddatum staat er "Deze code is verlopen". Geen SVG (Gmail toont dat niet), geen fonts van buiten (Poppins is vooraf omgezet naar letterbeelden in `src/glyphs.js`).

Status 26-11-2026: lokaal gebouwd en getest. **Niet gedeployd.** Geen Cloudflare-account gebruikt, geen DNS aangepast, niets in SendWILL of Shopify.

## Hoe het werkt

`https://<timer-subdomein>/?tot=2026-12-31T23:59` geeft een GIF van 1040 × 312 pixels (2x scherp, in de mail getoond op 520 × 156).

| Invoer `?tot=` | Betekenis |
|---|---|
| `2026-12-31T23:59` | 31 december 2026, 23:59 Amsterdamse tijd (zomer- en wintertijd gaan vanzelf goed) |
| `2026-12-31` | geldig tot en met die dag, 23:59 |
| `2026-12-31T23:59:00+01:00` of `...Z` | met tijdzone, ook goed |
| iets anders | neutraal beeld "Bekijk de einddatum in deze mail" (geen kapot icoon) |

- Alleen `tot` wordt gelezen. Andere parameters worden genegeerd. Zet nooit een code, naam of e-mailadres in de URL.
- Antwoord: `Content-Type: image/gif`, `Cache-Control: no-cache, no-store, must-revalidate, max-age=0`, zodat elke opening opnieuw rekent. Header `X-Timer-Status`: `aftellen`, `verlopen` of `ongeldig`.
- Er wordt niets opgeslagen en niets gelogd (`observability` staat uit in `wrangler.toml`).

| Bestand | Wat |
|---|---|
| `src/index.js` | de Worker (verzoek in, GIF uit) |
| `src/timer.js` | datum lezen, beeld opbouwen, frames maken |
| `src/teken.js` | tekenen met het HÏ Grip-palet (#0A0A0A, #1A1A1A, Volt #CCFF00, wit, #909194) |
| `src/gif.js` | GIF-maker zonder bibliotheken (werkt in Cloudflare en Node) |
| `src/glyphs.js` | Poppins als letterbeelden; opnieuw maken met `tools/maak_glyphs.py` (Poppins, SIL Open Font License) |
| `test/lokaal.mjs` | lokale test die de echte Worker aanroept |
| `tools/maak_beeld.mjs` | één beeld maken, bv. voor de screenshot van de mail |
| `voorbeelden/` | 3 dagen voor, 2 uur voor, na de einddatum, ongeldige invoer |

## Lokaal testen (zonder account)

1. Installeer Node.js 18 of nieuwer (getest met 24.16).
2. Open een terminal in deze map en draai `node test/lokaal.mjs`.
3. Verwacht: `TOTAAL: OK` en vier nieuwe GIF's in `voorbeelden/`. Open ze in een browser: ze tellen af.

Uitslag 26-11-2026: `TOTAAL: OK`. Groottes 77 KB (aftellen) en 10 KB (verlopen), ruim onder 150 KB. Rekentijd lokaal ongeveer 9 ms per beeld als de worker warm is.

## Stappen voor Lars (zelf uitvoeren)

1. **Account.** Maak een gratis account op dash.cloudflare.com (of log in als HÏ Grip er al een heeft).
2. **Wrangler.** Open een terminal in deze map en draai `npx wrangler login`. Er opent een browser; geef toestemming.
3. **Eerst lokaal in Cloudflare-stijl.** Draai `npx wrangler dev` en open de link die verschijnt met `/?tot=2026-12-31T23:59` erachter. Je ziet de timer. Stop met Ctrl+C.
4. **Deployen.** Draai `npx wrangler deploy`. Wrangler geeft een adres als `https://higrip-timer.<jouw-naam>.workers.dev`.
5. **Testen op workers.dev.** Open dat adres met `/?tot=` en een datum over een paar dagen, en met een datum in het verleden ("Deze code is verlopen"). Ververs: de seconden moeten elke keer opnieuw kloppen.
6. **Eigen subdomein (aanbevolen, bv. `timer.higrip.nl`).** Alleen als het domein higrip.nl in Cloudflare staat: Workers & Pages, `higrip-timer`, Settings, Domains & Routes, Add, Custom domain, `timer.higrip.nl`. Cloudflare maakt het DNS-record en het certificaat zelf. Staat higrip.nl niet in Cloudflare (bv. DNS bij Shopify of een registrar), gebruik dan het workers.dev-adres uit stap 4. Een eigen domein ziet er betrouwbaarder uit in de mail en komt minder snel in een spamfilter.
7. **Mail bijwerken.** In `kortingscode-verloopt/FINAL.html` staat twee keer `[CHECK: timer-subdomein, bv. timer.higrip.nl]` (de img-src en de toelichting). Vervang de img-src door je adres uit stap 4 of 6. Laat het weten, dan zet ik het in de bouwscript (`_build/mails/final_kortingscode-verloopt.py`, regel `TIMER_URL`) zodat het niet terugspringt.
8. **Merge-tag.** `hg_einddatum_iso` is een placeholder. In SendWILL moet hier de echte einddatum van de code als datum-tijd komen (bv. `2026-12-31T23:59`). Zo komt hij in de URL: `?tot=2026-12-31T23:59`. [CHECK: welke merge-tag SendWILL daarvoor heeft]
9. **Testmail.** Stuur jezelf een test naar Gmail, Outlook en Apple Mail (telefoon en computer). Controleer: het beeld laadt, de tijd klopt, en de datum eronder klopt met het beeld.

## Kosten (free tier)

- Cloudflare Workers Free: 100.000 verzoeken per dag, gratis. Elke opening van de mail is één verzoek (Gmail haalt het beeld soms één keer extra op). Voor deze mail is dat ruim genoeg.
- Rekentijd: het gratis plan staat 10 ms CPU per verzoek toe. Lokaal meet ik ongeveer 9 ms (warm), dus dit zit **dicht op de grens**. Cloudflare meet op eigen hardware; lokaal is geen garantie. Zie je in het dashboard fouten (code 1102, "Worker exceeded CPU"), dan is Workers Paid de oplossing: $5 per maand, met 30 seconden CPU per verzoek. [BESLISSING LARS als dat nodig blijkt]
- Een eigen subdomein kost niets extra als higrip.nl al in Cloudflare staat.

## Terugvalplan

- **Beeld laadt niet** (beelden uit, worker stuk, geen internet): de mail toont de alt-tekst "Je code is nog geldig tot <datum>, <tijd>" en daaronder staat de einddatum altijd als gewone tekst. De mail blijft dus kloppen.
- **Outlook voor Windows** toont alleen het eerste frame. Dat frame klopt op het moment van openen; het telt alleen niet af.
- **Gmail** bewaart beelden soms een tijdje in zijn eigen proxy. De `no-cache`-headers helpen, maar Gmail kan een oudere stand tonen bij opnieuw openen. Niet getest.
- **Worker uitzetten:** haal de img-regel uit de mail (de vorige versie zonder live timer staat in `kortingscode-verloopt/FINAL-v3-statisch.html`) of verwijder de worker in het Cloudflare-dashboard. De live datumregel blijft staan.
- **Na de einddatum:** de worker toont "Deze code is verlopen", zonder nepschaarste. De mail zelf toont geen timer als de einddatum bij verzenden al voorbij is.

## Niet getest

Echte Cloudflare-omgeving (`wrangler dev`/`deploy` is niet gedraaid, want niet ingelogd), CPU-tijd op Cloudflare, Gmail-proxy, Outlook, Apple Mail, echte verzending via SendWILL.

> Map: [[06 Website Agent — Index]]
