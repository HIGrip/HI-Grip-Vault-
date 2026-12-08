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
- Elke overgang betekent iets: alleen als tijd, plek of idee verandert of bij een echt impactmoment. Verder een cut op de tel. Een overgang tussen elke clip oogt goedkoop (TikTok @rabinn.fx, 2-12-2026).
- Contrast tussen snel en traag: niet alle shots even lang; het trage shot valt op het moment dat de kijker iets moet zien.
- Hooguit één signatuurtechniek (speed ramp, tekst achter de sporter, freeze-frame) per ongeveer 5 seconden; de rest zijn schone cuts op de tel.
- Overgangen 6 tot 8 frames; niets blijft hangen of stottert.
- De bewegingsrichting loopt door over de cut (whip naar rechts, volgend shot beweegt naar rechts).
- Nooit langer dan 2 s zonder nieuwe prikkel (re-hook: geluid, tekst of beeldwissel).
- Mix: geen clipping, piek onder -1 dB met limiter, spraak altijd verstaanbaar boven muziek en effecten.
- Kijk de preview één keer zonder geluid: is het verhaal te volgen en ziet het er strak uit?

## De gereedschapskist

> **Geluid (vaste regel Lars, 02-12-2026):** de kolom Geluid noemt alleen het *soort* geluid. Gebruik nooit effecten uit de ChatCut-bibliotheek of door ChatCut gegenereerd: ze kraken en klinken goedkoop. Alleen eigen effecten uit de Drive-map `Soundtracks   FX/SFX/`; staat daar niets passends, dan geen effect. Zie [[Geluidseffecten Bibliotheek]].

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

## Valkuilen in ChatCut (geleerd in de praktijk)

- **Inkorten met `apply_script` schuift alleen het spraakspoor en het gekoppelde beeld op** (Malta-reel, 2-12-2026). B-roll, labels, effectblokken, geluidseffecten, memes, logo en muziek blijven op hun oude tijd staan. Noteer vóór het knippen per weggeknipt stuk het begin, het eind en de lengte, en verschuif daarna alle andere sporen met de opgetelde verschuiving. Wat in een weggeknipt stuk valt, verwijder je of kort je in. Controleer met stills op elk hoofdstuklabel.
- **Overgangen hebben bronmarge nodig.** Clips die precies op hun bronbegin of -einde geknipt zijn, weigeren een overgang (insufficient-handles). Gebruik dan een kort effectblok (`curated:fx-chromatic-jitter`, 8 frames) op een eigen bovenste spoor, plus een geluidseffect.
- **Een gedupliceerde tijdlijn krijgt nieuwe item-ID's.** Lees de ID's opnieuw uit vóór je iets aanpast.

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

Samenvatting van de eerste vijf TikToks en wat waarvoor bruikbaar is: [[TikTok-referenties edit en strategie (02-12-2026)]].

### Songtekst woord voor woord
- Bron: https://vm.tiktok.com/ZGd4jfVGy/ (@subthisiscrazy, ontvangen 2-12-2026, van Lars)
- Wat je ziet: elk gezongen woord staat los, klein, wit en gecentreerd in beeld, precies op de zang.
- Wanneer gebruiken: sfeerstukken zonder spraak waarin de songtekst iets toevoegt (atleetintro, HÏ LIGHTS-opening).
- Niet als: de tekst ongepast is, er ook ondertitels van spraak staan, of de video uitleg geeft.
- ChatCut: zang transcriberen (`trigger_transcript`), ondertitels per woord met `edit_captions` (1 woord per kaart, Poppins, klein, midden).
- Geluid: geen extra; de muziek draagt het.
- Past vooral bij: welkomstreel, HÏ LIGHTS, sfeervideo team of club.
- Getest in: nog niet.

### Zwart-wit filmlook met vignet en korrel
- Bron: https://vm.tiktok.com/ZGd4jfVGy/ (@subthisiscrazy, 2-12-2026)
- Wat je ziet: alles in zwart-wit met hoog contrast, donkere hoeken en filmkorrel, in een 4:3-venster.
- Wanneer gebruiken: een hele sfeervideo, of een opbouw die op de drop naar kleur gaat.
- Niet als: het product of de sokkleur moet opvallen.
- ChatCut: `color:correction` (verzadiging 0, contrast omhoog), `color:texture` (korrel aan), vignet via `color:look` of `curated:fx-cinema-film-frame`.
- Geluid: geen extra.
- Past vooral bij: welkomstreel, HÏ LIGHTS, milestone.
- Getest in: zwart-wit naar kleur in Welkom Mees Voets (V4).

### Contrast snel en traag (ritme)
- Bron: https://vm.tiktok.com/ZGd4jXjxE/ (@johnbucog_, 2-12-2026)
- Wat je ziet: reeksen hele korte shots afgewisseld met één langer of trager shot; het verschil maakt het ritme.
- Wanneer gebruiken: in elke video met muziek; het trage shot op het moment dat de kijker iets moet zien (contact, product, kernwoord).
- Niet als: alles even snel is, dan wordt het vermoeiend en vlak.
- ChatCut: shotlengtes variëren op de beat-grid van `detect_beats` (bijvoorbeeld 4 shots van een halve tel, dan 1 shot van 2 tellen of slow-mo).
- Geluid: whoosh op de snelle reeks, impact op het trage shot.
- Past vooral bij: alle video's.
- Getest in: nog niet.

