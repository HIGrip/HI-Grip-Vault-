---
type: rapport
mail: retourlabel
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport retourlabel

## Trigger en doel
Shopify > Instellingen > Meldingen > Klantmeldingen > Retouren > **Return request approved** (Retour goedgekeurd) [CHECK: exacte Nederlandse naam in de admin]. Gaat uit als HÏ Grip een retouraanvraag goedkeurt. Doel: de klant weet in één keer wat hij moet doen (label printen, inpakken, wegbrengen) en waar het label is. Is er nog geen label, dan zegt de mail dat eerlijk en vraagt hij niets wat nog niet kan.

## Bestanden
- `A.html`, `B.html`, `C.html` (Liquid, plakklaar in de Shopify-editor), `screenshots/` (390 en 800 px per testgeval, plus 390/1280 in licht systeemthema).
- Bron: `_build/mails/retourlabel.py`, testdata `_build/testdata/retourlabel.py`. Gedeelde basis niet gewijzigd; stappenblok en ticketkader zitten in het eigen mailbestand.

| Versie | Onderwerp (tekens) | Preheader (tekens, langste tak) |
|---|---|---|
| A veilig | Je retour voor {{ order.name }} is goedgekeurd (40) | Download je label, plak het op het pakket en breng het weg. (59) |
| B psychologisch | Retour {{ order.name }}: 3 stappen en klaar (37) | Label downloaden, inpakken, wegbrengen. Meer is het niet. (57) |
| C gedurfd | Je retourlabel voor {{ order.name }} / zonder label: Retour {{ order.name }} is goedgekeurd (32) | Je label staat klaar. Printen, plakken, wegbrengen. (51) |

Zonder label wordt de preheader overal "Je retourlabel volgt in een aparte mail" (of met "Goedgekeurd." ervoor).

Versies: **A** volgt de Shopify-standaard (kop, knop, artikelen, instructies). **B** benoemd principe *taak opknippen* (chunking): drie stappen met elk één handeling, knop direct onder de stappen, artikelen eronder. **C** andere structuur: links uitgelijnd, het label als ticket (gestippeld kader met bestelling, vervoerder, trackcode, status en de knop), stappen als drie cijfers.

## Variabelen en bron
| Variabele | Bron |
|---|---|
| `return.deliveries.first.return_label.public_file_url` | Shopify-standaardtemplate Return label / Return approved (maizzle/shopify-notification-templates, kopie in scratch `f2c_return_label_notification.html`) |
| `return.deliveries.first.carrier_name`, `tracking_number` | idem [CHECK: in de editor-preview bevestigen] |
| `return.line_items` (`title_without_variant`, `variant.title`, `quantity`, `image`) | Shopify-standaardtemplate retourmeldingen |
| `order.name`, `order.order_status_url`, `customer.first_name` | Shopify notificatievariabelen |

## Feiten (bron: 00_Brand_Core/Feiten & Actuele Staat.md)
Alleen links naar /pages/retourbeleid, /pages/verzendbeleid en higrip.nl. info@higrip.nl en Instagram: [CHECK] niet in Feiten, overgenomen uit de goedgekeurde referentie. Bewust **niet** genoemd: retourkosten, geldigheid van het label, inlevertermijn, vervoerder (komt uit de variabele): staan niet in Feiten.

## Dronken-oma-test
Ronde 1 = eerste bouw. Ronde 2 = herstel na het bekijken van de screenshots: zonder label toonde A een "Trackcode: volgt"-raster dat niets zei (nu alleen bestelling + status), B zei "Meer dan dit hoef je niet te doen" terwijl het label nog moest komen (nu "Je label volgt in een aparte mail. Daarna is het dit:"), "label" werd overal "retourlabel" waar verwarring met het oude verzendlabel kon, en de preheader van C beloofde een trackcode die er niet altijd is. Geen derde ronde nodig: ronde 2 gaf geen nieuwe fouten.

| Punt | A r1 | B r1 | C r1 | A r2 | B r2 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 | 5 | 5 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 4 | 3 | 4 | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 4 | 4 |
| 7 Tekst | 4 | 4 | 4 | 5 | 5 | 4 |
| 8 Psychologie | 4 | 5 | 4 | 4 | 5 | 4 |
| **Totaal** | **35** | **35** | **34** | **37** | **38** | **35** |

Feiten 4 overal door info@/Instagram [CHECK]. C verliest op herkenning (klein logo in topbalk) en tekst (de korte stapwoorden zonder uitleg).

## Aanbeveling
**B.** Een retour voelt als gedoe; drie losse handelingen met de knop er direct onder maken het klein. Ook zonder label klopt de volgorde (stap 1 is wachten op het label). A is de veilige terugval.

