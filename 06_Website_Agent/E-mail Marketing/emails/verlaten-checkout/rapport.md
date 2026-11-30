---
type: rapport
mail: verlaten-checkout
datum: 2026-11-24
status: concept, correctieronde 1 na toets.md verwerkt; niets opgeslagen of geactiveerd in Shopify of SendWILL
---

# Rapport verlaten checkout

## Trigger en doel
- Trigger: een klant vult in de checkout zijn e-mailadres in en rekent niet af; er volgt automatisch een herinnering.
- Doel: de klant terug naar zijn eigen mandje brengen, zonder druk, nepdeadline, verzonnen schaarste of korting (kaartgrens).
- Systeem: **Shopify-klantmelding Abandoned checkout óf SendWILL** [CHECK, besluit Team HÏ Grip]. Lars noemde deze mail als SendWILL-mail met een commercieel doel. Geen Sendcloud.

## Correctieronde 1 (na `toets.md`, CORRIGEER 23:31)
| Toetspunt | Hersteld | Bewijs |
|---|---|---|
| 1 Afmeldlink ontbreekt | Footer A/B/C: Verzending, Retourneren, **Afmelden** met `href="{{ afmeld_url }}"`; `afmeld_url` komt uit placeholder `hg_afmeld_url` in de prelude | grep op de bron: 1 afmeldlink per versie; zichtbaar in alle 9 renders (testdata `ZICHTBAAR`), vision 390 en 800 |
| 2 SendWILL en dubbele verzending | Sectie hieronder | dit rapport |
| 3 `line_items` | Alle lussen, held en preheader op `subtotal_line_items` | grep `(?<!subtotal_)line_items` in A/B/C = 0; variabelentest toont alleen `subtotal_line_items` |
| 4 Ronde 3 | Uitgevoerd, zie Dronken-oma-test | tabel |
| 5 B zonder maat | Kop, intro en retourzin volgen `heeft_maat` (is er een regel met een echte `variant.title`?) | render `zonder-maat`: "Je keuze is al gemaakt", "je had je bestelling al samengesteld", "Toch niet wat je zocht?"; geen "maat" in de tekst (test `NIET_ZICHTBAAR`) |
| 6 C held zonder prijs | Regelprijs bij de held (`final_line_price`, doorgestreept `original_line_price` als die hoger is) | render: "Maat 43-47 · Aantal 3 · €44,95", lijst €17,95, subtotaal €62,90: de som klopt |
| 7 CHECK 3 achterhaald | Geschrapt | Feiten, wijzigingslog 2026-11-06: "gratis vanaf €35 geldt in alle landen" |

## SendWILL of Shopify, en dubbele verzending [CHECK]
- **Risico:** Shopify stuurt de Abandoned checkout-melding automatisch zolang die aanstaat. Neemt SendWILL deze mail over en blijft de Shopify-melding aan, dan krijgt de klant twee herinneringen voor hetzelfde mandje.
- **Advies:** één kanaal. Zet de Shopify-melding uit op het moment dat SendWILL hem overneemt (en niet eerder, anders krijgt niemand een herinnering). **Besluit voor Team HÏ Grip.**
- **Vertaling naar SendWILL** (niet bevestigd, nooit invullen op gevoel):

| In de mail (Shopify) | Wat SendWILL moet leveren [CHECK echte merge-tag] |
|---|---|
| `url` | link terug naar de eigen checkout of het mandje |
| `subtotal_line_items` met `title`, `product.title`, `variant.title`, `quantity`, `image`, `final_line_price`, `original_line_price` | productregels met foto, maat, aantal en regelprijs |
| `subtotal_price`, `shipping_price`, `total_price` | subtotaal, verzendkosten (of leeg), totaal in centen |
| `shipping_address.first_name`, `billing_address.first_name`, `customer.first_name` | voornaam (leeg mag: de mail heeft een tak zonder naam) |
| `hg_afmeld_url` (placeholder) | afmeldlink van SendWILL |

