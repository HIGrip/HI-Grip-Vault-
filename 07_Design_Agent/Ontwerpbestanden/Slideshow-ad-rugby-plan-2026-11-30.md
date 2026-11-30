---
type: plan
gebied: design-agent
status: voorstel (wacht op akkoord Lars op de fotobrief)
bijgewerkt: 2026-11-30
---

# Plan: slideshow-ad rugby "Van kleedkamer tot afzet"

Een korte video die bestaat uit 6 echte foto's achter elkaar, met muziek en ingebrande tekst. Goedkoper en sneller te maken dan een echte video, maar wel beweging in de feed. Past in het [[2026-11-29-meta-roas-3-plan|Meta ROAS 3-plan]] als extra concept naast C8 (carrousel) en als vervanger voor C1/C5 als de video-opnames niet op tijd klaar zijn.

**Waarom rugby eerst:** de rugbyfoto's van RC Eemland staan al in de catalogus (`Ads-Workflow/Foto-catalogus.csv`) en het materiaal dekt precies dit verhaal: sok aantrekken, gripzool, voeten in actie. Daarna dezelfde opbouw voor voetbal.

## 1. Format

| | Keuze |
|---|---|
| Formaat | 9:16 (Reels en Stories, per klik 30 tot 40% goedkoper dan feed) en 4:5 (feed) |
| Lengte | 12 tot 15 s, 6 slides van ca. 2 s, eindkaart 3 s |
| Overgang | harde cut op de beat, lichte zoom in per slide (Ken Burns); geen nagemaakte blur |
| Tekst | ingebrand, Poppins, wit of zwart op effen vlak; binnen de safe zone (9:16: boven 250 px en onder 340 px vrij) |
| Zonder geluid | moet volledig kloppen; muziek is extra |
| Muziek | alleen rechtenvrij voor advertenties (Meta Sound Collection of gelicenseerd); trending tracks van Spotify mogen **niet** in een betaalde ad |
| Maken | HTML/CSS per slide, headless Chrome naar frames, montage met ffmpeg (bestaande Ads-Workflow-tools) |

## 2. Verhaal en fotobrief per slide

Dit is de fotobrief: zo moet het beeld eruitzien. **Pas na jouw akkoord ga ik in de catalogus zoeken** en leg ik per slide 2 tot 3 kandidaten voor ([[Fotokeuze]], route B). Tekst is een voorstel op basis van goedgekeurde regels uit het ROAS-plan; de Ads Agent bevestigt de tekst.

| # | Tijd | Wat moet er te zien zijn | Tekst in beeld (voorstel) | Tekstruimte |
|---|---|---|---|---|
| 1 | 0 tot 2 s | **Hook.** Voeten in actie op het veld, dichtbij, met flits: afzet of duel, sok en schoen groot, donker gras rondom | JE VOET SCHUIFT. / JE SCRUM OOK. | donker vlak boven |
| 2 | 2 tot 4 s | **Kleedkamer.** Handen trekken de sok aan, frontaal, hele sok in beeld, warm hout op de achtergrond | VOOR JE EERSTE SPRINT. | vloer onder |
| 3 | 4 tot 6 s | **Het verschil.** Achteraanzicht, hiel van de grond, gripzool groot en scherp, dramatisch licht | DE GRIP ZIT IN JE SOK. | donker vlak links of boven |
| 4 | 6 tot 8 s | **Bewijs.** Rustig beeld (sok op de grond of close-up zool), ruimte voor twee getallen | 0,60 → 1,17 + bronregel klein | groot rustig vlak (half beeld) |
| 5 | 8 tot 10 s | **Actie.** Sporter in sprint of aanloop op het veld, lucht in beeld; mag klein, beweging moet echt zijn | WAAR JE VOET BLIJFT, GA JE DOOR. | lucht boven |
| 6 | 10 tot 12 s | **Productbewijs.** Voeten rond de bal, witte sokken met HÏ GRIP-tekst leesbaar | 3500+ SPORTERS GINGEN JE VOOR. | donker gras onder |
| 7 | 12 tot 15 s | **Eindkaart** (geen foto nodig): pack in beeld, effen zwart | 3 PAAR €44,95 · €14,98 PER PAAR · GRATIS VERZENDING · pill-CTA "Shop nu" | n.v.t. |

**Bronregel bij slide 4 (verplicht, letterlijk):** *Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17, 95% meer grip (Apps et al. 2022, Journal of Sports Sciences).* Nooit "HÏ Grip getest".

**Voorkeur bij de keuze:** liever geen herkenbaar gezicht en geen merk van een ander groot in beeld (Adidas-schoenen, RAM-bal); niet verboden, wel melden. Kernsport rugby; geen AI-beelden.

## 3. Advertentie in Meta (voorstel, Ads Agent beslist)

- **Primaire tekst:** *Van de kleedkamer tot je eerste afzet: je voet blijft waar hij hoort. Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17, 95% meer grip (Apps et al. 2022). 3 paar PERFORMANCE GRIP SOCKS 2.0 voor €44,95. Gratis verzending.*
- **Kop:** *Waar je voet blijft, ga je door* · **CTA:** Shop nu · **URL:** landingspagina gripsokken-rugby met `?ad=` en UTM uit het ROAS-plan.
- **Naam:** `c9_slideshow-rugby`. Advantage+ creative-verbeteringen uit (anders maakt Meta zelf een andere slideshow).
- Actie "Verdubbel je order (x2)" staat in het feitenbestand (26-11); alleen noemen als die nog loopt op de dag van livegang [CHECK].

## 4. Hoe we weten of het werkt

- **Hook-rate** (3 s weergaven / vertoningen): doel hoger dan de statics in dezelfde set.
- **Link-CTR** (doel 2,5% uit het ROAS-plan), **CPC**, **winkelwagens**; na 7 dagen vergelijken met C8 (carrousel) in dezelfde set.
- Wint de slideshow: voetbalversie met dezelfde opbouw (nieuwe fotobrief, voetbalfoto's).

## 5. Stappen en wie

1. **Lars:** akkoord op deze fotobrief (sectie 2), of aanpassen.
2. **Design Agent:** zoekt per slide 2 tot 3 kandidaten in de catalogus, legt ze voor op één contactvel.
3. **Lars:** kiest per slide.
4. **Ads Agent:** bevestigt tekst en primaire tekst; prijzen tegen het feitenbestand.
5. **Design Agent:** bewerkt de foto's (uitsnede 9:16 en 4:5, grading), bouwt de slides en de montage, kiest rechtenvrije muziek; zelfcontrole met de [[Creatieve loop]] en het vangnet (claim, safe zones, leesbaar op klein scherm, HÏ Grip met trema).
6. **Lars:** eindoordeel en online zetten. Niets wordt door een agent gepubliceerd.

## Niet gecontroleerd

- Of de foto's in de catalogus scherp genoeg zijn voor 9:16 op volle grootte (wordt per kandidaat op 100% bekeken).
- Toestemming van de RC Eemland-spelers voor betaald gebruik van hun beeld: nodig vóór livegang [CHECK Social].
- Welke muziek uit de Meta Sound Collection bij de merkstijl past.

> Map: [[07 Design Agent — Index]]
