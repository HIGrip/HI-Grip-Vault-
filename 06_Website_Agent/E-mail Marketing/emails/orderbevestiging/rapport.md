---
type: rapport
mail: orderbevestiging
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport orderbevestiging

## Trigger en doel
- Trigger: klant rondt de checkout af op higrip.nl.
- Doel: zekerheid dat de bestelling binnen is, wat er nu gebeurt en waar je hem volgt.
- Systeem: Shopify-klantmelding Order confirmation (Instellingen > Meldingen > Klantmeldingen). Geen Sendcloud-versie nodig.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/orderbevestiging.py`, niet met de hand wijzigen), `screenshots/` (24 beelden). Testdata: `_build/testdata/orderbevestiging.py` (verzonnen dummy).

| Versie | Onderwerp (tekens) | Preheader (tekens, langste tak, met voorbeeldwaarden) |
|---|---|---|
| A veilig | Bestelling {{ name }} is bevestigd (29) | Bestelling {{ name }} van {{ besteldatum }}. Binnen 1 werkdag verzonden. (66) |
| B psychologisch | Gelukt: zo gaat bestelling {{ name }} verder (39) | Binnen 1 werkdag verzonden. Je krijgt een mail zodra hij onderweg is. (69) |
| C gedurfd | Bevestigd: bestelling {{ name }} (27) | {{ item_count }} artikelen, totaal {{ total_price }}. Binnen 1 werkdag verzonden. (68) |

- A: volgorde van de Shopify-standaard (kop, statusbalk, knop, artikelen, klantgegevens) in de stijl van de referentie, plus 2-koloms belofte (1 werkdag, 30 dagen).
- B, principe **verwachting managen**: direct na de aankoop wil de klant weten wat er nu gebeurt; een tijdlijn (bevestigd, wij pakken in, bij jou) en de retourzekerheid staan vóór het bonnetje.
- C: ander skelet. Links uitgelijnd, bestelnummer als grote kop, totaalbedrag groot bovenaan, grote productfoto's, knop pas onderaan, topbalk in plaats van gecentreerd logo.

## Referentie en VOLT-fout
`check.py` op de referentie `orderbevestiging/optie-d-statusbalk.html`:
```
FOUT   kapot attribuut in <td> (regel 62): width=Q height=Q align=Q valign=Q bgcolor= + VOLT + r style=Q
FOUT   geen <!-- ONDERWERP: ... --> bovenin
LET OP preheader zonder class="preheader" (eerste verborgen div geteld)
```
De fout is gevangen. In de nieuwe basis staat de kleur als `bgcolor="#CCFF00"`; A, B en C geven 0 fouten. Zelftest `_build/testdata/check-zelftest.html` (bewust fout): 12 van 12 fouten gevonden.

## Variabelen en bron
Bron V: https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables. Bron L: https://shopify.dev/docs/api/liquid/objects/transaction.
| Variabele | Bron |
|---|---|
| `name`, `created_at`, `order_status_url`, `item_count`, `subtotal_price`, `total_price`, `tax_price`, `shipping_method.title`, `shipping_address.*`, `billing_address.*`, `customer.first_name`, `transactions` | V, Order properties |
| `subtotal_line_items` met `title`, `product.title`, `variant.title`, `quantity`, `image`, `original_line_price`, `final_line_price`, `groups`, `discount_allocations` | V, Line item properties / Line item group properties |
| `discount_applications` (`type`, `title`, `target_selection`), `discount_allocations.amount` | V, Discount properties |
| `delivery_agreements.delivery_method_type`, `delivery_instructions` | V, Delivery / Delivery Agreement properties |
| `transactions.kind`, `.status`, `.gateway_display_name`, `.payment_details.credit_card_last_four_digits` | L, object transaction [CHECK: eigenschapsnamen staan in de docs, de tekstweergave van de pagina toonde alleen de beschrijvingen] |

Het testscript lijst per versie alle gebruikte namen; er zit geen naam in buiten deze tabel en de eigen `assign`-variabelen.

## Feiten (bron: 00_Brand_Core/Feiten & Actuele Staat.md)
| Feit in de mail | Sectie |
|---|---|
| Binnen 1 werkdag verzonden | Verzending en retour |
| 30 dagen retour | Verzending en retour |
| Verzending €4,50 / buiten NL €5,00 / gratis vanaf €35 | Verzending en retour (alleen in testdata; de mail toont het echte Shopify-bedrag) |
| https://www.higrip.nl, /pages/verzendbeleid, /pages/retourbeleid | Webshop, Verzending en retour |
| Prijzen 2.0 €17,95 / €44,95 | Producten en prijzen (alleen testdata) |
| info@higrip.nl, Instagram higrip.nl | [CHECK] niet in Feiten, overgenomen uit de goedgekeurde referentie |

## Dronken-oma-test
Ronde 1 vond: aanhef kon "Hoi ," worden als `first_name` een spatie of leeg is (voornaam nu altijd string met `strip`, test toegevoegd); preheader C had "artikel(en)" (nu enkelvoud/meervoud); B had twee knopteksten voor dezelfde actie (nu overal "Bekijk je bestelling"). Ronde 2: geen punt onder 4.

| Punt | A r1 | A r2 | B r1 | B r2 | C r1 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 | 5 | 4 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 4 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 4 | 5 | 4 | 5 | 4 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 5 | 5 | 4 | 5 |
| 8 Psychologie | 4 | 4 | 5 | 5 | 4 | 4 |
| **Totaal** | 36 | **37** | 36 | **38** | 34 | **36** |

Feiten 4: contact en Instagram staan niet in het feitenbestand. Design 4: logo-URL geeft 404 en er zijn geen clienttests gedaan. C herkenning 4: het woord "bevestigd" staat klein; het nummer domineert.

## Aanbeveling
**B.** Het neemt de twee vragen direct na het betalen weg (wat gebeurt er nu, en wat als het niet past) zonder dat het bonnetje verdwijnt. A is de veilige terugval als je dicht bij de Shopify-standaard wilt blijven.

## [CHECK]-punten
1. Logo `https://cdn.shopify.com/s/files/1/0935/0918/9959/files/higrip-orderbev-logo-wit.png` geeft **404** (gecontroleerd 24-11-2026, ook in de referentie). Upload het bestand uit `orderbevestiging/assets/` naar Shopify > Content > Bestanden en zet de nieuwe URL in `_build/basis.py` (`LOGO`). Zonder dit toont de mail geen logo.
2. `info@higrip.nl` en Instagram `higrip.nl` bevestigen of opnemen in het feitenbestand.
3. Afhalen en lokale levering: takken bestaan en werken in de test; of HÏ Grip ze aanbiedt staat niet in Feiten.
4. Packkorting: de mail toont de titel van de korting zoals Shopify/Section Store hem meegeeft (testdata "3-pack"); de echte titel van de bundel-app is niet gecontroleerd.
5. Btw-regel gaat uit van prijzen incl. btw (Feiten: consumentenprijzen incl. btw).