- Kent SendWILL geen Liquid (`if`, `for`, `assign`), dan werken de takken (drempel, maat, meerdere artikelen) niet en moet de mail opnieuw worden opgezet in de SendWILL-editor. [CHECK]
- Blijft het een Shopify-melding: bevestig in de editor of `unsubscribe_url` bestaat en zet die in de prelude in plaats van `hg_afmeld_url`. Nooit een eigen URL invullen.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/verlaten-checkout.py`), `screenshots/` (24: 3 cases x 3 versies x 390/800 donker, plus 390/1280 licht). Testdata: `_build/testdata/verlaten-checkout.py` (verzonnen dummy; "Voorbeeldartikel" in case `zonder-maat` is geen bestaand product). Componenten: `_build/fase2a_extra.py` (checkout-totalen, regels), ongewijzigd; de lus wordt in de mailbron naar `subtotal_line_items` gezet. `basis.py` ongewijzigd.

| Versie | Onderwerp (tekens) | Preheader (tekens) |
|---|---|---|
| A veilig | Je mandje bij HÏ Grip wacht nog op je (37) | Je was bijna klaar. Ga verder waar je gebleven was. (51) |
| B psychologisch | Je hoeft niets opnieuw te kiezen (32) | Alles ligt nog in je mandje. Rond af en wij versturen binnen 1 werkdag. (71) |
| C gedurfd | Nog niet afgerekend: je mandje bij HÏ Grip (42) | {{ eerste product }} lag nog in je mandje. (54 met voorbeeld) |

- A: korte herinnering, het mandje, één knop, de drie vaste beloftes uit Feiten.
- B, principe **verliesaversie zonder druk (bezitseffect)**: wat je kwijtraakt is je eigen, al gekozen mandje en de feitelijke drempel voor gratis verzending ("Nog €17,05 tot gratis verzending"). Geen schaarste of deadline; de retourtermijn neemt maattwijfel weg. Het onderwerp is nu neutraal over maat (werkt ook zonder maat); de kop "Jouw maat is al gekozen" verschijnt alleen als er een maat is.
- C: ander skelet, product eerst. Links uitgelijnd, grote foto van het eerste product als held met maat, aantal en regelprijs, knop direct eronder, daarna "Ook in je mandje" (zonder het eerste product te herhalen) en de totalen.

## Variabelen en bron
Bron V: https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables. Bron B: https://help.shopify.com/en/manual/products/bundles/bundles-grouped-view-email-template-updates (de templates voor o.a. Abandoned cart gebruiken de lus `{% for line in subtotal_line_items %}`).
| Variabele | Bron |
|---|---|
| `subtotal_line_items` met `title`, `product.title`, `variant.title`, `quantity`, `image`, `original_line_price`, `final_line_price`, `discount_allocations` | B (lus in de verlaten-checkout-template), V (line item properties) [CHECK in de editor] |
| `subtotal_price`, `total_price`, `shipping_price` | V [CHECK: in V beschreven bij Order/Draft order; voor de checkout bevestigen in de editor] |
| `url` (knop terug naar de checkout) | [CHECK] Shopify-standaardtemplate gebruikt `{{ url }}`; bevestigen in de editor vóór plakken. |
| `shipping_address.first_name`, `billing_address.first_name`, `customer.first_name` | V, Order properties [CHECK voor checkout] |
| `hg_afmeld_url` | **Placeholder**, geen bevestigde variabele [CHECK SendWILL-merge-tag of Shopify `unsubscribe_url`] |

Niet gebruikt: `item_count` (niet nodig, het aantal regels komt uit `subtotal_line_items.size`).

## Feiten (bron: 00_Brand_Core/Feiten & Actuele Staat.md)
| Feit in de mail | Sectie |
|---|---|
| Gratis verzending vanaf €35, in alle landen (USP A, drempelzin B en C, "Gratis" in totalen vanaf €35) | Verzending en retour; wijzigingslog 2026-11-06 |
| Binnen 1 werkdag verzonden | Verzending en retour |
| 30 dagen retour | Verzending en retour |
| Maten 35-38, 39-42, 43-47 en €17,95 / €44,95 (alleen testdata) | Producten, 2.0 |
| Footerlinks en domein | Webshop |

Verzendkosten staan niet vast in de mail: ze komen uit `shipping_price`, zoals Shopify ze berekent. Mechanisch afwezig in alle renders: korting, %, voorraad, "op is op", "bijna uitverkocht", "nog maar", "laatste kans", "vandaag nog", "verloopt", "uur".

## Dronken-oma-test
Ronde 1 vond: in C stond het eerste product twee keer; nu toont de lijst alleen de overige artikelen (`offset: 1`). A gebruikte de USP-strip verkeerd, hersteld. Ronde 2: geen punt onder 4, maar de vieren waren niet uitgelegd.
Ronde 3 (na de toets): drie herstelpunten raakten de vieren. Feiten 4 kwam door de achterhaalde CHECK 3, nu 5. C Logica: de som was zonder prijs bij de held niet te volgen, nu wel. B kreeg een tak zonder maat, de kop klopt nu in elk mandje. Gevonden in ronde 3 en hersteld: B zei "Je gripsokken had je al uitgezocht. Het ligt nog in je mandje" (enkelvoud bij meervoud), nu "Alles ligt nog in je mandje".

| Punt | A r2 | A r3 | B r2 | B r3 | C r2 | C r3 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 | 5 | 5 | 5 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 5 | 5 | 5 | 5 | 5 | 5 |
| 5 Feiten | 4 | 5 | 4 | 5 | 4 | 5 |
| 6 Design | 4 | 4 | 4 | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 5 | 5 | 4 | 4 |
| 8 Psychologie | 4 | 4 | 5 | 5 | 4 | 4 |
| **Totaal** | **37** | **38** | **38** | **39** | **36** | **37** |

Waarom de vieren blijven:
- Design 4 (alle versies): op de screenshots geen afsnijding, overlap of contrastprobleem, maar het logo op de Shopify-CDN geeft nog 404 (renders gebruiken een lokale kopie) en er is geen clienttest. Een 5 kan pas na upload van het logo en een test in Gmail en Outlook.
- Tekst C 4: "Deze lag nog in je mandje." leunt op de foto; zonder productfoto staat er alleen de titel eronder.
- Psychologie A 4: A is bewust de neutrale versie, zonder eigen principe. Psychologie C 4: product-eerst trekt aandacht, maar de geruststelling (retour, 1 werkdag) staat pas onderaan.

## Aanbeveling
**B.** Het spreekt het echte verlies aan (je eigen, al gekozen mandje en de afstand tot gratis verzending) zonder iets te verzinnen, en het neemt de grootste twijfel weg: de maat. Zonder maat valt het netjes terug op "Je keuze is al gemaakt". Als Team HÏ Grip deze mail liever neutraal houdt, is A de veilige keuze.

## [CHECK]-punten
1. **Kanaal en dubbele verzending:** Shopify Abandoned checkout of SendWILL; nooit beide tegelijk aan. Besluit Team HÏ Grip.
2. **Afmeldlink:** `hg_afmeld_url` vervangen door de echte SendWILL-merge-tag, of in Shopify `unsubscribe_url` (eerst bevestigen dat die bestaat). Zonder echte waarde is de link leeg.
3. `{{ url }}` en `subtotal_line_items` bevestigen in de Shopify-editor (of de SendWILL-tegenhanger, zie tabel).
4. Of verlaten checkout als transactioneel telt (INVENTARIS). Bij SendWILL telt hij als commercieel: afmeldlink verplicht (staat er) en toestemming nodig.
5. Logo 404, info@ en Instagram niet in Feiten (geldt voor alle mails).
6. Variant `nil` in python-liquid toont in A en C "Maat" zonder waarde; in Shopify is nil gelijk aan blank. Controleren in de editorpreview.

## Getest (24-11-2026, na correctie)
| Test | Hoe | Uitkomst |
|---|---|---|
| Bouw + check bron | `bouw.py` via `fase2a_run.py verlaten-checkout --geen-links`, daarna los `check.py` op A/B/C | 0 fouten, exit 0 |
| Render + check uitvoer | `render.py` (via `fase2a_run.py`), 3 cases x 3 versies = 9 renders | 0 fouten; geen Liquid-resten, geen "Hoi ," |
| Takken | onder drempel 1 artikel ("Kies je in de checkout", "Nog €17,05" in B en C); boven drempel 2 artikelen zonder naam en tweede zonder foto ("Gratis", "€44,95" bij de held, subtotaal €62,90); zonder maat met verzending €4,50 (totaal €14,50, "Nog €25,00", geen "maat") | OK, `ZICHTBAAR`/`NIET_ZICHTBAAR` per case en tekstuitvoer gelezen |
| Variabelen, CTA, links, dark mode | `test_links_darkmode.py verlaten-checkout` (met de hulpbladen `_overzicht*` tijdelijk apart, want die hebben geen knop) | OK: alleen gedocumenteerde namen plus `hg_afmeld_url`; HTML + VML naar `url` in 9 renders; higrip.nl, verzend-, retourpagina en Instagram 200; afmeldplaceholder niet opgehaald; achtergrond #0A0A0A in licht systeemthema op 390 en 1280 |
| Visueel | Zelf bekeken met vision: overzichtsbladen 390 (zonder-maat, boven-drempel) en losse shots C 390, A 800, B 800 | Geen afsnijding, overlap of contrastprobleem; één knop; Afmelden zichtbaar in de footer; prijs bij de held leesbaar |

## Niet getest
- Gmail, Outlook, Apple Mail, iOS Mail: **niet gedaan**.
- Renderen in Shopify of SendWILL, een echte verlaten checkout, en checkouts met bundels (`line.components`): niet gedaan. Niets geplakt, opgeslagen of verstuurd.
- Een case met echte korting zit niet in de testset: de kaartgrens-test verbiedt het woord "korting" in de tekst. Een kortingsregel verschijnt alleen als Shopify die meegeeft (toets.md: case met-korting gaf "Korting −€5,90").

## V2 (25-11-2026, "winkelwagen vergeten")
Bestand: `V2.html`, gebouwd met `_build/mails/v2_verlaten-checkout.py` (bouwbasis V2, zie `_build/README.md` sectie V2). Uitgangsversie: **B** (aanbevolen, 39/40). A, B en C zijn niet aangeraakt.
- Onderwerp: "Klaar voor de volgende move?" (28 tekens). Preheader: "Je selectie wacht nog op je. Rond af en we versturen binnen 1 werkdag." (70 tekens).
- Opbouw: logo, eigen productfoto (klikbaar naar de checkout), kop "KLAAR VOOR DE VOLGENDE MOVE?", intro, statusbalk Gekozen / Checkout / Afrekenen, knop "Ga verder met afrekenen", paneel met de artikelen en totalen als live tekst, notitie van Lars Cretz, USP-strip, footer met Afmelden en de voet.
- Beeldtaal en kop uit `HiGripMedia/Content - HÏ Grip/Emailmarketing/VERLATEN WINKELWAGEN #1.png` (vraag als kop, witte sok op zwart, "ga door waar anderen stoppen"). Geen feit of korting uit het voorbeeld overgenomen. Foto: `Productfoto's/PERFORMANCE GRIP SOCKS/IMG_1566.JPG` (eigen productfoto, geen persoon, dus geen toestemmingsvraag).
- Variabelen: gelijk aan A/B/C (tabel hierboven), PRELUDE van V1 hergebruikt. Er zijn geen nieuwe variabelen.

