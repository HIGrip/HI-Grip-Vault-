---
type: kennis
gebied: social-agent
bijgewerkt: 2026-12-02
status: groeit met elke TikTok-referentie van Team HÏ Grip
bron: "Keuzes Lars 2-12-2026: technieken per video kiezen op wat past, professioneel ogen gaat boven alles, Lars stuurt TikToks over edittechnieken om van te leren"
---

# Edittechnieken video (bibliotheek)

Eén gereedschapskist voor **alle** HÏ Grip-video's (welkomstreel, performance, HÏ LIGHTS, announcement, milestone, explainer, video-ad). De edit-agent kiest per shot de techniek die past bij wat er in het beeld gebeurt. Er is geen vaste standaardstijl per contenttype. Per contenttype staat alleen wat vaak past: [[Boodschappenlijst audio en beeld per contenttype]]. Geluid per actie: [[Geluidseffecten Bibliotheek]].

## Hoofdregel (Lars, 2-12-2026)

1. **Het moet eruitzien alsof professionals het gemaakt hebben, en leuk zijn om naar te kijken.** Dat weegt zwaarder dan elke andere regel hier.
2. **De techniek volgt het beeld.** Een effect komt alleen op een moment waar al beweging, een contact, een kernwoord of een omslag in zit. Geen effect om het effect.
3. **De lengte volgt het verhaal.** Lengtes in [[Edit-presets video (ChatCut)]] zijn een richtlijn, geen eis.
4. **Rouleren.** Twee opeenvolgende video's openen niet met dezelfde techniek, en binnen één video komt dezelfde opvallende overgang niet twee cuts achter elkaar. De agent noteert per video welke technieken hij gebruikte (logboek onderaan).

## Pro-toets (vóór elke preview)

- Elke opvallende techniek is te verklaren met een moment in het beeld of de muziek (contact, drop, gesproken kernwoord, hoofdstukwissel).
- Hooguit één signatuurtechniek (speed ramp, tekst achter de sporter, freeze-frame) per ongeveer 5 seconden; de rest zijn schone cuts op de tel.
- Overgangen 6 tot 8 frames; niets blijft hangen of stottert.
- De bewegingsrichting loopt door over de cut (whip naar rechts, volgend shot beweegt naar rechts).
- Nooit langer dan 2 s zonder nieuwe prikkel (re-hook: geluid, tekst of beeldwissel).
- Mix: geen clipping, piek onder -1 dB met limiter, spraak altijd verstaanbaar boven muziek en effecten.
- Kijk de preview één keer zonder geluid: is het verhaal te volgen en ziet het er strak uit?

## De gereedschapskist