## Getest
| Test | Hoe | Uitkomst |
|---|---|---|
| Mechanische check bron A/B/C | `check.py` | 0 fouten |
| Check gerenderde uitvoer | `render.py`, 12 renders (3 versies x 4 cases) door `check.py` | 0 fouten, geen Liquid-resten |
| Takken | cases verzenden + kortingscode + packkorting + 2 producten + gratis verzending; buitenland zonder voornaam, zonder foto, betaalde verzending, ander factuuradres; afhalen; lokale levering met instructie | alle tonen juiste labels en tekst |
| Rekenregel | subtotaal min korting plus verzending = totaal, bedragen zichtbaar in uitvoer | OK in alle 12 |
| CTA-links | `test_links_darkmode.py`: HTML-knop en VML-knop wijzen in alle 12 renders naar `order_status_url`; mailto juist | OK |
| Overige links | GET op higrip.nl, /pages/verzendbeleid, /pages/retourbeleid, Instagram | 200; logo-afbeelding 404 (zie CHECK 1) |
| Variabelen | lijst gebruikte namen per versie tegen documentatie | geen onbekende namen |
| Visueel | screenshots 390 en 800 px (3 cases) en 390 en 1280 px licht systeemthema, zelf bekeken met vision | geen breuk, overlap of horizontale scroll; statusbalk en tijdlijn uitgelijnd |
| Dark mode | `color-scheme` dark, `keep-white`/`keep-volt` + `[data-ogsc]`, `bgcolor` op tabellen; render in licht én donker systeemthema | mail blijft #0A0A0A, tekst leesbaar |

## Niet getest
- Clienttests in Gmail (app en web), Outlook (Windows, VML-knop), Apple Mail en iOS Mail: **niet gedaan**. De Outlook-knop en de Gmail-dark-mode-inversie zijn alleen in code voorzien.
- Renderen in Shopify zelf (echte `money`, `date`, `img_url`-filters en echte orderdata): niet gedaan; de filters zijn nagebootst in `render.py`. Niets is in Shopify geplakt of opgeslagen, ook geen testmail.
- Logo in de mail: renders gebruiken een lokale kopie omdat de CDN-URL 404 geeft.
- Gemengde zending (deels afhalen, deels verzenden) en meerdere kortingscodes tegelijk: niet als case getest.

> Map: [[06 Website Agent — Index]]
