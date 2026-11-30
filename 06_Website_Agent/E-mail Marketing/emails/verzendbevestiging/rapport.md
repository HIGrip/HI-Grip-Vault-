---
type: rapport
mail: verzendbevestiging
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify of Sendcloud
---

# Rapport verzendbevestiging

## Trigger en doel
- Trigger: bestelling (deels) gefulfild in Shopify.
- Doel: melden dat het pakket de deur uit is en waar je het volgt.
- Systeem: Shopify-klantmelding Shipping confirmation (Instellingen > Meldingen). Sendcloud-variant niet gebouwd: [CHECK] of HÏ Grip Sendcloud gebruikt; de Shopify-mail dekt dezelfde taak met dezelfde gegevens.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/verzendbevestiging.py`), `screenshots/` (30 beelden). Groepscomponenten: `_build/verzending_extra.py` (nieuw, groep verzending; de gedeelde basis is niet gewijzigd). Testdata: `_build/testdata/verzendbevestiging.py` + `_build/testdata/verzending_testbasis.py` (verzonnen dummy).

| Versie | Onderwerp | Principe |
|---|---|---|
| A veilig | Bestelling {{ name }} is onderweg | Shopify-volgorde: kop, statusbalk, knop, track &amp; trace, inhoud |
| B psychologisch | Verzonden: zo volg je bestelling {{ name }} | **Controle geven**: de trackingcode groot bovenaan als iets wat je bezit, knop direct eronder |
| C gedurfd | Onderweg: bestelling {{ name }} | Links uitgelijnd, topbalk, grote kop, knop meteen, rest als lijst |

## Takken (allemaal als case gerenderd)
- Met tracking-URL: knop "Volg je pakket" naar `fulfillment.tracking_urls[0]`.
- Nummer zonder URL / geen tracking: knop valt terug op `order_status_url`, tekst wordt "Op je bestelpagina zie je de actuele stand".
- Deelzending (`fulfillment.item_count` &lt; `item_count`): melding "Deel van je bestelling. In dit pakket zit 1 artikel van de 3. Voor de rest krijg je een eigen verzendmail."
- Meerdere trackingnummers in één fulfillment: alle nummers onder elkaar, elk met eigen link.
- Lokale levering (`delivery_method_type == 'local'`): andere zin, geen vervoerder. Afhalen krijgt deze mail niet (Shopify stuurt dan Afhaalklaar).

## Variabelen (bron V: help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables)
`name`, `order_status_url`, `item_count`, `customer.first_name`, `shipping_address.*`, `delivery_agreements.delivery_method_type`, `fulfillment.tracking_company`, `.tracking_numbers`, `.tracking_urls`, `.fulfillment_line_items` (`line_item.title`, `.variant.title`, `.image`, `quantity`), `.item_count`. Het testscript vond geen naam buiten deze lijst en de eigen `assign`s.

## Feiten (00_Brand_Core/Feiten & Actuele Staat.md)
URL's higrip.nl, /pages/verzendbeleid, /pages/retourbeleid (Webshop, Verzending en retour). info@ en Instagram: [CHECK], uit de goedgekeurde referentie.

## Dronken-oma-test
Ronde 1: "In dit pakket zitten 1 van de 3 artikelen" (grammatica, nu enkelvoud/meervoud in `deel_melding`); intro zonder voornaam begon met kleine letter (nu `aanhef()` met hoofdletter-tak). Ronde 2: geen punt onder 4.

| Punt | A | B | C |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 |
| 2 Actie (één CTA) | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 4 |
| 8 Psychologie | 4 | 5 | 4 |
| **Totaal** | **37** | **38** | **36** |

Feiten 4: contact niet in Feiten. Design 4: logo-CDN 404, geen clienttests. C tekst 4: de lijstvorm leest zakelijker dan de rest van de familie.

## Aanbeveling
**B.** De vraag na "verzonden" is "waar is het nu"; B zet het antwoord (code + knop) in het eerste scherm. A is de veilige terugval.

## Getest
| Test | Uitkomst |
|---|---|
| `check.py` bron A/B/C en 12 renders (4 cases) | 0 fouten, geen Liquid-resten |
| CTA HTML + VML per case naar de verwachte URL (tracking of bestelpagina) | OK in 12 van 12 |
| Links higrip.nl, verzendbeleid, retourbeleid, Instagram | 200 |
| Screenshots 390 + 800 px (3 cases), 390 + 1280 px licht systeemthema, zelf bekeken | geen overlap of afsnijding; mail blijft #0A0A0A |

## Niet getest
Gmail, Outlook (VML), Apple Mail; render in Shopify zelf (filters nagebootst in `render.py`); logo (CDN 404, zie orderbevestiging CHECK 1); gemengde zending afhalen + verzenden.

## Toets fase 2a (ronde 3, 24-11, kaart t_601693bd)
Onafhankelijk opnieuw gedraaid met de gedeelde scripts, niet alleen het groepsscript in `verzending_extra.py`.

| Versie | Onderwerp (tekens) | Preheader (tekens, langste tak) |
|---|---|---|
| A | 28 | 52 |
| B | 38 | 72 |
| C | 26 | 49 |

| Test | Uitkomst |
|---|---|
| `py -3.12 bouw.py verzendbevestiging` | 0 fouten |
| `py -3.12 render.py verzendbevestiging` | exit 0, 12 renders, 18 screenshots 390/800, scrollWidth OK |
| `py -3.12 test_links_darkmode.py verzendbevestiging` | eerst FOUT (testdata miste de haken: CTA per case, eigen assigns, nep-tracking-URL's); haken toegevoegd in `testdata/verzendbevestiging.py`, daarna OK |
| Screenshots zelf bekeken (vision) | B tracking 390, C deelzending 390, overzicht 390 en 800: geen afsnijding, overlap of Liquid-resten; tekst nagelezen uit de gerenderde HTML |

Scores ronde 3: ongewijzigd (A 37, B 38, C 36). Inhoud niet aangepast.

## [CHECK]-punten
1. Gebruikt HÏ Grip Sendcloud (of een andere verzendtool) die zelf verzendmails stuurt? Dan dubbele mail voorkomen.
2. "Komt er een trackingnummer bij, dan mailen we je die": klopt alleen als de Shopify-melding Verzendupdate aan staat.
3. Logo-URL op de Shopify-CDN geeft 404 (orderbevestiging CHECK 1).
4. `info@higrip.nl` en Instagram staan niet in Feiten.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_verzendbevestiging.py` en de gedeelde laag `_build/verzending_v2.py` (bouwbasis V2, `_build/README.md` sectie V2). Uitgangsversie: **B** (aanbevolen, 38/40). A, B en C zijn niet aangeraakt.
- Onderwerp: "Verzonden: zo volg je bestelling {{ name }}" (38 tekens). Preheader: die van B (72 tekens).
- Opbouw: logo, kop "JE PAKKET IS ONDERWEG." met intro, statusbalk, knop "Volg je pakket" (zonder tracking-URL "Bekijk je bestelling"), paneel met code, vervoerder, adres en bestelling als live tekst, paneel "In dit pakket", notitie van Lars Cretz, USP-strip, footer.
- Geen foto: het doel is de code, niet sfeer (briefing V2 punt 2). Variabelen gelijk aan A/B/C, PRELUDE van V1 hergebruikt.
- Deze mail maakt ook de groepsbeelden `knop-volgen` en `status` (verzonden) die verzendupdate en bezorging-mislukt hergebruiken.

