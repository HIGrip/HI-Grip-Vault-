---
type: rapport
mail: bezorgd
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport bezorgd

## Trigger en doel
- Trigger: vervoerder meldt bezorgd (Shopify Delivered).
- Doel: bevestigen dat het pakket er is; hulp als het er niet is of de maat niet past.
- Systeem: Shopify-klantmelding Delivered. Zelfde vervoerder-voorwaarde als Onderweg [CHECK].

## Bestanden
`A.html`, `B.html`, `C.html` (`_build/mails/bezorgd.py`), `screenshots/` (30). Testdata `_build/testdata/bezorgd.py` (dummy).

| Versie | Onderwerp | Principe |
|---|---|---|
| A veilig | Bestelling {{ name }} is bezorgd | Statusbalk compleet, inhoud, zoekhulp, knop |
| B psychologisch | Ze zijn er: bestelling {{ name }} | **Moment van uitpakken + zorgen wegnemen**: na "ze zijn er" direct de twee vragen "niet gevonden?" en "maat niet goed?" |
| C gedurfd | Bezorgd: {{ name }} | Kop "Bezorgd." links, geen statusbalk, tekst i.p.v. kaarten |

Knop is overal "Bekijk je bestelling" naar `order_status_url` (het pakket is er; volgen is niet meer de taak). Geen verkoop of reviewvraag: dat hoort bij een aparte flow en de klant moet eerst ervaren.

## Takken (cases)
`bezorgd`, `deelzending-geen-naam` (deelmelding zichtbaar, BE), `geen-tracking` (zoekhulp zonder verwijzing naar de vervoerder).

## Feiten
30 dagen retour en /pages/retourbeleid (Feiten, Verzending en retour). Eerste versie zei "ruilen of terugsturen"; ruilen staat niet in Feiten, dus nu alleen "terugsturen".

## Dronken-oma-test
Ronde 1: "ruilen" verwijderd (niet in Feiten). Ronde 2: geen punt onder 4.

| Punt | A | B | C |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 |
| 2 Actie | 4 | 4 | 4 |
| 3 Doel = trigger | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 4 |
| 8 Psychologie | 4 | 5 | 4 |
| **Totaal** | **36** | **37** | **35** |

Actie 4: na bezorging is er geen echte hoofdactie; de knop is een vangnet. C tekst 4: zoekhulp en retour staan als twee losse alinea's vóór de knop.

## Aanbeveling
**B.** Beantwoordt de twee zorgen van dit moment in volgorde; A is de terugval met statusbalk.

## Getest
`check.py` bron en 9 renders: 0 fouten. CTA HTML + VML naar `order_status_url`: OK. Links higrip.nl, retourbeleid, verzendbeleid, Instagram 200. Screenshots 390/800 en licht 390/1280 zelf bekeken.

## Niet getest
Gmail, Outlook, Apple Mail; render in Shopify; logo (CDN 404); of de vervoerder "bezorgd" doorgeeft.

## Toets fase 2a (ronde 3, 24-11, kaart t_601693bd)
Gevonden en hersteld in B: elke vraag stond dubbel ("Pakket niet gevonden?" als label en "Niet gevonden?" als eerste woorden van de tekst, idem "Maat niet goed?" / "Past de maat niet?"). In B begint de tekst nu direct met het antwoord. A en C hebben geen label en houden de vraag in de zin.

| Versie | Onderwerp (tekens) | Preheader (tekens, langste tak) |
|---|---|---|
| A | 27 | 62 |
| B | 28 | 85 |
| C | 14 | 60 |

| Test | Uitkomst |
|---|---|
| `bouw.py bezorgd` | 0 fouten |
| `render.py bezorgd` | exit 0, 9 renders, 18 screenshots 390/800 |
| `test_links_darkmode.py bezorgd` | na toevoegen van de testdata-haken OK |
| `verzending_extra.py bezorgd` (groepstest) | OK |
| Vision | B bezorgd 390, overzicht geen-tracking 800: geen layoutfout, A/B/C duidelijk verschillend |

| Punt | A r2 | A r3 | B r2 | B r3 | C r2 | C r3 |
|---|---|---|---|---|---|---|
| 7 Tekst | 5 | 5 | 5 | 5 | 4 | 4 |
| Totaal | 36 | 36 | 37 | 37 | 35 | 35 |