### Drie verbeteringen ten opzichte van B
1. **Verleiden met eigen beeld.** Een eigen productfoto en de kop van Lars' voorbeeld ("Klaar voor de volgende move?") openen de mail, in plaats van alleen tekst. De foto linkt naar dezelfde checkout als de knop: er is één doel.
2. **Bijna klaar, zichtbaar.** De statusbalk toont Gekozen en Checkout als gedaan (Volt-vinkje) en alleen Afrekenen nog open. Dat is het doelgradiënt-effect: de stap die overblijft voelt klein. B zei dat alleen in tekst.
3. **Twijfel weg op twee plekken.** Een persoonlijke notitie van Lars Cretz vangt maattwijfel op ("Twijfel je nog over je maat ... Mail ons op info@higrip.nl"), en de USP-strip noemt de drie feiten in één blik: Gratis vanaf €35, 1 werkdag verzonden, 30 dagen retour. De drempelzin "Nog €X tot gratis verzending" blijft live in het paneel.
Wat verviel uit B: de kop met maat-tak ("Jouw maat is al gekozen"). De maat staat nu bij het artikel en de twijfel zit in de notitie; de kop werkt daardoor in elk mandje, met of zonder maat.

### Feiten (bron: 00_Brand_Core/Feiten & Actuele Staat.md)
Gratis verzending vanaf €35 in alle landen (Verzending en retour; wijzigingslog 2026-11-06) · binnen 1 werkdag verzonden (Verzending en retour) · 30 dagen retour (Verzending en retour; de USP linkt naar `/pages/retourbeleid`, die 30 dagen zegt). **Korting:** voor de verlaten winkelwagen staat geen kortingscode in het feitenbestand, dus geen korting in de mail ([CHECK] als Liquid-commentaar in `V2.html`).

