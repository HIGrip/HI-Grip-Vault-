---
type: rapport
mail: kortingscode-verloopt
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify of SendWILL
---

# Rapport kortingscode-verloopt

## Trigger en doel
- Trigger: een klant heeft een kortingscode die nog niet gebruikt is en binnenkort verloopt (automatiseringsmail; scope-uitbreiding Lars 24-11-2026). [CHECK] wanneer precies (bv. X dagen voor de einddatum) bepaalt het verzendsysteem.
- Doel: eerlijke herinnering dat de code nog geldig is tot de echte einddatum. Geen nepschaarste, geen nepdeadline, geen aftelklok, geen "laatste kans".
- Systeem: [CHECK] vermoedelijk SendWILL (app draait op de live site); niet bevestigd.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/kortingscode-verloopt.py`), `screenshots/` (18 beelden 390/800 px + 6 licht-thema 390/1280). Testdata: `_build/testdata/kortingscode-verloopt.py` (verzonnen dummy). Gebruikt dezelfde ticket-stub als nieuwsbrief-bedankt, zodat de twee mails één familie zijn.

| Versie | Onderwerp (tekens, met datum) | Preheader (tekens, langste tak) |
|---|---|---|
| A veilig | Je kortingscode is geldig tot {{ einddatum }} (40) | Code {{ kortingscode }}, {{ korting_waarde }} korting. Vul hem in bij het afrekenen. (66) |
| B psychologisch | Je code werkt nog tot {{ einddatum }} (32) | Eén klik: je code wordt bij het afrekenen automatisch toegepast. (64) |
| C gedurfd | Herinnering: je code loopt tot {{ einddatum }} (41) | Gebruik hem of laat hem verlopen. Geen nieuwe actie, gewoon een herinnering. (76) |

Zonder einddatum vallen onderwerp, intro en datumrij terug op "nog geldig" zonder datum. Getest.

- A: logo, kop "Je code is nog geldig", ticket met code, waarde en datum, één knop, verzend- en retourbelofte.
- B, principe **frictie weghalen**: de knop opent de shop met de code al toegepast (Shopify-kortingslink `/discount/CODE`), met de code als tekst eronder voor wie de knop niet werkt. De reden om te handelen is gemak, niet schaarste.
- C: ander skelet. Topbalk, korte kop links, de code groot als held, de einddatum als feitelijke rij ("Geldig tot"), één zin dat gebruiken of laten verlopen allebei prima is.
- Alle drie de knoppen gaan naar `code_url` (code automatisch toegepast, daarna /collections/all).

## Variabelen
Placeholders in het `PRELUDE`-blok bovenin elke HTML, geen bevestigde merge-tags: `hg_voornaam`, `hg_kortingscode`, `hg_korting_waarde` (bv. "10%" of "€5", mag leeg), `hg_einddatum` (echte einddatum als leesbare tekst, mag leeg), `hg_afmeld_url`. `code_url` wordt in de mail zelf opgebouwd uit de code.
[CHECK] exacte SendWILL- of Shopify-variabele per veld; alleen de hg_-namen vervangen.

## Feiten
| Feit | Bron |
|---|---|
| Binnen 1 werkdag verzonden, 30 dagen retour, /pages/verzendbeleid, /pages/retourbeleid | Feiten, "Verzending en retour" (links 200) |
| `https://www.higrip.nl/discount/CODE?redirect=/collections/all` | Shopify-functie kortingslink; met de voorbeeldcode geeft hij 200 en eindigt op /collections/all. [CHECK] met een echte code testen of hij wordt toegepast |
| info@higrip.nl, Instagram | [CHECK] niet in Feiten |

Code, percentage en einddatum zijn **niet** ingevuld of gekozen.

## Dronken-oma-test
Ronde 1 vond: code brak in de lopende tekst op 390 px midden in het woord af ("VOOR / BEELD10", nu breken alleen als het niet past); C toonde de einddatum twee keer (in de ticket én in de datumrij, ticket nu zonder datum); twee zinnen beloofden iets wat ik niet kan garanderen ("geen kleine lettertjes", "geen tweede herinnering", geschrapt); A en C stuurden naar de shop zonder code toe te passen terwijl dat kan (nu `code_url`). Ronde 2: geen punt onder 4.

