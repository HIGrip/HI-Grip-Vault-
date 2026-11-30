---
type: toets
mail: verlaten-checkout
datum: 2026-11-24
toetser: Website Agent (onafhankelijk, alleen-lezen)
verdict: CORRIGEER
---

# Toets verlaten checkout

Kaart t_98945361 toetst bouw van t_79905dec. Niets gebouwd, opgeslagen of verstuurd. Eigen renders stonden alleen in de scratchmap.

## Verdict: CORRIGEER (4 punten, 3 kleinere)

### Moet hersteld
1. **Afmeldlink ontbreekt in A, B en C.** Bewijs: `href`-lijst van alle drie bevat alleen higrip.nl, retour, verzending, Instagram, mailto en `{{ url }}`; regex op unsubscribe/afmeld/uitschrijf = 0 treffers; footer toont alleen de reden-zin. Lars draait deze mail in SendWILL (commercieel doel): afmeldlink verplicht. Voeg de SendWILL-afmeldvariabele toe (andere 2b/2e-mails gebruiken `hg_afmeld_url`, [CHECK echte merge-tag]) of de Shopify `unsubscribe_url`.
2. **Rapport mist SendWILL en dubbele verzending.** rapport.md zegt "Shopify-klantmelding, geen Sendcloud"; SendWILL staat er niet in, ook niet het risico dat Shopify Abandoned checkout en SendWILL tegelijk mailen (dubbele herinnering). Opnemen als [CHECK] met de SendWILL-vertaling van `url`, regels, totalen en voornaam, en het advies de Shopify-melding uit te zetten zodra SendWILL de mail overneemt (besluit voor Team HÏ Grip).
3. **Variabelen wijken af van de Shopify-standaardtemplate.** Bron mail: `line_items`. Standaard Abandoned checkout en de Shopify-docs/community gebruiken `subtotal_line_items` (excl. fooi-regels), plus `url`. `item_count` en `unsubscribe_url` ontbreken. Rapport noemt dit niet. Kies `subtotal_line_items` of motiveer `line_items` met bron, en zet het als [CHECK].
4. **Dronken-oma-test: 2 rondes, geen uitleg.** Lars vroeg alle 3 rondes voor deze mail; rapport heeft r1 en r2. Doe ronde 3 (of leg uit waarom niets onder 4 meer is) en pak de blijvende vieren aan (Feiten 4, Design 4, Psychologie A/C 4).

### Kleiner
5. **B, product zonder maat.** Render `zonder-maat` (Default Title): kop "Jouw maat is al gekozen", intro "je had je gripsokken al uitgezocht" en "Twijfel je over de maat?" staan er nog. Rapport CHECK 4 erkent dit, maar het is niet opgelost. Liquid-tak op `variant.title` of neutrale kop.
6. **C, held zonder prijs.** Bij 3 stuks zwart + 1 wit toont de lijst alleen de witte (€17,95), subtotaal €62,90: de som is niet te volgen. Prijs bij de held of totaalregel "Totaal van n artikelen".
7. **Rapport CHECK 3 is achterhaald.** Feiten (wijzigingslog 2026-11-06): "gratis vanaf €35 geldt in alle landen". Schrappen.

## Wat wel klopt (bewijs)
| Punt | Uitkomst |
|---|---|
| check.py A/B/C | 0 fouten (exit 0). Onderwerp 37/23/42 (max 50), preheader 51/76/54 (max 90). |
| Eigen check.py op 27 renders (9 cases x 3) | 0 fouten |
| Druk, nepdeadline, schaarste, voorraad, korting | Niet aanwezig in de tekst. Een echte kortingsregel verschijnt alleen als Shopify die meegeeft (case met-korting: "Korting −€5,90"). |
| Feiten | 1 werkdag, 30 dagen retour, gratis vanaf €35, verzending €4,50 (render) staan in Feiten (Verzending en retour). Trustpilot 4,6 en 3500+ staan niet in de mail: geen afwijking. |
| Rekenregel en drempel | 3500 − 1795 = "Nog €17,05"; exact €35,00 toont "Gratis"; met €4,50 verzending: totaal €22,45. |
| Takken | 1 artikel, 3 artikelen, geen naam en geen adres (geen "Hoi ,"), geen foto, Default Title (geen "Maat"-label): OK in A, B en C. |
| CTA | `{{ url }}` in HTML en VML, alle versies. |
| Screenshots | 390 en 800 zelf bekeken (vision): geen afsnijding of overlap; vision-toets bevestigt ontbrekende afmeldlink. |

## Open, geen blokkade
- Variant `nil` (python-liquid): "Maat" zonder waarde in A en C, B toont dezelfde kop. In Shopify is nil gelijk aan blank, dus waarschijnlijk geen echt probleem. [CHECK in editorpreview].
- Niet getest: Gmail, Outlook, Apple Mail, echte Shopify- of SendWILL-render.

> Map: [[06 Website Agent — Index]]
