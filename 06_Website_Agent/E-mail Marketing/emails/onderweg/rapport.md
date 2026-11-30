---
type: rapport
mail: onderweg
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify of Sendcloud
---

# Rapport onderweg

## Trigger en doel
- Trigger: vervoerder meldt "out for delivery" (Shopify Out for delivery). Shopify stuurt deze mail niet bij lokale levering.
- Doel: klant weet dat het pakket vandaag komt en mist het niet.
- Systeem: Shopify-klantmelding Out for delivery. Werkt alleen als de vervoerder trackingstatussen aan Shopify doorgeeft [CHECK: voor de door HÏ Grip gebruikte vervoerder niet bevestigd]. Sendcloud-variant niet gebouwd ([CHECK] Sendcloud-gebruik).

## Bestanden
`A.html`, `B.html`, `C.html` (`_build/mails/onderweg.py`), `screenshots/` (30). Testdata `_build/testdata/onderweg.py` (dummy).

| Versie | Onderwerp | Principe |
|---|---|---|
| A veilig | Bestelling {{ name }} komt vandaag | Statusbalk Verzonden, Vandaag (huidig), Bezorgd |
| B psychologisch | Vandaag binnen: je gripsokken | **Anticipatie + implementatie-intentie**: groot "Vandaag" en direct wat je doet als je niet thuis bent |
| C gedurfd | Vandaag: bestelling {{ name }} | Kop "Vandaag." 56 px links, knop direct, rest als lijst |

## Besluit bezorgdatum
`fulfillment.estimated_delivery_at` is in bron V alleen gevuld bij carrier-calculated rates (o.a. USPS, UPS, FedEx), dus voor NL-vervoerders vrijwel altijd leeg. Eerste versie toonde de datum als die er was; verwijderd, de mail zegt alleen "vandaag" (dat is precies wat de trigger betekent). Geen tijdvak genoemd: dat staat alleen bij de vervoerder.

## Takken (cases)
`vandaag`, `los-pakket` (1 artikel), `deelzending-geen-naam` (DHL, 2 nummers, BE), `geen-tracking` (knop naar bestelpagina, zin past zich aan).

## Feiten en claims
"Niet thuis?"-tekst belooft niets namens de vervoerder ("zie je welke opties je hebt, zoals de buren of een afhaalpunt"). Beleid van de vervoerder staat niet in de vault.

## Dronken-oma-test
Ronde 1: datumtak verwijderd (zie boven). Ronde 2: geen punt onder 4.

| Punt | A | B | C |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 |
| 2 Actie | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 |
| 7 Tekst | 4 | 5 | 5 |
| 8 Psychologie | 4 | 5 | 4 |
| **Totaal** | **36** | **38** | **37** |

## Aanbeveling
**B.** Het risico van deze dag is een gemiste bezorging; B maakt "vandaag" onmiskenbaar en geeft meteen de uitweg.

## Getest
`check.py` bron en 12 renders (4 cases): 0 fouten. CTA HTML + VML: OK. Links 200. Screenshots 390/800 en licht 390/1280 zelf bekeken.

## Niet getest
Of de vervoerder van HÏ Grip de status "out for delivery" aan Shopify doorgeeft (zonder dat wordt deze mail nooit verstuurd); Gmail, Outlook, Apple Mail; render in Shopify; logo (CDN 404).

## Toets fase 2a (ronde 3, 24-11, kaart t_601693bd)
Gevonden en hersteld: A-preheader beloofde "Volg het tijdvak met één tik" en de intro (alle versies, tak met tracking) zei "Het precieze tijdvak zie je bij de vervoerder". Dat de vervoerder een tijdvak toont staat niet in Feiten. Nu: "Volg je pakket met één tik." en "De actuele stand zie je bij de vervoerder."

| Versie | Onderwerp (tekens) | Preheader (tekens, langste tak) |
|---|---|---|
| A | 29 | 59 |
| B | 29 | 63 |
| C | 25 | 36 |

