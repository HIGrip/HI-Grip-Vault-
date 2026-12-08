---
type: werkwijze
gebied: social-agent
bijgewerkt: 2026-12-02
status: concept, aanvullen door Team HÏ Grip
bron: "Vraag Lars 2-12-2026: wat heeft de edit-agent nodig om elke keer muziek, geluid en beeld goed te kiezen; keuzes Lars 2-12-2026 over technieken, lengte en TikTok-referenties"
---

# Boodschappenlijst audio en beeld per contenttype

Wat de edit-agent per contenttype nodig heeft om video's te maken die eruitzien alsof professionals ze gemaakt hebben. Team HÏ Grip vult de Drive-map `Content - HÏ Grip/Soundtracks   FX` hiermee aan. Editstijl per pijler: [[Edit-presets video (ChatCut)]]. Technieken: [[Edittechnieken video (bibliotheek)]]. Geluid per actie: [[Geluidseffecten Bibliotheek]]. Rechten: [[Muziek & Licenties]].

## Werkverdeling (besluit Lars, 2-12-2026)

- **Team HÏ Grip kiest** de foto's, de beelden en de nummers.
- **De agent zet alles samen**: video in ChatCut, foto's en carrousels in Canva.
- **De agent meet en kiest niet op smaak**: tempo (BPM via ChatCut `detect_beats`), energie- en basverloop, vocals, scherpte, rustige vlakken. Met die data bepaalt hij waar de cuts, drops en effecten vallen.
- **Technieken volgen het beeld**, niet het contenttype. Per type staat hieronder wat vaak past; de agent kiest per shot uit de hele [[Edittechnieken video (bibliotheek)]].
- **Lengte volgt het verhaal.** De lengtes per pijler zijn een richtlijn.
- **Professioneel en leuk om naar te kijken** weegt het zwaarst (Lars, 2-12-2026).
- Foto-ads en carrousels lopen in een aparte sessie; deze notitie gaat over video.

## Waarom deze lijst

De agent koos eerst uit 40 ongelabelde bestanden waar beats en memesounds door elkaar staan. Hij hoort muziek niet zoals een mens. Wat hij wel goed kan: **meten** (tempo, energieverloop, waar de bas wegvalt en terugkomt, luidheid, vocals of niet) en **beeld meten** (scherpte, helderheid, rustige vlakken voor tekst, waar de held staat). Smaak kan hij niet meten. Daarom:

1. **Mens levert en keurt**: de juiste bestanden in de juiste map, met jouw ✅ of ❌ + reden.
2. **Agent meet**: per bestand een datakaart (zie "Wat de agent meet").
3. **Agent bouwt op data + jouw oordelen** en levert een preview ter goedkeuring.

## Mapindeling (voorstel, Drive)

```
Soundtracks   FX/
  Muziek/
    Hype (drill, hiphop, trending)/
    Rustig onder spraak/
    Announcement (house, trance)/
    Milestone (euforisch, klassiek)/
  SFX/
    Whoosh/  Impact en bas/  Riser/  Glitch en flash/  Sport/  Publiek/  Product/  UI en tekst/
  Memes (nooit bij atleet- of performance-edits)/
  _Afgekeurd/
```

Bestandsnaam: `Artiest - Titel.mp3`. Een goedgekeurd nummer krijgt `✅` vooraan, bijvoorbeeld `✅ KM X KEVIN - NO DAYS OFF.mp3`. De mappen bestaan nog niet; de agent verplaatst niets op de Drive zonder akkoord.

## Altijd controleren vóór de preview (alle video's)

- Pro-toets uit [[Edittechnieken video (bibliotheek)]] doorlopen.
- Stills op begin, midden en eind van elk shot: alleen de juiste persoon als held, geen logo's of scoreborden van anderen, geen herhaalde beelden.
- Cuts op de beat-grid van `detect_beats`; drop en contactframes vallen samen.
- Elk effect met zijn piek op het juiste frame (zie [[Geluidseffecten Bibliotheek]]).
- Geluidsmeting per spoor met `preview_timeline` (view sound): geen clipping, spraak verstaanbaar.
- Tekst: alleen claims uit [[Feiten & Actuele Staat]], Poppins, geen gedachtestreepjes, ondertitels buiten de onderste ~20% en de rechterrand.
- Logboek in [[Edittechnieken video (bibliotheek)]] aangevuld (tegen herhaling).

## Per contenttype

Aantallen zijn het minimum om te kunnen rouleren zonder herhaling. "Voorbeelden" zijn team-oordelen; cijfers van eigen posts konden op 2-12-2026 niet worden opgehaald (Buffer-koppeling gaf een fout).

### 1. Atleet-welkomstreel (recept: [[Recept atleet-welkomstreel (ChatCut)]])