| Punt | A r1 | A r2 | B r1 | B r2 | C r1 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 | 5 | 4 | 4 |
| 2 Actie (één CTA) | 4 | 5 | 5 | 5 | 4 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 4 | 5 | 4 | 5 | 3 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 4 | 4 |
| 7 Tekst | 5 | 5 | 4 | 5 | 4 | 5 |
| 8 Psychologie | 4 | 4 | 5 | 5 | 4 | 4 |
| **Totaal** | 35 | **37** | 36 | **38** | 32 | **36** |

Feiten 4: kortingslink en merge-tags niet met echte code getest. C herkenning 4: zonder datum is de datumrij weg en is de mail heel kaal.

## Aanbeveling
**B.** Eerlijk en het minste werk voor de klant: één klik en de code staat erop. A als veilige terugval; C als je de code zelf als beeld wilt laten werken.

## [CHECK]-punten
1. Welk systeem verstuurt deze mail, op welk moment, en de exacte variabelen voor code, waarde, einddatum en afmeldlink.
2. Alleen versturen als de code nog niet gebruikt en nog geldig is; anders klopt de mail niet.
3. Kortingslink `/discount/CODE` testen met een echte code in een testbestelling (niet afrekenen).
4. Of een klant zonder marketingtoestemming deze herinnering mag krijgen (AVG); de footer gaat uit van aanmelding.
5. Logo-URL 404 en contactgegevens, zelfde als orderbevestiging.

## Getest
| Test | Uitkomst |
|---|---|
| `py -3.12 bouw.py kortingscode-verloopt` (check.py) | 0 fouten; onderwerp max 41, preheader max 76 tekens |
| `render.py`: 9 renders (met alles; geen naam + lange code + €; geen waarde + geen datum) | 0 fouten, geen Liquid-resten |
| `test_links_darkmode.py` (gedeeld, via hooks in testdata) | OK |
| `test_links_darkmode_fase2e.py` (kopie in kanban-werkmap) | OK: 1 CTA per render naar `code_url` (HTML + VML), links 200, geen "geldig tot" of "korting." als de velden leeg zijn, geen nepschaarste-woorden |
| Visueel 390 en 800 px, zelf bekeken (vision, ook ingezoomd) | geen overlap of scroll; code heel in lopende tekst; datumrij past |
| Dark mode | achtergrond blijft #0A0A0A, keep-white aanwezig |

## Niet getest
- Gmail, Outlook (VML-knop), Apple Mail, iOS Mail.
- Render in SendWILL of Shopify; of SendWILL Liquid en `url_encode` ondersteunt.
- Of de kortingslink de code echt toepast in de checkout.
- Echte afmeldlink.

## V2 (26-11-2026, "je code werkt nog")
Bestand: `V2.html`, gebouwd met `_build/mails/v2_kortingscode-verloopt.py`. Uitgangsversie: **B** (aanbevolen, "in één klik"). A, B en C niet aangeraakt.
- Onderwerp: "Je code werkt nog tot {{ einddatum }}" (zonder datum: "Je code werkt nog"). Preheader: "Eén klik: je code wordt bij het afrekenen automatisch toegepast."
- Opbouw: logo, eigen productfoto (`Productfoto's/PERFORMANCE GRIP SOCKS/IMG_1551.JPG`, gripsok in het licht op zwart, geen persoon; klikbaar naar dezelfde kortingslink), kop "JE CODE WERKT NOG.", intro, codepaneel (code groot, waarde en einddatum, terugvaltekst), knop "Gebruik je code" naar `{{ code_url }}`, eerlijke regel "Gebruik je hem niet, dan vervalt hij na ... Meer is er niet.", notitie over maattwijfel, USP-strip, footer met Shop, Verzending en Afmelden.
- Beeldtaal uit `HiGripMedia/Content - HÏ Grip/Emailmarketing/DISCOUNT REMINDER #1.png` (korte kop, code groot op zwart). De "10% OFF" uit dat voorbeeld is niet overgenomen: code, waarde en datum komen uit het verzendsysteem.

### Wat V2 beter doet
1. **Code als held.** Code groot in een eigen paneel; op 800 px één regel, op 390 px breekt een code van 21 tekens netjes af (gemeten).
2. **Beeld en energie.** Eigen productfoto bovenaan, zoals de referentie.
3. **Eerlijk, zonder nepdruk.** Geen aftelklok of "laatste kans" (NOOIT-lijst 0 treffers); de einddatum is een feit, geen dreiging.

