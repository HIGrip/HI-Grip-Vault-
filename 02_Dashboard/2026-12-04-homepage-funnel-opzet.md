---
id: 2026-12-04-homepage-funnel-opzet
titel: "Opzet — homepage vernieuwen naar funnel (nieuwe volgorde, nieuw werkthema)"
kerntitel: "Homepage krijgt 13 secties in vaste volgorde; bouwen in kopie van live, video's later"
datum: 2026-12-04
bron: los
routine: ""
categorie: CRO
status: in-uitvoering
prioriteit: P1
samenvatting: "Opzet van Denzel voor de homepage-vernieuwing die Lars op 4-12 vroeg. De Website Agent kopieert live naar een nieuw werkthema, schrijft het detailplan en bouwt alles behalve de twee video's; live blijft onaangeraakt."
gerelateerd: []
vervangt: []
bronbestand: ""
deadline: ""
---
# Opzet — homepage vernieuwen naar funnel

> Map: [[Waar staat wat]]

## Wat is af
Een nieuw, unpublished werkthema (kopie van live `205814956359` "Live Website 1-12-26" op 4-12) waarin de homepage de 13 secties hieronder in exact deze volgorde toont, met werkende koop-CTA's, gecontroleerd op 390 px en desktop, plus een detailplan (`02_Dashboard/2026-12-04-homepage-funnel-plan.md`). De twee videosecties staan klaar met een videoveld en tonen tot de video's af zijn de huidige inhoud. Lars hoeft alleen te kijken en zelf live te zetten. Live niet aangeraakt.

## Opdracht van Lars (4-12-2026, letterlijk de volgorde)
| # | Sectie | Bron / ontwerp (aanname Denzel, Website toetst) |
|---|---|---|
| 1 | Hero video | `hp-01-hero`; videoveld toevoegen, video volgt |
| 2 | Product | `hp-02-kies-je-paar` |
| 3 | Tussensectie social proof | `hp-03-bewijsbalk` |
| 4 | Social proof | nieuw, ontwerp als social proof op de productpagina (`hi-pdp-proof` / `hi-pdp-reviews`) |
| 5 | Team order | `hp-14-teamorders` |
| 6 | Product 3D-model + koop | nieuw, ontwerp als op de live productpagina (sectie kenmerken `hi-pdp-zones`, 360°-reeks) + koopknop |
| 7 | Over ons video + link naar social | `hp-08-over-ons` + videoveld; de social-sectie wordt een carrousel van de beste Instagram-video's |
| 8 | Sporten | `hp-07-kies-je-sport` |
| 9 | Tussensectie zakelijk social proof | `hp-09-logoband` |
| 10 | Zakelijk | `hp-10-zakelijk` |
| 11 | Social media | carrousel beste Instagram-video's (selectie: [[2026-12-04-homepage-insta-carrousel-selectie]]); plek bevestigd door Lars 4-12 |
| 12 | FAQ | `hp-11-faq` |
| 13 | Ga door waar anderen stoppen | combinatie `hp-12-slogan` (home) + `hi-pdp-end` (productpagina) |

Niet in de volgorde: `hp-04-fotoraster` en `hp-06-brandvideo` gaan uit (disabled, niet verwijderd). Design blijft zoals de huidige homepage; alleen meer funnel.

## Succescriteria
1. Nieuw werkthema bestaat, ID en preview-URL genoemd; live en bestaande werkthema's ongewijzigd.
2. Volgorde 1-13 exact zoals hierboven op preview, 390 px en 1280 px.
3. Secties 4, 6 en 13 lijken aantoonbaar op hun productpaginabron (screenshot naast elkaar).
4. Minstens product (2) en 3D (6) laten direct kopen (winkelwagen/varianten), getest; geen prijs, korting of voorraad gewijzigd.
5. Social proof alleen met echte, zichtbare reviews/cijfers uit Feiten; niets verzonnen.
6. Instagram-carrousel met echte HÏ Grip-video's, gekozen met onderbouwing; geen externe embed-scripts zonder akkoord.

## Fasen
| Fase | Maker | Resultaat | Stopvoorwaarde |
|---|---|---|---|
| 1 | Website | Kopie van live + detailplan (per sectie: doel in funnel, bron, copy, CTA, mobiel, meting) | Plan klaar, niets gebouwd |
| 1b | Social (`content`) | Top Instagram-video's (6-8) met onderbouwing en bronbestand in HiGripMedia | Lijst klaar |
| — | Denzel + 2 read-only QA | Plan getoetst | GOED, anders max 2 rondes |
| 2 | Website | Bouw in het nieuwe werkthema, behalve video's | Screenshots 390/desktop + CTA-test |
| — | Denzel + 2 read-only QA | Bouw getoetst | GOED |
| 3 (later) | Website/Design | Hero- en over-ons-video plaatsen zodra af | Video's aangeleverd |

## Open punten voor Lars
- Besluit Lars 4-12: social media-sectie (Insta-carrousel) staat los op plek 11, tussen Zakelijk en FAQ; sectie 7 houdt alleen de link naar social. Nieuw werkthema: `206120517959` "Homepage funnel 04-12-2026".
- Aanname: "3D zoals op de productpagina" = de live 360°-weergave, niet het GLB-model uit werkthema `205342998855` (door Lars afgekeurd op 2-12).

## Voortgang
- 2026-12-04 · opzet geschreven, kaarten fase 1 en 1b aangemaakt.
- 2026-12-04 · fase 1 klaar: werkthema 206120517959, plan [[2026-12-04-homepage-funnel-plan]], selectie [[2026-12-04-homepage-insta-carrousel-selectie]]. QA (2 read-only children): 2x CORRIGEER (kleurkeuze in koopblokken, hp-koop.js afhankelijk van #hiPdp, carrousel-posters/formaat, mobiele criteria, ontbrekende besluiten). Correctieronde 1 naar Website.
- 2026-12-04 · correctie 1 (t_edb52a5e) klaar: plan v2, alle 11 punten verwerkt, door Denzel per punt nagelezen (geen aparte herkeuring; volgt op de bouw). Fase 2 bouwen gestart: t_b3ed92a9.
- 2026-12-04 15:00 · fase 2 (t_b3ed92a9) half af en geblokkeerd (429-botcheck bij koop-test). Denzel-check preview: volgorde 13 secties klopt, scrollWidth 390/1280 klopt; fouten: sectie 7-pill afgesneden op 390, kleurstaaltjes 34 px, reviewkaarten krap. Screenshots: HiGripMedia `_Output/Website/homepage-funnel-0412/denzel-check/`. Herstel + koop-test: t_915d9582. Lars via Telegram geïnformeerd.
- 2026-12-04 15:05 · Lars: "het ziet er niet uit". Agentwerk gestopt (t_915d9582 gearchiveerd); Lars laat Claude Code bouwen met een prompt van Denzel.
