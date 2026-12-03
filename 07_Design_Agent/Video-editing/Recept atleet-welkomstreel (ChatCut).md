---
type: proces
gebied: social-agent
bijgewerkt: 2026-12-03
bron: "Reverse engineering van de welkomstreel Mees Voets (ChatCut-project 'Welkom Mees Voets – HÏ Grip Athlete', tijdlijn V4 en 'V5 Flitscut drop' = preview v5), feedback van Lars op 1-12 en 3-12-2026, plus Lars' eigen indeling van Welkom Daan (3-12-2026)"
status: blauwdruk = Mees preview v5 (3-12-2026), naar Tigo voor akkoord
---

# Recept atleet-welkomstreel (ChatCut)

Hoe we een "NIEUWE HÏ GRIP ATHLETE"-reel maken, teruggerekend uit de Mees Voets-edit (1-12-2026). Basisstijl: de Vikas Meijer-reel (@higrip.nl, 11-11-2026). Effecten-referentie: https://www.youtube.com/shorts/UwICOphzZHc. Algemene presets blijven gelden: [[Edit-presets video (ChatCut)]], werkwijze in fases: [[Productieproces video ChatCut]].

> **Werkverdeling (besluit Lars 2-12-2026):** Team HÏ Grip kiest de beelden (map van de atleet) en het nummer; de agent bouwt de edit in ChatCut en levert een preview ter goedkeuring. De agent kiest geen nummer zelf. Wat per contenttype nodig is: [[Boodschappenlijst audio en beeld per contenttype]].

## 0. Blauwdruk: Mees preview v5 (3-12-2026)

Dit is de huidige standaard, teruggerekend uit de versie die Lars naar Tigo liet sturen. 21,6 s, 30 fps, 9:16. Nummer: "4AM x say u wanna love me" (~76 BPM, **1 tel = 23,5 frames**). Tijdlijn: ChatCut-project *Welkom Mees Voets*, tijdlijn "V5 Flitscut drop".

### Het principe in drie zinnen
1. **Elke cut valt op een tel** (gemeten met `detect_beats`, niet op gevoel); vóór de drop krijgt elk element precies 1 tel, een actieflits een halve tel.
2. **De hardste baslag van het nummer valt op de flitscut**: schuif het begin van het nummer (sourceIn) tot de bas-onset (low-pass < 150 Hz) exact op het flitsframe ligt. Het nummer mag daarvoor eerder starten.
3. **Een geluidseffect alleen als er iets gebeurt** (tekst komt in, contact, flits, try, eindtekst); verder doet de muziek het werk.

### Opbouw per frame

| Frame (tel) | Beeld | Tekst | Geluid (eigen Drive-SFX) |
|---|---|---|---|
| 0 tot 36 | Actie: atleet alleen met de bal | geen | natuurlijk geluid/commentaar van de clip |
| 36 (tel) | Zwart | **CAPTAIN** | d_hit_t, -11 dB |
| 48 (½ tel) | Actieflits (try-duik, 11 frames) | geen | geen |
| 59 (tel) | Zwart | klein CAPTAIN + **NAAM** in Volt | d_punch_t, -12 dB |
| 84 (tel) | Shoot-beeld (media day), alleen de atleet | geen | geen |
| 107 (tel) | Zwart | **HÏ GRIP ATHLETE** 4x gestapeld (regels op +0, +6, +8, +12 frames) | d_glitch kort (5 frames), -15 dB; riser (Tension Riser 5) start, eindigt exact op 178 |
| 131 (tel) | Actieflits zwart-wit, 8 frames | blijft staan | d_glitch, -13 dB |
| 142 (½ tel) | Actieflits zwart-wit, 8 frames | blijft staan | geen |
| 154 (tel) | Zwart | klein **NEW** erbij | geen |
| **178 (tel, DROP)** | **Flitscut**: 2 frames wit silhouet, 6 frames atleet in kleur op zwart, op 184 de achtergrond | geen | **d_boom_t, -9 dB** (diepe dreun, geen knal) + de hardste baslag van het nummer |
| 184 tot 226 | Atleet in volle kleur (rent met bal) | POSITIE + CENTRE | geen |
| 226 / 273 / 321 / 368 (om de 2 tellen) | Alleen actie: tackle, try nationale ploeg (slow-mo 0,7), tackle (slow-mo 0,6), fend-off | facts: label in Volt + groot wit, tweede regel 2 frames later | 270: d_punch_t -13 dB + lichte dreun (shake); 315: d_whoosh_t -16 dB (6 frames vóór de cut); 368: d_punch_t -12 dB |
| 406 tot 536 | De mooiste try met live commentaar | geen | d_punch_t -10 dB op de try, clipgeluid +4 dB |
| 536 tot 646 | Zwart, WELCOME + NAAM + MORE TO COME | gestapeld | d_boom_t, -13 dB |