**Vaak passend**: zwart-wit naar kleur op de drop, flash-frames tussen zwarte tekstschermen, slow-mo + zoom-in op tackle en try, Impact Jitter op contacten. Rouleren met: tekst achter de atleet op het shoot-beeld, freeze-frame + uitsnede voor de naam, speed ramp op een break.

**Geluid**: Cinematic Sub Drop op elk contact, Kinetic Punch Whoosh op stappen en passes, Cyberpunk Multi-Hit Glitch op tekstflitsen, Solid Cinematic Hit of Definitive Punch Impact op de naam, Short Bass Push Riser naar de drop, Massive Sub Strike op de drop, Excited Crowd Cheer bij een try, SLR Camera Shutter Snap alleen op het shoot-beeld.

**Voorbeelden**
- Welkom Mees Voets, V4 (ChatCut-project, 1-12-2026): de opbouw actie, zwart scherm, naam, drop is het niveau om naar te streven.
- Vikas Meijer-reel op @higrip.nl (11-11-2026): de basisstijl waar het recept op voortbouwt.
- Extern: https://www.youtube.com/shorts/UwICOphzZHc, de effecten-referentie voor flitsen en impact.

**Team levert aan**
- Map `HÏ Grip Athlete/<NAAM>/` met minstens 10 eigen actieclips (tackle, pass, sprint, try of goal), 1080p of hoger.
- 2 shoot-foto's of een stilstaande clip van de atleet alleen.
- 1 clip met commentaar waarin de naam valt.
- Feiten voor de teksten (positie, club, prestatie) en de titel (bijvoorbeeld CAPTAIN).
- Het nummer: hiphop of drill met een beat-intro van minstens 6 s zonder vocals en een catchy hook.

**Agent controleert extra**
- Opening is actie, nooit een statisch shot; na de intro geen portretten meer.
- Contactmoment staat midden in elk shot (frame voor frame gezocht).
- Commentaar alleen waar de muziek zacht is; nooit over vocals heen.
- Geen ongepaste tekst in het nummer (transcriptie gecontroleerd).

### 2. Performance, lifestyle en influencer

**Vaak passend**: tease-hook met shots van ±0,6 s, speed ramp en zoom-punch op contacten, whip-pan bij wissel van sport, split-screen met de grip in close-up. Close-up van sok en grip is verplicht. Lengte: wat het verhaal nodig heeft (vaak 15 tot 30 s).

**Geluid**: Fast Whoosh Slam of Massive Sub Strike op de drop, Heavy Air Slam op zoom-punches, Micro Whip Pan op whips, Soccer Ball Kick of Basketball Dribble Loop onder sportmomenten, het eigen grip-geluid op de close-up (nog op te nemen).

**Voorbeelden**
- Hook-stijl UpFront en MrBoost (tease van snelle shots vooraf), vastgelegd in [[Edit-presets video (ChatCut)]].
- De drop-opbouw van Mees (zwart-wit naar kleur) werkt ook los van atleten.
- Eigen performance-post die goed werkte: _nog aan te wijzen door het team_.

**Team levert aan**
- Per sport (voetbal, rugby, tennis, padel, futsal, basketbal) minstens 10 clips met de sok en grip in actie, 1080p of hoger, liefst 60 fps of meer (voor slow-mo).
- 10 hype-nummers (drill, hiphop, trending) met een drop binnen 5 s.
- Opnames van het grip-geluid (zool of sok op zaalvloer en kunstgras).
- Bij een creator: de ruwe clips, niet alleen hun eigen edit.

**Agent controleert extra**
- Sok of grip binnen de eerste 3 s in beeld en minstens één close-up.
- Bron in 60 fps of hoger voor elke slow-mo, anders `frame-interpolation` en controleren op artefacten.
- Bij een trending sound: mag die op een bedrijfsaccount ([[Muziek & Licenties]]).

### 3. Persoonlijk: HÏ LIGHTS OF THE WEEK, achter de schermen

**Vaak passend** (gekozen door Lars, 2-12-2026, per stukje wat past): hoofdstuklabels met glitch, handgetekende accenten, jump cuts op spraak, memes met mate. Vaste HÏ LIGHTS-intro, volledige ondertitels.

**Geluid**: Crisp Static Glitch Rip op een nieuw hoofdstuk, Warm Minimal Whoosh of Silky Air Swish op lichte overgangen, Snappy UI Pop-In op kernwoorden, Upward Pluck Pop bij krabbels, een korte dip en riser vlak voor een nieuw hoofdstuk. Memes (bijvoorbeeld Vine Boom Impact) alleen hier en uit de map Memes.

