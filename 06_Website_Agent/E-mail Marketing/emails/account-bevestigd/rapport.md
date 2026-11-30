---
type: rapport
mail: account-bevestigd
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport account-bevestigd

## Trigger en doel
- Trigger: klant activeert zijn account.
- Doel: welkom heten en laten zien wat het account oplevert.
- Systeem: Shopify-klantmelding Customer account welcome (Instellingen > Meldingen > Klantmeldingen). Zie CHECK 1.

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/account-bevestigd.py`), `screenshots/` (18 beelden). Testdata: `_build/testdata/account-bevestigd.py` (dummy). Extra component en test: `_build/account_extra.py`.

| Versie | Onderwerp (tekens) | Preheader (tekens) |
|---|---|---|
| A veilig | Welkom bij HÏ Grip, je account is actief (39) | Je bestellingen en adressen staan vanaf nu op één plek. (55) |
| B psychologisch | Je account is actief. Dit staat klaar (36) | Je bestellingen, je adressen en je eigen login. Alles op één plek. (66) |
| C gedurfd | Welkom in het team (18) | Je account op higrip.nl is actief. De keuze van 3500+ sporters. (63) |

- A: Shopify-standaard (welkom, knop naar account) in de stijl van de referentie, plus de vaste beloftes (1 werkdag, 30 dagen, gratis vanaf €35).
- B, principe **bezitseffect**: drie afgevinkte punten "van jou" (bestellingen, adressen, login) zodat het account meteen eigen voelt.
- C: merk eerst. Links uitgelijnd, grote kop "Welkom in het team", "Wij leggen de basis, jij presteert." (Brand Voice), 3500+ als held, knop naar de shop.

## C v2: meer sportsfeer (25-11-2026, opdracht Lars via Denzel)
Origineel bewaard als `C-v1.html` (screenshots `C-v1--*.png`). Nieuwe `C.html` (bron: `_build/mails/account-bevestigd.py`, v1-code als `account-bevestigd-v1-backup.py.txt`). Screenshots 390 en 800 px, met en zonder naam: `screenshots/C--*.png`.

| Onderdeel | v1 | v2 |
|---|---|---|
| Onderwerp (37) | Welkom in het team | Welkom in het team. Tijd om te spelen |
| Preheader (71) | ...De keuze van 3500+ sporters. | Je account op higrip.nl is actief. Nu speel jij mee met 3500+ sporters. |
| Opening | alleen topbalk | Kicker met schuine volt-strepen "/// Je staat in de selectie" (Raster-strepen uit Design Elementen, het enige rasterelement) |
| 3500+ | 44 px tussen lijnen | 72 px cursief volt, "sporters gingen je voor. Nu speel jij mee." als teamgevoel |
| Beloftes | drie kolommen | drie rijen als wedstrijdschema: grote getallen 1, 30, €35 met "Snelle aftrap", "Wisselen mag", "Gratis verzending" (zelfde feiten, Feiten sectie Verzending en retour) |
| Beweging | geen | cursieve getallen en 3500+ (schuine stand, alles dezelfde kant op) |
| Knop en rest | Naar de shop | ongewijzigd (witte pill, chevron, VML) |

Nieuwe score C v2 (ronde 1): Herkenning 5, Actie 4, Doel=trigger 4, Logica 5, Feiten 4, Design 4, Tekst 4, Psychologie 4. **Totaal 34/40** (v1 ronde 2: 34). De score meet de oma-test, niet de sportsfeer; die is zichtbaar in de screenshots.
Mechanisch: `bouw.py` en `check.py` 0 fouten (geen gedachtestreepjes of pijlen, trema, tags gesloten); `render.py` OK, geen Liquid-resten, geen "Hoi ,"; `account_extra.py` OK (één HTML- en VML-knop naar `shop.url`, links 200, geen horizontale scroll op 390 en 800 px, 375 px geen element buiten beeld).
Zelf bekeken (vision op 390 en 800, met en zonder naam). Vision is ruw; knop en getallen daarna met meetwaarden gecontroleerd (links uitgelijnd op 800 px, knop volle breedte op 390 px zoals de basis voorschrijft).

Nieuwe [CHECK]-punten:
1. **[CHECK: beeld nodig]** Teambeeld tussen kop en 3500+: groep sporters samen in beweging (voetbal, rugby, tennis/padel), in actie, kleur, volle breedte 600 px, ronde randen zonder halo, HÏ Grip-sokken zichtbaar. Er is geen bestaand beeld op de Shopify-CDN; alleen een echt bestand uit HiGripMedia dat Lars of Design uploadt. Zonder beeld is de sportsfeer vooral typografie; met beeld wordt het volledig (Leerregel E3, E9). Staat als HTML-commentaar in de mail, niets zichtbaar.
2. Copy "Snelle aftrap", "Wisselen mag", "Tijd om te spelen" en "Nu speel jij mee" zijn nieuw: laat Lars of de Copy Agent toetsen op klank (Leerregel E14). Het feit erachter is ongewijzigd.
3. Het halftone-raster (`higrip-orderbev-raster.png`) bestaat lokaal, maar staat niet op de Shopify-CDN; daarom niet gebruikt. Optie na upload: dotgolf als overgang boven de 3500+.
4. Kop "Account actief" en de strepen: het aanspreekpunt Design Agent bepaalt of de strepen als uiterlijk blijven.

## Variabelen en bron
Bron L: https://shopify.dev/docs/api/liquid/objects/customer en https://shopify.dev/docs/api/liquid/objects/shop. Bron V: https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables.
| Variabele | Bron |
|---|---|
| `customer.first_name` | L en V |
| `shop.url` | L en V |

Knop A en B: `{{ shop.url }}/account` [CHECK 2]; C: `{{ shop.url }}`.

## Feiten (bron: 00_Brand_Core/Feiten & Actuele Staat.md)
| Feit | Sectie |
|---|---|
| Binnen 1 werkdag verzonden, 30 dagen retour, gratis verzending vanaf €35 | Verzending en retour |
| 3500+ sporters (C) | Aantal sporters, besluit Lars 11-10-2026 |
| "Wij leggen de basis, jij presteert." (C) | Brand Voice & Tone of Voice |
| URL's footer | Webshop, Verzending en retour |
| info@higrip.nl, Instagram | [CHECK] niet in Feiten |

## Dronken-oma-test
Ronde 1 vond in C: de rij "3500+" herhaalde het getal in de zin ernaast ("De keuze van 3500+ sporters"), waardoor de regel dubbel en rommelig las. Nu: groot "3500+" met "sporters gingen je voor. Welkom erbij." Ronde 2: geen punt onder 4.

| Punt | A r1 | B r1 | C r1 | C r2 |
|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 4 | 4 |
| 2 Actie (één CTA) | 5 | 5 | 4 | 4 |
| 3 Doel = trigger | 5 | 5 | 4 | 4 |
| 4 Logica | 5 | 5 | 5 | 5 |
| 5 Feiten | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 3 | 4 |
| 7 Tekst | 5 | 5 | 3 | 5 |
| 8 Psychologie | 4 | 5 | 4 | 4 |
| **Totaal** | **37** | **38** | 31 | **34** |

C actie en doel 4: de knop gaat naar de shop, niet naar het account; dat schuurt met een welkomstmail. Feiten 4 en Design 4: zie accountuitnodiging (contact niet in Feiten, logo 404).

## Aanbeveling
**B.** Het laat zien wat de klant nu heeft, met één knop naar het account. A is de veilige terugval; C past alleen als je de welkomstmail bewust als merkmoment wilt gebruiken.

## [CHECK]-punten
1. `higrip.nl/account` stuurt op 24-11-2026 door naar de nieuwe Shopify-klantaccounts. Of Shopify deze welkomstmail daar verstuurt is niet bevestigd.
2. `/account` is het standaardpad van Shopify; met nieuwe klantaccounts werkt de doorverwijzing (gecontroleerd met curl), de eindpagina niet ingelogd bekeken.
3. Logo-URL 404, info@ en Instagram niet in Feiten (zie orderbevestiging).

## Getest
| Test | Hoe | Uitkomst |
|---|---|---|
| Check bron | `check.py` | 0 fouten |
| Renders | 6 renders (met naam, lege naam) | geen Liquid-resten, geen "Hoi ," |
| CTA | één HTML- en één VML-knop; A/B naar `shop.url/account`, C naar `shop.url` | OK |
| Links | GET op footerlinks (higrip.nl, verzend- en retourbeleid, Instagram); /account apart met curl | 200 (logo 404); /account stuurt door naar nieuwe klantaccounts |
| Visueel | 390/800 donker, 390/1280 licht, zelf bekeken met vision; 375 px | geen breuk of scroll; C-rij na ronde 2 opnieuw bekeken |

## Niet getest
- Clienttests Gmail, Outlook, Apple Mail, iOS Mail: **niet gedaan**.
- Render in Shopify zelf: niet gedaan; niets geplakt of verstuurd.

## V2 (26-11-2026)
Bestand: `V2.html`, bouw `_build/mails/v2_account-bevestigd.py` (+ `_build/account_v2_extra.py`). Uitgangsversie **C v2** (keuze Lars, `_BRIEFING-V2.md`). Familie van `orderbevestiging/optie-d-statusbalk.html`: vaste donkere basis met achtergrondbeeld, alle vaste tekst als beeld met volledige alt, aanhef live.
Onderwerp "Welkom in het team. Tijd om te spelen" (37 tekens). Preheader 71 tekens.

**Verbeteringen ten opzichte van C v2**
1. Echte atleetfoto: eigen eventfoto TVB Open 2026 (`Campagnes _ Events/FOTO'S TVB OPEN 2026/20260719-KC8A0087.jpg`), drie tennissers op gravel met HÏ Grip-sokken zichtbaar, geen gezichten. Beeldtaal van `NEW SUBSCRIBERS` en `RESULTAAT TELT.`.
2. Het "wedstrijdschema" (1 · 30 · €35) staat als drie strakke beeldrijen met Volt-cijfers; elke rij linkt naar het verzend- of retourbeleid.
3. Persoonlijke notitie van Lars Cretz en de familiefooter met "Ga door waar anderen stoppen.", zodat de welkomstmail dezelfde afzender voelt als de orderbevestiging.