Mix na afwerking: -12,7 LUFS, piek -1,0 dB, limiter op de master.

### Wat Lars ervan vond, en waarom het nu zo is (3-12-2026)

| Feedback | Les voor de volgende reel |
|---|---|
| "de beat klopt nog niet met de clipjes, de laatste bashit moet op de flitscut" | Eerst de bas-onset meten, dan pas monteren. Cuts en flits op `detect_beats`-tellen. |
| "kijk hoe ik Daan heb neergezet: kort op elke tel, harde bas op de flitscut" | Lars knipte bij Daan het nummer in tweeën: een rustig stuk als intro (-15 dB) en op de drop een sprong naar het harde deel van het nummer. Mag als het nummer zelf geen harde drop op de goede plek heeft. |
| "te veel irritante geluidseffecten", "die piep minder" | Max. ongeveer één effect per 1 à 2 seconden, alleen bij tekst, contact, flits, try, eind. Geen tonale effecten (de camerasluiter had pieken op 2,7 tot 4 kHz = piep). |
| "achtergrond en persoon hebben tegelijk effecten, ziet er raar uit" | Geen zoom of effect op de uitknip-kopieën. De klap komt pas als de achtergrond terugkomt. |
| "bij de tackle geen zoom-in maar een lichte dreun" | Ook een in het bronfilmpje ingebakken zoom telt: kies het deel vóór die zoom (bij Mees: bron 12,45 tot 13,23 s, slow-mo 0,5). Dreun = `builtin:effect-shake` als blok op een lege bovenste videotrack, 10 frames vanaf het contact: strength 1,1 naar 0 (ease-out), zoom 1,06, rotation 0,3, speed 6, breathe 0. Plus d_punch_t. Contact vlak vóór de cut op de tel. |
| "flitsgeluid klinkt als een wapen, past niet bij rugby" | Op de flits geen geluid met een scherpe transient boven 4 kHz (d_hit_t, d_cine). Een diepe boem (d_boom_t) past bij contactsport. |
| "check als allerlaatste de kleur van elke clip" | Zie de kleurstap hieronder. |

### Kleur per clip (laatste stap vóór de preview)
Meet elke clip in het midden (`preview_timeline` met `samples`, een vak over het beeld). Doel: gras rond tint 90°, verzadiging 40 tot 50 %, luma 0,4 tot 0,5; huid natuurlijk; donker en contrastrijk.
- **Neon-groen** (blauwkanaal op 0): verzadiging terug naar 1,0 à 1,05.
- **Geel/zon-verbleekt** (tint ~55°): temperature 5600, tint -10, highlights -0,3, exposure -0,1 à -0,15.
- **Flets** (verzadiging < 20 %): contrast 1,18, verzadiging 1,2, exposure -0,08.
- **Te donker drop-shot**: exposure +0,15.
- De uitknip-kopie van een clip krijgt **dezelfde grade** als de clip zelf.
- Zwart-witflitsen: saturation 0, contrast 1,2.

### Nog te verbeteren bij Mees (niet aangepast)
- In de drop-clip (frame 210 tot 226) komt een tegenstander groot in beeld: inkorten en een ander shot op tel 201.

## 1. Oude opbouw V4 (26 s, 1-12-2026, ter naslag)

Tempo: de muziek is ~78 BPM, 1 tel = 23 frames. Cuts vallen op tellen; in het actiedeel 1 tot 2 tellen per shot.

