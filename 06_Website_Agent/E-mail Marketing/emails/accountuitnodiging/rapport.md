---
type: rapport
mail: accountuitnodiging
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport accountuitnodiging

## Trigger en doel
- Trigger: een medewerker maakt een klantaccount aan en stuurt de uitnodiging (Shopify Admin > Klanten > klant > Accountuitnodiging versturen).
- Doel: klant activeert zijn account met één knop.
- Systeem: Shopify-klantmelding Customer account invite (Instellingen > Meldingen > Klantmeldingen). Alleen bij klassieke klantaccounts, zie CHECK 1.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/accountuitnodiging.py`, niet met de hand wijzigen), `screenshots/` (18 beelden). Testdata: `_build/testdata/accountuitnodiging.py` (verzonnen dummy, voorbeeld-URL). Extra component en test: `_build/account_extra.py` (gedeelde basis niet gewijzigd).

| Versie | Onderwerp (tekens) | Preheader (tekens) |
|---|---|---|
| A veilig | Je HÏ Grip-account staat klaar (30) | Kies een wachtwoord en je bent binnen. (38) |
| B psychologisch | Je account staat klaar, nog één stap (36) | Wij maakten je account al aan. Kies een wachtwoord en je bent binnen. (69) |
| C gedurfd | Uitnodiging: activeer je HÏ Grip-account (40) | Je account op higrip.nl staat klaar. Kies een wachtwoord en je bent binnen. (75) |

- A: inhoud en volgorde van de Shopify-standaard (wat er is, knop, weigeren) in de stijl van de referentie.
- B, principe **inspanningsheuristiek**: de stap klein maken. Een tijdlijn toont dat de eerste stap al gedaan is en dat de klant er nog maar één zet.
- C: ander skelet. Topbalk, links uitgelijnd, wit uitnodigingsticket als enige lichtvlak met zwarte knop, "wat je krijgt" in twee kolommen.
- Alle versies: link onder de knop als terugval ("Werkt de knop niet?"), breekt af op 375 px.

## Variabelen en bron
Bron L: https://shopify.dev/docs/api/liquid/objects/customer. Bron V: https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables.
| Variabele | Bron |
|---|---|
| `customer.first_name` | L en V |
| `customer.account_activation_url` | L [CHECK: niet in V, alleen klassieke accounts] |

`account_extra.py` lijst per versie alle gebruikte namen en velden; er zit niets buiten deze tabel en de eigen `voornaam`.

## Feiten (bron: 00_Brand_Core/Feiten & Actuele Staat.md)
| Feit in de mail | Sectie |
|---|---|
| https://www.higrip.nl, /pages/verzendbeleid, /pages/retourbeleid (footer) | Webshop, Verzending en retour |
| info@higrip.nl, Instagram | [CHECK] niet in Feiten, uit de goedgekeurde referentie |

Geen getallen of beloftes in de mail zelf.

## Dronken-oma-test
Ronde 1: geen punt onder 4. Geen tweede ronde nodig.

| Punt | A r1 | B r1 | C r1 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 5 |
| 8 Psychologie | 4 | 5 | 4 |
| **Totaal** | **37** | **38** | **36** |

Feiten 4: contact en Instagram staan niet in Feiten. Design 4: logo-URL geeft 404, geen clienttests. C herkenning 4: "Voor Voorbeeld" en de topbalk staan klein; de kop staat pas in het ticket.

## Aanbeveling
**B.** De mail zegt dat het meeste al gedaan is, waardoor de ene klik klein voelt. A is de veilige terugval.

## [CHECK]-punten
1. **Accountvariant.** `higrip.nl/account` stuurt op 24-11-2026 door naar de nieuwe Shopify-klantaccounts (inloggen met code). Daarbij verstuurt Shopify deze mail niet. Eerst bevestigen of klassieke accounts nog aanstaan; anders is deze mail niet nodig.
2. Logo-URL op de Shopify-CDN geeft 404 (zie rapport orderbevestiging, CHECK 1).
3. `info@higrip.nl` en Instagram bevestigen of opnemen in Feiten.
4. De tekst "weiger de uitnodiging" gaat uit van de knop Decline op de Shopify-activatiepagina; de Nederlandse tekst daarvan op higrip.nl is niet gecontroleerd.

## Getest
| Test | Hoe | Uitkomst |
|---|---|---|
| Mechanische check bron A/B/C | `check.py` (via `bouw.py`) | 0 fouten |
| Renders | `render.py`, 9 renders (3 versies x cases met naam, zonder naam, naam alleen spatie) | geen Liquid-resten; nooit "Hoi ," |
| CTA | `account_extra.py`: precies één HTML-knop en één VML-knop, beide naar `account_activation_url` | OK in 9 renders |
| Links | GET op footerlinks | 200 (logo 404, CHECK 2) |
| Variabelen | lijst gebruikte namen en velden tegen tabel | geen onbekende |
| Visueel | 390 en 800 px donker, 390 en 1280 px licht systeemthema, zelf bekeken met vision; 375 px geen element buiten beeld | geen breuk of horizontale scroll |
| Tekst | `check.py`: geen gedachtestreepjes, pijltjes of u-vorm | OK |

## Niet getest
- Clienttests Gmail, Outlook (VML-knop), Apple Mail, iOS Mail: **niet gedaan**.
- Render in Shopify zelf en een echte activatielink: niet gedaan; niets geplakt, opgeslagen of verstuurd.
- Logo: renders gebruiken een lokale kopie.

## V2 (26-11-2026)
Bestand: `V2.html`, bouw `_build/mails/v2_accountuitnodiging.py` (+ `_build/account_v2_extra.py`). Uitgangsversie **B** (aanbeveling hierboven). Doel: activeren; geen foto, geen promo, één knop.
Onderwerp "Je account staat klaar, nog één stap" (36 tekens). Preheader 69 tekens.

**Verbeteringen ten opzichte van B**
1. De tijdlijn is de familie-statusbalk geworden (Aangemaakt · Wachtwoord · Binnen, eerste stap met Volt-vinkje): de inspanningsheuristiek is in één oogopslag te zien.
2. Knop direct onder de uitleg, met de weigertekst en de reservelink (live tekst, breekt netjes af op 390 px) eronder: de hiërarchie is knop eerst, uitzondering daarna.
3. Persoonlijke notitie van Lars Cretz en de familiefooter in plaats van de losse vragenregel.

**Score V2 (ronde 1):** Herkenning 5, Actie 5, Doel 5, Logica 5, Feiten 4, Design 4, Tekst 5, Psychologie 5. **Totaal 38/40** (B: 38). Feiten 4: info@higrip.nl niet in Feiten. Design 4: geen clienttest.

**Gecontroleerd:** check.py 0 fouten; `render_v2.py` cases met-naam, geen-naam (first_name nil) en naam-spatie: 0 fouten, activatielink 2x als href (knop en reservelink), geen "Hoi" zonder naam, geen korting/%/shop. Browsermeting 390 px: reservelink binnen 24 tot 366 px, geen horizontale scroll. Screenshots `screenshots/V2--met-naam--390/800.png` en `V2--geen-naam--390/800.png` zelf bekeken.

**[CHECK]**
- Accountvariant: bij de nieuwe klantaccounts verstuurt Shopify deze mail niet.
- Tekst van de weigerknop op de activatiepagina ("Decline") op higrip.nl niet gecontroleerd.
- info@higrip.nl staat niet in Feiten.

**Uploaden naar Shopify Files (mens):** higrip-accountuitnodiging-titel.jpg, -status.jpg, -intro.jpg, -knop.jpg, -weigeren.jpg, -fallback.jpg, -notitie.jpg, -voet.jpg (8 bestanden, `assets/`).
**Niet getest:** Gmail, Outlook, Apple Mail, iOS Mail; echte activatielink in Shopify. Niets geplakt, opgeslagen of verstuurd.

## V3 (26-11-2026)
V3: `FINAL.html` = V2 + footer V3 (`_build/footer_v3.py`, referentie `_referentie/footer-lars-2026-11-25.png`); verder niets veranderd (`bouw_final.py` bouwt V2 eerst byte-gelijk na). check.py 0 fouten; `render_final.py` 3 cases, 0 nieuwe fouten tegenover V2, CTA als href, footerregels en Volt-Ï zichtbaar; screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink] (Shopify-transactiemail, geen gedocumenteerde afmeldvariabele). Uploaden (mens): `_build/footer_v3_assets/higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`. Lage prioriteit (wordt bijna nooit verstuurd). Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
