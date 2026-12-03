---
type: kennis
gebied: social-agent
bijgewerkt: 2026-12-02
bron: "ChatCut-bibliotheek doorzocht met browse_library (516 sound-effects, 2-12-2026); duur, piek en staart gemeten met ffmpeg op de bestanden in het ChatCut-project Welkom Mees Voets"
---

# Geluidseffecten Bibliotheek: HÏ Grip

> [!danger] Vaste regel (Lars, 02-12-2026): geen geluidseffecten uit de ChatCut-bibliotheek
> Lars vindt ze slecht: whooshes klinken krakerig, en eindes zoals Explosive Flash Impact klinken raar. Gebruik nooit `library:sound:` en geen door ChatCut gegenereerde geluiden (`submit_sound`). Geluidseffecten komen alleen uit de eigen map op de gedeelde Drive (`Soundtracks   FX/SFX/`, zie [[Boodschappenlijst audio en beeld per contenttype]]) of uit een bron die Team HÏ Grip zelf aanlevert. Is daar niets passends, dan geen effect.

> De tabellen hieronder zijn alleen nog naslag voor het soort geluid per actie (contact, stap, drop, logo). Zoek het effect zelf in de eigen Drive-map.

Welk effect bij welke actie, met de exacte naam en ID uit de ChatCut-bibliotheek. Welke techniek bij welk moment hoort: [[Edittechnieken video (bibliotheek)]]. Muziekrechten: [[Muziek & Licenties]].

## Zo lees je de tabel

- **Duur**: lengte van het bestand.
- **Piek**: waar het hardste moment zit, gerekend vanaf het begin van het bestand. Dat moment moet op het contactframe, de drop of het kernwoord vallen.
- **Staart**: tot wanneer het nog hoorbaar is (tot 30 dB onder de piek). Een lange staart inkorten met een fade (35 tot 60 frames), anders loopt hij over spraak of de volgende cut.
- **Plaatsen**: uit de bibliotheek met `edit_item adds:[{type:"audio", assetId:"library:sound:<id>", fromFrame:<contactframe>}]`; ChatCut lijnt dan zelf het ankerpunt uit. Staat het effect al in het project als bestand, dan is de start = contactframe min de piek (bij 30 fps: piek in seconden x 30).
- **Nog meten**: piek en staart zijn bekend zodra het effect één keer in een project staat. De agent meet het dan (ffmpeg of `preview_timeline` met view sound) en vult de tabel aan.

## Per actie

