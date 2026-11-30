---
type: rapport
mail: verzendupdate
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport verzendupdate

## Trigger en doel
- Trigger: trackinggegevens van een bestaande fulfillment wijzigen (Shopify Shipping update).
- Doel: nieuwe gegevens doorgeven zonder dat het als nieuwe zending of als probleem voelt.
- Systeem: Shopify-klantmelding Shipping update. Geen Sendcloud-tegenhanger.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/verzendupdate.py`), `screenshots/` (30). Componenten uit `_build/verzending_extra.py`. Testdata `_build/testdata/verzendupdate.py` (dummy).

| Versie | Onderwerp | Principe |
|---|---|---|
| A veilig | Update voor bestelling {{ name }} | Statusbalk blijft op "Verzonden": er is niets aan de status veranderd |
| B psychologisch | Je pakket heeft een nieuwe trackingcode | **Geruststellen vóór informeren**: "Niets aan de hand. Je pakket is gewoon onderweg." staat boven de code |
| C gedurfd | Nieuwe trackingcode voor {{ name }} | Alleen het nieuws: geen statusbalk, geen inhoudskaart, inhoud als één regel |

## Takken (cases)
`nieuwe-code` (1 nummer + URL), `twee-pakketten` (DHL, 2 nummers, deelzending, BE, geen voornaam), `geen-url` (nummer zonder URL en zonder vervoerder: knop naar `order_status_url`).

## Variabelen
Gelijk aan verzendbevestiging (bron V, Fulfillment properties). Geen onbekende namen.

## Dronken-oma-test
Ronde 1: in B stond 65 px leegte tussen geruststelling en code (kaart dichterbij gezet). Ronde 2: geen punt onder 4.

| Punt | A | B | C |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 |
| 2 Actie | 5 | 5 | 5 |
| 3 Doel = trigger | 4 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 |
| 7 Tekst | 4 | 5 | 5 |
| 8 Psychologie | 4 | 5 | 4 |
| **Totaal** | **35** | **38** | **37** |

A doel 4: met statusbalk en inhoudskaart lijkt A sterk op de verzendbevestiging; de klant kan denken dat er een tweede pakket komt.

## Aanbeveling
**B.** De grootste kans bij deze mail is de gedachte "is er iets mis?"; B haalt die als eerste weg.

## Getest
`check.py` bron en 9 renders: 0 fouten. CTA HTML + VML naar tracking-URL of bestelpagina: OK. Links 200. Screenshots 390/800 en licht 390/1280 zelf bekeken: geen breuk.

## Niet getest
Gmail, Outlook, Apple Mail; render in Shopify; logo (CDN 404). Of Shopify bij een update de oude of de nieuwe `tracking_numbers` meegeeft is niet in Shopify zelf gecontroleerd (doc zegt: actuele gegevens).

## Toets fase 2a (ronde 3, 24-11, kaart t_601693bd)
| Versie | Onderwerp (tekens) | Preheader (tekens, langste tak) |
|---|---|---|
| A | 28 | 78 |
| B | 39 | 77 |
| C | 30 | 42 |

| Test | Uitkomst |
|---|---|
| `bouw.py verzendupdate` | 0 fouten |
| `render.py verzendupdate` | exit 0, 9 renders, 18 screenshots 390/800 |
| `test_links_darkmode.py verzendupdate` | eerst FOUT (haken ontbraken in testdata), na toevoegen OK: CTA HTML + VML per case, links 200, donker blijft #0A0A0A in licht systeemthema |
| Vision | B nieuwe-code 390 en overzicht geen-url 800: geen layoutfout; tekst nagelezen uit gerenderde HTML |

| Punt | A r2 | A r3 | B r2 | B r3 | C r2 | C r3 |
|---|---|---|---|---|---|---|
| Totaal | 35 | 35 | 38 | 38 | 37 | 37 |

Ronde 3 geen inhoudswijziging. Shopify geeft het oude trackingnummer niet mee; de mail noemt dus alleen de nieuwe code (bewust).

## [CHECK]-punten
1. Of de Shopify-melding Verzendupdate aan staat en of een verzendtool (Sendcloud?) zelf al een update stuurt.
2. Logo-URL CDN 404; `info@higrip.nl` en Instagram niet in Feiten.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_verzendupdate.py` (bouwbasis V2). Uitgangsversie: **B** (aanbevolen, 38/40). A, B en C zijn niet aangeraakt.
- Onderwerp: "Je pakket heeft een nieuwe trackingcode" (39 tekens). Preheader: die van B (77 tekens).
- Opbouw: logo, kop "ZELFDE PAKKET, NIEUWE CODE." met intro, statusbalk verzonden (groepsbeeld), knop "Volg je pakket" of "Bekijk je bestelling", paneel met de nieuwe code groot, adres en bestelling, paneel "In dit pakket", notitie (twee codes of iets klopt niet: mail info@higrip.nl), USP-strip, footer.
- Geen foto en geen promo. Variabelen gelijk aan A/B/C, PRELUDE van V1 hergebruikt.

