---
type: rapport
mail: terugbetaling
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport terugbetaling

## Trigger en doel
- Trigger: terugbetaling verwerkt (Shopify > Instellingen > Meldingen > Klantmeldingen > **Order refund** / Terugbetaling).
- Doel: zeggen welk bedrag terugkomt, via welke betaalmethode en waarvoor. **Geen promo** (briefing).

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/terugbetaling.py`), `screenshots/` (24 beelden). Testdata: `_build/testdata/terugbetaling.py` (verzonnen).

| Versie | Onderwerp (tekens) | Preheader (langste tak, tekens) |
|---|---|---|
| A veilig | Terugbetaling {{ name }}: {bedrag} (31) | We hebben {bedrag} teruggestort via je betaalmethode. (55) |
| B psychologisch | {bedrag} komt terug op je rekening (36) | De terugbetaling voor bestelling {{ name }} is verwerkt. Je hoeft zelf niets meer te doen. (85) |
| C gedurfd | Teruggestort: {bedrag} (24) | Terugbetaling voor bestelling {{ name }} is verwerkt via je betaalmethode. (69) |

- A: Shopify-volgorde: kop, kaart met bedrag / via / bestelling, teruggestorte producten, knop.
- B, principe **afsluiting (closure)**: bedrag als kop, tijdlijn die eindigt bij "Op je rekening" met "je hoeft zelf niets meer te doen".
- C: ander skelet: kwitantie. Links uitgelijnd, groot bedrag, bonregels, producten zonder kaart.

## Variabelen en logica
| Variabele | Bron |
|---|---|
| `refund_line_items` (`line_item`, `quantity`) | Shopify email-variables, Refunds properties |
| `transactions` (`kind`, `status`, `amount`, `gateway_display_name`) | transaction object (shopify.dev) |
| `name`, `order_status_url`, `total_price`, adressen, `customer.first_name` | Shopify email-variables, Order properties |

Bedrag = som van geslaagde refund-transacties (mislukte refund telt niet, getest). "(deels)" als dat minder is dan `total_price`. Zonder `refund_line_items` (bijv. alleen verzendkosten terug) valt het productblok weg.
Ontbrekend component: productregels voor `refund_line_items` en een bedrag-als-held-blok; gebouwd in het eigen mails-bestand.

## Feiten
Bewust **niet** in de mail: termijn op de rekening (niet in Feiten; tekst "hangt af van je bank").

## Dronken-oma-test (8 criteria, 1 tot 5)
Ronde 2 na test: A en C gaven horizontale scroll op 390 px door "Via je oorspronkelijke betaalmethode" (geen regelafbreking in de bonregel). Ingekort tot "Je betaalmethode"; nu geen scroll.

| Punt | A r1 | B r1 | C r1 | A r2 | B r2 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 | 5 | 5 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 3 | 4 | 3 | 4 | 4 | 5 |
| 7 Tekst | 5 | 5 | 4 | 5 | 5 | 4 |
| 8 Psychologie | 4 | 5 | 4 | 4 | 5 | 4 |
| **Totaal** | **36** | **38** | **34** | **37** | **38** | **36** |

## Aanbeveling
**B.** Het bedrag is het enige wat de klant zoekt; B zet het in onderwerp en kop en sluit het verhaal af. C past als HÏ Grip een strakke kwitantie wil.

## [CHECK]-punten
1. Termijn waarop het geld op de rekening staat.
2. In de editor van Order refund bevestigen dat `transactions` per melding alleen de nieuwe refund bevat (bij een tweede deelrefund kan de som anders hoger uitvallen); anders de variabele voor het refundbedrag uit de standaardtemplate gebruiken.
3. info@higrip.nl en Instagram niet in Feiten; logo-URL op de CDN gaf 404 in fase 1.

## Getest en niet getest
Getest: `bouw.py terugbetaling` (check.py 0 fouten), `render.py` (9 renders, 3 cases: volledig met naam en foto / deels, geen naam, geen foto, Visa / alleen bedrag zonder producten en zonder gateway-naam, met een mislukte refund), bedrag per case in alle versies zichtbaar en mislukte refund nergens zichtbaar (eigen grep-controle), `test_links_darkmode.py` RESULTAAT OK. Screenshots 390 en 800 px zelf bekeken.
Niet getest: Gmail, Outlook, Apple Mail, render in Shopify zelf, meerdere deelrefunds op één order. Niets opgeslagen of verstuurd; live niet aangeraakt.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_terugbetaling.py` en `_build/retour_v2.py`, bouwbasis V2. Uitgangsversie: **B** (38/40). A, B en C zijn inhoudelijk niet gewijzigd.
- Onderwerp: "{{ terug | money }} komt terug op je rekening" (36 tekens). Preheader: "De terugbetaling voor bestelling {{ name }} is verwerkt. Je hoeft zelf niets meer te doen." (85).
- Opbouw: logo, kop "JE GELD KOMT TERUG.", intro, het bedrag groot als live tekst met "Volledig/Deels terugbetaald via (betaalmethode)", statusbalk Gestart / Verwerkt / Op je rekening, melding "Nu is je bank aan zet", knop "Bekijk je bestelling", paneel met bestelling, bedrag, via, soort en producten (live tekst), notitie van Lars Cretz, USP-strip, footer.
- **Geen promo**, geen foto, geen termijn op de rekening (niet in Feiten; de mail zegt "hangt af van je bank"). Bedraglogica en variabelen ongewijzigd uit V1 (som van geslaagde refund-transacties).

