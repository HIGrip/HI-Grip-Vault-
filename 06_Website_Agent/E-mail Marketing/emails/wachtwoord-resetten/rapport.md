---
type: rapport
mail: wachtwoord-resetten
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport wachtwoord-resetten

## Trigger en doel
- Trigger: klant vraagt een nieuw wachtwoord aan (Wachtwoord vergeten op de inlogpagina).
- Doel: klant zet in één klik een nieuw wachtwoord. Geen promo, één CTA.
- Systeem: Shopify-klantmelding Customer account password reset. Alleen klassieke klantaccounts, zie CHECK 1.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/wachtwoord-resetten.py`), `screenshots/` (18 beelden). Testdata: `_build/testdata/wachtwoord-resetten.py` (dummy, voorbeeld-URL). Extra component en test: `_build/account_extra.py`.

| Versie | Onderwerp (tekens) | Preheader (tekens) |
|---|---|---|
| A veilig | Kies een nieuw wachtwoord (25) | Je vroeg om een nieuw wachtwoord. Met de knop kies je er een. (61) |
| B psychologisch | Nieuw wachtwoord aangevraagd (28) | Was jij dit niet? Dan verandert er niets. Was jij het wel? Gebruik de knop. (75) |
| C gedurfd | Wachtwoord vergeten? Kies een nieuw (35) | Vroeg jij dit aan? Kies een nieuw wachtwoord. Niet jij? Dan hoef je niets te doen. (82) |

- A: Shopify-standaard (aanvraag, knop, negeren als jij het niet was).
- B, principe **geruststelling en controle**: wie de mail niet verwacht schrikt; een kaart "Was jij dit niet?" zegt meteen dat zonder klik niets verandert.
- C: keuze in twee kaarten, links uitgelijnd: "Jij vroeg dit aan" (met knop) en "Jij vroeg dit niet aan" (niets doen).
- Alle versies: geen productlinks, geen tagline in de footer, geen getallen. De geldigheidsduur van de link wordt niet genoemd (staat niet in de bronnen).

## Variabelen en bron
Bron L: https://shopify.dev/docs/api/liquid/objects/customer. Bron V: https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables.
| Variabele | Bron |
|---|---|
| `customer.first_name` | L en V |
| `customer.reset_password_url` | L [CHECK: niet in V, alleen klassieke accounts] |

## Feiten
Geen feiten in de mail behalve footerlinks (Webshop, Verzending en retour) en info@higrip.nl [CHECK, niet in Feiten].

## Dronken-oma-test
Ronde 1 vond in B: zonder voornaam begon de eerste zin met een kleine letter ("kies hieronder..."). Nu: "Kies hieronder..." zonder naam, "Hoi Sanne, kies hieronder..." met naam. Ronde 2: geen punt onder 4.

| Punt | A r1 | B r1 | B r2 | C r1 |
|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 |
| 3 Doel = trigger (geen promo) | 5 | 5 | 5 | 5 |
| 4 Logica | 5 | 4 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 |
| 7 Tekst | 5 | 3 | 5 | 5 |
| 8 Psychologie | 4 | 5 | 5 | 5 |
| **Totaal** | **37** | 35 | **38** | **37** |

C herkenning 4: de kop "Wachtwoord vergeten" gaat ervan uit dat de klant iets vergat; wie niets aanvroeg leest eerst iets dat niet klopt.

## Aanbeveling
**B.** De knop staat direct onder de kop en de schrik bij een onverwachte mail wordt in één kaart weggenomen. C is even veilig maar vraagt meer lezen.

## [CHECK]-punten
1. **Accountvariant.** `higrip.nl/account` stuurt op 24-11-2026 door naar de nieuwe Shopify-klantaccounts (inloggen met code, geen wachtwoord). Dan verstuurt Shopify deze mail niet. Eerst bevestigen welke variant aanstaat.
2. Geldigheid van de resetlink: niet in de bronnen, bewust niet genoemd.
3. Logo-URL 404, info@ niet in Feiten (zie orderbevestiging).

## Getest
| Test | Hoe | Uitkomst |
|---|---|---|
| Check bron | `check.py` | 0 fouten |
| Renders | 6 renders (met naam, geen naam) | geen Liquid-resten, hoofdletter goed na ronde 2 |
| CTA | precies één HTML- en één VML-knop naar `reset_password_url` | OK |
| Geen promo | `account_extra.py` zoekt in zichtbare tekst en links op products/collections/korting/actie/shop nu/3500+ | niets gevonden |
| Visueel | 390/800 donker, 390/1280 licht, zelf bekeken met vision; 375 px | geen breuk of scroll |

## Niet getest
- Clienttests Gmail, Outlook, Apple Mail, iOS Mail: **niet gedaan**.
- Render in Shopify en een echte resetlink: niet gedaan; niets geplakt of verstuurd.

## V2 (26-11-2026)
Bestand: `V2.html`, bouw `_build/mails/v2_wachtwoord-resetten.py` (+ `_build/account_v2_extra.py`). Uitgangsversie **B** (aanbeveling hierboven). Doel: veilig een nieuw wachtwoord kiezen. **Strak:** geen foto, geen promo, geen USP-strip, geen persoonlijke notitie, geen shop- of Instagramlink, één knop.
Onderwerp "Nieuw wachtwoord aangevraagd" (28 tekens). Preheader 75 tekens.

**Verbeteringen ten opzichte van B**
1. Kop, aanhef en knop staan in het eerste scherm; de familie-uitstraling (donkere basis, titel met Volt-punt) maakt de mail herkenbaar als echte HÏ Grip-mail, wat bij een beveiligingsmail vertrouwen geeft.
2. "Was jij dit niet?" staat in een rustig omlijnd kader met Volt-vinkje, zonder gevuld vlak: geruststelling zonder alarm.
3. Strakke footer: alleen info@higrip.nl en higrip.nl plus de voet; de winkellinks van de familiefooter zijn bewust weggelaten.

**Score V2 (ronde 1):** Herkenning 5, Actie 5, Doel 5, Logica 5, Feiten 4, Design 4, Tekst 5, Psychologie 5. **Totaal 38/40** (B r2: 38). Feiten 4: geldigheid van de link staat niet in de bronnen en wordt niet genoemd. Design 4: geen clienttest.

**Gecontroleerd:** check.py 0 fouten; `render_v2.py` cases met-naam en geen-naam: 0 fouten, resetlink 2x als href, geen "Hoi" zonder naam, en geen van de verboden woorden (korting, %, shop, collectie, Instagram, gratis, retour, verzend, 3500, gripsok, uur, minuten) in live tekst of alt. Browsermeting 390 px: reservelink binnen 20 tot 370 px, geen horizontale scroll. Screenshots `screenshots/V2--met-naam--390/800.png` en `V2--geen-naam--390/800.png` zelf bekeken: geen promo zichtbaar.

**[CHECK]**
- Accountvariant: bij de nieuwe klantaccounts (inloggen met code) verstuurt Shopify deze mail niet.
- Geldigheid van de resetlink niet bekend, dus niet genoemd.

**Uploaden naar Shopify Files (mens):** higrip-wachtwoord-resetten-titel.jpg, -knop.jpg, -kader.jpg, -fallback.jpg, -voet.jpg (5 bestanden, `assets/`).
**Niet getest:** Gmail, Outlook, Apple Mail, iOS Mail; echte resetlink in Shopify. Niets geplakt, opgeslagen of verstuurd.

## V3 (26-11-2026)
V3: `FINAL.html` = V2 + footer V3 (`_build/footer_v3.py`, referentie `_referentie/footer-lars-2026-11-25.png`); verder niets veranderd (`bouw_final.py` bouwt V2 eerst byte-gelijk na). check.py 0 fouten; `render_final.py` 2 cases, 0 nieuwe fouten tegenover V2, CTA als href, footerregels en Volt-Ï zichtbaar; screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink] (Shopify-transactiemail, geen gedocumenteerde afmeldvariabele). Uploaden (mens): `_build/footer_v3_assets/higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`. De V2-footer liet Instagram hier bewust weg; de footer V3 staat op verzoek van Lars in ALLE mails, dus ook hier de drie iconen. De NOOIT-test 'instagram' geldt nu voor de inhoud buiten de footer. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