| Techniek | Wanneer (meetbaar signaal) | Niet als | ChatCut-functie | Geluid (zie [[Geluidseffecten Bibliotheek]]) |
|---|---|---|---|---|
| **Speed ramp** | Een duidelijk contactmoment (tackle, schot, sprong, draai) in een clip met aanloop | Het contact niet scherp is of de clip korter dan 1 s | `split_item` vlak voor en na het contact; delen met `playbackRate` 1,0 dan 0,4 dan 1,5; vloeiend met de processor `frame-interpolation` | Whoosh erin, sub-drop op het contact |
| **Slow-mo + langzame zoom-in** | Het hoogtepunt (try, doelpunt, winnende slag) | Bron onder 50 fps zonder interpolatie, dan schokt het | `playbackRate` 0,6 tot 0,7 + transform-keyframes van 100% naar ~120% + `frame-interpolation` | Sub-drop, kort publiek erna |
| **Zoom-punch** | Een tel van de muziek of een gesproken kernwoord | Twee keer op rij | Overgang `curated:tr-impact-jitter` of `curated:tr-zoom-cut` (6 tot 8 frames), of `builtin:effect-zoom` op het shot | Heavy Air Slam of Deep Short Whoosh |
| **Whip-pan** | Wissel van plek, sport of tijd; beide shots bewegen dezelfde kant op | Rustige spraakdelen | `curated:tr-diagonal-whip`, `curated:tr-directional-blur`, `curated:tr-seamless-pan` | Micro Whip Pan of Swift Stereo Pan |
| **Zwart-wit naar kleur op de drop** | Er zit een opbouw van minstens 2 tellen vóór de drop | Er geen opbouw is | `color:correction`: verzadiging 0 en contrast 1,3 vóór de drop, verzadiging 1,3 op de drop | Riser die eindigt op de drop, dan Massive Sub Strike |
| **Tekst achter de sporter** | Een rustig shot (shoot-beeld, landing, portret) met een vlak achter de sporter | De sporter snel beweegt of de rand rafelig wordt | `builtin:item-mask` cutout `kind:"portrait"` als Track Matte (`invert:true` voor de laag erachter), tekst ertussen; `select_matte_object` voor sok of bal | Solid Cinematic Hit op de tekst |
| **Freeze-frame + uitsnede** | Het piekmoment van een actie, om een naam of feit te tonen | Er meer dan één persoon prominent in beeld staat | Still op het contactframe (`inspect_asset` met sourceTimes), terug in Assets, uitsnede met `builtin:item-mask`, witte rand | Sudden Bass Stop of Camera Flash Pop |
| **Flash-frame** | Tussen zwarte tekstschermen: actieflits van 8 tot 12 frames | Meer dan 3 flitsen achter elkaar | Kort shot + `curated:tr-impact-jitter` | Glitch-hit of Explosive Flash Impact |
| **Hoofdstuklabel met glitch** | Een nieuw deel van het verhaal (HÏ LIGHTS, day in the life) | Video's korter dan 15 s | `curated:tr-signal-strobe` of `curated:tr-crt-glitch` + label in HOOFDLETTERS (Poppins) | Crisp Static Glitch Rip |
| **Handgetekende accenten** | Een detail dat de kijker moet zien (sparkle, krabbel, kringeltje) | Over het product of over ondertitels | Motion graphic (skill chatcut-create-motion-graphics), wit, 1 tot 3 per video | Crisp Paper Swish of Upward Pluck Pop |
| **Jump cuts op spraak** | Iemand praat in de camera (explainer, HÏ LIGHTS) | Video's zonder spraak | `read_script` en `apply_script` (stiltes en versprekingen eruit), om de paar cuts een zoom naar 110% voor nadruk | Geen, of een lichte swoosh |
| **Reveal uit zwart** | Product of nieuws onthullen | Er geen opbouw voor staat | `curated:fx-opening-curtain` of belichting-keyframes; glans met `curated:tr-light-scan` of `curated:tr-anamorphic-flare` | Riser, dan Deep Arrival Boom |
| **Teller of countdown** | Een getal dat oploopt (milestone) of aftellen naar een launch | Het getal niet in [[Feiten & Actuele Staat]] staat | Motion graphic met oplopend getal, Poppins, eindgetal in Volt | Countdown Tension Tick, boom op het eindgetal |
| **Split-screen** | Twee dingen tegelijk tonen (actie en close-up van de grip) | Beide helften druk zijn | Twee videosporen, crop en positie via transform | Geen extra |
| **Camera-jitter** | Energiek moment zonder duidelijk contact | Rustige stukken onder spraak | `curated:tr-camera-jitter` of effect `curated:fx-chromatic-jitter` (beat burst) | Tight Fast Whoosh |

De vaste basis blijft gelden: [[Edit-presets video (ChatCut)]] (zwarte balken, logo bovenin, ondertitelstijl, endcard) en het kleurrecept in het ChatCut-geheugen (eerst corrigeren, dan één look).

## TikTok-intake (zo leert de agent)

Iemand van Team HÏ Grip stuurt een TikTok over een edittechniek. De agent:
1. Bekijkt de video eerst echt (skill `watch`: frames en transcript) en noteert pas daarna.
2. Maakt een kaart in het vaste format hieronder. Eén kaart per techniek: een TikTok met drie technieken geeft drie kaarten.
3. Zoekt de ChatCut-functie die het nabootst. Kan ChatCut het niet, dan staat dat op de kaart.
4. Zet een bruikbare techniek in de tabel hierboven, met de link als bron.

```
### <Naam techniek>
- Bron: <link TikTok> (ontvangen <datum>, van <naam>)
- Wat je ziet: <één zin>
- Wanneer gebruiken: <het moment in beeld of muziek>
- Niet als: <wanneer het amateuristisch wordt>
- ChatCut: <functie en waarden>, of "niet na te bouwen in ChatCut"
- Geluid: <effect uit de Geluidseffecten Bibliotheek>
- Past vooral bij: <contenttypes>
- Getest in: <project of video>, oordeel team <✅ of ❌ + reden>
```

## Kaarten

_Nog geen TikToks ontvangen. De eerste kaarten komen hier._

## Logboek (tegen herhaling)

| Datum | Video | Opening | Signatuurtechnieken |
|---|---|---|---|
| 2026-12-01 | Welkom Mees Voets (V4) | Actie + zwart tekstscherm | Zwart-wit naar kleur, Impact Jitter, slow-mo + zoom-in |

> Map: [[04 Social Agent — Index]]
