---
type: proces
gebied: social-agent
bijgewerkt: 2026-12-02
bron: "Reverse engineering van de welkomstreel Mees Voets (ChatCut-project 'Welkom Mees Voets – HÏ Grip Athlete', tijdlijn V4), 5 feedbackrondes van Lars op 1-12-2026"
status: vastgesteld na V4, bijsturen na feedback
---

# Recept atleet-welkomstreel (ChatCut)

Hoe we een "NIEUWE HÏ GRIP ATHLETE"-reel maken, teruggerekend uit de Mees Voets-edit (1-12-2026). Basisstijl: de Vikas Meijer-reel (@higrip.nl, 11-11-2026). Effecten-referentie: https://www.youtube.com/shorts/UwICOphzZHc. Algemene presets blijven gelden: [[Edit-presets video (ChatCut)]], werkwijze in fases: [[Productieproces video ChatCut]].

> **Werkverdeling (besluit Lars 2-12-2026):** Team HÏ Grip kiest de beelden (map van de atleet) en het nummer; de agent bouwt de edit in ChatCut en levert een preview ter goedkeuring. De agent kiest geen nummer zelf. Wat per contenttype nodig is: [[Boodschappenlijst audio en beeld per contenttype]].

## 1. Eindopbouw (26 s, 30 fps, 9:16)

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
11. **Geluidseffecten**: bass (sub-drop) op tackles en contact, geen "punch". Whoosh op stappen en passes, publiek bij een try, camerasluiter alleen op een shoot-beeld. Geen meme-sounds.
12. **Teksten** (facts, CAPTAIN, NAAM, WELCOME) waren goed: Poppins Black, wit + Volt #CCFF00, label klein boven groot.
13. **De atleet is meteen herkenbaar**: in de opening staat de atleet zelf direct in beeld en valt eerst de **naam**, daarna de titel (bijv. "CAPTAIN VAN HEREN XV"). Geen statische talking-head-shots (Lars, 1-12-2026, op de eerste versie voor Mees Voets).
14. **Muziektempo**: rustig genoeg dat het commentaar er verstaanbaar overheen kan, bijv. een Drake type beat uit de eigen map Soundtracks FX.

## 3. Effecten (ChatCut)

- **Kleur op de drop**: shot voor de drop zwart-wit (saturation 0, contrast 1,3), drop-shot verzadigd.
- **Overgangen**: `curated:tr-impact-jitter` (zoom-punch + belichtingsflits) op drop en contacten, `curated:tr-zoom-cut` en `curated:tr-camera-jitter` op overige cuts, 6 tot 8 frames.
- **Slow-motion** op de tackle (playbackRate 0,6) en de try-duik (0,7), met een langzame zoom-in (transform-keyframes 100% naar ~120%).
- **Muziekdynamiek** via volume-keyframes: intro -17 dB onder commentaar, -11 dB op het shoot-beeld, -7 tot -5 dB in de HÏ GRIP ATHLETE-build, -3 dB na de drop, -19 dB tijdens de try met commentaar.
- **SFX: niet meer uit de ChatCut-bibliotheek** (Lars, 02-12-2026: krakerige whooshes, raar einde). Gebruik het soort geluid hieronder, maar dan uit de eigen Drive-map (zie [[Geluidseffecten Bibliotheek]]). Oude lijst ter naslag: cinematic-sub-drop, massive-sub-strike, solid-cinematic-hit, definitive-punch-impact, deep-whoosh-impact, kinetic-punch-whoosh, heavy-sub-bass-glitch, cyberpunk-multi-hit-glitch, deep-arrival-boom, short-bass-push-riser, excited-crowd-cheer, slr-camera-shutter-snap, explosive-flash-impact. Lange SFX inkorten (35 tot 60 frames met fade), anders lopen ze over het commentaar.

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
3. Na de drop alleen actie, geknipt op het contactmoment, slow-mo + zoom-in op de tackle en de try, Impact Jitter op de cuts, bass-drop op elk contact.
4. Mooiste try met live commentaar, muziek duikt weg. Dan WELCOME [NAAM] op de hook.
5. Alleen de atleet in beeld: geen fotograaf, teamgenoot of tegenstander als hoofdpersoon, geen logo's of scoreborden, geen herhaalde beelden.
Lever een preview-MP4 en een lijst met per shot: bron, tijd, actie, contactframe. Stop voor akkoord, pas daarna afwerken (limiter, logo, endcard, export).
```

## 6. Open punten na Mees (1-12-2026)

- Mix piekt op 0 dB: limiter bij afwerken.
- "NO DAYS OFF" en de Drake type beats hebben rechten: bij publiceren het nummer in Instagram zelf kiezen.
- Beeldrechten Rugby Europe, Ziggo, DTV en The Dukes (incl. media day) nog vragen vóór publicatie.
- In de map van Mees zat maar één echte tackle in goede kwaliteit; vraag atleten om eigen actieclips (tackles, passes) bij aanmelding.

> Map: [[04 Social Agent — Index]]