## [CHECK]-punten
1. Geeft de vervoerder "bezorgd" door aan Shopify? Zo niet, dan wordt deze mail nooit verstuurd.
2. Reviewvraag of vervolgmail na bezorging bewust weggelaten; hoort in een aparte flow (buiten scope).
3. Logo CDN 404; `info@higrip.nl` en Instagram niet in Feiten.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_bezorgd.py` (bouwbasis V2). Uitgangsversie: **B** (aanbevolen, 37/40). A, B en C zijn niet aangeraakt.
- Onderwerp: "Ze zijn er: bestelling {{ name }}" (28 tekens). Preheader: die van B (85 tekens).
- Opbouw: logo, foto (552x300, afgeronde hoeken), kop "ZE ZIJN ER." met intro "Je pakket is bezorgd. Trek ze aan, je volgende training wacht.", statusbalk Bevestigd / Verzonden / Bezorgd (alle drie gedaan), knop "Bekijk je bestelling", paneel "In je pakket" met de artikelen, notitie (pakket niet gevonden), retourregel (30 dagen, link naar `/pages/retourbeleid`), USP-strip, footer.
- **Foto:** `HiGripMedia/Content - HÏ Grip/Campagnes _ Events/FOTO'S TVB OPEN 2026/20260719-KC8A0031.jpg`: rijen verpakte witte HÏ Grip-gripsokken op zwart. Eigen beeld, geen persoon, dus geen toestemmingsvraag. Gekozen uit 12 kandidaten (productfoto's 1.0 en 2.0, TVB Open 2026, WK 2026): de 2.0-productfoto's zijn verticaal en verliezen te veel in een liggende uitsnede, de atleetfoto's van de TVB Open tonen herkenbare gezichten ([CHECK: toestemming beeld] nodig). Deze foto past de donkere stijl en het moment "pakket open".
- Geen korting en geen verkoop. Variabelen gelijk aan A/B/C, PRELUDE van V1 hergebruikt.

### Dronken-oma-test V2
| Punt | B | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Foto + "ZE ZIJN ER." + statusbalk met drie vinkjes |
| 2 Actie | 4 | 4 | Knop "Bekijk je bestelling" (render: 2x als href); de retourregel is een tweede link, daarom blijft 4 |
| 3 Doel = trigger | 5 | 5 | Blij maken, geen verkoop (NOOIT-test op korting, "shop nu", "bestel opnieuw" 0 treffers) |
| 4 Logica | 5 | 5 | 3 takken: bezorgd, deelzending zonder naam, geen tracking |
| 5 Feiten | 4 | 4 | 30 dagen retour, info@higrip.nl |
| 6 Design | 4 | 4 | Foto scherp, afgeronde hoeken, sluit aan op de panelen (vision op 800); beelden nog niet geüpload, geen clienttest |
| 7 Tekst | 5 | 5 | check.py 0 fouten; alt volledig, ook van de foto |
| 8 Psychologie | 5 | 5 | Moment van uitpakken in beeld, daarna de twee zorgen: niet gevonden en maat |
| **Totaal** | **37** | **37** | |

Eerlijk: de score blijft 37. De winst zit in beeld en energie; punt 2 blijft 4 door de retourlink en punt 6 blijft 4 tot upload en clienttest.

### [CHECK]-punten V2
1. Wil Team HÏ Grip liever een atleet in beeld: dan een TVB Open-foto met [CHECK: toestemming beeld].
2. Uploaden naar Shopify Files (mens) onder exact deze naam.

### Uploadlijst V2 (`bezorgd/assets/`)
`higrip-bezorgd-foto.jpg`, `-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-notitie.jpg`, `-retour.jpg`, `-voet.jpg` (7). Gedeeld en al in Shopify Bestanden: `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Feiten
1 werkdag verzonden, 30 dagen retour, info@higrip.nl (bron: `00_Brand_Core/Feiten & Actuele Staat.md`, Verzending en retour; dezelfde USP-strip als verlaten-checkout V2).

### Getest V2 (26-11-2026)
| Test | Uitkomst |
|---|---|
| `beelden_v2.py`, `bouw_v2.py`, `check.py` op `V2.html` | 7 beelden, exit 0, 0 fouten |
| `render_v2.py` (3 cases) + check op elke render | 0 fouten; ZICHTBAAR, NIET_IN_BEELD en NOOIT per tak (testdata, blok V2), CTA als href, geen Liquid-resten |
| Screenshots `screenshots/V2--<case>--390.png` en `--800.png` (6 stuks) | zelf bekeken met vision; scrollWidth 390 en 800 gemeten, geen overloop |
| `maak_preview.py` | `_PREVIEW.html` bijgewerkt, V2 staat vooraan |

Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, weergave met afbeeldingen uit, renderen in Shopify of Sendcloud. Niets geüpload, in Shopify of Sendcloud gezet of opgeslagen.

## V3 (26-11-2026)
V3: `FINAL.html` = A + footer V3 (`_build/footer_v3.py`, referentie `_referentie/footer-lars-2026-11-25.png`); verder niets veranderd (`bouw_final.py` bouwt A eerst byte-gelijk na). check.py 0 fouten; `render_final.py` 3 cases, 0 nieuwe fouten tegenover A, CTA als href, footerregels en Volt-Ï zichtbaar; screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink] (Shopify-transactiemail, geen gedocumenteerde afmeldvariabele). Uploaden (mens): `_build/footer_v3_assets/higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`. [CHECK] Het kop-logo van A (`higrip-orderbev-logo-wit.png`) geeft 404 op de CDN; in de screenshot staat het geüploade `higrip-orderbev-logo.jpg`. In Shopify kapot tot upload of keuze voor het jpg-logo [BESLISSING LARS]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
