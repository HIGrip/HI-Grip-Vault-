---
type: plan
gebied: design-agent
status: voorstel v3 (wacht op akkoord Lars op de fotobrief)
bijgewerkt: 2026-11-30
---

# Plan: carrousel-ad rugby "Waarom glijdt hij niet weg?"

Een carrousel in Meta: losse kaarten waar je doorheen swipet. Echte foto's, geen video. Past in het [[2026-11-29-meta-roas-3-plan|Meta ROAS 3-plan]] als uitwerking van C8 (carrousel) en als vervanger voor C1/C5 als de video-opnames niet op tijd klaar zijn. Rugby eerst omdat de RC Eemland-foto's al in de catalogus staan (`Ads-Workflow/Foto-catalogus.csv`); daarna voetbal.

**Feedback Lars (30-11):** v1 was te lang en niet boeiend ("waarom zou iemand het einde halen?"). v2 was per ongeluk een video geworden; het moet een carrousel zijn.

## De vier regels

1. **Kaart 1 stelt een vraag, het antwoord komt pas op kaart 4.** Wie de vraag ziet, swipet om het antwoord te vinden.
2. **Elke kaart is één korte zin en één beeld.** Max 4 woorden groot in beeld. Geen uitleg op de kaarten.
3. **Het beeld loopt door over de kaartrand.** De voet of bal van kaart 1 is aan de rechterkant afgesneden en loopt verder op kaart 2 (naadloze carrousel). Een half beeld vraagt om te swipen.
4. **Wie niet swipet, heeft de boodschap toch.** Klein label "3 PAAR €44,95" op kaart 1. Het bewijs (0,60 → 1,17 met bron) staat in de primaire tekst.

## Format

| | Keuze |
|---|---|
| Type | Meta-carrousel, 5 kaarten, vaste volgorde (automatische volgorde uit) |
| Formaat kaart | 4:5 (1080x1350); Meta toont in Stories en Reels dezelfde kaarten |
| Naadloos | kaart 1 en 2 delen één doorlopend beeld; de rest staat los |
| Tekst | Poppins, wit of zwart op effen vlak of donkere foto; CTA als pill met chevron, nooit gevuld met een accentkleur |
| Per kaart in Meta | eigen kop onder de kaart (zie tabel) en dezelfde link |
| Maken | HTML/CSS per kaart, headless Chrome (bestaande Ads-Workflow-tools); het naadloze beeld als één brede uitsnede, daarna in twee geknipt |

## Fotobrief per kaart

Zo moet het beeld eruitzien. **Pas na jouw akkoord ga ik in de catalogus zoeken** en leg ik per kaart 2 tot 3 kandidaten voor ([[Fotokeuze]], route B). Tekst is een voorstel; de Ads Agent bevestigt.

| # | Rol | Wat moet er te zien zijn | Tekst op de kaart | Kop onder de kaart |
|---|---|---|---|---|
| 1 | **De vraag** | Voet vol in de afzet op het veld, dichtbij, flits, donker gras. De voet loopt over de rechterrand door naar kaart 2. Liggende foto nodig (breed genoeg voor twee kaarten) | WAAROM GLIJDT HIJ NIET WEG? · klein: 3 PAAR €44,95 | Waarom glijdt hij niet weg? |
| 2 | **Niet de schoen** | Vervolg van het beeld van kaart 1: de schoen in het gras | NIET DE SCHOEN. | Niet de schoen |
| 3 | **Niet het veld** | Ander beeld: sporter in sprint of aanloop op het veld, lucht in beeld, beweging echt | NIET HET VELD. | Niet het veld |
| 4 | **Het antwoord** | Hiel van de grond, gripzool groot en scherp, dramatisch licht. Het sterkste beeld van de reeks | DE SOK. | De grip zit in je sok |
| 5 | **Het aanbod** | Effen zwart of de witte sokken rond de bal; product herkenbaar | 3 PAAR €44,95 · €14,98 PER PAAR · GRATIS VERZENDING · pill "Shop nu" | 3 paar voor €44,95 |

**Voorkeur bij de keuze:** liever geen herkenbaar gezicht en geen merk van een ander groot in beeld (Adidas-schoenen, RAM-bal); niet verboden, wel melden. Bij kaart 2 is een schoen nodig: liefst een zonder groot zichtbaar logo. Alleen echte rugbyfoto's; geen AI-beelden.

## Advertentie in Meta (voorstel, Ads Agent beslist)

- **Primaire tekst:** *Waarom glijdt zijn voet niet weg in zijn schoen? Swipe. Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17, 95% meer grip (Apps et al. 2022, Journal of Sports Sciences). 3 paar PERFORMANCE GRIP SOCKS 2.0 voor €44,95. Gratis verzending.*
- **CTA:** Shop nu · **URL:** landingspagina gripsokken-rugby met `?ad=` en UTM uit het ROAS-plan, op alle kaarten dezelfde.
- **Naam:** `c8_carrousel-rugby`. Automatisch de best presterende kaart vooraan zetten: **uit** (anders verdwijnt de vraag van kaart 1). Advantage+ creative-verbeteringen uit.
- Actie "Verdubbel je order (x2)" alleen noemen als die op de dag van livegang nog loopt [CHECK].

## Hoe we weten of het werkt

- **Link-CTR** (doel 2,5% uit het ROAS-plan), **CPC** en **winkelwagens**, na 7 dagen naast de statics in dezelfde set.
- **Klikken per kaart** (Meta toont dit per kaart): halen mensen kaart 4? Klikt bijna niemand na kaart 2, dan is de vraag te zwak of de reeks te lang (terug naar 4 kaarten).
- Wint hij: voetbalversie ("WAAROM SCHUIFT HIJ NIET?").

## Stappen en wie

1. **Lars:** akkoord op de fotobrief, of aanpassen.
2. **Design Agent:** zoekt per kaart 2 tot 3 kandidaten in de catalogus, één contactvel.
3. **Lars:** kiest.
4. **Ads Agent:** bevestigt tekst en koppen; prijzen tegen het feitenbestand.
5. **Design Agent:** bewerkt de foto's (uitsnede 4:5, naadloze overgang kaart 1 en 2, grading) en bouwt de kaarten; zelfcontrole met de [[Creatieve loop]] en het vangnet (claim, leesbaar op klein scherm, HÏ Grip met trema).
6. **Lars:** eindoordeel en online zetten. Niets wordt door een agent gepubliceerd.

## Niet gecontroleerd

- Of er een liggende flitsfoto is die breed genoeg is voor kaart 1 en 2 samen (per kandidaat op 100% bekijken).
- Toestemming van de RC Eemland-spelers voor betaald gebruik van hun beeld: nodig vóór livegang [CHECK Social].

> Map: [[07 Design Agent — Index]]