**Voorbeelden**
- De laatste HÏ LIGHTS OF THE WEEK op @higrip.nl: referentie voor ondertitels en watermerk.
- Extern: [reel @maxryman](https://www.instagram.com/p/DfpjCzfyP0o/) voor hoofdstukken, overgangen en geluid.

**Team levert aan**
- Alle clips van de week in één Drive-submap, met een lijstje van de momenten die erin moeten.
- Zelf ingesproken voice-over (geen AI-stem).
- 8 rustige instrumentale nummers zonder grote drop, 2 minuten of loopbaar.
- Eventuele memes in de map Memes.

**Agent controleert extra**
- Ondertitels kloppen woord voor woord met de spraak.
- Muziek onder spraak zo zacht dat de stem altijd boven ligt.
- Rauw mag, slordig niet: geen beeld dat schokt zonder reden, geen klinkende stilte tussen cuts.

### 4. Announcement: launch, restock, actie

**Vaak passend** (Lars, 2-12-2026: per announcement wat past): reveal uit zwart, persoon met motion graphics, unboxing met echte geluiden, teller of countdown. Lengte wat het nieuws nodig heeft. Geen tease-hook.

**Geluid**: Epic Blockbuster Riser of Deep Cinematic Riser naar de reveal, Deep Arrival Boom op de reveal, Sparkle Bling Chime op het product in het licht, Thin Paper Crinkle en Organic Cloth Whoosh bij unboxing, Countdown Tension Tick onder een countdown, UI Spring Pop op graphics.

**Voorbeelden**
- Voorbeeldvideo's in Drive `Inspiratie - HÏ Grip > Video's` (genoemd in [[Edit-presets video (ChatCut)]]).
- Eigen announcement die goed werkte en een externe referentie: _nog aan te wijzen, via de TikTok-intake_.

**Team levert aan**
- Het nieuws in één zin plus wat er precies verandert (datum, product, actie), getoetst aan [[Feiten & Actuele Staat]].
- Echte productfoto's en clips van 2.0 (ook als referentie voor AI-productshots).
- Bij een persoon in beeld: de opname met spraak.
- 6 nummers (house of trance volgens [[Brand Sound]], of hype) met een duidelijke drop.
- Unboxing: opname van de doos en verpakking, met geluid.

**Agent controleert extra**
- Geen prijs, korting, datum of claim die niet in het feitenbestand staat.
- AI-productshot laat niets zien wat niet klopt aan het product.
- Reveal valt precies op de drop of de boom.

### 5. Milestone (bijvoorbeeld 3500+ sporters, een record)

**Vaak passend**: teller die oploopt naar het getal, snelle montage van veel sporters, slow-mo op het slotbeeld.

**Geluid**: Countdown Tension Tick onder de teller, Epic Blockbuster Riser ernaartoe, Deep Arrival Boom of Sweeping Trailer Impact op het eindgetal, Crowd Applause Cheers daarna.

**Voorbeelden**: _nog aan te wijzen, via de TikTok-intake_.

**Team levert aan**
- Het getal en de bron (alleen wat in [[Feiten & Actuele Staat]] staat, nu 3500+ sporters).
- Zoveel mogelijk korte clips of foto's van verschillende sporters en clubs.
- 4 nummers: euforisch of klassiek met een grote opbouw ([[Muziek & Licenties]], playlist Milestones).

**Agent controleert extra**
- Eindgetal exact gelijk aan het feitenbestand.
- Geen herkenbare klanten zonder toestemming in beeld.

### 6. Explainer: voetproblemen en product

**Vaak passend**: Upfront-stijl (founder aan tafel, props, grote kernwoorden), jump cuts op spraak, handgetekende accenten op het detail. Muziek **per video kiezen** (Lars, 2-12-2026): de agent stelt voor (geen muziek, of zacht onder spraak), het team beslist.

**Geluid**: UI Spring Pop en Snappy UI Pop-In op kernwoorden en graphics, Correct Answer Ding voor "goed", Soft Error Tone voor "fout" (geen meme-variant), Warm Minimal Whoosh op overgangen, Dark Reveal Boom op het probleem.

**Voorbeelden**
- Upfront: uitlegstijl gekozen door Tigo (2-12-2026), zie [[Explainers voetproblemen sporters]].
- Uitgewerkt eigen voorbeeld E1 in Buffer: `WAAROM KRIJG JIJ ECHT BLAREN? | REEL | 29 JAN`.

**Team levert aan**
- Opname met spraak (founder of teamlid) en de props in beeld.
- Close-ups van voeten en sok, blaren of glijden (eigen opnames, geen stock met gezicht).
- Bij muziek: 4 neutrale nummers zonder vocals.
- De bron van elke medische uitspraak.

**Agent controleert extra**
- Elke uitspraak heeft een bron; gezondheidsclaims alleen volgens de regels in [[Explainers voetproblemen sporters]].
- Kernwoorden in beeld kloppen met wat er gezegd wordt.

### 7. Video-ads (Meta, UGC)

**Vaak passend**: dezelfde technieken als de organische reels, of juist rauw en persoonlijk met een UGC-gevoel (Lars, 2-12-2026: testen wat werkt). Ondertitels zodat de ad ook zonder geluid werkt.

**Geluid**: zoals bij Performance, maar alleen met muziek met een commerciële licentie.

**Voorbeelden**
- Formats en beoordeling in [[Ads Bouwboek — bewezen elementen]] (feed-ads, team-oordeel, nog geen Meta-data).
- Eerste video-ads: _uitslag afwachten_; de Ads Agent leest de cijfers.

**Team levert aan**
- Minstens 6 rechtenvrije of gekochte tracks (geen Drake of andere labelmuziek in ads).
- Voor UGC: opnames met de telefoon, in eigen woorden, sok in beeld.
- De advertentietekst van de Ads Agent.

**Agent controleert extra**
- Muziek heeft een commerciële licentie (bewijs in de map).
- Twee varianten die op één ding verschillen (bijvoorbeeld de hook), zodat de test iets zegt.

### 8. Foto-ads en carrousels

Loopt in een aparte sessie (Lars, 2-12-2026). Basis blijft [[Fotokeuze]]: de catalogus per kernsport, nu alleen rugby (273 foto's). Nodig: voetbal, tennis, padel, futsal, basketbal, per sport minstens 30 bruikbare actiefoto's met zichtbare sok.

## Wat de agent meet

**Per muzieknummer** (datakaart in de catalogus):
- duur, tempo (BPM), gemiddelde luidheid
- energie per seconde: waar de opbouw, drop en outro zitten
- aandeel bas per moment: waar de bas wegvalt (break, opbouw) en terugkomt (drop). Dat zijn de knippunten
- vocals of niet per stuk (transcriptie), en de tekst van de hook
- lengte van de beat-intro zonder vocals
- jouw oordeel ✅ of ❌ + reden, en waar het al gebruikt is

**Per SFX**: duur, piek, staart, toonhoogte laag of hoog. Staat in [[Geluidseffecten Bibliotheek]].

**Per clip**: scherpte, fps (voor slow-mo), wie er in beeld staat, logo of scorebord van anderen, het contactframe van elke actie.

**Per foto**: scherpte, helderheid, rustige vlakken per zijde, held-positie, sok zichtbaar. Zie [[Fotokeuze]].

### Proef 2-12-2026: NO DAYS OFF tegen Elevator Music

| | NO DAYS OFF (goedgekeurd) | Elevator Music |
|---|---|---|
| Gemiddelde luidheid | -8 dB | -32 dB |
| Energieverloop | hoog en levendig, bas valt weg rond 11, 33 en 53 tot 57 s en komt hard terug | vlak, geen bas-drops |
| Lezing | knipbare opbouw en drops, geschikt voor hype | geen drop, ongeschikt voor sport-edits |

De meting onderscheidt dus goed en slecht. Let op: het tempo kwam in de snelle meting uit op ~103 BPM, terwijl ChatCut `detect_beats` ~78 BPM gaf (verhouding 4:3, een bekende fout bij tempo-schatting). Tempo dus altijd met `detect_beats` meten en op de beat-grid controleren.

## Volgende stappen

- [ ] P1 · Team HÏ Grip vult Soundtracks FX volgens deze lijst en zet memes apart
- [ ] P1 · Agent maakt de muziek- en SFX-catalogus met datakaart per bestand
- [ ] P1 · Team stuurt TikToks over edittechnieken; agent maakt per techniek een kaart in [[Edittechnieken video (bibliotheek)]]
- [x] 07-12-2026 · HÏ Grip SFX-pack (12 effecten: snap, boom, UI-tap, bass drops, typ-reeks, kick, blip, ka-ching, whoosh-klap, swoosh, rad-ticks) in `Soundtracks   FX/SFX/` en standaard gemaakt in [[Geluidseffecten Bibliotheek]]
- [ ] P1 · Team vult `Soundtracks   FX/SFX/` verder aan met losse, schone effecten (whoosh, glitch, riser, impact, logo-sting), één bestand per effect. ChatCut-effecten zijn niet meer toegestaan (Lars, 02-12-2026) en in de map staan nu alleen Tension Riser # 5, een TV-glitch-meme en een TikTok-opname (`SFX’s.mp4`) waar iemand doorheen praat
- [ ] P2 · Grip-geluid, karton, tennis en padel, net en fluit opnemen of aanleveren
- [ ] P2 · Team wijst per contenttype één eigen video aan die goed werkte (nu open bij performance, announcement, milestone)

> Map: [[07 Design Agent — Index]]
