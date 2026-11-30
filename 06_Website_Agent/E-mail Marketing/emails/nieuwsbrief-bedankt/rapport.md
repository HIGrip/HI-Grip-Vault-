---
type: rapport
mail: nieuwsbrief-bedankt
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify of SendWILL
---

# Rapport nieuwsbrief-bedankt

## Trigger en doel
- Trigger: klant meldt zich aan voor de nieuwsbrief op higrip.nl (automatiseringsmail, geen campagne; scope-uitbreiding Lars 24-11-2026).
- Doel: welkom, bevestigen dat de aanmelding binnen is, verwachting zetten (elke drie weken één waardevolle mail, Feiten "Nieuwsbrief") en, alleen als die bij aanmelding hoort, de kortingscode tonen.
- Systeem: [CHECK] vermoedelijk SendWILL (de SendWILL-app draait op de live site, gezien in `Homepage-prototype/refs/13-footer/live-home.html`); niet bevestigd welk systeem deze mail verstuurt.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/nieuwsbrief-bedankt.py`, niet met de hand wijzigen), `screenshots/` (18 beelden 390/800 px voor 3 cases + 6 licht-thema 390/1280). Testdata: `_build/testdata/nieuwsbrief-bedankt.py` (verzonnen dummy).

| Versie | Onderwerp (tekens) | Preheader (tekens, langste tak) |
|---|---|---|
| A veilig | Welkom bij HÏ Grip (18) | Je code {{ kortingscode }} vind je in deze mail. Elke drie weken één mail van ons. (74) |
| B psychologisch | Je eerste stap is gezet (23) | Je bent aangemeld voor de nieuwsbrief van HÏ Grip. Zo gaat het verder. (70) |
| C gedurfd | {{ voornaam }}, welkom bij HÏ Grip (29) | Elke drie weken één mail. Alleen inhoud waar je in je sport wat aan hebt. (73) |

- A: logo, kop, ticket met code, één knop "Naar de shop", kaart "Wat je kunt verwachten" (ritme, afmelden, 3500+ sporters).
- B, principe **commitment en consistentie**: de aanmelding wordt benoemd als eerste stap (vaste zin uit Brand Voice: "Elke sporter is ooit begonnen met de eerste stap"), daarna een tijdlijn van wat er komt en pas dan de code en één kleine volgende stap.
- C: ander skelet. Topbalk in plaats van gecentreerd logo, sportfoto als held, kop links en groot, grote code, knop links.
- Zonder code (veld leeg) verdwijnt het hele codeblok, ook in de preheader van A. Getest.

## Variabelen
Alle externe velden lopen via één blok bovenin elke HTML (`PRELUDE`). Dit zijn **placeholders**, geen bevestigde merge-tags:

| Placeholder | Betekenis |
|---|---|
| `hg_voornaam` | voornaam abonnee (mag leeg) |
| `hg_kortingscode` | code die bij aanmelding hoort (leeg = geen codeblok) |
| `hg_korting_waarde` | weergave van de waarde, bv. "10%" of "€5" (leeg = niet genoemd) |
| `hg_code_einddatum` | echte einddatum als tekst (leeg = niet genoemd) |
| `hg_afmeld_url` | afmeldlink van het verzendsysteem |

[CHECK] Exacte SendWILL-variabelen opzoeken en alleen de hg_-namen vervangen. Kent SendWILL geen Liquid (`if`/`assign`), dan vooraf één tak kiezen.

## Feiten
| Feit in de mail | Bron |
|---|---|
| Elke drie weken één mail met waardevolle inhoud | Feiten, "Nieuwsbrief" |
| De keuze van 3500+ sporters | Feiten, "Aantal sporters"; Brand Voice |
| Wij leggen de basis, jij presteert. / Ga door waar anderen stoppen. / Elke sporter is ooit begonnen met de eerste stap. | Brand Voice & Tone of Voice |
| Foto C: `higrip.nl/cdn/shop/files/Tennis_gripsokken_wit.jpg` | bestaand beeld op higrip.nl (200) |
| info@higrip.nl, Instagram | [CHECK] niet in Feiten, uit goedgekeurde referentie |

Code, waarde en einddatum: **niet ingevuld**. In de vault staat niet dat er een aanmeldcode bestaat. Testdata gebruikt `VOORBEELD10` / `VOORBEELDWELKOM2026XL`, duidelijk geen echte code.

## Dronken-oma-test
Ronde 1 vond: lange code brak midden in het woord af (`word-break:break-all`, nu alleen breken als het echt niet past); sportfoto C laadde niet (cdn.shopify.com onbereikbaar vanaf de testmachine, nu via higrip.nl/cdn, 200); derde punt in A herhaalde sporten zonder nut (nu vaste slogan). Ronde 2: geen punt onder 4.

| Punt | A r1 | A r2 | B r1 | B r2 | C r1 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 | 4 | 5 | 5 |
| 2 Actie (één CTA) | 5 | 5 | 5 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 4 | 5 | 4 | 5 | 4 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 3 | 4 |
| 7 Tekst | 4 | 5 | 5 | 5 | 5 | 5 |
| 8 Psychologie | 4 | 4 | 5 | 5 | 4 | 4 |
| **Totaal** | 35 | **37** | 36 | **37** | 35 | **37** |

Feiten 4: code-bestaan en contact niet in Feiten. Design 4: logo-URL 404 (zie orderbevestiging), geen clienttests. B herkenning 4: het woord "welkom" valt niet; de kop gaat over de stap.

## Aanbeveling
**B** bij een gelijke score. Het bevestigt de aanmelding als bewuste keuze en laat precies zien wat er komt, wat past bij een nieuwsbrief die maar eens per drie weken komt. **C** als er een welkomstcode is en je beeld wilt laten werken; **A** als veilige terugval.

## [CHECK]-punten
1. Hoort er een kortingscode bij aanmelding? Zo ja: welke code, waarde en einddatum (niet in Feiten). Zo nee: velden leeg laten, de mail werkt zonder.
2. Welk systeem verstuurt de mail (SendWILL?) en de exacte merge-tags voor voornaam, code, waarde, einddatum en afmeldlink.
3. Logo-URL geeft 404 (zelfde punt als orderbevestiging, `basis.py` `LOGO`).
4. info@higrip.nl en Instagram bevestigen in Feiten.
5. AVG: dubbele opt-in vereist of niet; zo ja, is dit de bevestigingsmail of komt hij daarna?

## Getest
| Test | Uitkomst |
|---|---|
| `py -3.12 bouw.py nieuwsbrief-bedankt` (check.py) | 0 fouten; onderwerp max 29, preheader max 74 tekens |
| `render.py`: 9 renders (3 versies x 3 cases: met code, zonder code en naam, lange code zonder datum) | 0 fouten, geen Liquid-resten |
| `test_links_darkmode.py` (gedeeld, via hooks in testdata) | OK |
| `test_links_darkmode_fase2e.py` (kopie in kanban-werkmap, zie onder) | OK: 1 CTA per render (HTML + VML), links 200, tekst per case wel/niet aanwezig, geen nepschaarste-woorden |
| Visueel 390 en 800 px, zelf bekeken (vision, ook ingezoomd) | geen overlap of scroll; lange code breekt netjes binnen de kaart; tijdlijn uitgelijnd |
| Dark mode | color-scheme, keep-white, [data-ogsc], bgcolor; achtergrond blijft #0A0A0A |

## Niet getest
- Gmail, Outlook (VML-knop), Apple Mail, iOS Mail: niet gedaan.
- Render in SendWILL of Shopify zelf; Liquid-ondersteuning van SendWILL onbekend.
- Echte afmeldlink (placeholder, niet opgehaald).
- Extra test: het gedeelde `test_links_darkmode.py` is niet gewijzigd; de strengere kopie staat in de kanban-werkmap `t_32168892` en niet in de vault.

## V2 (26-11-2026, "je eerste stap is gezet")
Bestand: `V2.html`, gebouwd met `_build/mails/v2_nieuwsbrief-bedankt.py`. Uitgangsversie: **B** (aanbevolen). A, B en C niet aangeraakt.
- Onderwerp: "Je eerste stap is gezet". Preheader: "Je code {{ kortingscode }} staat in deze mail." (alleen met code) + "Elke drie weken één mail van ons."
- Opbouw: logo, eigen productfoto (`Productfoto's/PERFORMANCE GRIP SOCKS/IMG_1555.JPG`, paar gripsokken in het licht op zwart, geen persoon), kop "JE EERSTE STAP IS GEZET.", intro, "Welkom bij HÏ Grip, <naam>." (zonder naam: "Welkom bij HÏ Grip."), lijst "Zo gaat het verder" (aangemeld, elke drie weken één mail, afmelden kan altijd), codepaneel alleen als er een code is, knop "Bekijk de gripsokken", notitie, USP-strip 3500+ sporters / Gratis vanaf €35 / 30 dagen retour, footer met Shop en Afmelden.
- Beeldtaal uit `HiGripMedia/Content - HÏ Grip/Emailmarketing/NEW SUBSCRIBERS #1.png` (grote welkomstkop, lijst op zwart). Niet overgenomen: "10% korting" en beloftes als exclusive deals, trends of behind the scenes (staan niet in Feiten; NOOIT-lijst 0 treffers).