**Score V2 (dronken-oma, ronde 1):** Herkenning 5, Actie 4, Doel 5, Logica 5, Feiten 4, Design 4, Tekst 5, Psychologie 5. **Totaal 37/40** (C v2: 34).
Actie 4: foto en schemarijen zijn ook klikbaar, al is "Naar de shop" de enige knop. Feiten 4: info@higrip.nl staat niet in Feiten (komt uit de referentie). Design 4: geen clienttest.

**Gecontroleerd:** `beelden_v2.py`, `bouw_v2.py` (check.py 0 fouten, alt-regel inbegrepen), `render_v2.py` met cases met-naam en geen-naam: 0 fouten, CTA naar `shop.url`, geen "Hoi ,", geen korting/%/code, geen horizontale scroll op 390 en 800. Screenshots `screenshots/V2--met-naam--390.png`, `--800.png`, `V2--geen-naam--390.png`, `--800.png` zelf bekeken (vision): geen afsnijding, foto scherp.

**[CHECK]**
- Accountvariant (zie hierboven): of Shopify deze mail bij de nieuwe klantaccounts verstuurt.
- Eventfoto: geen herkenbare personen in de uitsnede; bevestig dat foto's van TVB Open 2026 voor marketing gebruikt mogen worden.
- info@higrip.nl staat niet in Feiten.

