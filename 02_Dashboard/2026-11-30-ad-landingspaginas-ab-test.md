---
id: 2026-11-30-ad-landingspaginas-ab-test
titel: "Ad-landingspagina's A/B-test v2: A als echte merkpagina + QA-ronde-1-correcties"
kerntitel: "Drie HTML-previews v2 (A merk eerst, B puur product, C product + merkbeeld)"
datum: 2026-11-30
bron: los
routine: ""
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "v2 van de drie lokale HTML-previews. A is herbouwd als merkpagina (hero, sporters, waarom wij, stemmen van sporters, product pas laat). Sterren, vaste balk, Wat je krijgt, badges, levertijd, reviews en snelheid hersteld. Koopblok byte-identiek (hash). Niets in Shopify aangeraakt. Nieuwe onafhankelijke Website-QA nog niet gedaan."
gerelateerd: [2026-11-30-opzet-ad-landingspaginas-ab-test, 2026-11-29-meta-roas-3-plan]
vervangt: []
bronbestand: "06_Website_Agent/Landingspaginas-ab-test/v2/"
deadline: ""
---
# Ad-landingspagina's A/B-test v2

> Map: [[Waar staat wat]]

v1 blijft ongewijzigd bewaard in `06_Website_Agent/Landingspaginas-ab-test/v1/`.

## Waar
Map: `06_Website_Agent/Landingspaginas-ab-test/v2/` (open in de browser, ook op telefoonbreedte).
- `a-merkgevoel.html`: A. Merk eerst: full-bleed hero met "Ga door waar anderen stoppen.", sporters in actie (voetbal, rugby, padel), waarom HÏ Grip bestaat (3500+ sporters, drie founders), stemmen van sporters (Oranje-spelers uit v1.8 en Trustpilot-quotes), daarna pas het koopblok, wat je krijgt, onderzoek, FAQ.
- `b-puur-product.html`: B. Puur product: koopblok direct onder de header, daarna wat je krijgt, reviews, onderzoek, FAQ.
- `c-hybride.html`: C. Koopblok zoals B, direct daaronder een full-bleed merkbeeld "Gedragen door spelers van Oranje" met kort verhaal, daarna wat je krijgt, reviews, onderzoek, FAQ.
- Gedeeld: `lp.css`, `lp.js`, `assets/` (2,2 MB voor alle drie samen, webp/png), `build.py` (bewaakt koopblok-hash), `_koopblok-hash.txt`.
- Screenshots: `screenshots/` (per variant 390 en 1280: eerste scherm, volledig, scroll, maatkeuze, lade; 30 bestanden).

## Test-as
Alleen de merklaag verschilt. Koopblok (galerij, naam, sterren, kleur, bundel, maat, knop, levertijd, zekerheden, betaaliconen, mini-FAQ), prijs en aanbod: hash `74ed31a9b7415624`, identiek voor A, B en C (`build.py`: KOOPBLOK IDENTIEK True). De vergelijkingstabel is uit alle drie weg. B is puur product, C is koopblok plus merkbeeld direct eronder, A zet het merk voor het product.

