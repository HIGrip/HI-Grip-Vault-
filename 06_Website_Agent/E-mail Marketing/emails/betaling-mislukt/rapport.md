---
type: rapport
mail: betaling-mislukt
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport betaling mislukt

## Trigger en doel
- Trigger: de betaling van een order mislukt (transactie met status failure of error), bv. bij een uitgestelde betaalmethode.
- Doel: uitleggen dat er niets is afgeschreven en hoe de klant het opnieuw probeert, zonder schuld of paniek.
- Systeem: Shopify-klantmelding Payment error [CHECK: naam in de admin en wanneer Shopify hem voor gewone orders verstuurt]. Geen Sendcloud.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/betaling-mislukt.py`), `screenshots/` (18). Testdata: `_build/testdata/betaling-mislukt.py` (verzonnen dummy, betaalmethode "Voorbeeldbank"). Componenten: `_build/fase2a_extra.py`; draaiboek `_build/fase2a_run.py`.

| Versie | Onderwerp (tekens) | Preheader (tekens) |
|---|---|---|
| A veilig | Betaling niet gelukt voor bestelling {{ name }} (42) | Er is niets afgeschreven. Probeer het opnieuw, ook met een andere betaalmethode. (80) |
| B psychologisch | Geen zorgen: er is niets afgeschreven ({{ name }}) (45) | Je betaling kwam niet door. Opnieuw proberen kan ook met een andere betaalmethode. (82) |
| C gedurfd | Bestelling {{ name }}: de betaling kwam niet door (44) | Er is niets afgeschreven. Met één knop probeer je het opnieuw. (62) |

- A: wat er gebeurde plus geruststelling, knop, de bestelling.
- B, principe **angst en schuld wegnemen**: eerst het antwoord op de eerste vraag (is mijn geld weg?), dan drie gewone oorzaken zonder de klant de schuld te geven, dan één actie en een uitweg (andere betaalmethode, mail ons).
- C: ander skelet. Statusbalk (Besteld klaar, Betaald huidig, Verzonden open) laat zien waar het stokt; het witte ticket met de zwarte knop lost het op.

## Variabelen en bron
| Variabele | Bron |
|---|---|
| `transactions` met `status` (failure, error), `gateway_display_name` | L: https://shopify.dev/docs/api/liquid/objects/transaction |
| `name`, `created_at`, `order_status_url`, `subtotal_line_items`, `subtotal_price`, `total_price`, `tax_price`, adressen, `customer.first_name`, `discount_applications`, `delivery_agreements` | V: https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables, Order properties |

## Feiten
Geen namen van betaalmethodes in de tekst: welke methodes HÏ Grip aanbiedt staat niet in Feiten. De mail noemt alleen de naam die Shopify zelf meegeeft (`gateway_display_name`). Footer en domein: Feiten, Webshop. "Er is niets afgeschreven": [CHECK] hieronder.

## Dronken-oma-test
Ronde 1 vond: de oorzakenlijst noemde een betaalaanbieder bij naam die niet in Feiten staat (nu "bank of betaalaanbieder"); B zei "dat gebeurt vaker dan je denkt", een claim zonder bron (geschrapt); preheaders van A en B waren 97 tekens (nu 80 en 82); de statusbalk in C leek volgens de vision-check scheef, meting met `getBoundingClientRect` gaf label en stip op hetzelfde midden (78/78, 195/195, 312/312), dus geen fout. Ronde 2: geen punt onder 4.

| Punt | A r1 | A r2 | B r1 | B r2 | C r1 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 | 5 | 5 | 5 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 3 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 4 | 4 |
| 7 Tekst | 4 | 5 | 4 | 5 | 4 | 5 |
| 8 Psychologie | 4 | 4 | 5 | 5 | 4 | 4 |
| **Totaal** | 36 | **37** | 36 | **38** | 36 | **37** |

## Aanbeveling
**B.** Wie een mail over een mislukte betaling krijgt, schrikt eerst; B haalt die schrik weg in de kop en geeft daarna één duidelijke stap. A is de veilige terugval.

## [CHECK]-punten
1. "Er is niets van je rekening afgeschreven": klopt voor een mislukte transactie, maar laat Team HÏ Grip bevestigen dat dit geldt voor alle betaalmethodes in de checkout (die staan niet in Feiten).
2. Knop naar `order_status_url`: bevestigen dat de klant daar opnieuw kan betalen.
3. Wanneer Shopify Payment error verstuurt (alleen bij uitgestelde betalingen of ook bij andere fouten).
4. Logo 404, info@ en Instagram niet in Feiten.

## Getest
| Test | Hoe | Uitkomst |
|---|---|---|
| Check bron en uitvoer | `check.py`, 3 bronnen + 6 renders | 0 fouten |
| Takken | met voornaam en betaalmethode, 5-pack, gratis verzending; zonder voornaam, error zonder gateway-naam (geen losse "via"), zonder foto, verzending €4,50 | OK |
| Rekenregel | €17,95 plus €4,50 = €22,45; €69,95 gratis | OK |
| CTA | HTML + VML naar `order_status_url` | OK |
| Verboden woorden | korting, voorraad, betaalmethode-namen, "vaker dan" | afwezig |
| Visueel | 390/800, 390/1280 licht, zelf bekeken; statusbalk gemeten | geen overflow, uitgelijnd |

## Niet getest
- Gmail, Outlook, Apple Mail, iOS Mail: **niet gedaan**.
- Renderen in Shopify en een echte mislukte transactie: niet gedaan. Niets geplakt, opgeslagen of verstuurd.

## V2 (26-11-2026, "niets afgeschreven")
Bestand: `V2.html`, gebouwd met `_build/mails/v2_betaling-mislukt.py`. Uitgangsversie: **B** (aanbevolen). A, B en C niet aangeraakt.
- Onderwerp: "Geen zorgen: er is niets afgeschreven ({{ name }})" (45 tekens). Preheader: "Je betaling kwam niet door. Probeer het opnieuw, ook met een andere betaalmethode." (82).
- Opbouw: logo, kop "NIETS AFGESCHREVEN.", intro, statusbalk Besteld / Betalen / Verzenden, paneel met aanhef (met betaalmethode als bekend) en "Nog te betalen", knop "Probeer opnieuw te betalen" naar `{{ order_status_url }}`, lijst "Zo los je het op" (3 stappen), paneel met de bestelling, notitie (tweede keer mislukt: mail ons), USP-strip, footer.
- **Geen promo** (opdracht): geen korting, geen productaanbod; de USP-strip noemt alleen verzending, retour en contact. Geen foto.

### Wat V2 beter doet
1. **Schrik weg in kop en onderwerp.** "Niets afgeschreven" staat in onderwerp, kop en paneel.
2. **Stappenplan.** Drie korte stappen maken duidelijk dat het opnieuw proberen een minuut kost, en dat een andere methode mag.
3. **Vangnet.** Lukt het de tweede keer niet, dan staat er wat de klant moet doen (mail met bestelnummer).

### Dronken-oma-test V2
| Punt | B r2 | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Kop + statusbalk Betalen open |
| 2 Actie | 5 | 5 | Eén knop naar `{{ order_status_url }}` (render: 2x href) |
| 3 Doel = trigger | 5 | 5 | Geen promo, geen druk |
| 4 Logica | 5 | 5 | 2 cases: met betaalmethode (iDEAL), zonder naam en methode |
| 5 Feiten | 4 | 4 | 1 werkdag, 30 dagen retour; [CHECK] niets afgeschreven |
| 6 Design | 4 | 4 | Geen afsnijding 390/800, upload en clienttest open |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Geruststellen, kleine stappen, vangnet |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. **"Niets afgeschreven"** klopt alleen als een mislukte Shopify-betaling nooit een (tijdelijke) reservering op de rekening geeft; bevestigen bij de betaalprovider (zelfde [CHECK] als V1).
2. Upload (mens). 3. `transactions`/`gateway_display_name` in een echte mislukte betaling bevestigen.

### Uploadlijst V2 (bronbestanden in `assets/`)
`higrip-betaling-mislukt-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-knop.jpg`, `-lijst.jpg`, `-notitie.jpg`, `-voet.jpg` (7). Gedeeld en al in Shopify Bestanden (volgens eerdere rapporten): `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Getest V2 (26-11-2026)
- `bouw_v2.py` + `check.py` op `V2.html`: 0 FOUT (o.a. geen gedachtestreepje, pijl of u-vorm; alt dekt elk tekstbeeld; preheader binnen 90 tekens).
- `render_v2.py`: alle testgevallen 0 fouten (ZICHTBAAR, NIET_ZICHTBAAR, NOOIT-lijst, CTA als href naar de verwachte url).
- Screenshots `screenshots/V2--<case>--390.png` en `--800.png`: scrollWidth gelijk aan de breedte (geen horizontale scroll), geen kapotte beelden; zelf bekeken (in stukken van 1000 px).
### Niet getest V2
Gmail, Outlook en Apple Mail; dark mode in een echte client; echte Shopify- of SendWILL-verzending (niets in Shopify gezet, niets geüpload).

