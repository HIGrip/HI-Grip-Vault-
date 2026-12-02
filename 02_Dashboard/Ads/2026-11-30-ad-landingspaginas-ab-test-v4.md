---
id: 2026-11-30-ad-landingspaginas-ab-test-v4
titel: "Ad-landingspagina's A/B-test v4: compacte productpagina-volgorde (Stox-structuur), product en sfeer direct, knop in eerste scherm"
kerntitel: "Drie previews v4 (A merkgevoel, B puur product, C hybride) in dezelfde compacte volgorde"
datum: 2026-11-30
bron: los
routine: ""
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "v4 na Lars' oordeel 'de volgorde is dramatisch'. Volgorde nu: galerij met peek (product en sfeer in beeld), naam, subtitel, sterren, 2 regels, kleur, bundel, maat, knop, uitklappers, uitleg-beeld, gedragen door sporters, zekerheden, service. Paginalengte 390 px: A 2194, B 2362, C 2159 (v3: A 6166, B 3419, C 3421). Knop onderkant 785 tot 803 px op 390x844. Sweep: 0 overlappingen op 90 metingen. Alleen lokale HTML, niets in Shopify. Onafhankelijke QA nog niet gedaan."
gerelateerd: [2026-11-30-ad-landingspaginas-ab-test-v3, 2026-11-30-ad-landingspaginas-ab-test, 2026-11-30-opzet-ad-landingspaginas-ab-test]
vervangt: []
bronbestand: ""
deadline: ""
---
# Ad-landingspagina's A/B-test v4

> Map: [[Waar staat wat]]

## Waar
`06_Website_Agent/Landingspaginas-ab-test/v4/` met `a-merkgevoel.html`, `b-puur-product.html`, `c-hybride.html`, `lp.css`, `lp.js`, `build.py`, `assets/`, `screenshots/`. v1 tot en met v3 niet gewijzigd. Bouwen: `python build.py`. Stox is alleen als structuurreferentie gebruikt: geen tekst, beeld of claim overgenomen.

