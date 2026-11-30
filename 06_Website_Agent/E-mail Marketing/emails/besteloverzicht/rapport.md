---
type: rapport
mail: besteloverzicht
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport besteloverzicht

## Trigger en doel
- Trigger: een medewerker maakt in Shopify een conceptorder en verstuurt de factuur (vaak B2B of een bestelling op maat).
- Doel: de klant ziet in één oogopslag wat er is samengesteld en rekent met één knop af.
- Systeem: Shopify-klantmelding Draft order invoice (Instellingen > Meldingen > Klantmeldingen) [CHECK: Nederlandse naam in de admin]. Geen Sendcloud.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/besteloverzicht.py`, niet met de hand wijzigen), `screenshots/` (18). Testdata: `_build/testdata/besteloverzicht.py` (verzonnen dummy). Eigen componenten: `_build/fase2a_extra.py`. Draaiboek en extra tests: `_build/fase2a_run.py`. De gedeelde basis is niet gewijzigd.

| Versie | Onderwerp (tekens) | Preheader (tekens, langste tak) |
|---|---|---|
| A veilig | Je besteloverzicht {{ name }} van HÏ Grip (36) | Bestelling {{ name }}, totaal {{ total_price }}. Klopt alles? Dan reken je direct af. (73) |
| B psychologisch | Alleen nog afrekenen: bestelling {{ name }} (38) | Artikelen en prijzen zijn ingevuld. Jij klikt op afrekenen, wij versturen. (74) |
| C gedurfd | Besteloverzicht {{ name }}: {{ total_price }} (33) | {{ item_count }} artikelen voor je samengesteld. Klopt alles? Dan reken je af. (72) |

- A: volgorde van de Shopify-standaard (kop, knop, artikelen, totalen), in de stijl van de referentie.
- B, principe **moeite wegnemen**: de tijdlijn laat zien dat HÏ Grip het werk al deed (samengesteld, ingevuld). De klant ziet dat er nog maar één stap is: afrekenen.
- C: ander skelet, gebouwd als factuur. Links uitgelijnd, het te betalen bedrag is de kop, knop direct eronder, daarna producten en adres.

## Variabelen en bron
Bron V: https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables (Draft order properties, Line item properties).
| Variabele | Bron |
|---|---|
| `name`, `invoice_url`, `line_items`, `subtotal_price`, `shipping_price`, `tax_price`, `total_price`, `amount_due_now`, `reserve_inventory_until`, `requires_shipping`, `item_count` | V, Draft order properties |
| `shipping_address.*`, `billing_address.*`, `customer.first_name` | V, Order properties [CHECK: in de conceptorder-melding gebruikt de Shopify-standaard deze ook; bevestigen in de editor] |
| `line.title`, `product.title`, `variant.title`, `quantity`, `image`, `original_line_price`, `final_line_price`, `applied_discounts` (`title`, `amount`) | V, Line item properties (applied_discounts: "POS and draft orders only") |

`fase2a_run.py` lijst per versie alle gebruikte namen; er zit geen naam in buiten deze tabel en de eigen `assign`-variabelen.

## Feiten (bron: 00_Brand_Core/Feiten & Actuele Staat.md)
| Feit in de mail | Sectie |
|---|---|
| Binnen 1 werkdag verzonden (B tijdlijn, C adresblok) | Verzending en retour |
| https://www.higrip.nl, /pages/verzendbeleid, /pages/retourbeleid (footer) | Webshop, Verzending en retour |
| Prijzen 2.0 €17,95 / €44,95 | Producten en prijzen (alleen testdata) |
| info@higrip.nl, Instagram higrip.nl | [CHECK] niet in Feiten, overgenomen uit de goedgekeurde referentie |

## Dronken-oma-test
Ronde 1 vond: de reserveringszin verscheen ook zonder reservering ("vast tot" met lege datum), omdat `!= blank` op een lege datum in de test niet afving (nu `if reserve_inventory_until`, case zonder reservering toegevoegd); preheaders A en C beloofden "één klik", terwijl Shopify daarna nog een checkout toont (nu "reken je direct af"). Ronde 2: geen punt onder 4.

| Punt | A r1 | A r2 | B r1 | B r2 | C r1 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 | 5 | 5 | 5 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 3 | 5 | 3 | 5 | 3 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 4 | 4 |
| 7 Tekst | 4 | 5 | 4 | 5 | 4 | 5 |
| 8 Psychologie | 4 | 4 | 5 | 5 | 4 | 4 |
| **Totaal** | 34 | **37** | 35 | **38** | 34 | **37** |

Feiten 4: contact en Instagram staan niet in Feiten. Design 4: logo-URL geeft 404 en er zijn geen clienttests gedaan. Psychologie A en C 4: neemt twijfel weg, maar zegt niet wat er na het betalen gebeurt.

## Aanbeveling
**B.** Een conceptorder komt vaak onverwacht binnen; B laat direct zien dat alles al geregeld is en dat er één stap overblijft. Voor zakelijke klanten die vooral het bedrag willen zien is C een sterk alternatief.

## [CHECK]-punten
1. Logo-URL op de Shopify-CDN geeft 404 (zie rapport orderbevestiging, CHECK 1).
2. `info@higrip.nl` en Instagram bevestigen of opnemen in Feiten.
3. De Shopify-standaard toont ook een persoonlijk bericht van de medewerker (`custom_message`). Die variabele staat niet in de documentatie (V) en is daarom weggelaten; bevestigen in de editor en zo nodig toevoegen.
4. Btw-regel: bij prijzen excl. btw (zakelijk) toont de mail een aparte btw-regel, berekend als totaal min subtotaal min verzending. Bevestigen dat Shopify de conceptorder zo opbouwt.
5. Of HÏ Grip conceptorders gebruikt (B2B, teams) staat niet in Feiten.

## Getest
| Test | Hoe | Uitkomst |
|---|---|---|
| Mechanische check bron A/B/C | `check.py` via `bouw.py` | 0 fouten |
| Check gerenderde uitvoer | `render.py`, 6 renders (3 versies x 2 cases) door `check.py` | 0 fouten, geen Liquid-resten |
| Takken | consument met voornaam, regelkorting 3-pack, orderkorting €5, gratis verzending, reservering; zakelijk zonder voornaam, zonder foto, zonder reservering, btw apart, verzending €4,50, aanbetaling €100 | juiste tekst zichtbaar, verboden tekst afwezig (`fase2a_run.py`) |
| Rekenregel | €62,90 min €5,00 plus gratis = €57,90; €164,90 plus €4,50 plus €35,57 btw = €204,97 | OK |
| CTA-links | HTML-knop en VML-knop wijzen in alle 6 renders naar `invoice_url` | OK |
| Overige links | GET op higrip.nl, /pages/verzendbeleid, /pages/retourbeleid, Instagram | 200; logo 404 |
| Visueel | 390 en 800 px (2 cases), 390 en 1280 px licht systeemthema; overzichtsbladen zelf bekeken met vision | geen overlap of breuk; scrollWidth = viewport, 0 elementen buiten beeld |
| Dark mode | `color-scheme` dark, `keep-white`/`[data-ogsc]`, `bgcolor` | mail blijft donker in licht systeemthema |

## Niet getest
- Gmail, Outlook (VML-knop), Apple Mail en iOS Mail: **niet gedaan**.
- Renderen in Shopify zelf: niet gedaan; filters nagebootst. Niets geplakt, opgeslagen of verstuurd, ook geen testmail.
- Conceptorder met verzending afhalen of lokaal, en conceptorder zonder verzending (`requires_shipping` false): tak bestaat, niet als case gerenderd.

## Toets fase 2a (ronde 3, 24-11, kaart t_601693bd)
Gevonden en hersteld:
- `render.py` (gedeelde basis) gaf exit 1 op de zakelijke case: de datumberekening draaide ook zonder reservering (`nil | date`). Alleen `fase2a_run.py` ving dat af met een eigen datumfilter. De berekening staat nu binnen `if heeft_reservering`; in Shopify was het gedrag al hetzelfde.
- `test_links_darkmode.py` faalde (zocht `order_status_url` en telde de overzichtsbladen als renders). Haken toegevoegd in `testdata/besteloverzicht.py` (CTA = `invoice_url`); overzichtsbladen verplaatst naar `_build/render/_overzichtsbladen/besteloverzicht/`.
- C: "aanbetaling op €204,97" las als een bedrag óp het totaal; nu "aanbetaling, totaal €204,97".

| Test | Uitkomst |
|---|---|
| `bouw.py besteloverzicht` | 0 fouten |
| `render.py besteloverzicht` | exit 0, 6 renders, 12 screenshots 390/800 |
| `test_links_darkmode.py besteloverzicht` | OK (CTA HTML + VML naar `invoice_url` in 6 renders, links 200, dark mode) |
| `fase2a_run.py besteloverzicht --geen-shots --geen-links` | OK, takken en rekenregels |
| Vision | B korting 390, C zakelijk 800: geen layoutfout, prijzen rechts uitgelijnd |

Scores ronde 3 ongewijzigd: A 37, B 38, C 37.

## V2 (26-11-2026, "alleen nog afrekenen")
Bestand: `V2.html`, gebouwd met `_build/mails/v2_besteloverzicht.py` (bouwbasis V2, `_build/README.md` sectie V2). Uitgangsversie: **B** (aanbevolen). A, B en C niet aangeraakt.
- Onderwerp: "Alleen nog afrekenen: bestelling {{ name }}". Preheader: "Artikelen en prijzen zijn ingevuld. Jij klikt op afrekenen, wij versturen."
- Opbouw: logo, kop "ALLEEN NOG AFREKENEN.", intro, statusbalk Samengesteld / Afrekenen / Verzonden (zonder verzending: Bevestigd), knop "Reken je bestelling af" naar `{{ invoice_url }}`, reserveringsregel, paneel met artikelen (korting per regel grijs) en totalen als live tekst, notitie van Lars Cretz, USP-strip, footer.
- Geen foto en geen promo (zakelijke mail). Variabelen gelijk aan A/B/C, PRELUDE van V1.

### Wat V2 beter doet
1. **Eén stap zichtbaar.** De statusbalk zet Samengesteld op gedaan; alleen Afrekenen staat open.
2. **Knop boven het overzicht.** De actie staat in het eerste scherm, het overzicht eronder dient als controle.
3. **Aanpassen zonder drempel.** De notitie zegt dat een maat of aantal per mail te wijzigen is.

### Dronken-oma-test V2
| Punt | B r2 | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Kop + statusbalk in het eerste scherm |
| 2 Actie | 5 | 5 | Eén knop naar `{{ invoice_url }}` (render: 2x href) |
| 3 Doel = trigger | 5 | 5 | Geen promo, NOOIT-lijst 0 treffers |
| 4 Logica | 5 | 5 | 2 cases: korting + reservering, zakelijk zonder naam en foto |
| 5 Feiten | 4 | 4 | 1 werkdag, 30 dagen retour; contact en Instagram niet in Feiten |
| 6 Design | 4 | 4 | Geen afsnijding 390/800, beelden nog niet geüpload, geen clienttest |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Eén stap over (statusbalk), aanpassen zonder drempel |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. Uploaden naar Shopify Files (mens) onder exact deze namen; tot dan zijn de beeldvakken leeg.
2. `invoice_url` en `reserve_inventory_until` in de echte Shopify-conceptorder bevestigen.

### Uploadlijst V2 (bronbestanden in `assets/`)
`higrip-besteloverzicht-titel.jpg`, `-intro.jpg`, `-status-verzending.jpg`, `-status-zonder.jpg`, `-knop.jpg`, `-notitie.jpg`, `-voet.jpg` (7). Gedeeld en al in Shopify Bestanden (volgens eerdere rapporten): `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Getest V2 (26-11-2026)
- `bouw_v2.py` + `check.py` op `V2.html`: 0 FOUT (o.a. geen gedachtestreepje, pijl of u-vorm; alt dekt elk tekstbeeld; preheader binnen 90 tekens).
- `render_v2.py`: alle testgevallen 0 fouten (ZICHTBAAR, NIET_ZICHTBAAR, NOOIT-lijst, CTA als href naar de verwachte url).
- Screenshots `screenshots/V2--<case>--390.png` en `--800.png`: scrollWidth gelijk aan de breedte (geen horizontale scroll), geen kapotte beelden; zelf bekeken (in stukken van 1000 px).
### Niet getest V2
Gmail, Outlook en Apple Mail; dark mode in een echte client; echte Shopify- of SendWILL-verzending (niets in Shopify gezet, niets geüpload).

