---
type: rapport
mail: bezorging-mislukt
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify of Sendcloud
---

# Rapport bezorging-mislukt

## Trigger en doel
- Trigger: de vervoerder meldt een mislukte bezorgpoging.
- Doel: geruststellen (pakket is niet kwijt) en precies zeggen wat de klant nu doet.
- Systeem: **Shopify heeft hiervoor geen klantmelding voor pakketverzending** (INVENTARIS #7). Shopify kent alleen "Local order missed delivery" voor lokale levering. Sendcloud verstuurt tracking-mails per status [CHECK: of HÏ Grip Sendcloud-trackingmails gebruikt en of daar een status "bezorgpoging mislukt" in zit]. Deze versie is gebouwd op gedocumenteerde Shopify-fulfillmentvariabelen, zodat hij werkt als maatwerk-/app-melding met het fulfillment-object. Voor Sendcloud moeten de variabelen worden omgezet (tabel hieronder).

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/bezorging-mislukt.py`, niet met de hand wijzigen), `screenshots/` (18 beelden: 2 cases x 3 versies x 390/800, plus 390/1280 licht systeemthema). Testdata: `_build/testdata/bezorging-mislukt.py` (verzonnen).

| Versie | Onderwerp (tekens) | Preheader (langste tak, tekens) |
|---|---|---|
| A veilig | Bezorging van {{ name }} is niet gelukt (34) | {vervoerder} kon je pakket niet afleveren. In de track & trace zie je wat er nu gebeurt. (max 89) |
| B psychologisch | Je pakket {{ name }} wacht op je (27) | De bezorging lukte niet. Zo krijg je je pakket alsnog: volg hem in de track & trace. (84) |
| C gedurfd | Gemist: je pakket {{ name }} (23) | {vervoerder} kon je pakket niet afleveren. In drie stappen heb je hem alsnog. (max 78) |

- A: volgorde van een Shopify-verzendmelding: kop, statusbalk (Verzonden, Bezorgpoging, Bij jou), knop, bezorggegevens (adres + track & trace), artikelen, contact.
- B, principe **geruststelling vóór instructie**: kop "Je pakket wacht op je", tijdlijn met drie standen (klaar, nu, open) en één ding om te checken: het adres.
- C: ander skelet. Topbalk, links uitgelijnd, grote kop "Gemist", drie genummerde stappen met de knop ín stap 1.

## Variabelen en bron
| Variabele | Bron |
|---|---|
| `name`, `order_status_url`, `shipping_address.*`, `customer.first_name` | Shopify email-variables, Order properties |
| `fulfillment.tracking_company`, `fulfillment.tracking_numbers`, `fulfillment.tracking_urls`, `fulfillment.fulfillment_line_items` (`line_item`, `quantity`) | Shopify email-variables, Fulfillment properties |
| Sendcloud-tegenhanger | Sendcloud-tracking-mails gebruiken eigen placeholders (o.a. tracking-link, vervoerder, bestelnummer) [CHECK: exacte namen in het Sendcloud-paneel; niet opgehaald en niets opgeslagen] |

Logica: knop gaat naar de track & trace als die er is, anders naar `order_status_url`; zonder vervoerdersnaam staat er "de vervoerder" (zinsbegin "De vervoerder").

Ontbrekend component: `b.tijdlijn` kent alleen klaar/open. Voor "nu" (Volt-ring) is `tijdlijn_status()` in het eigen mails-bestand gebouwd; basis.py is niet gewijzigd.

## Feiten
Geen feiten uit Feiten & Actuele Staat nodig behalve de footer (verzend-/retourbeleid, higrip.nl). Bewust **niet** in de mail: wat de vervoerder doet na een mislukte poging (tweede poging, afhaalpunt, bewaartermijn) en de reden van de mislukte poging. De mail verwijst daarvoor naar de track & trace.

## Dronken-oma-test (8 criteria, 1 tot 5)
Ronde 1 = eerste bouw. Ronde 2 na eigen screenshot-review: B toonde een vinkje bij "Bezorgpoging gedaan" (leest als gelukt), A noemde de vervoerder twee keer in één zin, B beloofde "je pakket is gewoon onderweg" (niet zeker). Opgelost: Volt-ring "Bezorgpoging niet gelukt", neutrale zinnen.

| Punt | A r1 | B r1 | C r1 | A r2 | B r2 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 | 5 | 5 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 4 | 5 | 5 | 5 | 5 |
| 4 Logica | 4 | 3 | 5 | 5 | 5 | 5 |
| 5 Feiten | 4 | 3 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 5 | 4 |
| 7 Tekst | 4 | 4 | 5 | 5 | 5 | 5 |
| 8 Psychologie | 4 | 5 | 4 | 4 | 5 | 4 |
| **Totaal** | **35** | **33** | **36** | **37** | **39** | **36** |

Feiten 4 overal door info@/Instagram [CHECK]. C verliest op herkenning (klein logo in topbalk).

## Aanbeveling
**B.** Wie een gemiste bezorging ziet, denkt eerst "is mijn pakket weg?". B beantwoordt dat in de kop en laat in de tijdlijn zien wie nu aan zet is. C is een sterk alternatief voor klanten die snel willen handelen.

## [CHECK]-punten
1. Welk systeem deze mail verstuurt (Sendcloud-trackingstatus, vervoerder zelf, of een app); Shopify heeft geen standaardmelding.
2. Werkwijze van de vervoerder na een mislukte poging en hoe lang een pakket bewaard wordt.
3. Sendcloud-placeholders als de mail via Sendcloud gaat.
4. info@higrip.nl en Instagram niet in Feiten; logo-URL op de CDN gaf 404 in fase 1.

## Getest en niet getest
Getest: `py -3.12 bouw.py bezorging-mislukt` (check.py 0 fouten, A/B/C, onderwerp ≤ 50, preheader ≤ 90), `render.py` (6 renders, 2 cases: met tracking, voornaam en twee artikelen / zonder tracking, zonder vervoerder, zonder voornaam, zonder foto, België met address2; geen Liquid-resten, geen "Hoi ,"), `test_links_darkmode.py` RESULTAAT OK (variabelen, CTA HTML + VML naar track & trace of `order_status_url` per case, links 200, licht systeemthema blijft #0A0A0A, geen horizontale scroll). Screenshots 390 en 800 px zelf bekeken (vision), herstel uit ronde 1 opnieuw bekeken.
Niet getest: Gmail, Outlook, Apple Mail, render in Shopify of Sendcloud zelf (Liquid lokaal met python-liquid nagebootst), de verzonnen track & trace-URL. Niets opgeslagen, geactiveerd of verstuurd; live niet aangeraakt.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_bezorging-mislukt.py` (bouwbasis V2). Uitgangsversie: **B** (aanbevolen, 39/40 na ronde 2). A, B en C zijn niet aangeraakt.
- Onderwerp: "Je pakket {{ name }} wacht op je" (27 tekens). Preheader: die van B (84 tekens).
- Opbouw: logo, kop "JE PAKKET WACHT OP JE." met intro "Geen zorgen. ...", statusbalk Verzonden / Bezorgpoging / Bij jou, knop, paneel "Dit is de stand van je pakket" met drie stappen als live tekst (Verzonden, Bezorgpoging niet gelukt, Volgende stap) en "Check even je adres", paneel "In dit pakket", notitie (adres klopt niet: mail info@higrip.nl), footer.
- Bewust zonder foto, promo of USP-strip: de mail moet geruststellen, niet verkopen. Variabelen gelijk aan A/B/C, PRELUDE van V1 hergebruikt.

### Dronken-oma-test V2
| Punt | B r2 | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | "JE PAKKET WACHT OP JE." + "Geen zorgen." in het eerste scherm |
| 2 Actie | 5 | 5 | Eén knop: met tracking "Volg je pakket", anders "Bekijk je bestelling" |
| 3 Doel = trigger | 5 | 5 | Geruststellend: geen foto, geen promo, geen USP-strip (NOOIT-test 0 treffers, ook geen beloofde termijn of "morgen") |
| 4 Logica | 5 | 5 | 2 takken: met tracking, zonder tracking en zonder naam |
| 5 Feiten | 4 | 4 | Geen reden van de mislukte poging (komt niet mee in de variabelen, [CHECK]) |
| 6 Design | 5 | 4 | Geen overloop; stappen als live tekst zonder Volt; beelden nog niet geüpload, geen clienttest |
| 7 Tekst | 5 | 5 | check.py 0 fouten; alt volledig |
| 8 Psychologie | 5 | 5 | Eerst "wacht op je", dan waar het staat, dan de adrescheck |
| **Totaal** | **39** | **38** | |

Eerlijk: V2 scoort 1 lager dan B r2 op design, omdat de tekstbeelden nog niet geüpload en in geen enkele mailclient getest zijn (zelfde maatstaf als verlaten-checkout V2).

### [CHECK]-punten V2
1. Trigger: Shopify heeft hiervoor geen standaardmelding (zie [CHECK]-punten hierboven); Sendcloud of de vervoerder moet hem leveren.
2. De reden van de mislukte poging komt niet mee; de tekst blijft algemeen (Liquid-commentaar in `V2.html`).
3. Uploaden naar Shopify Files (mens); knop-volgen komt uit de verzendbevestiging.

### Uploadlijst V2 (`bezorging-mislukt/assets/`)
`higrip-bezorging-mislukt-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-notitie.jpg`, `-voet.jpg` (5) + `higrip-verzendbevestiging-knop-volgen.jpg`. Gedeeld en al in Shopify Bestanden: `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Feiten
Alleen info@higrip.nl. Geen termijn of tweede bezorgpoging beloofd (staat niet in Feiten).

### Getest V2 (26-11-2026)
| Test | Uitkomst |
|---|---|
| `beelden_v2.py`, `bouw_v2.py`, `check.py` op `V2.html` | 5 beelden, exit 0, 0 fouten |
| `render_v2.py` (2 cases) + check op elke render | 0 fouten; ZICHTBAAR, NIET_IN_BEELD en NOOIT per tak (testdata, blok V2), CTA als href, geen Liquid-resten |
| Screenshots `screenshots/V2--<case>--390.png` en `--800.png` (4 stuks) | zelf bekeken met vision; scrollWidth 390 en 800 gemeten, geen overloop |
| `maak_preview.py` | `_PREVIEW.html` bijgewerkt, V2 staat vooraan |
| Herstel in testdata | `groups: []` toegevoegd aan de testregel (Shopify levert dat altijd als lijst); NOOIT-term `shop` aangescherpt tot los woord, want hij raakte `cdn.shopify.com` |

Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, weergave met afbeeldingen uit, renderen in Shopify of Sendcloud. Niets geüpload, in Shopify of Sendcloud gezet of opgeslagen.

## V3 (26-11-2026)
V3: `FINAL.html` = A + footer V3 (`_build/footer_v3.py`, referentie `_referentie/footer-lars-2026-11-25.png`); verder niets veranderd (`bouw_final.py` bouwt A eerst byte-gelijk na). check.py 0 fouten; `render_final.py` 2 cases, 0 nieuwe fouten tegenover A, CTA als href, footerregels en Volt-Ï zichtbaar; screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink] (Shopify-transactiemail, geen gedocumenteerde afmeldvariabele). Uploaden (mens): `_build/footer_v3_assets/higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`. [CHECK] Het kop-logo van A (`higrip-orderbev-logo-wit.png`) geeft 404 op de CDN; in de screenshot staat het geüploade `higrip-orderbev-logo.jpg`. In Shopify kapot tot upload of keuze voor het jpg-logo [BESLISSING LARS]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