### Wat V2 beter doet
1. **Welkom valt nu echt.** B miste het woord "welkom" (herkenning 4); V2 zet het direct onder de kop, met of zonder naam.
2. **Beeld en energie.** Eigen productfoto bovenaan, zoals de referentie.
3. **Verwachting concreet.** De lijst zegt wat er komt (elke drie weken één mail, uit Feiten) en dat afmelden altijd kan; de code staat alleen in beeld als hij er is.

### Dronken-oma-test V2
| Punt | B r2 | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 4 | 5 | Foto + kop + "Welkom bij HÏ Grip" in het eerste scherm |
| 2 Actie | 5 | 5 | Foto en knop naar de shop (render: 4x href incl. footer) |
| 3 Doel = trigger | 5 | 5 | Bevestigen en verwachting zetten |
| 4 Logica | 5 | 5 | 3 cases: met code, zonder code en naam, lange code zonder datum |
| 5 Feiten | 4 | 4 | 3500+, elke drie weken, €35, 30 dagen uit Feiten; welkomstcode niet in Feiten |
| 6 Design | 4 | 4 | Geen afsnijding 390/800, upload en clienttest open |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Commitment (eerste stap), sociale bevestiging (3500+) |
| **Totaal** | **37** | **38** | |

### [CHECK]-punten V2
1. Bestaat er een welkomstcode? Niet in Feiten; zonder code verdwijnt het paneel (getest).
2. Platform en merge-tags (`hg_`-placeholders) en de echte afmeldlink.
3. Upload (mens). De USP gebruikt `higrip-verlaten-checkout-usp-gratis.jpg` (uploadlijst verlaten-checkout).

