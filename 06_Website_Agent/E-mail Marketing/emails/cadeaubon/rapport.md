---
type: rapport
mail: cadeaubon
datum: 2026-11-24
status: concept, niets opgeslagen of geactiveerd in Shopify
---

# Rapport cadeaubon

## Trigger en doel
- Trigger: er wordt een cadeaubon aangemaakt (gekocht in de winkel, of uitgegeven via Shopify Admin > Producten > Cadeaubonnen).
- Doel: de ontvanger kan code en saldo direct gebruiken, en weet waar en hoe.
- Systeem: Shopify-klantmelding Gift card created / Cadeaubon aangemaakt (Instellingen > Meldingen > Klantmeldingen).

## Bestanden
`A.html`, `B.html`, `C.html` (gebouwd met `_build/mails/cadeaubon.py`, niet met de hand wijzigen), `screenshots/` (30 beelden: 4 cases x 3 versies op 390 en 800 px, plus 390 en 1280 px in licht systeemthema). Testdata: `_build/testdata/cadeaubon.py` (verzonnen, code `TEST 0000 0000 000x`, voorbeeld-URL's).

| Versie | Onderwerp (tekens, langste tak) | Preheader (tekens, langste tak) |
|---|---|---|
| A veilig | Een cadeaubon voor jou van {{ saldo }} (37) | Saldo {{ saldo }}. Geldig tot {{ datum }}. Gebruik de code bij het afrekenen. (75) |
| B psychologisch | {{ saldo }} tegoed bij HÏ Grip: zo werkt het (43) | Kies je gripsokken en vul je code in bij het afrekenen. Geldig tot {{ datum }}. (78) |
| C gedurfd | {{ afzender }} geeft je {{ saldo }} bij HÏ Grip (42) | Je code staat in deze mail. Geldig tot {{ datum }}. Gebruik hem op higrip.nl. (76) |

Zonder vervaldatum staat er "Geen vervaldatum"; zonder ontvanger "Je HÏ Grip-cadeaubon" / "Je hebt ...".

## De drie versies
- **A veilig:** volgorde van de Shopify-standaard: logo, kop, eventueel bericht van de gever, één kaart met saldo, code en geldigheid, knop "Bekijk je cadeaubon".
- **B psychologisch, implementatie-intentie (gebruiksplan):** de kop is het bedrag ("€50,00 tegoed"), daarna de code en een stappenplan in drie stappen (ontvangen, kiezen, code invullen). Wie weet waar en hoe hij de bon gebruikt, gebruikt hem eerder. Dezelfde knop als A, met daaronder een tekstlink naar de winkel.
- **C gedurfd, andere structuur:** links uitgelijnd, met topbalk. Een kort bericht van de gever (max 60 tekens) is de kop ("Van Kim voor Sam"), en de bon zelf is één grote kaart met het logo erin. Bij een lang bericht valt C terug op een normale kop met een berichtkaart, zodat er geen kop van 200 tekens ontstaat.

## Variabelen en bron
| Variabele | Bron |
|---|---|
| `gift_card.balance`, `.code`, `.expires_on`, `.message`, `.url`, `.pass_url`, `.customer`, `.recipient` | L, https://shopify.dev/docs/api/liquid/objects/gift_card [CHECK: niet in de lijst met notificatievariabelen (V); wel in de Shopify-standaardtemplate] |
| `gift_card.recipient.nickname`, `.name` | L, object recipient |
| `shop.url` | V |

Eigen assigns: `voornaam`, `afzender`, `is_cadeau`, `vervaldatum` (Nederlandse datum via `DATUM_NL`), `kort_bericht`, `blen`.

## Feiten
Geen feiten uit Feiten & Actuele Staat in de mail behalve higrip.nl en de beleidspagina's in de footer. Contact `info@higrip.nl` en Instagram komen uit de goedgekeurde referentie [CHECK]. Geen promo, geen korting.

## Dronken-oma-test
Ronde 1 vond vier dingen. (1) In C kwam een punt in volt achter een citaat dat al op "!" eindigde, en een lang bericht werd een enorme kop: nu alleen als kop bij max 60 tekens, met terugval. (2) In B ging de knop naar de winkel en niet naar de bon: één CTA-doel voor alle versies (`gift_card.url`), de winkel nu als tekstlink. (3) De aanhef gaf "Hoi Sam, Je krijgt" (hoofdletter na de komma): de intro is nu per tak opgebouwd. (4) De testcode "VOOR BEEL DCOD" las als een tikfout: nu `TEST 0000 0000 0001`. In ronde 2 scoort geen punt lager dan 4.

| Punt | A r1 | A r2 | B r1 | B r2 | C r1 | C r2 |
|---|---|---|---|---|---|---|
| 1 Herkenning | 5 | 5 | 5 | 5 | 4 | 5 |
| 2 Actie (één CTA) | 5 | 5 | 3 | 5 | 5 | 5 |
| 3 Doel = trigger | 5 | 5 | 5 | 5 | 5 | 5 |
| 4 Logica | 4 | 5 | 4 | 5 | 3 | 4 |
| 5 Feiten | 4 | 4 | 4 | 4 | 4 | 4 |
| 6 Design | 4 | 4 | 4 | 4 | 3 | 4 |
| 7 Tekst | 4 | 5 | 4 | 5 | 4 | 5 |
| 8 Psychologie | 4 | 4 | 5 | 5 | 5 | 5 |
| **Totaal** | 35 | **37** | 34 | **38** | 33 | **37** |

Feiten 4: of HÏ Grip cadeaubonnen verkoopt en de contactgegevens staan niet in Feiten. Design 4: het logo geeft 404 en er zijn geen clienttests gedaan. C logica 4: met en zonder kort bericht is de kop in C anders, dat moet een mens nog in Shopify zelf zien.

## Aanbeveling
**B.** Een cadeaubon die niet gebruikt wordt, is een gemiste klant. B geeft de code en meteen het plan (kies je maat, vul de code in), zonder het saldo te verbergen. **C** is de keuze als cadeaubonnen vooral als cadeau worden verstuurd: dan staat het bericht van de gever voorop. A is de veilige terugval.

## [CHECK]-punten
1. **Verkoopt HÏ Grip cadeaubonnen?** Er staat niets over in Feiten, en op 24-11-2026 is op higrip.nl geen cadeaubonproduct zichtbaar (alleen een snelle productscan). De mail gaat ook uit bij een bon die met de hand in de admin is aangemaakt.
2. Logo-URL op de CDN geeft 404 (zelfde punt als in de orderbevestiging).
3. `info@higrip.nl` en Instagram bevestigen in Feiten.
4. De exacte naam van het cadeaubonveld in de Nederlandse checkout ("Kortingscode of cadeaubon"?) is niet gecontroleerd. De tekst zegt daarom alleen "vul de code in bij het afrekenen".
5. Apple Wallet (`pass_url`): de link verschijnt alleen als Shopify hem meegeeft. Of Wallet-passen voor de winkel aan staan, is niet gecontroleerd.
6. Stuurt Shopify bij een cadeau de mail naar de ontvanger, met de koper in `gift_card.customer`? Zo lezen we de docs, maar het is niet getest in Shopify zelf.

## Ontbrekende component (gemeld, niet in basis.py gebouwd)
`code_vak()` (code groot in een donker vak) en `bedrag()` zitten in `mails/cadeaubon.py`. De extra tekstcontrole (`VERWACHT_TEKST`/`VERBODEN_TEKST`) zit in `linktest()` in hetzelfde bestand en draait daarna het gedeelde `test_links_darkmode.py`, zonder het te wijzigen.

## Getest
| Test | Hoe | Uitkomst |
|---|---|---|
| Mechanische check bron A/B/C | `py -3.12 bouw.py cadeaubon` (check.py) | 0 fouten |
| Renders | `py -3.12 render.py cadeaubon`: 12 renders (3 versies x 4 cases: zelf zonder vervaldatum met Wallet, cadeau met kort bericht, cadeau met lang bericht zonder nickname, geen naam met vervaldatum) | 0 fouten, geen Liquid-resten, rc 0 |
| Tekst per tak | `py -3.12 mails/cadeaubon.py --test cadeaubon`: verwachte namen, bedragen, NL-datum en bericht per case; geen "None", "nil" of "Hoi ," | OK, 12/12 |
| CTA-links | `test_links_darkmode.py` (via dezelfde aanroep): HTML- en VML-knop in alle 12 renders naar `gift_card.url` | OK |
| Overige links | GET op higrip.nl, /pages/verzendbeleid, /pages/retourbeleid, Instagram | 200. Bon- en Wallet-URL zijn verzonnen en niet opgehaald; logo 404 |
| Dark mode | render in licht en donker systeemthema, 390 en 1280 px | achtergrond blijft #0A0A0A, geen horizontale scroll |
| Visueel | screenshots 390 en 800 px zelf bekeken met vision (A/B/C), na de herstelronde opnieuw | geen breuk of overlap; aanhef, kop en berichtkaart kloppen |

## Niet getest
Gmail, Outlook, Apple Mail; de render in Shopify zelf (echte `gift_card`-data, `pass_url`, ontvanger versus koper); het checkoutveld; lange bedragen boven €999 (voor gripsokken niet aannemelijk).

## V2 (26-11-2026)
Bestand: `V2.html`, gebouwd met `_build/mails/v2_cadeaubon.py` en `_build/retour_v2.py` (`code_vak`, `groot_bedrag`, `stappen`), bouwbasis V2. Uitgangsversie: **B** (38/40). A, B en C zijn inhoudelijk niet gewijzigd.
- Onderwerp: "{{ gift_card.balance | money }} tegoed bij HÏ Grip: zo werkt het" (43 tekens). Preheader: "Kies je gripsokken en vul je code in bij het afrekenen. Geldig tot (datum)." of "... Geen vervaldatum." (max 78).
- Opbouw: logo, eigen productfoto (klikbaar naar de bon), kop "EEN CADEAU VOOR JOU." (cadeau) of "JE CADEAUBON STAAT KLAAR." (zelf), intro, paneel met aanhef, bericht van de gever, saldo, geldigheid en code (live tekst), drie stappen als beeld, knop "Bekijk je cadeaubon", Apple Wallet-link als Shopify die meegeeft, notitie van Lars Cretz, USP-strip (1 werkdag verzonden, 30 dagen retour, Vragen), footer.
- Foto: `Productfoto's/PERFORMANCE GRIP SOCKS/IMG_1566.JPG` (eigen productfoto, geen persoon, dus geen toestemmingsvraag; ook gebruikt in verlaten-checkout V2). Geen korting, geen actie.

### Drie verbeteringen ten opzichte van B
1. **Cadeaugevoel met eigen beeld.** Een eigen productfoto en een kop per tak ("Een cadeau voor jou." of "Je cadeaubon staat klaar.") in plaats van alleen het bedrag als tekst. Foto en knop gaan naar dezelfde bon: één doel.
2. **De bon als één blok.** Aanhef, bericht van de gever, saldo, geldigheid en code staan samen in één paneel, de code in een gestippeld vak. B verdeelde dat over twee kaarten.
3. **Eén CTA in plaats van twee.** De extra tekstlink "Naar higrip.nl" uit B is weg; het gebruiksplan staat in drie stappen als beeld (kiezen, code invullen, saldo via de knop).

### Dronken-oma-test V2
| Punt | B | V2 | Toelichting V2 |
|---|---|---|---|
| 1 Herkenning | 5 | 5 | Foto + kop per tak + bedrag |
| 2 Actie | 5 | 5 | Eén knop; foto en knop beide naar `gift_card.url` (2x als href) |
| 3 Doel = trigger | 5 | 5 | Geen korting of promo (`NOOIT`-test 0 treffers) |
| 4 Logica | 5 | 5 | 4 cases: zelf zonder vervaldatum met Wallet / cadeau met kort bericht en datum / cadeau met lang bericht zonder nickname / geen naam met datum; titel-tak per case getest |
| 5 Feiten | 4 | 4 | Of HÏ Grip cadeaubonnen verkoopt staat niet in Feiten |
| 6 Design | 4 | 4 | Geen scroll op 390/800, upload en clienttest open |
| 7 Tekst | 5 | 5 | check.py 0 fouten |
| 8 Psychologie | 5 | 5 | Implementatie-intentie + cadeaugevoel |
| **Totaal** | **38** | **38** | |

### [CHECK]-punten V2
1. Verkoopt HÏ Grip cadeaubonnen? (ongewijzigd uit V1)
2. Naam van het cadeaubonveld in de Nederlandse checkout niet gecontroleerd (Liquid-commentaar in `V2.html`).
3. Apple Wallet en ontvanger versus koper: niet in Shopify getest.
4. Uploaden naar Shopify Files (mens).

### Uploadlijst V2 (`cadeaubon/assets/`)
`higrip-cadeaubon-foto.jpg`, `-titel.jpg`, `-titel-cadeau.jpg`, `-intro.jpg`, `-stappen.jpg`, `-knop.jpg`, `-notitie.jpg`, `-voet.jpg` (8). Gedeeld en al geüpload: logo, achtergrond, usp-verzending, usp-retour, usp-vragen, footerlinks.

### Getest V2
`beelden_v2.py`, `bouw_v2.py` (0 fouten), `render_v2.py` (4 cases, exit 0: namen, bedragen, NL-datum, bericht, code, titel-tak, Wallet alleen waar meegegeven). 8 screenshots 390/800 zelf bekeken. Niet getest: clients, afbeeldingen uit, echte `gift_card`-data in Shopify. Niets geüpload of opgeslagen.

> Map: [[06 Website Agent — Index]]