### Dronken-oma-test V2
| Punt | B | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | "Je pakket is onderweg." + statusbalk Bevestigd / Verzonden / Bezorgd bovenaan |
| 2 Actie | 5 | 5 | Eén knop: met tracking-URL "Volg je pakket", anders "Bekijk je bestelling" (render: 2x als href per tak) |
| 3 Doel = trigger | 5 | 5 | Geen promo en geen foto: de klant wil zijn code |
| 4 Logica | 5 | 5 | 4 takken: tracking, geen tracking, deelzending 2 pakketten, nummer zonder URL |
| 5 Feiten | 4 | 4 | Alleen de drie USP-feiten; bezorgtermijn niet genoemd (staat niet in Feiten) |
| 6 Design | 4 | 4 | Geen overloop op 390/800, maar nieuwe beelden nog niet geüpload en geen clienttest |
| 7 Tekst | 5 | 5 | check.py: geen gedachtestreepje, pijl of vulwoord; alt dekt elk tekstbeeld |
| 8 Psychologie | 5 | 5 | Controle: code, vervoerder en adres in één paneel |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. Uploaden naar Shopify Files (mens) onder exact deze naam vóór gebruik.
2. Sendcloud of Shopify als afzender van de verzendmail: ongewijzigd, zie [CHECK]-punten hierboven.

### Uploadlijst V2 (`verzendbevestiging/assets/`)
`higrip-verzendbevestiging-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-knop-volgen.jpg`, `-notitie.jpg`, `-voet.jpg` (6). Gedeeld en al in Shopify Bestanden: `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Feiten
1 werkdag verzonden, 30 dagen retour, info@higrip.nl (bron: `00_Brand_Core/Feiten & Actuele Staat.md`, Verzending en retour; dezelfde USP-strip als verlaten-checkout V2).

### Getest V2 (26-11-2026)
| Test | Uitkomst |
|---|---|
| `beelden_v2.py`, `bouw_v2.py`, `check.py` op `V2.html` | 6 beelden, exit 0, 0 fouten |
| `render_v2.py` (4 cases) + check op elke render | 0 fouten; ZICHTBAAR, NIET_IN_BEELD en NOOIT per tak (testdata, blok V2), CTA als href, geen Liquid-resten |
| Screenshots `screenshots/V2--<case>--390.png` en `--800.png` (6 stuks) | zelf bekeken met vision; scrollWidth 390 en 800 gemeten, geen overloop |
| `maak_preview.py` | `_PREVIEW.html` bijgewerkt, V2 staat vooraan |

Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, weergave met afbeeldingen uit, renderen in Shopify of Sendcloud. Niets geüpload, in Shopify of Sendcloud gezet of opgeslagen.

> Map: [[06 Website Agent — Index]]
