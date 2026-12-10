---
id: 2026-12-08-opzet-testplan-video-ideeen
titel: "Opzet testplan video-ideeën uit de Ideeënbank (Meta, nieuwsgierigheid en UGC)"
kerntitel: "Opzet: vijf bewaarde video-ideeën eerlijk testen op blijven kijken, klik en bezoek"
datum: 2026-12-08
bron: los
routine: ""
categorie: Social
status: nieuw
prioriteit: P2
samenvatting: "Opzet voor een testplan van de vijf video-ideeën die Lars op 07-12 bewaarde. De Ads Agent schrijft het plan, onafhankelijke QA toetst. Niets wordt gezet, gefilmd of uitgegeven zonder akkoord van Lars of Timo."
gerelateerd: [2026-12-02-meta-ads-winnaars-en-video-opzet, 2026-12-04-ads-teamorder-klikvraagtest-opzet, 2026-11-29-meta-roas-3-plan, 2026-12-04-teamorder-ads-voorstel-meta-inrichting]
vervangt: []
bronbestand: ""
deadline: ""
---
# Opzet: testplan video-ideeën

> Map: [[Waar staat wat]]

Opdracht (Lars, 07-12-2026): "kan jij voor deze ideeën een uitwerkplan maken om dit te testen?" Het gaat om de ideeën in [[Ideeënbank video-ads]].

## Wanneer is het af
Eén plannotitie in `02_Dashboard/Ads/` waarmee Lars of Timo zonder uitleg kan beslissen welke video's eerst gemaakt worden, wat er gefilmd moet worden, wat de test kost en wanneer een idee door mag of stopt. Onafhankelijke QA gaf GOED. Niets is gezet, gefilmd of uitgegeven.

## Wat er getest wordt
1. Hoe kwam het zover (voetbal, juichen en terugspoelen)
2. Elke stop kost iets (padel, blaren, UGC × performance)
3. Kijk naar zijn tenen (voetbal, blauwe tenen, UGC × performance)
4. Eén blijft over (rugby, zoektocht naar een sok, conversie)
5. Founder-ad "Ons heb je nog niet gezien" (rugby en voetbal)

## Succescriteria voor het plan
1. Per idee een hypothese en één hoofdmaat die past bij de laag: aandacht = hook rate (3-s weergaven ÷ vertoningen) en hold rate (ThruPlay ÷ 3-s weergaven); interesse = link-CTR en kosten per landingspaginaweergave; conversie = kosten per winkelwagen, met de meetvalkuilen erbij.
2. Drempels voor door/stop afgeleid van de eigen cijfers ([[2026-12-02-meta-ads-winnaars-en-video-opzet]]: CTR 1,1 tot 3,3%) en gangbare benchmarks, met de rangorde no-go eerst, dan go, de rest verbeteren. Geen winnaar op te weinig data: minimale vertoningen per variant.
3. Productieplan: welke ideeën één shootdag delen, wat er van de Drive komt en wat nieuw gefilmd moet worden, wie maakt (Design monteert, Ads schrijft de advertentietekst, een mens zet online), toestemming spelers.
4. Testopzet in Ads Manager: fasering (goedkoop eerst hook-varianten testen, dan pas volledige versies), adsets, budget per fase als voorstel, looptijd.
5. Timing: niet in december (besluit Timo 04-12, kersttijd niet representatief); passend naast de teamordercampagne in januari ([[2026-12-04-teamorder-ads-voorstel-meta-inrichting]]).
6. Elke claim en elk aanbod uit [[Feiten & Actuele Staat]]; de grip-claim volgens de formuleringsregel; niemand belooft minder blaren of blauwe tenen.

## Fasen
| Fase | Maker | QA | Resultaat | Stop als |
|---|---|---|---|---|
| 1 Plan | Ads Agent (kaart op `ads`) | twee read-only QA-children (feiten en rekensommen; uitvoerbaarheid in Ads Manager) | plannotitie | QA na 2 rondes geen GOED |
| 2 Besluit | Lars of Timo | | keuze ideeën, budget, startdatum | |
| 3 Productie | Design Agent (na akkoord) | Content-QA, Tigo keurt video goed | video's per variant | geen echt beeld voor een kernmoment |

## Open besluiten voor Lars
- Budget en startdatum van de test (geld: alleen na akkoord).
- Houden we in ads de lijn dat niemand minder blaren belooft, terwijl de one-pagers "geen blaren" noemen?

## Wat Denzel niet kan toetsen
Hoe de video's echt presteren; alleen de logica van het plan en de cijfers erin.

## Voortgang
| Fase | Status | Bewijs |
|---|---|---|
| 1 Plan | GOED na 2 correctierondes (08-12) | v1 t_fce81301, v2 t_e50168f6, v3 t_8751c5f0; QA A en B ronde 1 CORRIGEER, herkeuring v2 23/26 OK, v3 door Denzel nagelopen (4.420 woorden, R1-R7 aanwezig, bedragen ongewijzigd). Plan: [[2026-12-08-testplan-video-ideeen]] |
| 2 Besluit | wacht op Lars of Timo | vijf ja/nee-besluiten in sectie 1 van het plan |