## V3 (26-11-2026)
V3: `FINAL.html` volgt de opbouw van de orderbevestiging (`orderbevestiging/optie-d-statusbalk.html`): logo, kop, intro, statusbalk, knop, paneel met artikelen en totalen, paneel Overzicht met adressen, notitie Lars, servicebalk, footer V3. Anders omdat het doel anders is: kop "ALLEEN NOG AFREKENEN.", statusbalk Samengesteld / Afrekenen / Verzonden (of Bevestigd zonder verzending), knop "Reken je bestelling af" naar `{{ invoice_url }}`; in het Overzicht bestelling, totaal, aanbetaling en "Vastgehouden tot" in plaats van besteldatum, verzend- en betaalmethode (die staan niet in de Draft order-variabelen); notitie over aanpassen; geen Instagram-knop (één doel, Instagram staat in de footer). Geen nieuwe beelden: alles bestaat al (V2 en gedeelde orderbevestigingsbeelden). De twee HTML-fouten uit de referentie (`bgcolor=` met volt-r en een extra sluittag) zitten hier niet in.
Testgevallen: korting + reservering, zakelijk zonder naam/foto met aanbetaling; 0 testmeldingen, CTA 1x als href. Statusbalk is 335 px breed, smaller dan de panelen (zoals in V2 en de orderbevestiging).
**Score V3:** Herkenning 5, Actie 5, Doel 5, Logica 5, Feiten 4, Design 5, Tekst 5, Psychologie 4. **Totaal 38/40.** Psychologie 4: geen eigen beeld; Feiten 4: footer-[CHECK]s.
Gebouwd met `_build/bouw_final_nieuw.py` (opbouw in `_build/mails/final_<mail>.py`), footer V3 uit `_build/footer_v3.py`. check.py 0 fouten; `render_final.py` zonder regressievergelijking (inhoud is bewust anders): elke testmelding telt als fout, testwaarden in `testdata/<mail>.py` dict `FINAL`. Screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. Footer-checks als in fase 1: [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet. Score (dronken-oma, max 40) door de maker zelf; Website-QA bestaat nog niet, dus de onafhankelijke toets ontbreekt.

> Map: [[06 Website Agent — Index]]
