---
type: ontwerpnotitie
gebied: design-agent
status: voorstel (niets gepubliceerd; wacht op beoordeling Lars)
bijgewerkt: 2026-11-30
bron: Ontwerptechnieken (concept, kennisbron voor de vrije laag)
---

# Herontwerp met Ontwerptechnieken (30-11-2026)

Opdracht Lars: "kijk hoe je oude designs zou verbeteren nu je meer weet". Vijf eigen stukken opnieuw gemaakt met één techniek uit [[Ontwerptechnieken]] en één regelbreuk. Zelfde copy, zelfde feiten. Originelen niet aangeraakt.

Bestanden: gedeelde Drive > _Output > design > herontwerp-technieken-2026-11-30 (voorna_1 t/m 5 = voor/na-blad; nieuw_1 t/m 5 = alleen het nieuwe stuk; map iteraties = tussenversies).

| # | Stuk | Techniek | Regelbreuk | Verdict |
|---|---|---|---|---|
| 1 | Voetbal 4x5, ELKE AFZET TELT | 1 Diepte door lagen | AFZET loopt over beide randen | Duidelijk beter: één idee, twee schalen. Nu één sok i.p.v. twee. |
| 2 | Product 4x5, GRIP WAAR HET TELT | 5 Zichtbare constructie | Sok schuin door recht raster | Minst verbeterd: oud had al callouts; leiderlijnen en minder geel zijn winst, geen sprong. |
| 3 | Rugby 9x16, KRACHT BEGINT ONDERAAN. | 3 Typografie als omgeving | ONDERAAN. loopt van het canvas | Beter: woord ligt op het veld onder de voet. Onderste 250 px liggen in de Story-UI. |
| 4 | Mail hero Performance Days B | 4 Echte data als microtekst | Meetliniaal langs de onderrand | Matig beter: editorial, sok blijft klein. |
| 5 | Mail hero early access | 7 Harde snit | Kop snijdt de fotorand | Beter qua merk-zwart en contrast; oude persoonsfoto en voornaamregel niet nagebouwd. |

Vijf verschillende technieken; geen twee stukken na elkaar dezelfde.

## Ronde 1 (30-11-2026, na onafhankelijke QA; v1 ongewijzigd, nieuwe bestanden met suffix `_r1` in dezelfde map)
- **1 Voetbal:** witte halo van de uitsnede langs de sok weggehaald (kleur van de randpixels vervangen door de binnenkant, rand 2 px ingekort), contactschaduw onder de teen, overgang zwart naar gras als zachte fotorand (geen vlakverloop). Of de splinter volledig weg is, is gemeten (lichte randpixels minder) en niet door een mens bekeken.
- **2 Product:** claims '15–20 mmHg' en 'voert vocht af' eruit. Alleen nog 30% Coolmax (Feiten; label niet gecontroleerd), maten 35–47 (Feiten) en 'gripzones op de zool' (benaming, niet in Feiten; Lars of Website Agent bevestigt). Callouts 40 px zonder nummers; prijs, 'per paar' en knop op dezelfde 40 px; totaal twee tekstschalen (124 en 40).
- **3 Rugby:** ONDERAAN. en BIJ HOUVAST. liggen met vluchtpunt op het veldvlak (zijkanten convergeren naar het midden, verkorting, graskorrel door de letters). Foto 240 px omhoog, alle tekst boven y=1662, onderste 250 px leeg zwart. Links geen verloopstrook meer gemeten in de nieuwe render; de bron laat hem ook niet zien.
- **5 Early Access:** drie kopregels lopen de fotorand in, de fotozijde schuift 24 px omlaag (harde snit); Volt-punt direct na BIJ; aanhef 'Hoi [INVUL: voornaam],' terug uit het origineel (placeholder zoals in v3); hoogte van 650 naar 560.
- Stuk 4 ongewijzigd. Leerpunt: claims bij productposters alleen uit Feiten, niet uit de productnotitie; getoetste beelden via een beeldmodel zijn onbetrouwbaar, dus meten (pixels) en een mens laten kijken.

## Wat uit het werk volgt
- Een schone uitsnede is de poort voor techniek 1. Alleen de sok heeft een echte alfa-uitsnede; de mappen met sporteruitsneden bevatten fotocrops met achtergrond, geen vrijgestelde sporters. Kopwoord achter een sporter kan dus nog niet.
- Microtekst die op 390 px niet leesbaar is (callouts in 2, kleine regels in 1, 4 en 5) is een afweging: editorial-gevoel tegen telefoonleesbaarheid.
- Niet getest: echte mailclients, echte telefoon, Story-UI-overlay, onafhankelijke Design-QA.

> Map: [[07 Design Agent — Index]]
