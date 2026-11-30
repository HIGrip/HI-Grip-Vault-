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
- **3 Rugby:** ONDERAAN. en BIJ HOUVAST. liggen met vluchtpunt op het veldvlak (zijkanten convergeren naar het midden, verkorting, graskorrel door de letters). Foto 260 px omhoog, alle tekst boven y=1662, onderste 250 px leeg zwart. Links geen verloopstrook meer gemeten in de nieuwe render; de bron laat hem ook niet zien.
- **5 Early Access:** drie kopregels lopen de fotorand in, de fotozijde schuift 24 px omlaag (harde snit); Volt-punt direct na BIJ; aanhef 'Hoi [INVUL: voornaam],' terug uit het origineel (placeholder zoals in v3); hoogte van 650 naar 560.
- Stuk 4 ongewijzigd. Leerpunt: claims bij productposters alleen uit Feiten, niet uit de productnotitie; getoetste beelden via een beeldmodel zijn onbetrouwbaar, dus meten (pixels) en een mens laten kijken.

## Ronde 2 (30-11-2026, laatste correctieronde; suffix `_r2`, r1/v1 niet overschreven; per punt een bewijs-crop `bewijs_N_<punt>.png` in dezelfde map)
- **1 Voetbal (vanaf r1):** witte splinter links van de sokneus weggehaald met een nieuwe alfa-rand (opening, rand 1 px ingekort, blur 0,8 px), alleen in het splintergebied. Lichte randpixels (>225) in die zone: 116 → 59 (rest is de sok zelf); op 5x-crop beoordeeld. Horizon: gras en zwart gaan nu over in een zachte fotografische vignettering (gemeten 10 → 43 grijswaarde over 300 px; r1 sprong 10 → 31 binnen 20 px). Geen vlakverloop over tekst of sok.
- **2 Product (vanaf v1, niet r1):** alleen de claims vervangen: '30% COOLMAX® IN HET MATERIAAL' en 'DRIE MATEN 35–47' (beide in Feiten). 'GRIPZONES OP DE ZOOL' wijst met leiderlijn en Volt-hoekkader naar het zwarte zoolgebied (ankerpunt op bronpixel 560,1735; daar zit zwart). Elk tekstblok heeft een zwart vrijvlak; callouts 42 px op 1122 px breed = 14,6 px op 390 px. Splinter in de bron-alfa (sock_cut_v3) weggehaald in een nieuw bestand `iteraties/sock_cut_v3_r2.png`; origineel onaangeroerd. Prijs '€17,95' 118 px.
- **3 Rugby:** techniek 3 opnieuw met een echte `cv2.getPerspectiveTransform` per woord. ONDERAAN.: bovenrand 401 px, onderrand 1010 px = 60% smaller; BIJ HOUVAST. 16% (kort vlak). Dekking via graskorrel (hoogfrequent luminantie van de foto), geen spetters. Foto vult het hele canvas (geen strook links, geen zwarte zone); alle tekst tussen y=266 en y=1660; bovenste en onderste 250 px bevatten geen tekstpixels (gemeten: 0). Spatiëring per rij op gelijke inktafstand; de witruimte tussen BIJ en HOUVAST is één woordspatie, binnen HOUVAST. geen gat.
- **5 Early Access (vanaf r1):** de snede is nu één diagonale lijn van 10° (gelijk aan de italic) door foto en kop; het rechterdeel schuift als één stuk 16 px langs die lijn. Gemeten: hoek 9,97°, afwijking van een rechte lijn max 1,7 px (op 2x); het rechterdeel is pixelgelijk aan de ongeknipte versie verschoven met één vector (gemiddeld verschil 0,0). Volt-punt is een vierkant op de basislijn van BIJ. Voornaamregel: in het origineel (early-access-v3) staat `[INVUL: voornaam]`, geen merge-tag; dus die placeholder blijft. (In andere testmails staat `{{voornaam}}`; of SendWILL die tag gebruikt is niet bevestigd.)
- Niet getest: echte mailclients, echte telefoon, Story-UI-overlay, onafhankelijke Design-QA. Het beeldmodel dat ik gebruikte om crops te lezen was onbetrouwbaar (las letters verkeerd); de conclusies steunen op metingen, maar een mens moet de bewijs-crops nog bekijken.

## Wat uit het werk volgt
- Een schone uitsnede is de poort voor techniek 1. Alleen de sok heeft een echte alfa-uitsnede; de mappen met sporteruitsneden bevatten fotocrops met achtergrond, geen vrijgestelde sporters. Kopwoord achter een sporter kan dus nog niet.
- Microtekst die op 390 px niet leesbaar is (callouts in 2, kleine regels in 1, 4 en 5) is een afweging: editorial-gevoel tegen telefoonleesbaarheid.
- Niet getest: echte mailclients, echte telefoon, Story-UI-overlay, onafhankelijke Design-QA.

> Map: [[07 Design Agent — Index]]