### Dronken-oma-test V2
| Punt | B r2 | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Foto + kop + code in het eerste scherm |
| 2 Actie | 5 | 5 | Foto en knop naar `{{ code_url }}` (render: 2x href) |
| 3 Doel = trigger | 5 | 5 | Herinnering zonder nepdeadline |
| 4 Logica | 5 | 5 | 3 cases: alles, lange code zonder naam, zonder waarde en datum |
| 5 Feiten | 4 | 4 | Gratis vanaf €35, 1 werkdag, 30 dagen; kortingslink niet met echte code getest |
| 6 Design | 4 | 4 | Geen afsnijding 390/800, upload en clienttest open |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Bezit (je code), frictie weg, twijfel weg |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. Platform (SendWILL of Shopify) en de echte merge-tags voor `hg_voornaam`, `hg_kortingscode`, `hg_korting_waarde`, `hg_einddatum`, `hg_afmeld_url` (PLACEHOLDERS).
2. Kortingslink `/discount/<code>?redirect=/collections/all` met een echte code testen.
3. Upload (mens). De USP gebruikt `higrip-verlaten-checkout-usp-gratis.jpg` (staat op de uploadlijst van verlaten-checkout).

### Uploadlijst V2 (bronbestanden in `assets/`)
`higrip-kortingscode-verloopt-foto.jpg`, `-titel.jpg`, `-intro.jpg`, `-knop.jpg`, `-notitie.jpg`, `-link-shop.jpg`, `-link-afmelden.jpg`, `-voet.jpg` (8). Gedeeld en al in Shopify Bestanden (volgens eerdere rapporten): `higrip-orderbev-achtergrond, -logo, -knop-bestelling, -usp-verzending, -usp-retour, -usp-vragen, -link-verzending, -link-retour, -link-mail, -link-instagram, -link-site`.

### Getest V2 (26-11-2026)
- `bouw_v2.py` + `check.py` op `V2.html`: 0 FOUT (o.a. geen gedachtestreepje, pijl of u-vorm; alt dekt elk tekstbeeld; preheader binnen 90 tekens).
- `render_v2.py`: alle testgevallen 0 fouten (ZICHTBAAR, NIET_ZICHTBAAR, NOOIT-lijst, CTA als href naar de verwachte url).
- Screenshots `screenshots/V2--<case>--390.png` en `--800.png`: scrollWidth gelijk aan de breedte (geen horizontale scroll), geen kapotte beelden; zelf bekeken (in stukken van 1000 px).
### Niet getest V2
Gmail, Outlook en Apple Mail; dark mode in een echte client; echte Shopify- of SendWILL-verzending (niets in Shopify gezet, niets geüpload).

## V3 (26-11-2026)
Bestand: `FINAL.html`, gebouwd met `_build/mails/final_kortingscode-verloopt.py` via `_build/fase2b_final.py`. Basis: **A**, verder uitgewerkt met een **statische timer** (keuze Lars).
- Opbouw: logo, kop "Je code is nog geldig" met de einddatum in de intro, **timerblok** ("Nog geldig", grote cijfers dagen en uren in Volt, daaronder "Geldig tot <dag maand jaar>, <uu:mm>" en "Stand op het moment dat we deze mail verstuurden."), ticket met de code (zonder dubbele datum), knop **"Shop met je code"** (was "Naar de shop"; zegt nu wat er gebeurt), regel "Je code staat dan al klaar bij het afrekenen. Werkt dat niet, vul hem dan zelf in.", USP-strip, footer V3 met een echte afmeldlink (`afmeld_url`, SendWILL).
- Hoe de timer rekent: uit één nieuwe waarde `hg_einddatum_iso` (de echte einddatum als datum-tijd, bv. `2026-11-30T23:59:00+01:00`) min het moment van verzenden (`"now" | date: "%s"`). Datum in de tekst en timer komen uit dezelfde waarde, ze kunnen niet uit elkaar lopen.
- Geen nepschaarste: geen datum, geen timer. Einddatum voorbij: geen datum en geen timer. Minder dan een uur: alleen de datum. Bij minder dan een dag vervalt het dagenvak (alleen uren). Geen minuten of seconden: in een statisch beeld kloppen die bij het openen al niet meer. Geen woorden als "laatste kans" of "bijna weg" (NOOIT-test).
- **[BESLISSING LARS: live countdown-dienst]** Een klok die bij elke opening opnieuw rekent, vraagt een externe beelddienst (bv. Sendtric, MotionMail, NiftyImages). Dat is een nieuwe tool en een extern domein in de mail; niet gekozen of ingebouwd.
- [CHECK] `hg_einddatum_iso` is een placeholder zoals de andere hg_-namen. Rekent SendWILL geen Liquid, dan moeten dagen, uren en datum als aparte merge-tags komen of blijft de timer weg. Het onderwerp gebruikt nog `hg_einddatum` als tekst (zoals A).