| Test | Uitkomst |
|---|---|
| `bouw.py onderweg` | 0 fouten |
| `render.py onderweg` | exit 0, 12 renders, 18 screenshots 390/800 |
| `test_links_darkmode.py onderweg` | na toevoegen van de testdata-haken OK |
| `verzending_extra.py onderweg` (groepstest, overzichtsbladen opnieuw) | OK |
| Vision | B vandaag 390, overzicht deelzending 800: geen layoutfout, A/B/C duidelijk verschillend |

| Punt | A r2 | A r3 | B r2 | B r3 | C r2 | C r3 |
|---|---|---|---|---|---|---|
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| Totaal | 36 | 36 | 38 | 38 | 37 | 37 |

Scores gelijk: de tijdvak-belofte was een feitrisico dat in ronde 2 niet was meegeteld; na herstel blijft Feiten 4 (contact niet in Feiten).

## [CHECK]-punten
1. Geeft de vervoerder van HÏ Grip "out for delivery" door aan Shopify? Zo niet, dan wordt deze mail nooit verstuurd.
2. Sendcloud of andere verzendtool met eigen statusmails: dubbel voorkomen.
3. Opties bij niet thuis (buren, afhaalpunt) zijn vervoerderbeleid, niet in Feiten; de mail verwijst daarom naar de vervoerder.
4. Logo CDN 404; `info@higrip.nl` en Instagram niet in Feiten.

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_onderweg.py` (bouwbasis V2). Uitgangsversie: **B** (aanbevolen, 38/40). A, B en C zijn niet aangeraakt.
- Onderwerp: "Vandaag binnen: bestelling {{ name }}" (32 tekens). Preheader: die van B (63 tekens).
- Opbouw: logo, kop "VANDAAG BINNEN." met intro, eigen statusbalk Verzonden / Vandaag / Bezorgd, knop, regel "Niet thuis? Bij de vervoerder zie je welke opties je hebt, zoals de buren of een afhaalpunt.", paneel met vervoerder, code, adres en bestelling, paneel "In dit pakket", notitie, USP-strip, footer.
- Geen foto en geen promo. Variabelen gelijk aan A/B/C, PRELUDE van V1 hergebruikt.

### Dronken-oma-test V2
| Punt | B | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | "VANDAAG BINNEN." + statusbalk met "Vandaag" als actieve stap |
| 2 Actie | 5 | 5 | Eén knop, tak met of zonder tracking (render: href per tak) |
| 3 Doel = trigger | 5 | 5 | Niet missen: direct onder de knop "Niet thuis?" |
| 4 Logica | 5 | 5 | 4 takken: vandaag, los pakket, deelzending zonder naam, geen tracking |
| 5 Feiten | 4 | 4 | Geen tijdstip of tijdvak (NOOIT-test op "12:00" en "tussen" 0 treffers); opties bij niet thuis als [CHECK] |
| 6 Design | 4 | 4 | Geen overloop; beelden nog niet geüpload, geen clienttest |
| 7 Tekst | 5 | 5 | check.py 0 fouten; alt volledig |
| 8 Psychologie | 5 | 5 | Anticipatie plus uitweg: de klant weet wat hij doet als hij niet thuis is |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. Opties bij niet thuis (buren, afhaalpunt) verschillen per vervoerder; de tekst noemt ze als voorbeeld (Liquid-commentaar in `V2.html`).
2. Trigger: Shopify kent "out for delivery" alleen als de vervoerder die status doorgeeft; zie [CHECK]-punten hierboven.
3. Uploaden naar Shopify Files (mens); knop-volgen komt uit de verzendbevestiging.

### Uploadlijst V2 (`onderweg/assets/`)
`higrip-onderweg-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-thuis.jpg`, `-notitie.jpg`, `-voet.jpg` (6) + `higrip-verzendbevestiging-knop-volgen.jpg`. Gedeeld en al in Shopify Bestanden: `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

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

