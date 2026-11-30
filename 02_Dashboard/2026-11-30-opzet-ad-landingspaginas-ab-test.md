---
id: 2026-11-30-opzet-ad-landingspaginas-ab-test
titel: "Opzet: 3 ad-landingspagina's voor A/B-test (merkgevoel, puur product, hybride)"
kerntitel: "Drie testbare landingspagina's na een ad, gericht op toevoegen aan winkelmand"
datum: 2026-11-30
bron: los
routine: ""
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "Lars vraagt drie landingspagina-varianten na een ad om te A/B-testen, met als enig doel zoveel mogelijk bezoekers iets aan de winkelmand te laten toevoegen. De Website Agent bouwt ze in het werkthema (niet live) op de bestaande hi-adl-secties; Website-QA toetst; live en de testverdeling in Meta blijven bij Lars."
gerelateerd: [2026-11-29-meta-roas-3-plan]
vervangt: []
bronbestand: ""
deadline: ""
---
# Opzet: 3 ad-landingspagina's voor A/B-test

> Map: [[Waar staat wat]]

## In het kort
**Af is:** drie aparte pagina's in het werkthema (niet live), elk met een eigen preview-URL, waarop een bezoeker op de telefoon zonder scrollen een knop "In winkelmand" ziet die echt werkt. Per variant zijn er screenshots op 390 px en 1280 px. Een korte notitie legt per element uit welk psychologisch principe het gebruikt. Website-QA geeft GOED. Lars hoeft daarna alleen nog te kiezen of het live gaat en de ads op de drie URL's te zetten.

Opdracht van Lars (30-11-2026): "maak een landingspagina voor na een ad die ik kan A/B-testen: eentje gefocust op het merkgevoel, eentje puur op product, 3 varianten. Doel: zoveel mogelijk mensen iets laten toevoegen aan hun winkelmandje. Juiste psychologie, de knop snel vindbaar op de telefoon, en andere e-com hacks voor meer conversie."