### Dronken-oma-test FINAL
| Punt | A r2 | FINAL | Toelichting |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Kop plus timer: in één blik "nog geldig, zo lang nog" |
| 2 Actie | 5 | 5 | Eén knop, tekst zegt dat de code meegaat (render: code_url als href) |
| 3 Doel = trigger | 5 | 5 | Herinnering aan een echte einddatum |
| 4 Logica | 5 | 5 | 4 takken: dagen en uren, alleen uren, datum voorbij, geen datum |
| 5 Feiten | 4 | 4 | Merge-tags, Liquid in SendWILL en de kortingslink niet met een echte code getest |
| 6 Design | 4 | 4 | Timer in de huisstijl (paneel, Volt alleen in de cijfers); geen clienttest |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 4 | 5 | Echte deadline zichtbaar en concreet, zonder druk te verzinnen |
| **Totaal** | **37** | **38** | |

### Getest FINAL (26-11-2026)
`fase2b_final.py`: check.py 0 fouten op `FINAL.html`; 4 cases gerenderd met einddatums vanaf het moment van renderen (3 dagen 5 uur; 7 uur; 2 uur geleden; geen datum), 0 testmeldingen: timer en datum per tak juist, geen timer en geen datum als die voorbij of onbekend is, CTA als href, footerregels en Volt-Ï zichtbaar. Screenshots `screenshots/FINAL--met-alles--390.png`, `--800.png`, `FINAL--laatste-dag-lange-code--*`, `FINAL--zonder-waarde-zonder-datum--*` zelf bekeken; lange code past op 390 px. Lokaal draait de timer op een nagebootste date-filter (`fase2b_final.py`); in Shopify/SendWILL niet getest. Niet getest: Gmail, Outlook, Apple Mail, dark mode in een client, echte verzending. Niets geüpload of in SendWILL gezet.

## V3.1 live timer (26-11-2026, opdracht Lars "maak een timer via Cloudflare")
De statische timer in `FINAL.html` is vervangen door een **aftellende GIF** van de eigen Cloudflare Worker in `../_timer-worker/` (lokaal gebouwd en getest, **niet gedeployd**). Vorige versie bewaard: `FINAL-v3-statisch.html`.
- Beeld: `<img src="https://[CHECK: timer-subdomein, bv. timer.higrip.nl]/?tot={{ eind_iso }}" width="520" height="156">`, alt "Je code is nog geldig tot <datum>, <tijd>". In het beeld: kop "Je code is nog geldig tot <datum>, <tijd>" en vakken DAGEN, UREN, MIN, SEC (cijfers Volt op #1A1A1A, achtergrond #0A0A0A, Poppins). Elke opening rekent opnieuw en telt 60 seconden af. Na de einddatum: "Deze code is verlopen".
- Daaronder blijft de einddatum live tekst ("Geldig tot <datum>, <tijd>"): klopt ook als beelden uit staan of de worker niet bereikt wordt. De regel "Stand op het moment dat we deze mail verstuurden." is weg (het beeld rekent nu per opening).
- Zelfde waarde `hg_einddatum_iso` voor tekst, alt en `?tot=`. Geen datum of al voorbij: geen beeld en geen datum (ongewijzigd).
- [CHECK] timer-subdomein (na deploy invullen), [CHECK] echte merge-tag voor `hg_einddatum_iso`. URL bevat alleen de datum, geen code, naam of e-mailadres.
- Getest: `_timer-worker/test/lokaal.mjs` (echte Worker-handler, 40 controles OK), voorbeelden 3 dagen voor, 2 uur voor, na einddatum (77 KB, 77 KB, 10 KB). `fase2b_final.py`: 5 cases, 0 testmeldingen; screenshots 390 en 800 px zelf bekeken, met het lokaal gemaakte timerbeeld. Niet getest: echte Cloudflare-omgeving, Gmail-proxy, Outlook, Apple Mail.
- Opmerking: de einddatum staat nu drie keer (intro, beeldkop, live regel). Zo gevraagd; de beeldkop kan eruit als Lars het te veel vindt.

> Map: [[06 Website Agent — Index]]