## [CHECK]-punten
1. Shopify-retourlabels werken alleen in de VS en Canada: HÏ Grip moet bij goedkeuren zelf een label uploaden (Sendcloud/MyParcel?). Zonder upload gaat de "label volgt"-tak uit: wie stuurt die volgende mail?
2. Wie de retourkosten betaalt en hoe lang een label geldig is: niet in Feiten, nu weggelaten.
3. `carrier_name` en `tracking_number` in de editor-preview bevestigen.
4. info@higrip.nl en Instagram niet in Feiten; logo-URL op de CDN gaf 404 in fase 1.

## Getest en niet getest
Getest: `bouw.py` (check.py 0 fouten, A/B/C; ook `check.py` los op de 3 uitvoerbestanden: 0 fouten), `render.py` (6 renders, 2 cases: met label, vervoerder, trackcode en naam / zonder label, zonder naam, product zonder maat), `test_links_darkmode.py` RESULTAAT OK (variabelen, CTA HTML + VML, links 200, dark mode, licht systeemthema, geen horizontale scroll), eigen inhoudstest per case (verplichte tekst zichtbaar, geen "Default Title", geen "Hoi ,", geen promo): OK. Screenshots 390 en 800 px zelf bekeken in twee rondes.
Niet getest: Gmail, Outlook, Apple Mail, render in Shopify zelf (Liquid lokaal nagebootst), een echt geüpload label. Niets opgeslagen, geactiveerd of verstuurd; live niet aangeraakt.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_retourlabel.py` en `_build/retour_v2.py`, bouwbasis V2. Uitgangsversie: **B** (38/40). A, B en C zijn inhoudelijk niet gewijzigd.
- Onderwerp: met label "Je retourlabel voor {{ order.name }}", zonder label "Retour {{ order.name }} is goedgekeurd" (max 32 tekens). Preheader: "Label downloaden, inpakken, wegbrengen. Meer is het niet." (57) of "Goedgekeurd. Je label volgt in een aparte mail." (47).
- Opbouw: logo, kop "RETOUR IN 3 STAPPEN.", intro per tak, de drie stappen als beeld, knop (met label: "Download je retourlabel" naar het label; zonder: "Bekijk je bestelling"), paneel met bestelling, vervoerder, trackcode en artikelen (live tekst), notitie van Lars Cretz, USP-strip, footer.
- Zakelijk, geen foto, geen promo. Geen uitspraak over wie de retourkosten betaalt of hoe lang het label geldig is (niet in Feiten).

### Drie verbeteringen ten opzichte van B
1. **De taak als één beeld.** Drie genummerde stappen met Volt-cijfer en uitleg, direct boven de knop. Wie scant, ziet de hele klus in één blok.
2. **Elke tak een eigen beeld.** Zonder label wordt stap 1 "Wacht op je retourlabel" en wijst de knop naar de bestelling. De verkeerde knop staat nooit in de verkeerde tak (`NIET_IN_BEELD`-test).
3. **Gegevens als bon.** Bestelling, vervoerder, trackcode en "Retourlabel: volgt in een aparte mail" in twee kolommen; lege velden vallen weg. Plus de notitie voor printproblemen.

### Dronken-oma-test V2
| Punt | B | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | "Retour in 3 stappen" + intro per tak |
| 2 Actie | 5 | 5 | Eén knop per tak; label-tak: knop 1x naar het label |
| 3 Doel = trigger | 5 | 5 | Geen promo, geen "gratis retour" |
| 4 Logica | 5 | 5 | 2 cases: label + vervoerder + trackcode + 2 artikelen / geen label, geen vervoerder, geen naam, geen foto, geen maat |
| 5 Feiten | 4 | 4 | Retourkosten en geldigheid label niet in Feiten, dus niet genoemd |
| 6 Design | 4 | 4 | Geen scroll op 390/800, upload en clienttest open |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Klus klein gemaakt (chunking) |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. Shopify-retourlabels alleen in VS/Canada: HÏ Grip uploadt het label zelf (MyParcel of Sendcloud), zoals in V1.
2. Uploaden naar Shopify Files (mens).

### Uploadlijst V2 (`retourlabel/assets/`)
`higrip-retourlabel-titel.jpg`, `-intro-label.jpg`, `-intro-geen-label.jpg`, `-stappen-label.jpg`, `-stappen-geen-label.jpg`, `-knop-label.jpg`, `-notitie.jpg`, `-usp-status.jpg`, `-voet.jpg` (9).

### Getest V2
`beelden_v2.py`, `bouw_v2.py` (0 fouten), `render_v2.py` (2 cases, exit 0, CTA per tak juist, verkeerde tak nergens zichtbaar). 4 screenshots 390/800 zelf bekeken. Niet getest: clients, afbeeldingen uit, echte labelbijlage. Niets geüpload of opgeslagen.

## V3 (26-11-2026)
vervallen, opgegaan in retour-aangevraagd (Lars 25-11)

Geen FINAL.html voor deze mail. Het label staat nu in `retour-aangevraagd/FINAL.html` (zie dat rapport, sectie V3); de testcases van deze mail (`_build/testdata/retourlabel.py`) worden daar hergebruikt.

> Map: [[06 Website Agent — Index]]