## Varianten
- **A · Merkgevoel:** identiteit en gevoel eerst (sporter, doorgaan waar anderen stoppen, echte atleetfoto's). Product en knop staan wel direct in beeld.
- **B · Puur product:** sok, voordeel, prijs en knop. Minimale tekst, bewijs en specificaties.
- **C · Hybride (aanname Denzel):** boven de vouw het product en de knop, daaronder het merkverhaal. Lars noemde drie varianten maar beschreef er twee; C is de gebruikelijke derde testarm. Wil Lars iets anders, dan vervangt dat alleen C.

## Succescriteria
1. Op 390 px staat de knop "In winkelmand" in het eerste scherm, en een sticky knop blijft zichtbaar tijdens het scrollen (duimzone, minimaal 48 px hoog).
2. Klikken voegt echt toe aan de winkelmand en de winkelmand toont het. Getest per variant.
3. De varianten verschillen alleen in de test-as (merkgevoel tegenover product). Koopblok, prijs, aanbod en bundelkeuze zijn gelijk, zodat de test eerlijk is.
4. Alle claims, prijzen en aanbiedingen komen uit `00_Brand_Core/Feiten & Actuele Staat.md`. Er staat geen verzonnen schaarste of timer in. De Performance Days-actie eindigt 30-11 om 23:59 en wordt niet meegebouwd.
5. De pagina's zijn noindex (zoals de bestaande ad-pagina's), het merk is consistent (Poppins, #CCFF00 alleen als accent) en de mobiele laadsnelheid is niet slechter dan die van `/pages/performance-gripsokken`.

## Fasen
| Fase | Maker | QA | Tussenresultaat | Stop als |
|---|---|---|---|---|
| 1 Bouw | Website Agent (Copy + Conversie & Analyse) | — | 3 templates in het werkthema + rationale-notitie + screenshots | het werkthema-ID onduidelijk is, of er een live-push nodig zou zijn |
| 2 Toets | Website-QA (alleen lezen) | — | verdict per criterium, met bewijs | — |
| 3 Check | Denzel | — | eigen screenshots op 390 en 1280 px + de knop getest | max 2 correctierondes |

## Buiten scope
Live zetten, de testverdeling en het budget in Meta (Ads Agent/Lars), nieuwe AI-beelden (alleen bestaande `adl-*`-foto's en drivefoto's), en wijzigingen aan de bestaande live ad-pagina's.

## Open besluiten voor Lars
- Het standaard voorgeselecteerde pakket (3-pack of 1 paar) hangt samen met het P1-besluit in [[2026-11-29-meta-roas-3-plan]]. Het wordt gebouwd als instelling; de standaard is 3-pack totdat Lars anders beslist.

## Wat Denzel niet kan toetsen
De echte conversie. Die blijkt pas na livegang uit Meta en GA4, met genoeg bezoekers per variant.

## Voortgang
- 30-11: opzet geschreven, kaarten aangemaakt (bouw t_14e339bc, QA t_ed0184e1).
- 30-11 13:57, wijziging Lars: "maak het als preview, nog niet in Shopify". Het wordt dus een lokale HTML-preview in `06_Website_Agent/Landingspaginas-ab-test/`, zonder push naar welk thema dan ook. Lees "werkthema" en "noindex" hierboven als "preview". Omzetten naar Shopify is een latere, aparte opdracht na akkoord van Lars.
- 30-11, Lars: "output moet top zijn, doe zo veel QA-rondes als nodig". De lat is top: elk ⚠️ telt als CORRIGEER. De standaardgrens van max 2 correctierondes geldt voor deze opdracht niet. Na elke ronde toetst Denzel zelf en bij een patroon meldt hij dat aan Lars.
- 30-11 14:16: v1 opgeleverd (t_14e339bc). Onafhankelijke QA-ronde 1 (2 read-only children: feiten/functie en uitstraling/UX): CORRIGEER. P1-punten: de sterren zijn kapot (build.py), de test-as is niet zuiver (vergelijkingstabel alleen in B, C lijkt te veel op B), "Wat je krijgt" is te lang en de sticky balk bedekt het 3-pack. Lars: "a is toch geen merkgevoel". Herstelkaart v2: t_53a888e6.
- 30-11 14:41: v2 opgeleverd. QA-ronde 2: CORRIGEER. Opgelost: feiten, sterren, koopblokhash en winkelmandflow. P1-punten: de sticky balk bedekt de maatkiezer en de pakketten (A, B, C); de knop staat niet in het eerste scherm van B en C; C is boven de vouw gelijk aan B; A kan nog meer merk (sporter met gezicht, Oranje-foto, minder quotes). Herstelkaart v3: t_d289f391, met een meetbaar sticky-bewijs (sweep, 0 overlappingen).
- 30-11: v3 opgeleverd. Lars: "de volgorde is echt dramatisch" en "gelijk product en vibe afbeelding, snel add to cart zichtbaar, niet te veel poespas, gewoon duidelijk", met als referentie de Stox-productpagina (running socks). QA-ronde 3 op v3 gestopt, omdat die versie vervalt. Nieuwe richting v4 (t_f9865422): een compacte productpagina in Stox-volgorde (galerij met product en sfeer, naam en sterren, korte tekst, kleur/maat/knop, uitklappers, sporters, vertrouwen). De A/B-as zit alleen nog in de galerij en de subtitel.
- 30-11 15:40: v4 opgeleverd. QA-ronde 4: CORRIGEER. Feiten en functie zijn in orde (geen P1). Bij UX zijn er 3 P1-punten: de knop is niet zichtbaar op 390x664 bij het laden, de desktopgalerij heeft witte balken en de sporterstrook is niet uitgelijnd. Daarnaast nog P2-afwerking. Herstelkaart v5: t_d9cff202.
- Leerregel (voor Stafchef): bij een ad-landingspagina is de eerste referentie een compacte productpagina van een topmerk (zoals Stox), geen lange verhaalpagina. Lars: "niet te veel poespas, gewoon duidelijk" (30-11-2026).
