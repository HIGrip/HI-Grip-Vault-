---
type: rapport
mail: afhaalklaar
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport afhaalklaar

## Trigger en doel
- Trigger: medewerker markeert een afhaalorder als klaar (Shopify > Instellingen > Meldingen > Klantmeldingen > **Ready for local pickup** / Klaar voor afhalen).
- Doel: de klant weet waar, wanneer en met wat hij zijn bestelling ophaalt.
- **[CHECK] Of HÏ Grip afhalen aanbiedt staat niet in Feiten** (zelfde punt als fase 1). Deze mail is klaar voor als het aan gaat; is er geen afhaallocatie, dan is hij niet nodig.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/afhaalklaar.py`), `screenshots/` (18 beelden). Testdata: `_build/testdata/afhaalklaar.py` (verzonnen, afhaalpunt verzonnen).

| Versie | Onderwerp (tekens) | Preheader (tekens) |
|---|---|---|
| A veilig | Je bestelling {{ name }} ligt klaar (30) | Je kunt je bestelling ophalen. Neem je bestelnummer {{ name }} mee. (62) |
| B psychologisch | Je grip ligt klaar: {{ name }} (25) | Waar, wanneer en wat je meeneemt om je bestelling op te halen. (62) |
| C gedurfd | Ophalen maar: {{ name }} ligt klaar (30) | Laat je bestelnummer {{ name }} zien bij het afhaalpunt. (51) |

- A: Shopify-volgorde: kop, statusbalk (Besteld, Klaar, Opgehaald), knop, afhaalkaart (afhaalpunt + neem mee), artikelen zonder prijs.
- B, principe **implementatie-intentie**: wie vooraf weet waar, wanneer en wat mee, haalt sneller op. Drie regels Waar / Wanneer / Neem mee.
- C: ander skelet. Een afhaalbon met het bestelnummer groot (Volt-rand links): het ene ding dat de klant laat zien. Links uitgelijnd, knop onderaan.

## Variabelen en bron
| Variabele | Bron |
|---|---|
| `name`, `order_status_url`, `subtotal_line_items`, `shipping_method.title`, `delivery_agreements`, adressen, `customer.first_name` | Shopify email-variables (Order, Line item, Delivery properties); `b.ORDER_PRELUDE` |
| Afhaalpunt | `shipping_method.title` (naam van de afhaalmethode). [CHECK: adres en afhaalinstructies van de locatie; Shopify toont die op de bestelpagina, de variabele daarvoor is niet bevestigd, daarom verwijst de mail naar de bestelpagina] |

## Feiten
Geen prijzen in de mail (alleen product, maat, aantal). Bewust **niet** in de mail: adres, openingstijden, bewaartermijn, legitimatie: staan niet in Feiten.

## Dronken-oma-test (8 criteria, 1 tot 5)
Ronde 1 = eerste bouw (voor de render al aangepast: C beloofde "je loopt zo weer naar buiten" en had een dubbele link naar dezelfde pagina; beide weg). Screenshot-review vond geen nieuwe fouten; geen tweede ronde nodig.

| Punt | A r1 | B r1 | C r1 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 |
| 5 Feiten | 3 | 3 | 3 |
| 6 Design | 4 | 4 | 5 |
| 7 Tekst | 5 | 5 | 4 |
| 8 Psychologie | 4 | 5 | 5 |
| **Totaal** | **36** | **37** | **36** |

Feiten 3: afhaaladres, openingstijden en het aanbod zelf zijn onbekend, plus info@/Instagram [CHECK].

## Aanbeveling
**B**, zodra afhalen bestaat. De drie vragen van een afhaler staan in één blok. C is de beste keuze als bij het afhaalpunt het bestelnummer wordt gecontroleerd.

## [CHECK]-punten
1. Biedt HÏ Grip afhalen aan? Zo niet: mail niet nodig.
2. Adres, openingstijden, bewaartermijn en wat de klant moet meenemen (de mail zegt nu: bestelnummer, deze e-mail laten zien).
3. Variabele voor afhaaladres/-instructies in de editor bevestigen; dan kan de verwijzing naar de bestelpagina weg.
4. info@higrip.nl en Instagram niet in Feiten; logo-URL op de CDN gaf 404 in fase 1.

## Getest en niet getest
Getest: `bouw.py afhaalklaar` (check.py 0 fouten), `render.py` (6 renders, 2 cases: met naam, afhaalpunt en twee artikelen / zonder naam, zonder afhaalpunt-titel, zonder foto), `test_links_darkmode.py` RESULTAAT OK. Screenshots 390 en 800 px zelf bekeken; tekst van de renders nagelezen (jaartal 2026, knoptekst juist).
Niet getest: Gmail, Outlook, Apple Mail, render in Shopify zelf, of Shopify `shipping_method.title` bij afhalen vult met de locatienaam. Niets opgeslagen of verstuurd; live niet aangeraakt.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_afhaalklaar.py` (bouwbasis V2). Uitgangsversie: **A** (keuze Lars, `_BRIEFING-V2.md`; A was 36/40). A, B en C zijn niet aangeraakt.
- Onderwerp: "Je bestelling {{ name }} ligt klaar" (30 tekens). Preheader: die van A (62 tekens).
- Opbouw: logo, kop "KLAAR OM AF TE HALEN." met intro, statusbalk (Bevestigd en Klaar gedaan, Opgehaald is de stap van de klant), knop "Bekijk afhaaldetails", paneel met afhaalbon (bestelnummer groot), afhaalpunt, "Neem mee" en de details uit A, paneel "Klaar voor je" met de artikelen, notitie, footer.
- Geen foto, geen promo en geen USP-strip (verzending speelt hier niet). Variabelen gelijk aan A/B/C, PRELUDE van V1 hergebruikt.