### Kinetische typografie (kernwoorden groot)
- Bron: https://vm.tiktok.com/ZGd4jXjxE/ (@johnbucog_) en https://vm.tiktok.com/ZGd4jBaSP/ (@wsdmr.media), 2-12-2026
- Wat je ziet: het gesproken kernwoord vult het beeld, draait om de persoon heen of loopt achter hem langs.
- Wanneer gebruiken: hook, kernclaim of de 2 tot 3 belangrijkste woorden van een explainer of announcement.
- Niet als: de hele video zo is; dan wordt het onrustig.
- ChatCut: motion graphic (skill chatcut-create-motion-graphics), Poppins, wit, zwart of Volt; tekst achter de persoon met `builtin:item-mask` portrait cutout.
- Geluid: Snappy UI Pop-In of Solid Cinematic Hit op het woord.
- Past vooral bij: explainer, announcement, hook van performance.
- Getest in: nog niet.

### Genummerde voortgang bovenin
- Bron: https://vm.tiktok.com/ZGd4jBByU/ (@lacedmedia, 2-12-2026)
- Wat je ziet: rondjes 1, 2, 3 bovenin; het actieve nummer licht op met een klein label eronder.
- Wanneer gebruiken: video's met een lijstje (3 tips, 3 fouten, 3 redenen).
- Niet als: er geen lijst is.
- ChatCut: motion graphic, wit met Volt voor het actieve nummer, onder het logo.
- Geluid: UI Spring Pop bij elk nieuw nummer.
- Past vooral bij: explainer, HÏ LIGHTS.
- Getest in: nog niet.

### Overgangen als grammatica
- Bron: https://vm.tiktok.com/ZGd4jCrfW/ (@rabinn.fx, ontvangen 2-12-2026, van Lars)
- Wat je ziet: uitleg dat een overgang een betekenis heeft: cut = in het moment blijven, dissolve = tijd verstreken, fade naar zwart = einde.
- Wanneer gebruiken: bij elke overgangskeuze. Whip bij een wissel van plek of sport; dissolve of light leak bij een sprong in tijd (bijvoorbeeld ochtend naar wedstrijd in HÏ LIGHTS); zoom-punch op een echt impactmoment; fade naar zwart alleen vlak voor de endcard.
- Niet als: er niets verandert; dan een cut op de tel.
- ChatCut: cut (geen transitie); whip `curated:tr-diagonal-whip`; tijdsprong `curated:tr-grain-dissolve` of `curated:tr-light-leak-dissolve`; impact `curated:tr-impact-jitter`.
- Geluid: whoosh bij een whip, niets of een zachte swoosh bij een dissolve.
- Past vooral bij: alle video's.
- Getest in: nog niet.

### Gedempte muziek onder spraak (low-pass)
- Bron: https://vm.tiktok.com/ZGd4jMEBk/ (@anderson.tai, 2-12-2026)
- Wat je ziet: muziek klinkt dof zolang iemand praat, zodat zang en stem niet botsen.
- Wanneer gebruiken: spraak of commentaar over een nummer met zang; ook als overgang (dof tijdens spraak, open op de drop).
- Niet als: de muziek het hoofdmoment is (drop, hook).
- ChatCut: `builtin:audio-effect-low-pass` op het muziekspoor, cutoff 300 tot 600 Hz; daarna het volume op de stem afstemmen. Openen naar de drop door de cutoff hoog te zetten of het effect daar te beëindigen.
- Geluid: riser naar het moment dat de muziek weer open gaat.
- Past vooral bij: welkomstreel (commentaar), HÏ LIGHTS, explainer met muziek.
- Getest in: nog niet.

## Logboek (tegen herhaling)

| Datum | Video | Opening | Signatuurtechnieken |
|---|---|---|---|
| 2026-12-01 | Welkom Mees Voets (V4) | Actie + zwart tekstscherm | Zwart-wit naar kleur, Impact Jitter, slow-mo + zoom-in |
| 2026-12-08 | Welkom Daan van der Avoird V19 (SFX op export V18) | Zelfde als V18 (actie + zwart DAAN) | Eerste edit met het HÏ Grip SFX-pack: `10_Swoosh-voorbij` op de 3 fact-teksten (frame 287, 334, 382; -8 dB, piek 0,21 s op het tekstframe), `02_Boom-impact` op de eindkaart (start frame 638, -11 dB, fade vanaf 0,6 s); limiter -1 dB. Bewust niets op de drop (basklap zit al in het nummer). Akkoord Tigo |
| 2026-12-02 | Malta sportleven reel V3 (ingekort, 2:53) | Zelfde als V2 | 6 herhalende zinnen weggeknipt met `apply_script` (29 s); alle ChatCut-geluidseffecten verwijderd na feedback Lars (krakerig, raar einde) |
| 2026-12-02 | Malta sportleven reel V2 (ChatCut, tijdlijn "V2 (nieuwe regels)") | Stem + tease van 4 shots (0,6 s) | Hoofdstuklabels met glitch (chromatic jitter + Crisp Static Glitch Rip + riser), whip alleen bij plekwissel, grain-dissolve naar de logo-animatie |

> Map: [[07 Design Agent — Index]]