## V3 (26-11-2026)
Bestand: `FINAL.html`, gebouwd met `_build/mails/final_onderweg.py` via `_build/fase2b_final.py`. Basis: **V2** (keuze Lars, `_BRIEFING-V3.md`).
- Wat anders is dan V2: (1) de knop "Volg je pakket" is nu **"Bekijk track & trace"** en gaat naar de vragenpagina, (2) footer V3. De rest is V2; `final_onderweg.py` stopt als de V2-opbouw verandert.
- Aanname: "plus de knop" = deze knop vervangt "Volg je pakket", zodat er één hoofdknop blijft (zelfde functie, nu via de vragenpagina).
- Link: `https://www.higrip.nl/pages/[CHECK: vragenpagina]?tracking={{ trk_url | url_encode }}`. Meegeven als parameter kan: Shopify Liquid heeft het filter `url_encode`. Testrender: `...?tracking=https%3A%2F%2Fvoorbeeld.invalid%2Ftrack%2F3SHIG0001042`.
- Zonder tracking-URL: knop "Bekijk je bestelling" naar de bestelpagina, gelijk aan V2 (er is niets om naar door te sturen).
- [BESLISSING LARS] De trackingnummers in het paneel blijven, net als in V2, direct naar de vervoerder linken. Wil je dat iedereen via de vragenpagina gaat, dan worden ze gewone tekst.

### Wat de vragenpagina moet doen (niet gebouwd)
1. Adres: een Shopify-pagina op higrip.nl, handle nog te kiezen (nu `[CHECK: vragenpagina]`). Geen inlog nodig.
2. Leest de parameter `tracking` uit de URL.
3. Toont kort 1 tot 3 vragen ("Hoe ben je bij ons gekomen?" en dergelijke; welke vragen precies is [BESLISSING LARS]), met keuzerondjes. Antwoorden opslaan zonder persoonsgegevens (alleen totalen, AVG); waar ze terechtkomen (Shopify-formulier, GA4-event of een tool) is [BESLISSING LARS]. Geen nieuwe app zonder akkoord.
4. Altijd een duidelijke knop **"Sla over en bekijk je pakket"**: de klant moet ook zonder antwoord meteen bij zijn tracking kunnen. Na verzenden of overslaan direct doorsturen.
5. Veiligheid: alleen doorsturen naar bekende vervoerdersdomeinen (bv. PostNL, DHL; lijst [CHECK]). Is de parameter leeg of onbekend: doorsturen naar `/account` of de bestelstatus, nooit naar een willekeurige URL (anders is het een open redirect die misbruikt kan worden voor phishing).
6. Mobiel eerst, snel (geen zware scripts), in de huisstijl van de site (Design Agent).

### Dronken-oma-test FINAL
| Punt | V2 | FINAL | Toelichting |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Gelijk aan V2 |
| 2 Actie | 5 | 4 | Eén knop, href per tak getest; maar de vragenpagina bestaat nog niet, dus de knop werkt pas als die er is |
| 3 Doel = trigger | 5 | 5 | Gelijk aan V2 |
| 4 Logica | 5 | 5 | 4 takken; zonder tracking blijft de bestelknop |
| 5 Feiten | 4 | 4 | Gelijk aan V2 |
| 6 Design | 4 | 4 | Nieuwe knop in dezelfde pill-stijl; beelden nog niet geüpload |
| 7 Tekst | 5 | 5 | check.py 0 fouten, alt = tekst in beeld |
| 8 Psychologie | 5 | 5 | Gelijk aan V2 |
| **Totaal** | **38** | **37** | |

### Uploadlijst FINAL
`assets/higrip-onderweg-final-knop-trackentrace.jpg` (nieuw) + de V2-lijst hierboven, zonder `-voet.jpg` (footer V3) + de 3 footer-iconen uit `_build/footer_v3_assets/`.

### Getest FINAL (26-11-2026)
`fase2b_final.py`: check.py 0 fouten op `FINAL.html`; 4 cases gerenderd, 0 testmeldingen (ZICHTBAAR, NIET_IN_BEELD met "Volg je pakket" nergens meer, NOOIT, CTA als href, geen Liquid-resten, geen "Hoi ,"), footerregels en Volt-Ï zichtbaar. Screenshots `screenshots/FINAL--<case>--390.png` en `--800.png` (6) zelf bekeken, scrollWidth 390 en 800, geen kapotte beelden. `_PREVIEW.html` bijgewerkt. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, afbeeldingen uit, render in Shopify, de vragenpagina (bestaat niet). Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