### Dronken-oma-test V2
| Punt | B r3 | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Foto + "Klaar voor de volgende move?" + "Je selectie wacht nog op je" in de eerste scherm hoogte |
| 2 Actie | 5 | 5 | Eén knop; foto en knop gaan beide naar `{{ url }}` (render: 2x als href) |
| 3 Doel = trigger | 5 | 5 | Verleiden zonder druk: geen deadline, schaarste of korting (`NOOIT`-test 0 treffers) |
| 4 Logica | 5 | 5 | 3 cases: onder drempel 1 artikel (€17,95, "Kies je in de checkout", "Nog €17,05"), boven drempel 2 artikelen zonder naam en zonder foto (subtotaal = totaal €62,90, "Gratis"), zonder maat met verzending (€10,00 + €4,50 = €14,50) |
| 5 Feiten | 5 | 5 | Alleen de drie feiten hierboven |
| 6 Design | 4 | 4 | Geen afsnijding of scroll op 390 en 800 (gemeten), maar 9 nieuwe beelden nog niet geüpload en geen clienttest |
| 7 Tekst | 5 | 5 | check.py: geen gedachtestreepje, pijl, u-vorm of vulwoord; alt dekt elk tekstbeeld |
| 8 Psychologie | 5 | 5 | Bezitseffect (je selectie), doelgradiënt (statusbalk), twijfel weg (notitie, retour) |
| **Totaal** | **39** | **39** | |

