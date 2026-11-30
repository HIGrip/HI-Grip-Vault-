---
type: rapport
mail: contactformulier-bevestiging
datum: 2026-11-24
status: concept, niets opgeslagen, geactiveerd of geïnstalleerd
---

# Rapport contactformulier-bevestiging

## Trigger en doel
- Trigger: klant verstuurt het contactformulier op higrip.nl.
- Doel: bevestigen dat het bericht binnen is en dat antwoord per mail komt.
- Systeem: **[CHECK] geen standaard Shopify-mail.** Shopify stuurt het contactformulier alleen naar de winkel. Mogelijk via Shopify Flow, Shopify Forms, een helpdesk-app of een autoreply op de mailbox. Niets geïnstalleerd; keuze ligt bij Team HÏ Grip.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/contactformulier-bevestiging.py`), `screenshots/` (15 beelden, waarvan 3 van de ruwe bron zonder render). Extra component `footer_statisch()` en test in `_build/account_extra.py`.

Omdat het systeem onbekend is, zijn de mails **statisch**: geen Liquid, geen merge-tags, geen voornaam. Ze werken zo in elk systeem. Ook de footer heeft geen jaartal-Liquid.

| Versie | Onderwerp (tekens) | Preheader (tekens) |
|---|---|---|
| A veilig | We hebben je bericht ontvangen (30) | Bedankt. We antwoorden per mail, op het adres dat je invulde. (61) |
| B psychologisch | Bericht ontvangen. Dit gebeurt er nu (36) | Je bericht staat bij ons. Je krijgt antwoord per mail. (54) |
| C gedurfd | Je bericht is binnen (20) | We antwoorden per mail. Snel antwoord over verzending en retour staat hieronder. (80) |

- A: wat een gewone autoreply zegt (ontvangen, we antwoorden per mail, je hoeft niets te doen). Geen knop.
- B, principe **open lus sluiten** (Zeigarnik): een tijdlijn laat zien waar het bericht nu is en wat de volgende stap is.
- C: zelfhulp eerst. Links uitgelijnd, "Snel antwoord" met de drie vaste beloftes uit Feiten.
- Geen reactietermijn genoemd: staat niet in Feiten.

## Variabelen en bron
Geen. [CHECK] Kiest Team HÏ Grip een systeem met variabelen (bv. voornaam), dan pas na bevestiging van de syntax in dat systeem toevoegen.

## Feiten (bron: 00_Brand_Core/Feiten & Actuele Staat.md)
| Feit | Sectie |
|---|---|
| 1 werkdag verzonden, 30 dagen retour, gratis vanaf €35 (C) | Verzending en retour |
| URL's footer | Webshop, Verzending en retour |
| info@higrip.nl | [CHECK] niet in Feiten |

## Dronken-oma-test
Ronde 1: geen punt onder 4.

| Punt | A r1 | B r1 | C r1 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 |
| 2 Actie (niets doen duidelijk) | 5 | 5 | 4 |
| 3 Doel = trigger | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 5 |
| 8 Psychologie | 4 | 5 | 4 |
| **Totaal** | **37** | **38** | **35** |

C 4: de strip met beloftes trekt de aandacht weg van "ontvangen" en "niets doen", en "gratis verzending vanaf" breekt op 390 px over twee regels (zelfde strip als in de goedgekeurde orderbevestiging).

## Aanbeveling
**B.** Het beantwoordt de enige vraag na het versturen (komt het aan, wat nu) zonder knop of ruis. A is de kortste terugval, geschikt als autoreply.

## [CHECK]-punten
1. Verzendsysteem kiezen (Flow, Forms, helpdesk-app of mailbox-autoreply). Een app installeren vraagt akkoord van Lars en Timo.
2. Reactietermijn bepalen en in Feiten zetten; daarna kan hij in de mail.
3. `info@higrip.nl` bevestigen of opnemen in Feiten.
4. Logo-URL 404 (zie orderbevestiging).

## Getest
| Test | Hoe | Uitkomst |
|---|---|---|
| Check bron | `check.py` | 0 fouten |
| Geen Liquid | `account_extra.py`: geen `{{` of `{%` in de bron; ruwe bron geopend zonder render | geen code zichtbaar |
| Geen knop | geen `class="btn"` of VML-knop | OK |
| Links | footer en mailto | 200 (logo 404) |
| Visueel | 390/800 donker, 390/1280 licht, ruwe bron 390, zelf bekeken met vision; 375 px | geen breuk of scroll |

## Niet getest
- Clienttests Gmail, Outlook, Apple Mail, iOS Mail: **niet gedaan**.
- Werking in Flow, Forms of een helpdesk: niet gedaan, systeem onbekend.

## V2 (26-11-2026)
Bestand: `V2.html`, bouw `_build/mails/v2_contactformulier-bevestiging.py` (+ `_build/account_v2_extra.py`, `statisch()`). Uitgangsversie **B** (aanbeveling hierboven). Statisch: geen Liquid of placeholders (bouw faalt hard als er Liquid overblijft; uitvoer gecontroleerd: 0 keer `{{` of `{%`). Geen knop: de klant hoeft niets te doen.
Onderwerp "Bericht ontvangen. Dit gebeurt er nu" (36 tekens). Preheader 54 tekens.

**Verbeteringen ten opzichte van B**
1. De tijdlijn is de familie-statusbalk (Ontvangen · Wij lezen · Antwoord): de open lus sluit in één blik.
2. "Je hoeft niets te doen" staat groot en wit direct onder de statusbalk; aanvullen met bestelnummer staat in de persoonlijke notitie van Lars Cretz, klikbaar naar info@.
3. USP-strip met de gedeelde vakken (1 werkdag verzonden, 30 dagen retour, Vragen? info@higrip.nl) als snel antwoord op de meest gestelde vragen, zonder nieuwe beelden.

**Score V2 (ronde 1):** Herkenning 5, Actie 5, Doel 5, Logica 5, Feiten 4, Design 4, Tekst 5, Psychologie 5. **Totaal 38/40** (B: 38). Feiten 4: info@higrip.nl niet in Feiten; geen reactietermijn genoemd (staat niet in Feiten). Design 4: geen clienttest.

**Gecontroleerd:** check.py 0 fouten; `render_v2.py` case standaard: 0 fouten, geen uur/werkdagen/binnen 24/vandaag, geen korting of %. Screenshots `screenshots/V2--standaard--390.png` en `--800.png` zelf bekeken: USP-strip in drie gelijke vakken, alle beelden geladen, geen horizontale scroll.

**[CHECK]**
- Verzendsysteem kiezen (Flow, Forms, helpdesk-app of mailbox-autoreply); een app installeren vraagt akkoord van Lars en Timo.
- Reactietermijn staat niet in Feiten en wordt niet genoemd.
- info@higrip.nl staat niet in Feiten.

**Uploaden naar Shopify Files (mens):** higrip-contactformulier-bevestiging-titel.jpg, -intro.jpg, -status.jpg, -nu.jpg, -notitie.jpg, -voet.jpg (6 bestanden, `assets/`). Gedeelde `higrip-orderbev-usp-*` staan er al.
**Niet getest:** Gmail, Outlook, Apple Mail, iOS Mail; werking in het (nog te kiezen) verzendsysteem. Niets geplakt, opgeslagen of verstuurd.

## V3 (26-11-2026)
V3: `FINAL.html` is nieuw (familie V2/optie D): logo, kop "WE HEBBEN JE BERICHT ONTVANGEN.", paneel "Je bericht" met naam, e-mail en bericht (max 400 tekens, HTML ge-escaped), dan "We komen zo snel mogelijk bij je terug." en de footer. Geen retourinfo, geen stappenplan, geen USP's, geen notitie. Altijd je. Lege velden vallen weg; zonder gegevens valt het paneel weg.
[CHECK: verzendsysteem] Dit is geen standaard Shopify-melding. `hg_naam`, `hg_email` en `hg_bericht` zijn PLACEHOLDERS: vervang ze door de variabelen van het systeem dat de mail verstuurt. Kan dat systeem geen Liquid, dan vervalt het overzicht. Reactietermijn staat niet in Feiten en wordt niet genoemd. Nieuwe beelden (uploaden, mens): `assets/higrip-contactformulier-bevestiging-final-titel.jpg`, `-final-terug.jpg`.
Testgevallen: met bericht (met HTML in de tekst), lang bericht zonder naam, zonder gegevens; 0 testmeldingen. Geen knop (niet gevraagd).
**Score V3:** Herkenning 5, Actie 5, Doel 5, Logica 5, Feiten 3, Design 5, Tekst 5, Psychologie 5. **Totaal 38/40.** Feiten 3: verzendsysteem en variabelen onbekend, footer-[CHECK]s.
Gebouwd met `_build/bouw_final_nieuw.py` (opbouw in `_build/mails/final_<mail>.py`), footer V3 uit `_build/footer_v3.py`. check.py 0 fouten; `render_final.py` zonder regressievergelijking (inhoud is bewust anders): elke testmelding telt als fout, testwaarden in `testdata/<mail>.py` dict `FINAL`. Screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. Footer-checks als in fase 1: [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet. Score (dronken-oma, max 40) door de maker zelf; Website-QA bestaat nog niet, dus de onafhankelijke toets ontbreekt.

> Map: [[06 Website Agent — Index]]
