---
type: prompt
datum: 2026-11-24
eigenaar: Denzel → Website Agent (E-mail Marketing + Design Agent) → Website-QA
status: klaar om door te zetten
---

# Prompt: orderbevestiging, drie ontwerpopties

## Routering (Denzel)

| Stap | Wie | Skills |
|---|---|---|
| 1. Copy en Liquid-logica | `email-marketing-agent` via `/website-agent` | `/email-marketing`, `email-marketing-bible` (de-slop) |
| 2. Drie ontwerpen bouwen | `design-agent` | `/design-agent`, `design-taste-frontend`, `minimalist-ui` |
| 3. Liquid controleren | Website Agent | `shopify-dev` (`search_docs_chunks`: order confirmation notification variables) |
| 4. Toetsen vóór Lars | `website-qa-agent` | kwaliteitskaart onderaan |

Bewust overgeslagen: Social, Partnership, Ads, Operations (geen raakvlak). Geen `/marketing-psychology`: een orderbevestiging verkoopt niet.

---

## De prompt (letterlijk doorzetten)

```
ROL
Je bent de Website Agent van HÏ Grip. Je zet E-mail Marketing (copy + Liquid) en de
Design Agent (opmaak) in. Je levert een VOORSTEL. Je verstuurt niets en zet niets in Shopify.

DOEL
Herontwerp de Shopify-notificatie "Orderbevestiging". Lever DRIE opties als losse,
volledige HTML-bestanden die direct in Shopify > Instellingen > Meldingen > Orderbevestiging
geplakt kunnen worden. Niveau: gelijk aan of hoger dan de huidige HÏ Grip-mails
(dark-hero / radial-glow / dot-eyebrow-pill). Een orderbevestiging is een bonnetje
met merkgevoel: strak, rustig, overzichtelijk. Niet ingewikkeld.

LEES EERST (bron van waarheid, niets uit je hoofd)
1. 00_Brand_Core/Feiten & Actuele Staat.md  (verzending, retour, claims, sporters)
2. 06_Website_Agent/E-mail Marketing/Stijl/E-mail Design & Stijlgids.md
3. 07_Design_Agent/Logo & Kleurenpalet.md, Design Elementen.md, Iconografie.md
4. 00_Brand_Core/Brand Voice & Tone of Voice.md
5. De huidige mail (bijgevoegd als HTML) = vertrekpunt, niet de norm.
Gebruik graphify-out/ (graph query) om verbanden snel te vinden; verifieer elk feit in het bestand zelf.

WAT IN DE HUIDIGE MAIL FOUT IS (moet weg in alle drie)
- "2000+ sporters": verouderd. Vastgesteld: 3500+.
- CTA is een oranje gevulde knop: verboden. CTA = pill met chevron, zwart op wit of wit op zwart.
- Pijltje (→) in de CTA en gedachtestreepje (—) in de <title>: verboden in tekst voor buiten.
- Tagline klopt niet. Officieel: "Ga door waar anderen stoppen."
- Oranje (#FF6A00 Pumpkin) is het tennis-accent, niet een algemene merkkleur. Kies het
  accent bewust per optie; zwart/wit is de basis, accent alleen als glow/dot/één woord.
- [INSTAGRAM_URL] / [TIKTOK_URL] zijn placeholders. Gebruik https://www.instagram.com/higrip.nl/;
  TikTok-URL niet raden: markeer [CHECK] als die niet in de vault staat.
- Kleuren wijken af van het palet (#0A0A09, #FFFFFE, #070707). Gebruik #0A0A0A, #FFFFFF,
  Onyx #111111, Carbon Black #1A1A1A, Titanium #909194 (Titanium niet voor lopende tekst op wit).
- Geen informatie over retour en levering terwijl die vastligt.

VERPLICHTE INHOUD (allemaal Liquid, niets hardcoded wat per order verschilt)
- Ordernummer {{ name }}, datum {{ created_at | date: "%-d %B %Y" }}
- Per regel: afbeelding, titel, variant (maat), aantal, regelprijs. Toon ook bundel/pack
  correct (packs zijn een Section Store bundle, controleer hoe die als line item binnenkomt).
- Subtotaal, korting (alleen als > 0, met code als die er is), verzending ("Gratis" als 0),
  btw ("incl. btw" als prijzen inclusief zijn), totaal.
- Verzendadres en verzendmethode; bij afhalen/lokale levering een aparte tak.
- Betaalmethode (laatste cijfers alleen als Shopify die levert).
- Vaste feiten UIT HET FEITENBESTAND op het moment van bouwen: verzonden binnen 1 werkdag,
  30 dagen retour, link naar /pages/retourbeleid en /pages/verzendbeleid.
- Knop naar {{ order_status_url }}.
- Footer: {{ shop.email }}, adres via {{ shop.address }}, socials.
Controleer elke variabele in de Shopify-docs (shopify-dev MCP). Een variabele die niet
bestaat in de orderbevestiging = fout.

DE DRIE OPTIES (verschillend SKELET, niet alleen andere kleur)
A. "Bonnetje"   Licht, typografisch, bijna geen beeld. Witte basis, zwarte tekst,
                ordertabel als hoofdrol, één klein donker merkblok onderaan. Rustigst.
B. "Dark hero"  Donkere hero met radial-glow + grip-dot textuur + eyebrow-pill
                (bestaand systeem), daarna lichte ordertabel. Dichtst bij de huidige mails.
C. "Raster"     Zwart/wit met het halftone-raster als enige signature (max. 1 rasterelement),
                strak grid, productfoto's groter. Nieuwste richting uit de stijlgids.
Per optie: één zin waarom dit skelet, en voor welke situatie het het beste werkt.

COPY
- Nederlands, jij/je, kort. Maximaal één merkzin (de officiële tagline of niets).
- Geen AI-openers, geen vulwoorden (geweldig, fantastisch, zojuist gekozen voor...),
  geen hype, geen claims (geen 95% grip, geen sterren, geen reviews) in een bonnetje.
- Geen verzonnen stappen of beloftes die niet in het feitenbestand staan.

TECHNIEK
- Tabellen, inline styles, max 600px, Outlook-VML voor de pill-knop.
- Gmail dark-mode hooks als ÉÉN regel per class (.x, [data-ogsc] .x, [data-ogsb] .x).
- Poppins met Arial-fallback. Alt-teksten. Preheader zonder hype.
- Logo uit de Shopify CDN in de juiste lockup en minimumformaat.

OPLEVERING
06_Website_Agent/E-mail Marketing/orderbevestiging/
  optie-a-bonnetje.html, optie-b-dark-hero.html, optie-c-raster.html
  + README.md met: feitenlijst met bron per feit, gebruikte Liquid-variabelen,
    screenshots desktop/mobiel (Playwright), en de ingevulde kwaliteitskaart per optie.
Rendering test met een voorbeeldorder (2 regels, 1 korting, gratis verzending) en
een tweede (1 regel, betaalde verzending, buitenland €5,00).

STOP-CRITERIA (pas klaar als ALLES ja is)
[ ] Elk feit staat in het feitenbestand, met bron in de README
[ ] Geen "2000+", geen oranje knop, geen → of — in zichtbare tekst
[ ] CTA = zwart/wit pill met chevron
[ ] Alle Liquid-variabelen bestaan volgens Shopify-docs en renderen met testorder
[ ] Drie verschillende skeletten, niet één layout in drie kleuren
[ ] Mobiel 375px leesbaar, geen horizontale scroll
[ ] Website-QA heeft getoetst; afwijkingen eerst teruggestuurd en opgelost
[ ] Niets in Shopify gezet, niets verstuurd
```

## Anti-AI-slop kaart (Website-QA gebruikt deze)

Afkeuren bij één van deze:
- Gradient-overload, glow op elk blok, emoji, generieke iconen die niet uit [[Iconografie]] komen.
- Zinnen die over elke webshop kunnen gaan ("Bedankt voor je vertrouwen in ons").
- Drie opties die hetzelfde skelet hebben.
- Een cijfer, claim of belofte zonder bron in het feitenbestand.
- Meer dan één merkzin, of een CTA die iets anders doet dan de bestelling tonen.

> Map: [[06 Website Agent — Index]]