| Actie in beeld | Effect (ChatCut-naam, ID) | Duur | Piek | Staart | Opmerking |
|---|---|---|---|---|---|
| **Contact** (tackle, landing, schot) | Cinematic Sub Drop `cinematic-sub-drop` | 5,76 s | 0,04 s | 5,07 s | Eerste keus. Inkorten tot 35 tot 60 frames. Geen "punch" op contact (feedback Lars). |
| Contact, zwaarder | Massive Sub Strike `massive-sub-strike` | 3,91 s | 0,21 s | 3,31 s | Ook voor de drop. |
| **Drop** | Fast Whoosh Slam `fast-whoosh-slam` | 6,50 s | 0,54 s | 4,85 s | Whoosh loopt aan, slam op de drop. |
| Drop met beeldflits | Explosive Flash Impact `explosive-flash-impact` | 4,35 s | 0,48 s | 3,53 s | Bij een witte flits of WELCOME-scherm. |
| **Riser naar de drop** | Short Bass Push Riser `short-bass-push-riser` | 2,15 s | 1,86 s | 2,15 s | Einde van het bestand op de drop leggen. |
| Riser, lang | Deep Cinematic Riser `deep-cinematic-riser` | 5,87 s | 5,80 s | 5,82 s | Voor een opbouw van 5 s of langer. |
| Riser, groots | Epic Blockbuster Riser `epic-blockbuster-riser` | 5,75 s | 5,47 s | 5,63 s | Announcement, milestone. |
| Riser met harde stop | Urgent Drop Cut Riser `urgent-drop-cut-riser` | ~2 s | nog meten | nog meten | Voor een cut naar zwart. |
| **Stap, pass, sprint** | Kinetic Punch Whoosh `kinetic-punch-whoosh` | 2,75 s | 0,63 s | 2,01 s | Sportief, met korte bas. |
| Stap, zwaar | Deep Whoosh Impact `deep-whoosh-impact` | 4,69 s | 1,73 s | 4,59 s | Late piek: ruim vóór de cut starten. |
| Snelle beweging | High Velocity Whoosh `high-velocity-whoosh` | nog meten | nog meten | nog meten | Pass-by, sprint langs de camera. |
| **Whip-pan** | Micro Whip Pan `micro-whip-pan` | nog meten | nog meten | nog meten | Kort en strak. |
| Whip-pan, breed | Swift Stereo Pan `swift-stereo-pan` | nog meten | nog meten | nog meten | Links naar rechts, volgt de richting. |
| **Zoom-punch** | Heavy Air Slam `heavy-air-slam` | 0,92 s | 0,42 s | 0,77 s | Kort, geen staart. |
| Zoom-punch, licht | Deep Short Whoosh `deep-short-whoosh` | nog meten | nog meten | nog meten | Onder spraak. |
| Snelle cut | Tight Fast Whoosh `tight-fast-whoosh` | nog meten | nog meten | nog meten | Jump cuts met energie. |
| **Tekstflits, zwart scherm** | Cyberpunk Multi-Hit Glitch `cyberpunk-multi-hit-glitch` | 1,69 s | 0,18 s | 1,65 s | HÏ GRIP ATHLETE-build. |
| Tekstflits met bas | Heavy Sub-Bass Glitch `heavy-sub-bass-glitch` | 1,36 s | 1,05 s | 1,32 s | Let op: piek pas na 1 s. |
| Hoofdstuklabel | Crisp Static Glitch Rip `crisp-static-glitch-rip` | nog meten | nog meten | nog meten | HÏ LIGHTS, day in the life. |
| **Naam of titel** | Solid Cinematic Hit `solid-cinematic-hit` | 2,56 s | 0,13 s | 1,61 s | Naam van de atleet, kernzin. |
| Naam, hard | Definitive Punch Impact `definitive-punch-impact` | 3,50 s | 0,05 s | 2,28 s | Titel op zwart (CAPTAIN). |
| Naam, sportief | Taiko Hit `taiko-hit` | 2,23 s | 0,35 s | 1,41 s | Afwisseling met Solid Cinematic Hit. |
| **Reveal** | Deep Arrival Boom `deep-arrival-boom` | 4,22 s | 0,26 s | 3,66 s | Product of nieuws uit zwart. |
| Reveal, donker | Dark Reveal Boom `dark-reveal-boom` | 5,00 s | 0,85 s | 4,03 s | Cliffhanger, probleem in een explainer. |
| Reveal met aanloop | Sweeping Trailer Impact `sweeping-trailer-impact` | 4,83 s | 1,47 s | 4,55 s | Finale, eindkaart van een announcement. |
| **Shoot-beeld** | SLR Camera Shutter Snap `slr-camera-shutter-snap` | 0,40 s | 0,13 s | 0,27 s | Alleen op een echt fotomoment. |
| **Freeze-frame** | Sudden Bass Stop `sudden-bass-stop` | nog meten | nog meten | nog meten | Beeld bevriest, muziek valt stil. |
| Freeze-frame, foto | Camera Flash Pop `camera-flash-pop` | nog meten | nog meten | nog meten | Met witte flits. |
| **Try, doelpunt, winst** | Excited Crowd Cheer `excited-crowd-cheer` | 6,91 s | 3,87 s | 5,17 s | Begint pas op 2,79 s: eerste 2,7 s wegknippen. |
| Publiek, langer | Crowd Applause Cheers `crowd-applause-cheers` | nog meten | nog meten | nog meten | Milestone, event-recap. |
| **Voetbal schot** | Soccer Ball Kick `soccer-ball-kick` | nog meten | nog meten | nog meten | Onder de sub-drop leggen voor gewicht. |
| **Sprint op gras** | Grass Running Footsteps `grass-running-footsteps` | nog meten | nog meten | nog meten | Voetbal, rugby. |
| Sprint binnen | Hallway Sprint & Breathing `hallway-sprint-breathing` | nog meten | nog meten | nog meten | Zaalsport; ademhaling eruit als er spraak is. |
| **Basketbal** | Basketball Dribble Loop `basketball-dribble-loop` | nog meten | nog meten | nog meten | Loop: inkorten tot 2 tot 3 stuiters. |
| **Ondertitel, kernwoord** | Snappy UI Pop-In `snappy-ui-pop-in` | nog meten | nog meten | nog meten | Bij woorden die ploppen; spaarzaam, niet elk woord. |
| Kaartje, icoon | UI Spring Pop `ui-spring-pop` | ~0,3 s | nog meten | nog meten | Graphics in explainers. |
| Krabbel, accent | Upward Pluck Pop `upward-pluck-pop` | nog meten | nog meten | nog meten | Handgetekende accenten. |
| Lichte overgang onder spraak | Warm Minimal Whoosh `warm-minimal-whoosh` | nog meten | nog meten | nog meten | HÏ LIGHTS, explainer. |
| Lichte overgang | Silky Air Swish `silky-air-swish` | nog meten | nog meten | nog meten | Tekst die in- of uitschuift. |
| **Goed** (explainer) | Correct Answer Ding `correct-answer-ding` | nog meten | nog meten | nog meten | "Met grip": goed. Geen meme-variant. |
| **Fout** (explainer) | Soft Error Tone `soft-error-tone` | nog meten | nog meten | nog meten | "Zonder grip": fout, zonder lachfactor. |
| **Teller loopt op** | Countdown Tension Tick `crisp-countdown-tension-tick` | nog meten | nog meten | nog meten | Onder het oplopende getal, boom op het eindgetal. |
| Aftellen | 10-Second Countdown Beep `countdown-10s-beep` | ~10 s | nog meten | nog meten | Launch-countdown. |
| Spanning, hartslag | Sub Heartbeat Riser `sub-heartbeat-riser` | nog meten | nog meten | nog meten | Vlak voor een beslissend moment. |
| **Product in het licht** | Sparkle Bling Chime `sparkle-bling-chime` | nog meten | nog meten | nog meten | Glans over de sok. |
| Product, overgang | Bright Sparkle Whoosh `bright-sparkle-whoosh` | nog meten | nog meten | nog meten | Productshots achter elkaar. |
| **Unboxing** | Thin Paper Crinkle `thin-paper-crinkle` | nog meten | nog meten | nog meten | Tissuepapier. |
| Unboxing, scheuren | Crisp Paper Rip `crisp-paper-rip` | nog meten | nog meten | nog meten | Zakje of label open. |
| Stof uitvouwen | Organic Cloth Whoosh `organic-cloth-whoosh` | nog meten | nog meten | nog meten | Sok uit de verpakking. |
| **Logo, endcard** | Sparkle Burst Whoosh `sparkle-burst-whoosh` | nog meten | nog meten | nog meten | Als de endcard zelf geen geluid heeft. |
| Logo, rustig | Deep Minimal Whoosh `deep-minimal-whoosh` | nog meten | nog meten | nog meten | Onder spraak of na een rustige video. |
| **Meme** (alleen HÏ LIGHTS) | Vine Boom Impact `vine-boom-impact` | 2,90 s | 0,06 s | 2,83 s | Nooit bij atleet-, performance- of ad-edits. |

## Niet in de ChatCut-bibliotheek (team levert aan of neemt op)

Gezocht op 2-12-2026, niet gevonden:
- **Grip-geluid**: piepende zool of sok op zaalvloer, stof dat strak trekt. Het belangrijkste productgeluid; liefst zelf opnemen bij een shoot (telefoon dicht bij de voet).
- **Karton opensnijden** en doos openen.
- **Tennis en padel**: racket op bal, bal op de baan.
- **Net**: bal in het doelnet.
- **Fluitsignaal** van een scheidsrechter.

Zet ze op de Drive in `Soundtracks   FX/SFX/` volgens de mapindeling in [[Boodschappenlijst audio en beeld per contenttype]].

> Map: [[07 Design Agent — Index]]
