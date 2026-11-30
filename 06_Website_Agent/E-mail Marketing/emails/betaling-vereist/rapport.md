---
type: rapport
mail: betaling-vereist
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport betaling vereist

## Trigger en doel
- Trigger: een order met betaaltermijn (bv. zakelijk, "betalen binnen x dagen") heeft nog een openstaand bedrag; Shopify stuurt een herinnering.
- Doel: de klant betaalt alsnog, met één duidelijke knop, zonder dat de mail streng of dreigend klinkt.
- Systeem: Shopify-klantmelding Payment reminder [CHECK: naam in de admin en of HÏ Grip betaaltermijnen gebruikt]. Geen Sendcloud.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/betaling-vereist.py`), `screenshots/` (18). Testdata: `_build/testdata/betaling-vereist.py` (verzonnen dummy). Eigen componenten: `_build/fase2a_extra.py` (groot bedrag, wit ticket, punten); draaiboek `_build/fase2a_run.py`.

| Versie | Onderwerp (tekens) | Preheader (tekens, langste tak) |
|---|---|---|
| A veilig | Betaling open voor bestelling {{ name }} (35) | Openstaand: {{ amount_due }}. Betalen kan tot {{ vervaldatum }}. (52 met voorbeeld) |
| B psychologisch | Zo betaal je bestelling {{ name }} (29) | {{ amount_due }} openstaand. Wat, wanneer en hoe, in drie regels. (59) |
| C gedurfd | Nog één ding voor bestelling {{ name }} (34) | Alleen de betaling ontbreekt nog: {{ amount_due }}. (45) |

- A: wat staat open, tot wanneer, knop, daarna de bestelling. "Al betaald? Dan hoef je niets te doen" haalt de ergernis weg bij wie al betaalde.
- B, principe **implementatie-intentie**: wat, wanneer en hoe in drie regels. Mensen handelen sneller als de concrete stap en het moment benoemd zijn; geen dreiging, geen boete.
- C: ander skelet. Links uitgelijnd, korte kop, één wit ticket met het bedrag als held en een zwarte knop erin; de rest blijft rustig donker.

## Variabelen en bron
Bron V: https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables.
| Variabele | Bron |
|---|---|
| `payment_schedule.amount_due`, `payment_schedule.due_at` | V, Payment schedule properties |
| `name`, `created_at`, `order_status_url`, `subtotal_line_items`, `subtotal_price`, `total_price`, `tax_price`, `shipping_address.*`, `billing_address.*`, `customer.first_name`, `transactions`, `discount_applications`, `delivery_agreements` | V, Order properties (via de gedeelde ORDER_PRELUDE en orderregels) |

Te laat of niet: berekend door `payment_schedule.due_at` en `now` in seconden te vergelijken. `payment_schedule.overdue?` staat ook in V, maar de `?` in de naam is niet getest in de editor; daarom de rekenvorm.

## Feiten
Geen termijnen, boetes, incasso of rente in de mail (staan niet in Feiten; de test zoekt er mechanisch op). Footerlinks en domein: Feiten, Webshop en Verzending en retour. Contact info@ en Instagram: [CHECK] niet in Feiten.

## Dronken-oma-test
Ronde 1 vond: het onderwerp van B gebruikte `te_laat` en `vervaldatum` uit de body; het onderwerpveld van Shopify kent die `assign`s niet, dus de render toonde "Betaal bestelling #1101 vóór" zonder datum (nu een onderwerp met alleen `name`); in B stond in de te-laat-tak "liep tot ... dus het liefst vandaag" (te dwingend, en het woord verlopen ontbrak; nu "is op ... verlopen, dus zo snel als het je lukt"). Ronde 2: geen punt onder 4.

| Punt | A r1 | A r2 | B r1 | B r2 | C r1 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 | 5 | 5 | 5 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 3 | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 4 | 5 | 5 | 5 |
| 8 Psychologie | 4 | 4 | 5 | 5 | 4 | 4 |
| **Totaal** | 37 | **37** | 35 | **38** | 37 | **37** |

## Aanbeveling
**B.** Wat, wanneer en hoe maakt de betaling concreet en vriendelijk, ook als de termijn al verlopen is. C werkt goed als de klant vooral het bedrag moet zien.

## [CHECK]-punten
1. Of HÏ Grip betaaltermijnen gebruikt; zo niet, dan wordt deze mail nooit verstuurd.
2. Of `payment_schedule` in de Payment reminder-melding direct zo heet (V noemt de eigenschappen, niet de variabelenaam in deze melding). Bevestigen in de editor; de Shopify-standaard gebruikt mogelijk `payment_terms`.
3. Knop gaat naar `order_status_url`; bevestigen dat de klant daar kan betalen (Shopify-standaard doet dit zo).
4. Logo 404, info@ en Instagram niet in Feiten (zie orderbevestiging).

## Getest
| Test | Hoe | Uitkomst |
|---|---|---|
| Check bron en uitvoer | `check.py` op 3 bronnen en 6 renders | 0 fouten, geen Liquid-resten |
| Takken | op tijd (consument, gratis verzending); te laat, zonder voornaam, zonder foto, deel betaald (€12,45 open van €22,45), verzending €4,50 | juiste tak en datum zichtbaar; "verlopen" alleen bij te laat |
| Rekenregel | €17,95 plus €4,50 = €22,45; €44,95 gratis = €44,95 | OK |
| CTA-links | HTML + VML naar `order_status_url` in alle renders | OK |
| Links | footerlinks | 200; logo 404 |
| Visueel | 390/800 px, 390/1280 licht systeemthema, zelf bekeken | geen overflow; wit ticket en zwarte knop leesbaar |

## Niet getest
- Gmail, Outlook, Apple Mail, iOS Mail: **niet gedaan**.
- Renderen in Shopify zelf en de echte naam van de schedule-variabele: niet gedaan. Niets geplakt, opgeslagen of verstuurd.

## V2 (26-11-2026, wat, wanneer en hoe)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_betaling-vereist.py`. Uitgangsversie: **B** (aanbevolen). A, B en C niet aangeraakt.
- Onderwerp: "Zo betaal je bestelling {{ name }}". Preheader: "{{ payment_schedule.amount_due | money }} openstaand. Wat, wanneer en hoe, in één overzicht."
- Opbouw: logo, kop "NOG ÉÉN STAP." (op tijd) of "EVEN EEN HERINNERING." (termijn verlopen), intro, statusbalk Besteld / Betalen / Verzenden, paneel met openstaand bedrag en termijn, knop "Betaal je bestelling", regel "Al betaald?", paneel met de bestelling, notitie, USP-strip, footer met Mijn bestelling.
- Geen foto en geen promo. Variabelen gelijk aan A/B/C.

