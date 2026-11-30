---
type: plan
gebied: design-agent
status: voorstel v2 (wacht op akkoord Lars op de fotobrief)
bijgewerkt: 2026-11-30
---

# Plan: slideshow-ad rugby "Waarom glijdt hij niet weg?"

Korte video van echte foto's, snel gemonteerd op de beat. Past in het [[2026-11-29-meta-roas-3-plan|Meta ROAS 3-plan]] naast C8 (carrousel) en als vervanger voor C1/C5 als de video-opnames niet op tijd klaar zijn. Rugby eerst omdat de RC Eemland-foto's al in de catalogus staan (`Ads-Workflow/Foto-catalogus.csv`); daarna voetbal.

**Feedback Lars op v1 (30-11):** te lang en niet boeiend; waarom zou iemand het einde halen? v1 was een rustig verhaal van 15 s met 2 s per foto, uitleg in beeld en de beloning (prijs) pas aan het eind.

## De drie regels van v2

1. **Een vraag in seconde 1, het antwoord pas aan het eind.** De kijker blijft om het antwoord te zien (open loop). Geen uitleg ertussen.
2. **Snel.** 7 seconden totaal, foto's van 0,3 tot 0,5 s op de beat. Elke cut is een nieuwe prikkel; geen foto blijft lang genoeg staan om weg te scrollen.
3. **Wie afhaakt, heeft de boodschap toch.** Klein prijslabel "3 PAAR €44,95" vanaf seconde 0 in de hoek. Het bewijs (0,60 → 1,17 met bron) staat in de primaire tekst, niet in de video.

Extra: het laatste beeld loopt naadloos over in het eerste, zodat Reels hem vanzelf opnieuw afspeelt (loop). Herhaalde weergaven tellen mee en het antwoord wordt tweede keer beter gezien.

## Format

| | Keuze |
|---|---|
| Formaat | 9:16 (Reels en Stories, per klik 30 tot 40% goedkoper dan feed) en 4:5 (feed) |
| Lengte | 7 s, loop |
| Montage | harde cuts op de beat, korte zoom in per foto; geen nagemaakte blur |
| Tekst | ingebrand, Poppins, max 4 woorden per beeld; binnen de safe zone (9:16: boven 250 px, onder 340 px vrij) |
| Zonder geluid | moet kloppen; muziek versterkt alleen het ritme |
| Muziek | alleen rechtenvrij voor advertenties (Meta Sound Collection of gelicenseerd), met een duidelijke beat of drop rond seconde 4 |
| Maken | HTML/CSS per beeld, headless Chrome naar frames, montage met ffmpeg (bestaande Ads-Workflow-tools) |

## Fotobrief per beeld

Zo moet het beeld eruitzien. **Pas na jouw akkoord ga ik in de catalogus zoeken** en leg ik per beeld 2 tot 3 kandidaten voor ([[Fotokeuze]], route B). Tekst is een voorstel; de Ads Agent bevestigt.

| # | Tijd | Wat moet er te zien zijn | Tekst in beeld |
|---|---|---|---|
| 1 | 0 tot 1,2 s | **De vraag.** Voet vol in de afzet op het veld, dichtbij, flits, sok en schoen groot, donker gras. Het beeld moet "kracht op één voet" laten zien | WAAROM GLIJDT HIJ NIET WEG? |
| 2 tot 5 | 1,2 tot 3,8 s | **Vier snelle cuts (0,4 tot 0,6 s).** Elke cut een andere rugbybeweging met de voet centraal: afzet, draai, sprint, voeten bij de bal. Zelfde kader (voet ongeveer op dezelfde plek), zodat het als één beweging voelt | één woord per cut: AFZET. / DRAAI. / SPRINT. / SCRUM. |
| 6 | 3,8 tot 5,5 s | **Het antwoord (op de drop).** Hiel van de grond, gripzool groot en scherp in beeld, dramatisch licht. Dit is de beloning voor wie blijft kijken | DIT. |
| 7 | 5,5 tot 7 s | **Eindkaart.** Effen zwart, gripzool klein of pack, loopt over in beeld 1 | 3 PAAR €44,95 · pill "Shop nu" |

Doorlopend vanaf 0 s: klein label "3 PAAR €44,95" in de hoek (geen accentvlak, wit op donker).

**Voorkeur bij de keuze:** liever geen herkenbaar gezicht en geen merk van een ander groot in beeld (Adidas-schoenen, RAM-bal); niet verboden, wel melden. Alleen echte rugbyfoto's; geen AI-beelden. Bij de vier snelle cuts telt de voet, niet de achtergrond: donkere flitsfoto's van het veld werken het best samen.

## Advertentie in Meta (voorstel, Ads Agent beslist)

- **Primaire tekst:** *Waarom glijdt zijn voet niet weg in zijn schoen? De grip zit in de sok. Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17, 95% meer grip (Apps et al. 2022, Journal of Sports Sciences). 3 paar PERFORMANCE GRIP SOCKS 2.0 voor €44,95. Gratis verzending.*
- **Kop:** *De grip zit in je sok* · **CTA:** Shop nu · **URL:** landingspagina gripsokken-rugby met `?ad=` en UTM uit het ROAS-plan.
- **Naam:** `c9_slideshow-rugby`. Advantage+ creative-verbeteringen uit (anders maakt Meta zelf een andere montage).
- Actie "Verdubbel je order (x2)" alleen noemen als die op de dag van livegang nog loopt [CHECK].

## Hoe we weten of het werkt

- **Hook-rate** (3 s weergaven / vertoningen) en **gemiddelde kijkduur** ten opzichte van 7 s; doel: meer dan de helft kijkt tot het antwoord (beeld 6).
- **Link-CTR** (doel 2,5% uit het ROAS-plan), **CPC**, **winkelwagens**; na 7 dagen vergelijken met C8 in dezelfde set.
- Haakt men af vóór beeld 6: vraag sterker maken of antwoord eerder; wint hij: voetbalversie ("WAAROM SCHUIFT HIJ NIET?").

## Stappen en wie

1. **Lars:** akkoord op de fotobrief, of aanpassen.
2. **Design Agent:** zoekt per beeld 2 tot 3 kandidaten in de catalogus, één contactvel.
3. **Lars:** kiest.
4. **Ads Agent:** bevestigt tekst; prijzen tegen het feitenbestand.
5. **Design Agent:** bewerkt de foto's (uitsnede 9:16 en 4:5, grading, voet steeds op dezelfde plek), bouwt de montage op de beat, kiest rechtenvrije muziek; zelfcontrole met de [[Creatieve loop]] en het vangnet (claim, safe zones, leesbaar op klein scherm, HÏ Grip met trema).
6. **Lars:** eindoordeel en online zetten. Niets wordt door een agent gepubliceerd.

## Niet gecontroleerd

- Of er genoeg scherpe actiefoto's zijn voor vier snelle cuts met de voet op dezelfde plek (de catalogus noemt sterke flitsfoto's, maar per kandidaat op 100% bekijken).
- Toestemming van de RC Eemland-spelers voor betaald gebruik van hun beeld: nodig vóór livegang [CHECK Social].
- Welke rechtenvrije muziek een drop rond seconde 4 heeft.

> Map: [[07 Design Agent — Index]]