## Volgorde (alle drie gelijk)
1. Galerij met peek: eerste foto plus een stuk van de tweede, dus product en sfeer in één blik, stipjes (mobiel) of miniaturen (desktop)
2. Naam, subtitel (verschilt), sterren plus aantal reviews (Trustpilot, link opent Reviews), twee regels beschrijving
3. Kleur, bundel (3-pack voorgeselecteerd), maat, knop "In winkelmand · prijs", levertijd, betaaliconen
4. Uitklappers: Kenmerken en voordelen, Materiaal, Maat en pasvorm, Verzending en retourneren, Reviews
5. Eén uitleg-beeld ("Grip is meetbaar", 95% met Feiten-formulering en bronregel)
6. Gedragen door sporters (rij echte foto's, teamfoto met credit "Teamfoto: Rugby-Shots")
7. Zekerheden-strook (4 iconen) en service (info@higrip.nl)
Vaste knop (wit op zwart, nooit #CCFF00) pas nadat het koopblok voorbij is.

## Wat verschilt (A/B/C-as)
| | A merkgevoel | B puur product | C hybride |
|---|---|---|---|
| Galerij-volgorde (wit) | Oranje-teamfoto (gezichten), pack, voetbalactie, sok achter, detail, zool | pack, voetbalactie, sok achter, detail, zool | pack, Oranje-teamfoto, sok achter, voetbalactie, detail, zool |
| Subtitel | Ga door waar anderen stoppen. | Gripsokken voor voetbal, rugby en padel. | Gripsokken voor voetbal, rugby en padel. Gedragen door spelers van Oranje. |
| Sporters-rij | direct onder het koopblok + 2 regels merkverhaal | na het uitleg-beeld | na het uitleg-beeld |
| Uitklapper open | geen | Kenmerken en voordelen | geen |

## Punt, nu, bewijs
| Punt Lars | Nu | Bewijs |
|---|---|---|
| Volgorde zoals Stox | zie hierboven | build.py, screenshots `*-390-volledig.png` |
| Product en vibe direct | Slide 1 plus peek van slide 2 (ca. 100 px) in eerste scherm; A sfeer+product, B product+actiefoto, C product+Oranje-sfeer | DOM: slides op x 16-281 en 289-554 bij 390 breed; `screenshots/*-390-1-eerste-scherm.png` |
| ATC snel | Knop onderkant: A 785, B 795, C 803 px (< 844) | `screenshots/first-screen-en-lengte.json` |
| Geen poespas | Geen hero, geen lange verhaalblokken, geen eyebrows, geen sluit-CTA-blok; merktekst in A max 2 regels | HTML-telling |
| Paginalengte 390 px | A 2194, B 2362 (Kenmerken open), C 2159. v3: A 6166, B 3419, C 3421 (gemeten bij 390, 2x). Richtwaarde 4500 ruim gehaald | `first-screen-en-lengte.json`, v3 gemeten met dezelfde methode |
| Koopformulier identiek | sha256 gelijk in A, B, C; kop (naam, sterren, beschrijving) zonder subtitel ook gelijk | `_koopblok-hash.txt` |
| Sticky | 0 overlappingen op 90 metingen (390x844 en 1280x800, per 100 px, A/B/C) | `screenshots/sticky-sweep.json` |
| Scherpte | alle fotos: natuurlijke breedte ≥ 2x getoonde breedte (cover-schaal gemeten, 390 en 1280, 17 tot 25 beelden per pagina); detailfoto op desktop gecapt op 408 px | meetscript in sessie |
| Werking | ATC zonder maat opent maatlade, maat kiezen vult winkelmand (3-pack wit 39-42 = €44,95); kleur zwart wisselt galerij; 5-pack toont €69,95; stipje volgt swipe | browsertest A, B, C |

## Behouden uit QA-rondes
5 sterren (4,6 = 4 hele + 1 gedeeltelijke), geen "extra laag onder hiel", 95% alleen met Feiten-formulering en bron, alleen badge "Meest gekozen", levertijd eindigt op "in huis", betaaliconen bij knop, 30 dagen retour, credit teamfoto, geen nep-timer of schaarste, geen AI-beelden, "ÉÉN" nergens nodig (geen kop met dat woord in v4).

## Open besluit Lars (niet zelf ingevuld)
- Besluit: Trustpilot 4,6 · 21 (Feiten) of 4,5 · 14 (live)? Staat op 4,6 · 21 (één variabele in build.py).
- Besluit: ads-landing zonder actie of met de lopende "Verdubbel je order"-actie (Feiten r.55)? Staat zonder actie.
- Besluit: uitklapper "Materiaal" tonen? Cijfers uit Feiten (30% Coolmax, 28% katoen, 25% polyester, 14% nylon, 3% spandex) zijn "nog niet tegen het label gecontroleerd". Staat erin; bij twijfel weghalen.

## Ontbreekt (**[HÏ GRIP]**)
- Wasvoorschrift: niet in vault of Feiten. Daarom heet de uitklapper "Maat en pasvorm" en niet "Dragen & wassen".
- "Gemaakt in" en "getest" in de zekerhedenstrook: niet in Feiten. Strook toont alleen gratis verzending, 30 dagen retour, 1 werkdag verzonden, 3500+ sporters.
- Bronbestand atleet-2 is 480 px breed; getoond max 240 px (mobiel 138 px), dus scherp genoeg.

## Niet getest
- iOS Safari en echte telefoon (alleen Chrome op 390x844 en 1280x800).
- Eerste scherm op lagere telefoons (bv. 390x667): knop dan na een korte duim-scroll, vaste balk verschijnt pas daarna.
- Echte touch-swipe en momentum-scroll; Gmail-achtige zaken niet van toepassing.
- Teamfoto Rugby-Shots: gebruiksrechten en credit door Lars te bevestigen.
- Onafhankelijke Website-QA ontbreekt nog (niet gestart).

## Shopify
Niet aangeraakt: geen thema, pagina of bestand. Live niet aangeraakt.

## Volgende stap
Lars kiest op zicht welke variant dichtst bij zijn bedoeling zit; daarna Website-QA (alleen lezen) en besluit over de drie open punten.