## Punt, nu, bewijs
| Punt | Wat er nu staat | Bewijs |
|---|---|---|
| P1 A is geen merkgevoel | A herbouwd: full-bleed rugbyafzet-hero met één zin, sporters-in-actie-raster, "Eén sok waar we alles in stoppen" met 3500+ sporters en drie founders, twee sporters met portret en twee met alleen quote (Oranje, uit v1.8), vier Trustpilot-stemmen, product pas op ca. 4075 px (390). Geen eyebrows, geen AI-beeld. A lijkt niet op C: C begint met product | `a-390-volledig.png`, `a-1280-volledig.png`, sectie-posities gemeten in DOM |
| P1 sterren kapot | `('<i>'+STAR+'</i>')*full` plus een gedeeltelijke ster voor de 0,6 | Gemeten: elke `.stars` heeft 5 `<i>` (A, B, C op 390 en 1280, 2 blokken per pagina); 4,6 toont 4 volle sterren en een ster voor 60% |
| P1 test-as zuiver | Tabel overal weg; koopblok byte-identiek; C is koopblok + merkbeeld, B puur product | Hash `74ed31a9b7415624` ×3 |
| P1 Wat je krijgt | 1 actiefoto met persoon (voetballer, voet op de bal) + 2 close-ups (compressie, mesh) | `*-volledig.png`; teksten uit Performance Grip Socks 2.0 (15–20 mmHg) en Feiten (30% Coolmax) |
| P1 vaste balk | Verschijnt alleen als de echte koopknop (hoofd- of afsluiterknop) uit beeld is; mobiel niet over 3-pack of "Meest gekozen"; desktop alleen als het koopblok uit beeld is. A: vanaf eerste scherm (koopmoment staat laag) | Gemeten per 150 px scroll (A390 44, A1280 38, B 21+21, C 25+24 posities): 0 keer balk met zichtbare koopknop, 0 keer over 3-pack, 0 keer desktopbalk met koopblok in beeld. B en C tonen de balk niet in het eerste scherm |
| P2 "Gedempt, extra laag onder je hiel" | Weg | Zoekopdracht in de drie HTML: 0 treffers |
| P2 "95% MEER GRIP" | Kop is nu "Grip is meetbaar." met de verplichte Feiten-formulering (gripsokken in het algemeen, 0,60 naar 1,17, Apps et al. 2022, niet over de HÏ Grip-sok zelf) | Feiten r.101, 102, 108 |
| P2 badges | Alleen "Meest gekozen". "Meest voordelig" weg. VOETBAL/RUGBY-labels op foto's weg | Feiten r.45; 0 treffers in de HTML |
| P2 levertijdbelofte | Onder de knop: "Bestel je nu, dan gaat je pakket uiterlijk [werkdag] de deur uit", uit "binnen 1 werkdag verzonden" (vr/za/zo geeft maandag/dinsdag). Geen besteltijdstip | Feiten r.78, 89; `lp.js` `#shipLine`. v1.8 noemde een tijdstip: vervallen, bewust niet overgenomen |
| P2 reviews | 6 Trustpilot-reviews (letterlijk uit v1.8, naam en datum) in B en C, plus clubregel (V.V. Lyra, V.V. Spirit, SVS, Concordia, Sport 2000). A: 4 Trustpilot-quotes plus 4 sporters | `REVIEWS` en `ATHLETES` in `build.py`; niets nieuw verzonnen |
| P2 snelheid | Hero `fetchpriority="high"` met preload (A) of eerste galerijfoto (B, C); galerijfoto 2+ en sectiebeelden `loading="lazy"`; jpg naar webp; Poppins alleen gebruikte gewichten; ongebruikte v1-assets weg | Zie paginagewicht |
| P2 A desktop | Vaste balk met knop in het eerste scherm (1280×800) | `a-1280-1-eerste-scherm.png`, meting `sticky_eerste_scherm: true` |
| Trustpilot-cijfer | Eén variabele `TP_SCORE`/`TP_COUNT` in `build.py`, nu 4,6 · 21 (Feiten) | Zie open besluit |

## Paginagewicht (zonder Poppins, uit bestandsgroottes)
| Variant | Eerste lading (HTML, CSS, JS, eerste beelden) | Alle beelden samen (na scrollen) |
|---|---|---|
| A | ca. 183 KB | ca. 2,1 MB |
| B | ca. 195 KB | ca. 1,4 MB |
| C | ca. 196 KB | ca. 1,5 MB |

CSS 20 KB, JS 10 KB. v1 had 3,0 MB aan assets. Niet gemeten met Lighthouse.

## Open besluit Lars
Trustpilot-score: Feiten zegt 4,6 · 21 reviews (5-11), de live Trustpilot-pagina toonde op 30-11 4,5 · 14. Voorlopig 4,6 · 21; aanpassen op één plek in `build.py`. Nodig vóór er ads naartoe gaan. [HÏ GRIP]

## Niet getest / aannames
- Alleen Chromium met viewportemulatie (390×844, 1280×800). Niet op een echte telefoon of Safari/iOS.
- Geen Lighthouse. Paginagewicht komt uit bestandsgroottes, niet uit netwerkmeting.
- Beeldbeoordelingen deels met een beeldmodel dat niet altijd betrouwbaar was (het noemde bv. onjuiste prijzen); sterren, balk en overflow zijn met DOM-metingen gecontroleerd (geen horizontale scroll op alle zes).
- Claim "Gedragen door spelers van Oranje" (Feiten r.145), 3500+ en drie founders naast hun studie komen uit Feiten en Brand Identity. Namen en quotes van sporters komen uit v1.8 (eerder goedgekeurd), niet opnieuw bevestigd.
- De hero van A is de rugbyafzet uit v1.8; een nieuwe shoot kan mooier zijn.
- Afrekenen is niet actief (preview). Geen echte Shopify-bundel of Cart API.
- Nieuwe onafhankelijke Website-QA nog niet gedraaid. Dit is mijn eigen zelfcheck.

## Shopify
Niet aangeraakt: geen thema, pagina of bestand. Live niet aangeraakt.

## Volgende stap
Website-QA-ronde 2 (alleen lezen). Daarna besluit Lars welke variant(en) naar Shopify gaan (aparte opdracht).
