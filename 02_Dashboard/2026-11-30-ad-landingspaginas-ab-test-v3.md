---
id: 2026-11-30-ad-landingspaginas-ab-test-v3
titel: "Ad-landingspagina's A/B-test v3: sticky-fix, knop in eerste scherm, C onderscheidend, A meer merk"
kerntitel: "Drie HTML-previews v3 (A merk eerst, B puur product, C product + smalle merkband)"
datum: 2026-11-30
bron: los
routine: ""
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "v3 herstelronde 2 na QA. Vaste balk nooit meer over het koopblok (sweep: 0 overlappingen op 6 metingen). Hoofdknop in B en C op 390x844 volledig in het eerste scherm. C heeft een smalle merkband boven het koopblok. A heeft sporter in beeld, teamfoto en 2 portretten + 3 quotes. Alleen lokale HTML, niets in Shopify. Onafhankelijke QA nog niet gedaan."
gerelateerd: [2026-11-30-ad-landingspaginas-ab-test, 2026-11-30-opzet-ad-landingspaginas-ab-test]
vervangt: []
bronbestand: ""
deadline: ""
---
# Ad-landingspagina's A/B-test v3

> Map: [[Waar staat wat]]

## Waar
`06_Website_Agent/Landingspaginas-ab-test/v3/` met `a-merkgevoel.html`, `b-puur-product.html`, `c-hybride.html`, `lp.css`, `lp.js`, `build.py`, `assets/`, `screenshots/`. v1 en v2 niet gewijzigd. Bouwen: `python build.py`. Koopblok blijft byte-identiek in A, B en C (hash). Meetscript: scratch `ab_v3_measure_2026-11-30.py`.

## Punt, nu, bewijs
| Punt | Nu | Bewijs |
|---|---|---|
| 1 Sticky balk | IntersectionObserver op `#koop` plus rect-check; verdwijnt direct (geen slide-out). A: zichtbaar vanaf eerste scherm, weg zodra `#koop` in beeld is. B en C: pas als hoofdknop boven uit beeld is. Ook weg zolang hoofdknop of afsluitknop in beeld is. | `screenshots/sticky-sweep.json`: per 100 px op 390x844 en 1280x800, A/B/C: 0 overlappingen, 0 overtredingen |
| 2 Knop in eerste scherm B en C (390x844) | Galerij 236 px (B) en 172 px (C), compactere pakketkaarten | DOM-meting `first-screen.json`: B knop onderkant 826 px, C 828 px (< 844) |
| 3 C onderscheidend | Full-bleed merkband 100 px (12% van 844) met Oranje-teamfoto en kop "Gedragen door spelers van Oranje", credit eronder; daarna koopblok. B blijft puur product | C-390 eerste scherm, bandhoogte 100 px |
| 4 A meer merk | Held: voetballer (IMG_3830, hoofd in beeld). Teamfoto Oranje in A (portretuitsnede, credit "Teamfoto: Rugby-Shots"). Stemmen: 2 portretten + 3 korte quotes. Sporters in actie: hardloper, 2 voetballers, echte foto's, geen alleen-voeten | HTML-tellingen: 2 portretten, 3 quotes; screenshots a-390 |
| P2 | Credit onder C-band; "ÉÉN SOK"; "sporters"; kop met `text-wrap: balance`; levertijd eindigt op "snel in huis"; rugby-sokken-naast-bal weggehaald; C-kop en beeld gaan beide over Oranje | build.py, lp.js regel 132 |
| atleet-2 | Bron is 480 px breed, geen hogere bron in HiGripMedia of vault gevonden. Wordt nergens groter getoond dan 480 px (desktop ca. 370 px) | assets |

## Gemeten paginagewicht (Chrome CDP, transfergrootte, cache uit, lokaal file://)
Eerste scherm = alles dat bij laden en 3 s wachten binnenkomt; volledig = na doorscrollen. Inclusief Google Fonts (ca. 48 tot 57 KB).
| Variant | 390 @2x eerste scherm | 390 volledig | 1280 eerste scherm | 1280 volledig |
|---|---|---|---|---|
| A | 726 KB | 1339 KB | 815 KB | 1912 KB |
| B | 625 KB | 625 KB | 1108 KB | 1108 KB |
| C | 768 KB | 768 KB | 1252 KB | 1252 KB |
Bij B en C staan de afbeeldingen buiten het koopblok niet lazy of ontbreken; volledig is gelijk aan eerste scherm. Alle gewichten: `screenshots/page-weights.json`.

## Open besluit Lars (niet zelf ingevuld)
- Besluit: Trustpilot 4,6 · 21 (Feiten) of 4,5 · 14 (live)? Staat nu op 4,6 · 21.
- Besluit: ads-landing zonder actie of met de lopende actie? Staat nu zonder actie.

## Niet getest / aannames
- iOS Safari en een echte telefoon (alleen Chrome headless 390x844 en 1280x800 gemeten).
- Sticky op echte touch-scroll (momentum scroll kan een paar px afwijken, sweep is stapsgewijs per 100 px).
- Held-foto: in de voetbalmap staat geen scherpe foto met gezicht naar de camera gevonden; hoofd is volledig in beeld, gezicht kijkt naar de bal of is van achter. Alternatief: nieuwe opname met gezicht.
- Levertijdzin "...en heb je ze snel in huis": woordkeuze afgeleid van de verzendbeleid-pagina ("snel in huis"), niet letterlijk in v1.8 teruggevonden.
- Padel- en futsalmappen bevatten alleen voeten en benen; daarom niet gebruikt.
- Teamfoto Rugby-Shots: gebruiksrechten en credit door Lars te bevestigen.

## Shopify
Niet aangeraakt: geen thema, pagina of bestand. Live niet aangeraakt.

## Volgende stap
Onafhankelijke Website-QA ronde 3 (alleen lezen). Daarna besluit Lars.