## V3 (26-11-2026)
V3: `FINAL.html` is nieuw (familie V2/optie D). Opening "OEPS, ER IS IETS MISGEGAAN." en "Je betaling is niet gelukt. Bekijk je bestelling en rond hem af, nu het nog kan." Eén knop "Rond je bestelling af" naar `{{ order_status_url }}`. Daaronder de artikelen ZONDER prijs (naam, maat, aantal), zodat de klant ziet om welke bestelling het gaat. GEEN bedrag: geen totalen, geen btw, geen betaalmethode, en de claim "er is niets afgeschreven" uit V2 is weg. Notitie van Lars ("Lukt betalen ook de tweede keer niet? ...") blijft, geen statusbalk, geen USP-strip. Nieuwe beelden (uploaden, mens): `assets/higrip-betaling-mislukt-final-titel.jpg`, `-final-intro.jpg`, `-final-knop.jpg`.
Testgevallen: met naam, zonder naam en zonder foto; test "nooit €, totaal, btw, afgeschreven" in de inhoud: 0 meldingen. CTA 1x als href. [CHECK] Of Shopify bij een mislukte betaling `order_status_url` laat afronden, is niet getest in Shopify.
**Score V3:** Herkenning 5, Actie 5, Doel 5, Logica 5, Feiten 4, Design 5, Tekst 5, Psychologie 5. **Totaal 39/40.** Feiten 4: afronden via `order_status_url` niet bevestigd in Shopify.
Gebouwd met `_build/bouw_final_nieuw.py` (opbouw in `_build/mails/final_<mail>.py`), footer V3 uit `_build/footer_v3.py`. check.py 0 fouten; `render_final.py` zonder regressievergelijking (inhoud is bewust anders): elke testmelding telt als fout, testwaarden in `testdata/<mail>.py` dict `FINAL`. Screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. Footer-checks als in fase 1: [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet. Score (dronken-oma, max 40) door de maker zelf; Website-QA bestaat nog niet, dus de onafhankelijke toets ontbreekt.

> Map: [[06 Website Agent — Index]]