### Dronken-oma-test V2
| Punt | A | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | "KLAAR OM AF TE HALEN." + statusbalk Bevestigd / Klaar / Opgehaald |
| 2 Actie | 5 | 5 | Eén knop "Bekijk afhaaldetails" naar de bestelpagina (render: 2x als href) |
| 3 Doel = trigger | 5 | 5 | Waar heen en wat meenemen; geen promo en geen verzend-USP (NOOIT-test 0 treffers) |
| 4 Logica | 5 | 5 | 2 takken: met naam en locatie, zonder naam en zonder locatie ("Zie je bestelpagina") |
| 5 Feiten | 3 | 3 | Afhalen, afhaalpunt, openingstijden en bewaartermijn staan niet in Feiten ([CHECK]) |
| 6 Design | 4 | 4 | Geen overloop; beelden nog niet geüpload, geen clienttest |
| 7 Tekst | 5 | 5 | check.py 0 fouten; alt volledig |
| 8 Psychologie | 4 | 5 | Afhaalbon "Laat dit zien bij het afhaalpunt" met het bestelnummer groot; de statusbalk toont dat de klant nu aan zet is |
| **Totaal** | **36** | **37** | |

### [CHECK]-punten V2
1. Of HÏ Grip afhalen aanbiedt, het afhaalpunt, de openingstijden, de bewaartermijn en of een ID nodig is: niet in Feiten (Liquid-commentaar in `V2.html`). Zolang dat open is, niet activeren.
2. Uploaden naar Shopify Files (mens) onder exact deze naam.

### Uploadlijst V2 (`afhaalklaar/assets/`)
`higrip-afhaalklaar-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-knop.jpg`, `-notitie.jpg`, `-voet.jpg` (6). Gedeeld en al in Shopify Bestanden: `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Feiten
Alleen info@higrip.nl. Geen afhaalfeit genoemd dat niet in A stond.

### Getest V2 (26-11-2026)
| Test | Uitkomst |
|---|---|
| `beelden_v2.py`, `bouw_v2.py`, `check.py` op `V2.html` | 6 beelden, exit 0, 0 fouten |
| `render_v2.py` (2 cases) + check op elke render | 0 fouten; ZICHTBAAR, NIET_IN_BEELD en NOOIT per tak (testdata, blok V2), CTA als href, geen Liquid-resten |
| Screenshots `screenshots/V2--<case>--390.png` en `--800.png` (4 stuks) | zelf bekeken met vision; scrollWidth 390 en 800 gemeten, geen overloop |
| `maak_preview.py` | `_PREVIEW.html` bijgewerkt, V2 staat vooraan |

Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, weergave met afbeeldingen uit, renderen in Shopify of Sendcloud. Niets geüpload, in Shopify of Sendcloud gezet of opgeslagen.

## V3 (26-11-2026)
V3: `FINAL.html` = V2 + footer V3 (`_build/footer_v3.py`, referentie `_referentie/footer-lars-2026-11-25.png`); verder niets veranderd (`bouw_final.py` bouwt V2 eerst byte-gelijk na). check.py 0 fouten; `render_final.py` 2 cases, 0 nieuwe fouten tegenover V2, CTA als href, footerregels en Volt-Ï zichtbaar; screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink] (Shopify-transactiemail, geen gedocumenteerde afmeldvariabele). Uploaden (mens): `_build/footer_v3_assets/higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
