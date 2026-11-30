---
id: 2026-11-30-ad-landingspaginas-ab-test
titel: "Ad-landingspagina's A/B-test v1: drie HTML-previews + rationale"
kerntitel: "Drie HTML-previews (A merkgevoel, B puur product, C hybride) met werkende winkelmand-simulatie"
datum: 2026-11-30
bron: los
routine: ""
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "Drie lokale HTML-previews voor de A/B-test na een ad. Koopblok, prijs, aanbod en bundelkeuze zijn byte-identiek (hash gecontroleerd); alleen de merklaag verschilt. Niets in Shopify aangeraakt. Website-QA moet nog toetsen."
gerelateerd: [2026-11-30-opzet-ad-landingspaginas-ab-test, 2026-11-29-meta-roas-3-plan]
vervangt: []
bronbestand: "06_Website_Agent/Landingspaginas-ab-test/v1/"
deadline: ""
---
# Ad-landingspagina's A/B-test v1

> Map: [[Waar staat wat]]

## Waar
Map: `06_Website_Agent/Landingspaginas-ab-test/v1/` (open in de browser, ook op telefoonbreedte).
- `a-merkgevoel.html`: A. Beeld-hero met merkbelofte, daarna koopblok, merkverhaal (Voetbal/Rugby), reviews, wat je krijgt, onderzoek, FAQ.
- `b-puur-product.html`: B. Koopblok staat direct onder de header (geen hero, geen merkverhaal), daarna wat je krijgt, vergelijking met gewone sok, onderzoek, reviews, FAQ.
- `c-hybride.html`: C. Korte kop boven het koopblok, daarna één merkbeeld ("Gedragen door spelers van Oranje"), wat je krijgt, reviews, onderzoek, FAQ.
- Gedeeld: `lp.css`, `lp.js` (±9 KB, geen bibliotheken), `assets/` (3,0 MB, alleen echte foto's uit v1.8/HiGripMedia). Opnieuw bouwen: `build.py` (bewaakt dat het koopblok identiek blijft).
- Screenshots: `screenshots/` (per variant 390 en 1280: eerste scherm, volledig, scroll met vaste knop, maatkeuze, winkelmand-lade).

## Test-as (het enige dat verschilt)
Hoeveel merk staat vóór de knop en hoe veel merk/uitleg erna. Het koopblok (galerij, naam, sterren, kleur, bundel 1/3/5, maat, knop, zekerheden, betaaliconen, mini-FAQ), prijs, aanbod en de vaste knop zijn gelijk; hash `2e59b4d7fbee3fc0` voor alle drie.

## Psychologie per element
| Element | Principe | Waarom hier |
|---|---|---|
| Vaste zwarte balk onderaan (pakket + prijs + knop, 52 px) | Lage frictie, duimzone, altijd één stap van de aankoop | Op 390 px staat de knop zonder scrollen in beeld; hij verdwijnt zodra de grote knop zichtbaar is, dus geen dubbele knop |
| Eén primaire actie, geen menu of links naar andere pagina's | Keuzeoverbelasting vermijden (Hick) | Doel is alleen toevoegen aan winkelmand |
| Bundel 3-pack voorgeselecteerd, "Meest gekozen", doorgestreept €53,85 | Standaardeffect, anker, sociale norm | Standaard 3-pack volgens open besluit in het ROAS-plan; 1 paar als lage ankerprijs |
| 5-pack "Meest voordelig", €13,99 per paar | Decoy/ankering, prijs per eenheid | Maakt 3-pack redelijk en 5-pack aantrekkelijk voor teams |
| "Gratis verzending" op de kaart, en in de lade een voortgangsbalk naar €35 met knop "Maak er een 3-pack van" | Doel-gradiënt, drempel zichtbaar maken | Alleen zichtbaar bij 1 paar (€17,95); verhoogt de orderwaarde |
| Sterren 4,6 · 21 reviews · 3500+ sporters bij de titel | Sociaal bewijs op het beslismoment | Cijfers uit Feiten; review-citaten letterlijk uit de goedgekeurde v1.8 |
| 30 dagen retour, binnen 1 werkdag verzonden, gratis vanaf €35 (3 icoontjes) | Risico-omkering, verlieskans wegnemen | Direct onder de knop, waar twijfel ontstaat |
| Mini-FAQ onder de knop (maat, past niet, levering) | Bezwaren wegnemen bij de knop | Maat is het grootste bezwaar; de lade vraagt maat alleen als hij nog ontbreekt |
| Maat-lade bij klik zonder maat (3 grote knoppen, 60 px) | Lage frictie, geen foutmelding en terugscrollen | Eén tik kiest maat en voegt toe |
| Betaaliconen onder de knop | Vertrouwen, bekende betaalmethoden | Klarna, PayPal, Apple Pay, Google Pay, Bancontact, Visa, Mastercard, Maestro |
| Lade met pakket, maat, prijs, doorgestreept bedrag, totaal | Directe bevestiging (feedback) | Teller in header gaat 0 naar 1; knop toont even "Toegevoegd" |
| Onderzoek 0,60 naar 1,17 (95% meer grip) met bronregel | Autoriteit, concreet getal | Formulering volgens Feiten: onderzoek naar gripsokken in het algemeen, niet naar onze sok |
| Foto's in het koopblok (pakketfoto, achterkant, detail, actie) | Zien is geloven; product in gebruik | Echte foto's, kleurwissel wisselt de reeks |
| Kleur eerst, dan bundel, dan maat | Volgorde van beslissen: smaak, waarde, pasvorm | Kleur is de goedkoopste keuze, maat de moeilijkste en komt daarom vlak voor de knop |
| A: hero "Alles beweegt. Jouw voet niet." | Message match met de ad, identiteit | Merkgevoel eerst; knop meteen via de vaste balk |
| B: geen hero, vergelijking met gewone sok | Rationele rechtvaardiging | Voor de bezoeker die al wil kopen |
| C: korte kop + één merkbeeld, "Gedragen door spelers van Oranje" | Autoriteit en identificatie zonder de knop weg te duwen | Claim bevestigd 27-11 (Feiten) |

## Controle per criterium
| Criterium | Status | Bewijs |
|---|---|---|
| 1. 390 px: knop in eerste scherm, vaste balk, ≥48 px, geen overlap | ✅ | Gemeten in Chromium (Playwright) op 390x844 en 390x700: vaste knop 52 px hoog, onderrand 10 px van de schermrand, `sw` 390 = geen horizontale scroll, geen overlappende elementen. De grote knop (58 px) staat bij B op 1046 px, A 1638 px, C 1137 px; op het eerste scherm zit de vaste knop |
| 2. Klik werkt, lade toont pakket + prijs, per variant | ✅ | Vaste knop zonder maat opent maatlade, maat 39–42 kiezen voegt toe: lade toont "3-pack · Wit · maat 39–42, €44,95, €53,85 doorgestreept, gratis verzending, totaal €44,95", teller 1. Gedaan voor A, B, C op 390 en 1280 px, screenshot `x-NNN-4-winkelmand.png` |
| 3. Varianten verschillen alleen op test-as | ✅ | `build.py` hasht het koopblok: identiek voor A/B/C |
| 4. Claims en prijzen uit Feiten, geen nep-schaarste, Performance Days niet erin | ✅ | €17,95 / €44,95 (was €53,85) / €69,95 (was €89,75), €4,50 verzending, €35 drempel, 30 dagen retour, 1 werkdag, 3500+, 4,6 · 21 uit Feiten. Geen timer, geen voorraadclaim, geen "x2"-aanbod |
| 5. Poppins, #CCFF00 alleen accent, licht | ⚠️ | Poppins via Google Fonts (online); #CCFF00 alleen als accent (korting-label, balk 1,17, voortgangsbalk gratis verzending); knoppen zijn zwart of wit. JS 9 KB, CSS 19 KB, HTML 16 KB, assets 3,0 MB voor alle drie samen. Niet gemeten met Lighthouse |
| Geen overlap met cookiebanner/chat | ⚠️ | De preview heeft geen cookiebanner of chat; de vaste balk is `z-index:40`. In Shopify opnieuw testen |

## Niet getest / aannames
- Alleen Chromium via Playwright. Niet op een echte telefoon, niet in Safari/iOS (safe-area staat wel in de css).
- Beeldbeoordeling is deels door een beeldmodel gedaan dat soms onbetrouwbaar is; ik heb de bevindingen met DOM-metingen gecontroleerd (alle 39 afbeeldingen laden, geen overflow).
- Nog geen Website-QA-toets. De beoordeling "naast Upfront/Gymshark" is mijn eigen oordeel, geen bewijs.
- Afrekenen is niet actief (preview). Geen echte Shopify-bundel, geen echte Cart API.
- Tekstregels "Wat doen die gripzones precies?" en "Voor welke sporten is het?" in de FAQ zijn uit v1.8 en Feiten afgeleid, niet nieuw bedacht, maar pas na akkoord van Lars definitief.
- Bij kleurwissel op zwart verandert de galerij naar de zwarte pakketfoto en de zwarte actiefoto; de wit-galerij heeft meer beelden. Niet gelijk, wel binnen het koopblok-gedrag.

## Let op voor Lars
1. **Reviewscore**: Feiten zegt 4,6 (21 reviews); de live Trustpilot-pagina toont nu 4,5 met 14 reviews. Ik heb Feiten gevolgd, maar dit moet kloppen vóór er ads naartoe gaan. [HÏ GRIP]
2. **Hero-beeld A** is een echte actiefoto, geen studio; mooier kan met een nieuwe shoot.
3. Shopify niet aangeraakt: geen thema, geen pagina, geen bestand. Live niet aangeraakt.

## Volgende stap
Website-QA toetst (alleen lezen). Daarna besluit Lars welke variant(en) naar Shopify gaan (aparte opdracht).