| Tijd | Beeld | Tekst | Geluid |
|---|---|---|---|
| 0,0 tot 1,1 s | **Actie**: atleet alleen met de bal (sprint) | geen | Whoosh. Commentaar begint ("And here's the...") |
| 1,1 tot 1,5 s | Zwart scherm | **CAPTAIN** (precies op het gesproken woord) | Punch-impact |
| 1,5 tot 1,9 s | **Actieflits** (duik/try, 10 frames) | geen | Whoosh-impact |
| 1,9 tot 2,7 s | Zwart scherm | klein "CAPTAIN" + groot **NAAM** in Volt (op de gesproken naam) | Cinematic hit |
| 2,7 tot 4,2 s | **Shoot-beeld**: atleet stil maar goed in beeld (media day/portret), alleen de atleet | geen | Camerasluiter, muziek komt iets op |
| 4,2 tot 6,7 s | Zwart + 2 actieflitsen (8 frames) | **HÏ GRIP ATHLETE** 4x gestapeld, links uitgelijnd, elke regel 4 frames later, laatste in Volt, daarna klein "NEW" | Glitch-hits op elke flits, boom, riser naar de drop |
| 6,7 tot 7,7 s | Atleet met bal, **zwart-wit** | geen | Whoosh, beat bouwt op |
| 7,7 s | **DROP**: kleur knalt erin (verzadiging 1,3, contrast 1,15) | facts beginnen | Sub-strike, Impact Jitter-overgang |
| 7,7 tot 15,3 s | **Alleen actie**: pass, dribbel, tackle (slow-mo), try-duik nationale ploeg (slow-mo), break | facts per 2 tellen: label in Volt + groot wit (POSITIE/CLUB/JEUGD/LAND/RECORD) | Bass-drop op elk contact, whoosh op stappen/passes, publiek bij een try |
| 15,3 tot 19,7 s | De mooiste try **met live commentaar** | **TRY TIME** (Volt) op "try time" | Muziek duikt naar ~-19 dB, commentaar +4 dB, publiek bij het neerleggen |
| 19,7 tot 23,3 s | Zwart | label "OUR FIRST RUGBY CAPTAIN", **WELCOME** wit, **NAAM** in Volt op de vocal "no no days off", ">> MORE TO COME" | Flash-impact, muziek vol |
| 23,3 tot 26 s | Endcard HÏ Grip (logo-animatie) | | Muziek fade-out |

## 2. Harde regels (uit de feedback van Lars)

1. **Opening = actie**, nooit een statisch shot als eerste beeld.
2. **Tussen de zwarte tekstschermen actiebeelden**, kort (8 tot 12 frames) als flits.
3. **Na de intro geen statische beelden**: de atleet als speler (iemand voorbij rennen, tackelen, passen, try). Geen portretten, geen vieringen zonder actie.
4. **Knip op de piek van de actie**: zoek frame voor frame het contactmoment en zet het in het midden van het shot. Te vroeg geknipt (aanloop) of te laat (nasleep) = "net niet".
5. **Alleen de atleet in beeld**: geen fotograaf, geen teamgenoot vooraan, geen tegenstander als hoofdpersoon. Check begin, midden en eind van elk shot.
6. **Geen logo's of watermerken van anderen** (Dukes-reels hebben "The Dukes"-overlay aan het eind, Ziggo-reels ondertitels en logo). Scoreborden van livestreams wegcroppen (inzoomen, top naar boven schuiven).
7. **Geen herhaalde beelden**; let op replays in compilatiereels (dezelfde tackle uit een andere hoek telt als herhaling).
8. **Beste beelden van de nationale ploeg** moeten erin (try, close-up met bal).
9. **Commentaar met de naam van de atleet hoort erin**, maar alleen waar de muziek zacht is (intro) of waar de muziek bewust wegduikt (de try). Nooit commentaar over de vocals heen, tenzij de muziek daar dof is gemaakt met een low-pass (300 tot 600 Hz, `builtin:audio-effect-low-pass`), zie [[Edittechnieken video (bibliotheek)]].
10. **Muziek**: een trending hiphop-nummer met een catchy beat-intro. Intro = beat zonder vocals onder commentaar; drop op de hook. Regels met ongepaste tekst overslaan. Bibliotheekmuziek en generieke beats vond Lars "poep".
11. **Geluidseffecten** (bijgewerkt 3-12-2026): alleen eigen Drive-SFX, alleen bij tekst, contact, flits, try en eindtekst; zie de tabel in de blauwdruk. Op contact een korte doffe dreun (d_punch_t), op de flits een diepe boem (d_boom_t), nooit een knal of piep. Geen camerasluiter meer (tonale piep). Geen meme-sounds.
12. **Teksten** (facts, CAPTAIN, NAAM, WELCOME) waren goed: Poppins Black, wit + Volt #CCFF00, label klein boven groot.
13. **De atleet is meteen herkenbaar**: in de opening staat de atleet zelf direct in beeld en valt eerst de **naam**, daarna de titel (bijv. "CAPTAIN VAN HEREN XV"). Geen statische talking-head-shots (Lars, 1-12-2026, op de eerste versie voor Mees Voets).
14. **Muziektempo**: rustig genoeg dat het commentaar er verstaanbaar overheen kan, bijv. een Drake type beat uit de eigen map Soundtracks FX.