### Uploadlijst V2 (bronbestanden in `assets/`)
`higrip-nieuwsbrief-bedankt-foto.jpg`, `-titel.jpg`, `-intro.jpg`, `-lijst.jpg`, `-knop.jpg`, `-notitie.jpg`, `-usp-sporters.jpg`, `-link-shop.jpg`, `-link-afmelden.jpg`, `-voet.jpg` (10). Gedeeld en al in Shopify Bestanden (volgens eerdere rapporten): `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Getest V2 (26-11-2026)
- `bouw_v2.py` + `check.py` op `V2.html`: 0 FOUT (o.a. geen gedachtestreepje, pijl of u-vorm; alt dekt elk tekstbeeld; preheader binnen 90 tekens).
- `render_v2.py`: alle testgevallen 0 fouten (ZICHTBAAR, NIET_ZICHTBAAR, NOOIT-lijst, CTA als href naar de verwachte url).
- Screenshots `screenshots/V2--<case>--390.png` en `--800.png`: scrollWidth gelijk aan de breedte (geen horizontale scroll), geen kapotte beelden; zelf bekeken (in stukken van 1000 px).
### Niet getest V2
Gmail, Outlook en Apple Mail; dark mode in een echte client; echte Shopify- of SendWILL-verzending (niets in Shopify gezet, niets geüpload).

## V3 (26-11-2026): FINAL, volledig nieuw ontwerp (opdracht Lars 25-11-2026)
Bestand: `FINAL.html` (volledig nieuw ontwerp, familie V2, nieuwe footer V3). Screenshots: `screenshots/FINAL--standaard--390.png` en `--800.png`. A, B, C en V2 blijven staan. Bouw: `_bouw/maak_beelden_v3.py` (beelden), `_bouw/bouw_final_v3.py` (HTML + `check.py`), `_bouw/render_v3.py` (lokale render en screenshots).

### Ontwerp
1. **Hero (600 x 820, volle breedte)**: titel "JE EERSTE STAP IS GEZET." over de foto heen. De kop staat in het zwart boven de bovenbenen en loopt erin over; "STAP" is groot in Volt. De sokken (HÏ Grip-logo leesbaar) en schoenen staan onder de titel en worden niet bedekt. Beeld: TVB OPEN 2026 `20260719-KC8A0104.jpg`, twee benen, geen gezicht.
2. **Band (600 x 806)**: "3500+" groot in Volt over een zwart-wit foto van vier paar benen (`20260719-KC8A0061.jpg`, geen gezichten). De uitgeknipte 5-pack (originele PNG met alpha, `Performance Gripsokken 2.0 Wit 5-pack productfoto ZA.png`) komt over de rand van de foto de stappen in en raakt de onderkant van het plusteken (echte verweving, de sokken liggen voor de tekst). Daaronder de stappen 01 t/m 03 met tekst van minimaal 13 px op een telefoon van 390 px.
3. Rest: logo, intro, knop "Bekijk de gripsokken" en notitie van Lars zijn de bestaande V2-beelden (ongewijzigd), daarna footer V3.

Referentie uit `Emailmarketing/`: NEW SUBSCRIBERS #1 (grote kop, Volt als enige accent) en #4 (foto's die in de kop overlopen), RESULTAAT TELT. (tekst over een foto van voet met sok). Niet overgenomen: "10% korting", code GRIP50 en "50% OFF" (staan niet in Feiten & Actuele Staat).

### Merkregels
Volt alleen voor accenten (STAP, 3500+, nummers, slotpunt), nooit als knopvulling. Foto's zijn donker en hoog contrast; de bovenste foto behoudt zijn warme klei als enige warme licht, de tweede is zwart-wit zodat Volt de enige kleur is. Eén aandachtspunt per beeld. Eigen beelden alleen. Geen gedachtestreepjes, u/uw of verzonnen feiten (3500+ en elke drie weken staan in Feiten).

### Beeldbron en toestemming
- `20260719-KC8A0104.jpg` en `20260719-KC8A0061.jpg` (Campagnes _ Events/FOTO'S TVB OPEN 2026): alleen benen en voeten, geen gezicht, dus geen herkenbare persoon. [CHECK: toestemming beeld] blijft staan als Lars of Timo toch een rechthebbende verwacht (fotograaf, spelers). Hij gaat uit van beeldrechten van HÏ Grip op eigen campagnemateriaal.
- Originelen zijn niet gewijzigd; bewerkt werk staat alleen in `assets/`.

### [CHECK]-punten V3
1. Welkomstkorting: staat niet in Feiten, dus er is geen code en geen kortingsvak ([CHECK: welkomstkorting]; VOORHEEN stond er een `hg_kortingscode`-placeholder in V2).
2. Afmeldlink: SendWILL-variabele niet gedocumenteerd, "Afmelden" in de footer is onderstreepte tekst zonder link ([CHECK: afmeldlink]).
3. Footer: TikTok- en Facebook-URL ontbreken ([CHECK: URL]); de iconen staan zonder link.
4. Platform en echte client: nog niet getest in SendWILL of mailclients.
5. Beeldrechten en gezichten: zie boven.

### Uploadlijst V3 (naar Shopify Files, door een mens)
Nieuw: `higrip-nieuwsbrief-bedankt-final-hero.jpg`, `higrip-nieuwsbrief-bedankt-final-band.jpg` (beide `assets/`).
Hergebruikt uit V2 (al in `assets/`, zelfde bestandsnaam): `-intro.jpg`, `-knop.jpg`, `-notitie.jpg`.
Gedeeld (staat al in Shopify): `higrip-orderbev-logo.jpg`, `higrip-orderbev-achtergrond.jpg`.
Footer V3 (map `_build/footer_v3_assets/`): `higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`.
Niet meer gebruikt in FINAL: `-foto.jpg`, `-titel.jpg`, `-lijst.jpg`, `-usp-sporters.jpg`, `-link-shop.jpg`, `-link-afmelden.jpg`, `-voet.jpg`.

### Getest V3
- `bouw_final_v3.py` + `check.py` op `FINAL.html`: 0 fouten. Alt van elk beeld bevat alle tekst in het beeld (manifest `_teksten.json`).
- `render_v3.py`: geen Liquid-resten, geen ontbrekende beelden, scrollWidth gelijk aan de viewport (390 en 800), geen horizontale scroll.
- Zijranden van de foto's lopen 34 px uit in het zwart (gemeten: op 800 px kleuren de pixels naast de kolom en direct binnen de rand dicht bij #0A0A0A, geen harde rand).
- Zelf bekeken: screenshots 390 en 800 px in stukken (vision), plus 100%-uitsnedes van de hero en de band. Overlap sokken met tekst gemeten in code (tekstbox en alpha-bbox van de sokken); alleen het plusteken van "3500+" wordt bewust licht geraakt.
### Niet getest V3
Gmail, Outlook, Apple Mail, iOS Mail; dark mode in een echte client (de mail heeft een vaste donkere basis); SendWILL-test; beelden van de CDN (nog niet geüpload, de render gebruikt lokale bestanden); Outlook (Word-engine) met tekst-in-beeld en de volle-breedte rijen. Geen onafhankelijke Design-QA beschikbaar. Beeldgewicht: hero 325 KB, band 217 KB, samen ruim 540 KB; op mobiel acceptabel maar zwaarder dan de V2-mails.
### Wat ik mis of kan beter
- De hero is een foto met kleur uit de klei; een echte atleet-uitsnede is niet gemaakt: de 18 bestaande cutouts in `HiGripMedia/_Output/design/early-access-v3/cut/` tonen meestal geen voeten of sokken en de automatische uitsnede van de TVB-foto's gaf kleirand. Daarom verweef ik de uitgeknipte productsokken (schone alpha) met de tekst en niet een atleet.
- Echte tekst achter een uitgeknipte atleet kan pas met een handmatig vrijgestelde uitsnede (fotograaf of Photoshop). Voorstel voor Lars, kost tijd of een tool.

> Map: [[06 Website Agent — Index]]