### Dronken-oma-test V2
| Punt | B | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | "ZELFDE PAKKET, NIEUWE CODE." en "Niets aan de hand" in het eerste scherm |
| 2 Actie | 5 | 5 | Eén knop, tak gelijk aan de verzendbevestiging (render: href per tak) |
| 3 Doel = trigger | 5 | 5 | Alleen de nieuwe code, groot; NOOIT-test op promo 0 treffers |
| 4 Logica | 5 | 5 | 3 takken: nieuwe code, twee pakketten (twee codes), geen URL |
| 5 Feiten | 4 | 4 | Alleen de drie USP-feiten |
| 6 Design | 4 | 4 | Geen overloop, lange codes passen op 390; beelden nog niet geüpload, geen clienttest |
| 7 Tekst | 5 | 5 | check.py 0 fouten; alt volledig |
| 8 Psychologie | 5 | 5 | Eerst geruststellen, dan pas de code |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. Uploaden naar Shopify Files (mens). Groepsbeelden `higrip-verzendbevestiging-status.jpg` en `-knop-volgen.jpg` komen uit de verzendbevestiging.
2. Trigger (Shopify "verzendupdate" of Sendcloud): ongewijzigd, zie [CHECK]-punten hierboven.

### Uploadlijst V2 (`verzendupdate/assets/`)
`higrip-verzendupdate-titel.jpg`, `-intro.jpg`, `-notitie.jpg`, `-voet.jpg` (4) + de 2 groepsbeelden van de verzendbevestiging. Gedeeld en al in Shopify Bestanden: `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Feiten
1 werkdag verzonden, 30 dagen retour, info@higrip.nl (bron: `00_Brand_Core/Feiten & Actuele Staat.md`, Verzending en retour; dezelfde USP-strip als verlaten-checkout V2).

### Getest V2 (26-11-2026)
| Test | Uitkomst |
|---|---|
| `beelden_v2.py`, `bouw_v2.py`, `check.py` op `V2.html` | 4 beelden, exit 0, 0 fouten |
| `render_v2.py` (3 cases) + check op elke render | 0 fouten; ZICHTBAAR, NIET_IN_BEELD en NOOIT per tak (testdata, blok V2), CTA als href, geen Liquid-resten |
| Screenshots `screenshots/V2--<case>--390.png` en `--800.png` (6 stuks) | zelf bekeken met vision; scrollWidth 390 en 800 gemeten, geen overloop |
| `maak_preview.py` | `_PREVIEW.html` bijgewerkt, V2 staat vooraan |

Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, weergave met afbeeldingen uit, renderen in Shopify of Sendcloud. Niets geüpload, in Shopify of Sendcloud gezet of opgeslagen.

## V3 (26-11-2026)
V3: `FINAL.html` = A + footer V3 (`_build/footer_v3.py`, referentie `_referentie/footer-lars-2026-11-25.png`); verder niets veranderd (`bouw_final.py` bouwt A eerst byte-gelijk na). check.py 0 fouten; `render_final.py` 3 cases, 0 nieuwe fouten tegenover A, CTA als href, footerregels en Volt-Ï zichtbaar; screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink] (Shopify-transactiemail, geen gedocumenteerde afmeldvariabele). Uploaden (mens): `_build/footer_v3_assets/higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`. [CHECK] Het kop-logo van A (`higrip-orderbev-logo-wit.png`) geeft 404 op de CDN; in de screenshot staat het geüploade `higrip-orderbev-logo.jpg`. In Shopify kapot tot upload of keuze voor het jpg-logo [BESLISSING LARS]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