## 3. Effecten (ChatCut)

- **Kleur op de drop**: shot voor de drop zwart-wit (saturation 0, contrast 1,3), drop-shot verzadigd.
- **Overgangen** (Lars, 3-12-2026, Welkom Daan): preset-overgangen (impact-jitter, zoom-cut, camera-jitter, whip, flash) voelen **amateuristisch**. Gebruik harde cuts op de tel plus uitknip-trucs met de atleet (referentie: https://vm.tiktok.com/ZGd4rY3GR/, 4 tot 6 s):
  - **Wit silhouet, dan atleet over het oude beeld**: de nieuwe clip begint 6 tot 8 frames later; de vorige clip loopt door als achtergrond. Daarboven een kopie van de nieuwe clip met portrait-masker (eerste 2 frames wit: kleurcorrectie exposure 5, brightness 1, saturation 0), daarna de atleet zelf. Op de drop: atleet in kleur over de zwart-witachtergrond.
  - **Carry-over**: de uitgeknipte atleet van de vorige clip blijft 8 tot 10 frames over de nieuwe clip staan.
  - **Spaarzaam: alleen op de drop** (Lars, 3-12-2026: "die eerste flash cut is goed, daarna minder"). De rest van de cuts hard op de tel.
  - Alleen op shots waar de atleet vrij staat; bij veel spelers rond hem geeft het portrait-masker rommel (gaten, tegenstanders mee). Feitentekst pas laten inkomen na de truc.
- **Slow-motion** op de tackle (playbackRate 0,5 tot 0,6) en de try-duik (0,7). **Geen zoom-in op een tackle** (Lars, 3-12-2026), wel een lichte dreun (shake-blok, zie de blauwdruk).
- **Muziekdynamiek** via volume-keyframes: intro -17 dB onder commentaar, -11 dB op het shoot-beeld, -7 tot -5 dB in de HÏ GRIP ATHLETE-build, -3 dB na de drop, -19 dB tijdens de try met commentaar.
- **SFX: niet meer uit de ChatCut-bibliotheek** (Lars, 02-12-2026: krakerige whooshes, raar einde). Gebruik de eigen Drive-kit: `d_punch_t`, `d_hit_t`, `d_whoosh_t`, `d_glitch`, `d_boom_t` (bestanden in het Daan-project `workspace/sfx-kit/drive/`, in elk nieuw project importeren in bin `Assets/Drive SFX`); zie [[Geluidseffecten Bibliotheek]]. Piek-frames: punch en hit op frame 2, whoosh op 6 (dus 6 frames vóór de cut zetten), boom op 0, glitch op 9. Oude lijst ter naslag: cinematic-sub-drop, massive-sub-strike, solid-cinematic-hit, definitive-punch-impact, deep-whoosh-impact, kinetic-punch-whoosh, heavy-sub-bass-glitch, cyberpunk-multi-hit-glitch, deep-arrival-boom, short-bass-push-riser, excited-crowd-cheer, slr-camera-shutter-snap, explosive-flash-impact. Lange SFX inkorten (35 tot 60 frames met fade), anders lopen ze over het commentaar.

## 4. Werkwijze stap voor stap

1. **Beelden verzamelen**: Drive `HÏ Grip Athlete/<NAAM>/` (zie de beeldbank per atleet). Alles importeren in een nieuw ChatCut-project in drie bins (Wedstrijdbeelden, Instagram-reels, Foto's), transcriptie uit. Bestanden die Drive niet lokaal heeft eerst kopiëren.
2. **Commentaar vinden**: alleen clips met commentaar transcriberen (cloud) en zoeken op de naam (ook verbasterd: "Foets", "Fets", "Foots"). Bruikbaar = de naam valt bij een actie of "here's the captain".
3. **Beelden scouten**: per clip contactsheets, daarna frame voor frame (0,15 s) rond elk actiemoment. Lijst maken: actie, bron, exacte contacttijd, wie er nog in beeld staat, logo ja/nee.
4. **Muziek kiezen**: uit `Soundtracks FX` (bijv. KM X KEVIN, NO DAYS OFF). Beats meten (`detect_beats`), vocals transcriberen; intro-beat en drop-regel bepalen; ongepaste regels overslaan door het nummer in twee stukken te knippen op een downbeat.
5. **Intro bouwen** volgens de tabel, tekst op de gesproken woorden.
6. **Actiedeel bouwen**: per shot sourceIn zo zetten dat het contact midden in het shot valt; SFX-anker op het contactframe.
7. **Try met commentaar**, muziek ducken met keyframes.
8. **Controleren**: stills op begin/midden/eind van elk shot (wie staat er in beeld, logo?), geluidsmeting per track, korte preview-MP4 naar Lars.
9. **Afwerken** (na akkoord): limiter op de mix (piek nu 0 dB), wit logo bovenin, echte endcard, export 1080x1920.

## 5. Kant-en-klare prompt (ChatCut)

```
Maak in een nieuw ChatCut-project een welkomstreel "[NAAM] = HÏ GRIP ATHLETE" van 26 s, 9:16, 30 fps, volgens het recept "Recept atleet-welkomstreel (ChatCut)" in de vault.
Bronnen: alle beelden uit G:\Gedeelde drives\HÏ GRIP WORKSPACE\Content - HÏ Grip\HÏ Grip Athlete\[NAAM]\ en muziek "[NUMMER]" uit Soundtracks FX.
Feiten voor de teksten: [POSITIE], [CLUB], [JEUGD/PRESTATIE], [LAND + PRESTATIE], [RECORD]. Titel: [CAPTAIN/ROL].
1. Zoek commentaar waarin de naam valt (transcriptie, ook verbasterde spelling) en de beste actiemomenten frame voor frame: tackles, passes, breaks, tries, beste beelden van de nationale ploeg.
2. Intro: actie, zwart [ROL], actieflits, zwart [NAAM], shoot-beeld, HÏ GRIP ATHLETE 4x gestapeld met actieflitsen, zwart-wit naar de drop.
3. Meet de tellen (detect_beats) en de bas-onset; leg de hardste baslag precies op de flitscut (wit silhouet 2 frames, atleet op zwart 6 frames, dan achtergrond). Elke cut op een tel. Na de drop alleen actie om de 2 tellen, geknipt op het contactmoment, slow-mo op tackle en try, geen zoom-in maar een lichte dreun op het contact, harde cuts zonder preset-overgangen.
3b. Alleen eigen Drive-SFX en alleen bij tekst, contact, flits, try en eindtekst. Als laatste de kleur per clip meten en gelijktrekken.
4. Mooiste try met live commentaar, muziek duikt weg. Dan WELCOME [NAAM] op de hook.
5. Alleen de atleet in beeld: geen fotograaf, teamgenoot of tegenstander als hoofdpersoon, geen logo's of scoreborden, geen herhaalde beelden.
Lever een preview-MP4 en een lijst met per shot: bron, tijd, actie, contactframe. Stop voor akkoord, pas daarna afwerken (limiter, logo, endcard, export).
```

## 6. Open punten na Mees (1-12-2026)

- Mix piekt op 0 dB: limiter bij afwerken.
- "NO DAYS OFF" en de Drake type beats hebben rechten: bij publiceren het nummer in Instagram zelf kiezen.
- Beeldrechten Rugby Europe, Ziggo, DTV en The Dukes (incl. media day) nog vragen vóór publicatie.
- In de map van Mees zat maar één echte tackle in goede kwaliteit; vraag atleten om eigen actieclips (tackles, passes) bij aanmelding.

> Map: [[07 Design Agent — Index]]