### Drie verbeteringen ten opzichte van B
1. **Bedrag als held, in live tekst.** Het bedrag staat groot direct onder de kop, met in één regel of het volledig of deels is en via welke betaalmethode. B noemde volledig of deels nergens.
2. **De bank als volgende stap.** Statusbalk plus melding "Nu is je bank aan zet": de klant ziet dat HÏ Grip klaar is en waarom het nog even kan duren, zonder een termijn te verzinnen.
3. **Gegevens als kwitantie.** Bestelling, terugbetaald, via en soort in twee kolommen, daaronder alleen de producten als die er zijn (een refund van alleen verzendkosten toont geen leeg blok). Plus een notitie "Klopt er iets niet?" met info@.

### Dronken-oma-test V2
| Punt | B | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Kop + bedrag in de eerste schermhoogte |
| 2 Actie | 5 | 5 | Eén knop, "Je hoeft zelf niets meer te doen" |
| 3 Doel = trigger | 5 | 5 | Geen promo of upsell (`NOOIT`-test op korting, shop nu, gratis, termijnen: 0 treffers) |
| 4 Logica | 5 | 5 | 3 cases: volledig €62,90 iDEAL + 2 producten / deels €17,95 Visa, geen naam, geen foto / alleen €4,50 zonder producten en zonder gateway, mislukte refund €9,99 nergens zichtbaar |
| 5 Feiten | 4 | 4 | Termijn op de rekening niet in Feiten, dus niet genoemd |
| 6 Design | 4 | 4 | Geen scroll op 390/800, upload en clienttest open |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Afsluiting + bank als verklaring |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. Termijn waarop het geld op de rekening staat (Feiten).
2. Bevat `transactions` per melding alleen de nieuwe refund? Ongewijzigd uit V1, in de Shopify-editor bevestigen.
3. De USP "30 dagen retour" staat ook in deze mail (familie). Wil Team HÏ Grip in een refundmail geen USP's, dan valt de strip weg zonder andere wijziging.
4. Uploaden naar Shopify Files (mens).

### Uploadlijst V2 (`terugbetaling/assets/`)
`higrip-terugbetaling-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-melding.jpg`, `-notitie.jpg`, `-usp-status.jpg`, `-voet.jpg` (7).

### Getest V2
`beelden_v2.py`, `bouw_v2.py` (0 fouten), `render_v2.py` (3 cases, exit 0: bedrag, volledig/deels, betaalmethode, producten en de lege tak per case). 6 screenshots 390/800 zelf bekeken. Niet getest: clients, afbeeldingen uit, render in Shopify, meerdere deelrefunds. Niets geüpload of opgeslagen.

## V3 (26-11-2026)
V3: `FINAL.html` = A + footer V3 (`_build/footer_v3.py`, referentie `_referentie/footer-lars-2026-11-25.png`); verder niets veranderd (`bouw_final.py` bouwt A eerst byte-gelijk na). check.py 0 fouten; `render_final.py` 3 cases, 0 nieuwe fouten tegenover A, CTA als href, footerregels en Volt-Ï zichtbaar; screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink] (Shopify-transactiemail, geen gedocumenteerde afmeldvariabele). Uploaden (mens): `_build/footer_v3_assets/higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`. [CHECK] Het kop-logo van A (`higrip-orderbev-logo-wit.png`) geeft 404 op de CDN; in de screenshot staat het geüploade `higrip-orderbev-logo.jpg`. In Shopify kapot tot upload of keuze voor het jpg-logo [BESLISSING LARS]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
