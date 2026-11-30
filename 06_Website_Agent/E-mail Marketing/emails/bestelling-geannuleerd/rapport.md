---
type: rapport
mail: bestelling-geannuleerd
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport bestelling-geannuleerd

## Trigger en doel
- Trigger: order geannuleerd (Shopify > Instellingen > Meldingen > Klantmeldingen > **Order canceled** / Bestelling geannuleerd).
- Doel: duidelijk zeggen dat de bestelling vervalt en wat er met het geld gebeurt. **Geen promo** (briefing).

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/bestelling-geannuleerd.py`), `screenshots/` (24 beelden: 3 cases x 3 x 390/800 plus licht thema). Testdata: `_build/testdata/bestelling-geannuleerd.py` (verzonnen, prijzen uit Feiten).

| Versie | Onderwerp (langste tak, tekens) | Preheader (langste tak, tekens) |
|---|---|---|
| A veilig | Bestelling {{ name }} is geannuleerd (31) | We hebben {bedrag} teruggestort. We versturen niets. (54) |
| B psychologisch | Geannuleerd: je geld komt terug / je betaalt niets (31) | Je bestelling {{ name }} is geannuleerd. {bedrag} komt terug op je rekening. (73) |
| C gedurfd | Geannuleerd: bestelling {{ name }} (29) | {bedrag} komt terug op je rekening. We versturen niets. (57) |

- A: Shopify-volgorde: kop met reden, kaart "wat er met je geld gebeurt", overzicht met totalen, knop, contact.
- B, principe **verliesaversie: geld eerst**. De vraag "ben ik mijn geld kwijt?" wordt in de kop beantwoord; tijdlijn: eerst geannuleerd, dan het geld.
- C: ander skelet. Links uitgelijnd, bedrag als held (teruggestort / afgeschreven €0,00 / bestelbedrag), daarna pas de bon.

## Variabelen en logica
| Variabele | Bron |
|---|---|
| `cancel_reason`, `cancelled_at`, `financial_status`, `total_price`, `subtotal_line_items`, `transactions`, adressen | Shopify email-variables (Order properties) en transaction object (shopify.dev) |
| Totalen, productregels, betaalmethode | `b.ORDER_PRELUDE`, `b.orderregels()`, `b.totalen()` (rekenregel gecontroleerd in render.py) |

Reden (`cancel_reason`): customer = "op jouw verzoek", inventory = "omdat we het product niet op voorraad hadden", declined = "omdat de betaling niet gelukt is", fraud en other = geen reden (nooit beschuldigend).
Geld (`financial_status`): refunded = terug (bedrag + methode), voided/pending/authorized/expired = niets afgeschreven, partially_refunded = deels (verwijst naar bestelpagina), anders = "we regelen de terugbetaling en sturen een bevestiging" [CHECK].

## Feiten
Bedragen komen uit de order. Bewust **niet** in de mail: termijn waarop het geld op de rekening staat (niet in Feiten; tekst: "hangt af van je bank"), korting of tegoed om opnieuw te bestellen (geen promo).

## Dronken-oma-test (8 criteria, 1 tot 5)
Ronde 2 na eigen tekst- en screenshot-review: aanhef "Hoi Voorbeeld." werd "Hoi Voorbeeld, je bestelling"; B zei het geldverhaal twee keer (intro en tijdlijn) en "je betaalt niets" drie keer; opgelost. C: het woord "Geannuleerd" in 40 px kon op 390 px net tegen de rand lopen (horizontale scroll in één testrun); kop een maat kleiner op mobiel. C Logica 4: "Afgeschreven €0,00" staat boven een bon met totaal €22,95, dat vraagt een tweede blik.

| Punt | A r1 | B r1 | C r1 | A r2 | B r2 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 | 5 | 5 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 5 | 4 | 5 | 5 | 5 | 4 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 4 | 4 |
| 7 Tekst | 4 | 3 | 4 | 5 | 5 | 4 |
| 8 Psychologie | 4 | 5 | 5 | 4 | 5 | 5 |
| **Totaal** | **36** | **35** | **36** | **37** | **38** | **35** |

## Aanbeveling
**B.** Bij een annulering is geld de eerste zorg; B zet het antwoord in onderwerp en kop. A blijft de veilige keuze.

## [CHECK]-punten
1. Termijn waarop een terugbetaling op de rekening staat (niet in Feiten).
2. "Anders"-tak: betaalde order geannuleerd zonder refund. Bevestig dat HÏ Grip dan altijd terugbetaalt en de terugbetalingsmail stuurt.
3. Waarden van `cancel_reason` en `financial_status` in de editor-preview bevestigen.
4. info@higrip.nl en Instagram niet in Feiten; logo-URL op de CDN gaf 404 in fase 1.

## Getest en niet getest
Getest: `bouw.py bestelling-geannuleerd` (check.py 0 fouten), `render.py` (9 renders, 3 cases: terugbetaald op verzoek / vervallen, niet op voorraad, geen naam, geen foto, buitenland / betaald zonder refund, andere reden; rekenregel en bedragen zichtbaar, geen Liquid-resten), `test_links_darkmode.py` RESULTAAT OK. Screenshots 390 en 800 px zelf bekeken, tekst van renders nagelezen.
Niet getest: Gmail, Outlook, Apple Mail, render in Shopify zelf, deels terugbetaald (alleen in de logica, geen eigen case). Niets opgeslagen of verstuurd; live niet aangeraakt.

## V2 (26-11-2026, uitgangsversie A, keuze Lars)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_bestelling-geannuleerd.py`. Uitgangsversie: **A** (keuze Lars, `_BRIEFING-V2.md`). A, B en C niet aangeraakt.
- Onderwerp: "Bestelling {{ name }} is geannuleerd" (zoals A). Preheader per geldsituatie: teruggestort met bedrag / niets afgeschreven / "Zo zit het met je betaling", plus "We versturen niets."
- Opbouw: logo, kop "BESTELLING GEANNULEERD.", intro "We versturen niets. Hieronder lees je wat er met je geld gebeurt.", paneel met aanhef, reden (neutraal), annuleerdatum en het bedrag groot (Teruggestort / Afgeschreven €0,00 / Betaald bedrag), paneel met de geannuleerde artikelen, knop "Bekijk je bestelling", notitie, footer met Mijn bestelling en Retourneren.
- **Geen promo** (opdracht): geen foto, geen USP-strip, geen shoplink, geen korting. Testdata bevat een NOOIT-lijst (kortingscode, gratis verzending, vanaf €35, bekijk de gripsokken, shop nu, 1 werkdag): 0 treffers.