### Wat V2 beter doet
1. **Bedrag en termijn als held.** Het openstaande bedrag staat groot in een eigen paneel, boven de knop.
2. **Toon past zich aan.** Bij een verlopen termijn een andere kop (vriendelijk, geen dreiging).
3. **Kruisende berichten opgevangen.** "Al betaald? Dan hoef je niets te doen" direct onder de knop.

### Dronken-oma-test V2
| Punt | B r2 | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Kop + bedrag in het eerste scherm |
| 2 Actie | 5 | 5 | Eén knop naar `{{ order_status_url }}` (render: 2x href) |
| 3 Doel = trigger | 5 | 5 | Geen promo |
| 4 Logica | 5 | 5 | 2 cases: op tijd, te laat zakelijk zonder naam |
| 5 Feiten | 4 | 4 | Verzending en retour uit Feiten; contact niet in Feiten |
| 6 Design | 4 | 4 | Geen afsnijding 390/800, upload en clienttest open |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Wat, wanneer, hoe; kruisende berichten opgevangen |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. Upload (mens). 2. `payment_schedule` (amount_due, due_at) bevestigen in een echte betaaltermijn-order.
3. Gedeeld beeld `higrip-orderbev-link-bestelling.jpg`: niet in de lijst van al geüploade bestanden gevonden; bevestigen of meeuploaden.

### Uploadlijst V2 (bronbestanden in `assets/`)
`higrip-betaling-vereist-titel.jpg`, `-titel-te-laat.jpg`, `-intro.jpg`, `-status.jpg`, `-knop.jpg`, `-al-betaald.jpg`, `-notitie.jpg`, `-voet.jpg` (8). Gedeeld en al in Shopify Bestanden (volgens eerdere rapporten): `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Getest V2 (26-11-2026)
- `bouw_v2.py` + `check.py` op `V2.html`: 0 FOUT (o.a. geen gedachtestreepje, pijl of u-vorm; alt dekt elk tekstbeeld; preheader binnen 90 tekens).
- `render_v2.py`: alle testgevallen 0 fouten (ZICHTBAAR, NIET_ZICHTBAAR, NOOIT-lijst, CTA als href naar de verwachte url).
- Screenshots `screenshots/V2--<case>--390.png` en `--800.png`: scrollWidth gelijk aan de breedte (geen horizontale scroll), geen kapotte beelden; zelf bekeken (in stukken van 1000 px).
### Niet getest V2
Gmail, Outlook en Apple Mail; dark mode in een echte client; echte Shopify- of SendWILL-verzending (niets in Shopify gezet, niets geüpload).

## V3 (26-11-2026)
V3: `FINAL.html` = A (layout en tekst ongewijzigd, `versie_a()`), plus de stappen van V2: statusbalk Besteld / Betalen / Verzenden (`assets/higrip-betaling-vereist-status.jpg`, al gemaakt in V2) direct onder de kop, en footer V3 in plaats van de A-footer. Het bouwscript controleert dat de kop van A en de A-footer op de verwachte plek staan. Geen nieuwe beelden.
Testgevallen: op tijd, te laat zakelijk zonder naam met deelbetaling; 0 testmeldingen (ook "verlopen" alleen in de te-laat-tak), CTA 2x (knop en link, zoals A). Let op: `render_final.py` kreeg de date-filter met `%s` uit `fase2a_run.py`; zonder die filter rendert de te-laat-tak lokaal niet.
Kanttekening ontwerp: de statusbalk heeft de V2-stijl (volt voor de huidige stap) in een A-mail; Lars vroeg dit zo. Logo bovenin: `higrip-orderbev-logo-wit.png` geeft 404 op de CDN (al vóór V3) [BESLISSING LARS].
**Score V3:** Herkenning 5, Actie 5, Doel 5, Logica 5, Feiten 4, Design 4, Tekst 5, Psychologie 5. **Totaal 38/40.** Design 4: A-logo 404 en twee stijlen samen; Feiten 4: footer-[CHECK]s.
Gebouwd met `_build/bouw_final_nieuw.py` (opbouw in `_build/mails/final_<mail>.py`), footer V3 uit `_build/footer_v3.py`. check.py 0 fouten; `render_final.py` zonder regressievergelijking (inhoud is bewust anders): elke testmelding telt als fout, testwaarden in `testdata/<mail>.py` dict `FINAL`. Screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. Footer-checks als in fase 1: [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet. Score (dronken-oma, max 40) door de maker zelf; Website-QA bestaat nog niet, dus de onafhankelijke toets ontbreekt.

> Map: [[06 Website Agent — Index]]