Eerlijk: de score blijft 39, omdat de V1-schaal bij B al op 5 zat voor herkenning en psychologie. De winst zit in beeld en energie (punt 6 blijft 4 tot upload en clienttest).

### [CHECK]-punten V2
1. **Korting:** geen kortingscode voor de verlaten winkelwagen in Feiten; Team HÏ Grip beslist of er een komt.
2. **Uploaden naar Shopify Files** (mens, onder exact deze naam) vóór gebruik; tot dan zijn de vakken leeg.
3. Kanaal Shopify of SendWILL, `hg_afmeld_url` en `{{ url }}`/`subtotal_line_items` bevestigen: ongewijzigd, zie [CHECK] 1 t/m 4 hierboven.
4. Tekst in beeld (kop, intro, statusbalk, knop, notitie, voet) leest een klant met afbeeldingen uit via de alt; getest is alleen dat de alt volledig is, niet hoe Gmail of Outlook die toont.

### Uploadlijst V2 (bronbestanden in `verlaten-checkout/assets/`)
`higrip-verlaten-checkout-foto.jpg`, `-titel.jpg`, `-intro.jpg`, `-status.jpg`, `-knop.jpg`, `-notitie.jpg`, `-usp-gratis.jpg`, `-link-afmelden.jpg`, `-voet.jpg` (9 stuks, alle met prefix `higrip-verlaten-checkout`). Gedeeld en al in Shopify Bestanden (orderbevestiging/README.md): `higrip-orderbev-achtergrond, -logo, -usp-verzending, -usp-retour, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Getest V2 (25-11-2026)
| Test | Uitkomst |
|---|---|
| `beelden_v2.py`, `bouw_v2.py`, `check.py` op `V2.html` | 9 beelden, exit 0, 0 fouten |
| `render_v2.py` (3 cases) + check op de renders | 0 fouten; bedragen, CTA-link, geen Liquid-resten, geen "Hoi ," |
| Negatieve test alt-regel | ingekorte alt op knop en USP geeft 2 FOUT |
| Screenshots `screenshots/V2--<case>--390.png` en `--800.png` (6 stuks) | zelf bekeken met vision; afsnijding gemeten in de browser: prijzen binnen het paneel (390: tot 350 px bij paneelrand 370) |
| `maak_preview.py` | `_PREVIEW.html` bijgewerkt, V2 staat vooraan bij verlaten checkout |

Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, weergave met afbeeldingen uit, renderen in Shopify of SendWILL. Niets geüpload, geplakt of opgeslagen.

## V3 (26-11-2026)
V3: `FINAL.html` = V2, met de toon die Lars vroeg: kop "HÉ, JE BENT IETS VERGETEN." en "Maar geen zorgen, we hebben je winkelwagen voor je bewaard." Daarna direct het paneel met de winkelwagen (artikelen, subtotaal, verzending, drempel gratis verzending) en één knop "Terug naar je winkelwagen" naar `{{ url }}`. Weg tegenover V2: de grote foto bovenaan en de statusbalk (voelde als een formulier, minder luchtig), en de oude footer. Notitie van Lars en de USP-strip blijven. Nieuwe beelden (uploaden, mens): `assets/higrip-verlaten-checkout-final-titel.jpg`, `-final-intro.jpg`, `-final-knop.jpg`. Placeholder `hg_afmeld_url` is niet meer nodig. [CHECK: korting] blijft: geen kortingscode in Feiten, dus geen korting getoond.
Testgevallen: onder drempel 1 artikel, boven drempel zonder naam, zonder maat; 0 testmeldingen, CTA 1x als href.
**Score V3:** Herkenning 5, Actie 5, Doel 5, Logica 5, Feiten 4, Design 5, Tekst 5, Psychologie 5. **Totaal 39/40.** Feiten 4: afmeldlink en sociale URL's nog [CHECK].
Gebouwd met `_build/bouw_final_nieuw.py` (opbouw in `_build/mails/final_<mail>.py`), footer V3 uit `_build/footer_v3.py`. check.py 0 fouten; `render_final.py` zonder regressievergelijking (inhoud is bewust anders): elke testmelding telt als fout, testwaarden in `testdata/<mail>.py` dict `FINAL`. Screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. Footer-checks als in fase 1: [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet. Score (dronken-oma, max 40) door de maker zelf; Website-QA bestaat nog niet, dus de onafhankelijke toets ontbreekt.

> Map: [[06 Website Agent — Index]]