### Wat V2 beter doet
1. **Geld als eerste antwoord.** A zei het in tekst; V2 zet het bedrag groot met een label per situatie.
2. **Rust in beeld.** Zakelijke opbouw in de huisstijl, zonder verkoopelementen.
3. **Eén vervolgstap.** Alleen de bestelpagina en een mailadres als het niet klopt.

### Dronken-oma-test V2
| Punt | A r2 | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Kop + bedrag in het eerste scherm |
| 2 Actie | 5 | 5 | Eén knop naar de bestelling (render: 2x href) |
| 3 Doel = trigger | 5 | 5 | Geen promo (NOOIT-lijst 0) |
| 4 Logica | 5 | 5 | 3 cases: terugbetaald, vervallen zonder naam (€0,00), betaald nog geen refund |
| 5 Feiten | 4 | 4 | Geen verkoopfeiten; contact niet in Feiten |
| 6 Design | 4 | 4 | Geen afsnijding 390/800, upload en clienttest open |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 4 | 4 | Zekerheid over geld; weinig ruimte voor meer |
| **Totaal** | **37** | **37** | |

### [CHECK]-punten V2
1. Bij `geld == 'deels'` toont het paneel het bestelbedrag, niet het teruggestorte deel (Shopify geeft dat niet eenvoudig in deze mail); bevestigen of dat zo mag.
2. Upload (mens). 3. `cancel_reason`-teksten en `financial_status` in een echte annulering bevestigen.

### Uploadlijst V2 (bronbestanden in `assets/`)
`higrip-bestelling-geannuleerd-titel.jpg`, `-intro.jpg`, `-notitie.jpg`, `-voet.jpg` (4). Gedeeld en al in Shopify Bestanden (volgens eerdere rapporten): `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Getest V2 (26-11-2026)
- `bouw_v2.py` + `check.py` op `V2.html`: 0 FOUT (o.a. geen gedachtestreepje, pijl of u-vorm; alt dekt elk tekstbeeld; preheader binnen 90 tekens).
- `render_v2.py`: alle testgevallen 0 fouten (ZICHTBAAR, NIET_ZICHTBAAR, NOOIT-lijst, CTA als href naar de verwachte url).
- Screenshots `screenshots/V2--<case>--390.png` en `--800.png`: scrollWidth gelijk aan de breedte (geen horizontale scroll), geen kapotte beelden; zelf bekeken (in stukken van 1000 px).
### Niet getest V2
Gmail, Outlook en Apple Mail; dark mode in een echte client; echte Shopify- of SendWILL-verzending (niets in Shopify gezet, niets geüpload).

## V3 (26-11-2026)
V3: `FINAL.html` = V2 + footer V3 (`_build/footer_v3.py`, referentie `_referentie/footer-lars-2026-11-25.png`); verder niets veranderd (`bouw_final.py` bouwt V2 eerst byte-gelijk na). check.py 0 fouten; `render_final.py` 3 cases, 0 nieuwe fouten tegenover V2, CTA als href, footerregels en Volt-Ï zichtbaar; screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink] (Shopify-transactiemail, geen gedocumenteerde afmeldvariabele). Uploaden (mens): `_build/footer_v3_assets/higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