**Uploaden naar Shopify Files (mens):** higrip-account-bevestigd-foto.jpg, -getal.jpg, -intro.jpg, -kicker.jpg, -knop.jpg, -notitie.jpg, -schema-gratis.jpg, -schema-retour.jpg, -schema-verzonden.jpg, -titel.jpg, -voet.jpg (11 bestanden, `assets/`). Gedeelde `higrip-orderbev-*` staan er al.
**Niet getest:** Gmail, Outlook, Apple Mail, iOS Mail; render in Shopify. Niets geplakt, opgeslagen of verstuurd.

## V3 (26-11-2026)
V3: `FINAL.html` = A + footer V3 (`_build/footer_v3.py`, referentie `_referentie/footer-lars-2026-11-25.png`); verder niets veranderd (`bouw_final.py` bouwt A eerst byte-gelijk na). check.py 0 fouten; `render_final.py` 2 cases, 0 nieuwe fouten tegenover A, CTA als href, footerregels en Volt-Ï zichtbaar; screenshots `screenshots/FINAL--*--390.png` en `--800.png` zelf bekeken. [CHECK: URL TikTok] [CHECK: URL Facebook] [CHECK: afmeldlink] (Shopify-transactiemail, geen gedocumenteerde afmeldvariabele). Uploaden (mens): `_build/footer_v3_assets/higrip-footer-instagram.png`, `-tiktok.png`, `-facebook.png`. [CHECK] Het kop-logo van A (`higrip-orderbev-logo-wit.png`) geeft 404 op de CDN; in de screenshot staat het geüploade `higrip-orderbev-logo.jpg`. In Shopify kapot tot upload of keuze voor het jpg-logo [BESLISSING LARS]. Lars vroeg 'heel simpel houden': A is ongewijzigd gelaten (opdracht: alleen de footer). Moet A nog verder versimpeld worden, dan is dat een aparte ronde [BESLISSING LARS]. Niet getest: Gmail, Outlook, Apple Mail, iOS Mail, render in Shopify. Niets geüpload of in Shopify gezet.

> Map: [[06 Website Agent — Index]]
