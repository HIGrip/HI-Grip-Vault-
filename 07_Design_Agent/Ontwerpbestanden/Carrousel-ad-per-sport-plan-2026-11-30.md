---
type: plan
gebied: design-agent
status: voorstel v5 (wacht op akkoord Lars op de fotobrief)
bijgewerkt: 2026-11-30
---

# Plan: één carrousel-ad per sport

Per kernsport een eigen productcarrousel: elke kaart gaat over die ene sport. Gebaseerd op [[2026-11-30-bewezen-carrousel-slideshow-ads|het onderzoek naar bewezen carrousels]] (productcarrousels in één sjabloon, prijs op elke kaart, eigen link) en hoort bij het [[2026-11-29-meta-roas-3-plan|Meta ROAS 3-plan]] (uitwerking van C8).

**Besluit Lars (30-11):** één carrousel per sport, niet één carrousel met alle sporten. Reden: wie in een gemengde carrousel doorswipet, ziet daarna kaarten van andere sporten en haakt af omdat ze niet meer relevant zijn. In een sportcarrousel is elke volgende kaart weer voor hem.

**Eerdere versies (niet meer gebruiken):** v1 rustig verhaal van 15 s, v2 per ongeluk video, v3 raadselcarrousel, v4 één kaart per sport in één carrousel.

## De regels

1. **Alles op elke kaart is voor dezelfde sporter.** Zelfde sport, zelfde soort beeld, zelfde sportaccent.
2. **Elke kaart staat op zichzelf**: een eigen reden om te klikken en klein de prijs. Wie na kaart 1 stopt, heeft de boodschap al.
3. **Eén sjabloon** voor alle kaarten en alle sporten; alleen foto, kop en accentkleur wisselen.
4. **Reden vóór prijs** (Ads Bouwboek): eerst de beweging uit die sport, dan het product, dan het aanbod.
5. **Geen sportlabel** (leerregel 2); de foto en de zin laten de sport zien. Wel het accent van die sport als dunne lijn ([[Logo & Kleurenpalet]]).

## Opbouw per carrousel (zelfde voor elke sport)

| # | Rol | Wat moet er te zien zijn | Tekst op de kaart |
|---|---|---|---|
| 1 | **Beweging 1** | De bekendste beweging van die sport in actie, sok goed zichtbaar, voet in de onderste helft, rustig vlak boven | sportkop 1 (zie tabel) · klein: 3 PAAR €44,95 |
| 2 | **Beweging 2** | Een tweede, andere beweging uit dezelfde sport, zelfde kadering | sportkop 2 · klein: 3 PAAR €44,95 |
| 3 | **Het product** | Gripzool groot en scherp, in de setting van die sport (veld, baan, kleedkamer) | DE GRIP ZIT IN JE SOK. · klein: 3 PAAR €44,95 |
| 4 | **Kies je kleur** | Zwart en wit naast elkaar, gedragen in die sport | ZWART OF WIT. · klein: 3 PAAR €44,95 |
| 5 | **Aanbod** | Effen zwart, de sokken klein | 3 PAAR €44,95 · €14,98 PER PAAR · GRATIS VERZENDING · pill "Shop nu" |

Sjabloon: foto vult de kaart · kop boven (Poppins Black Italic, wit) · onderin een dunne lijn in het sportaccent en de prijsregel · logo klein linksboven · CTA als pill met chevron, wit op zwart, nooit gevuld met een accentkleur. Formaat 4:5 (1080x1350).

## Per sport: koppen, beelden en link

Tekst is een voorstel; de Ads Agent bevestigt.

| Sport (accent) | Kaart 1: beweging + kop | Kaart 2: beweging + kop | Link (alle kaarten) | Foto's op de Drive |
|---|---|---|---|---|
| **Rugby** (Tangerine) | afzet of duel, voet vol op de grond · JE SCRUM STAAT. JE VOET OOK. | sprint of aanloop naar de bal · ELKE AFZET TELT. | `/pages/gripsokken-rugby` | 273, gecatalogiseerd |
| **Voetbal** (Volt) | draai met standbeen · JE DRAAIT. JE VOET NIET. | sprint of trap · ELKE SPRINT BEGINT IN JE SCHOEN. | `/pages/gripsokken-voetbal` | 265 |
| **Tennis** (Pumpkin) | zijwaartse stop · ELKE STOP. JE VOET BLIJFT. | split-step of uitval · ELKE SPLIT-STEP. VAST. | `/pages/performance-gripsokken` | 401 |
| **Padel** (Royal Blue) | richtingverandering bij het glas · ELKE DRAAI. JE VOET BLIJFT. | uitval naar de bal · ELKE UITVAL. VAST. | `/pages/performance-gripsokken` | 32 (weinig) |

Alle links met `?ad=` en de UTM uit het ROAS-plan.

**Volgorde voorstel:** eerst rugby en voetbal (eigen landingspagina, genoeg foto's), daarna tennis; padel pas als er genoeg goede foto's zijn.

**Fotobrief voor alle kaarten:** echte foto van die sport op de gedeelde Drive, sok goed zichtbaar, voet op ongeveer dezelfde plek op elke kaart (zodat de kaarten bij elkaar horen). Liever geen herkenbaar gezicht en geen merk van een ander groot in beeld; niet verboden, wel melden. Geen AI-beelden. **Pas na jouw akkoord ga ik zoeken** en leg ik per kaart 2 tot 3 kandidaten voor ([[Fotokeuze]], route B).

## Advertentie in Meta (voorstel, Ads Agent beslist)

- **Primaire tekst (rugby, de rest volgt hetzelfde patroon):** *Scrum, tackle, sprint: alles begint bij je voet in je schoen. Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17, 95% meer grip (Apps et al. 2022, Journal of Sports Sciences). 3500+ sporters gingen je voor. 3 paar PERFORMANCE GRIP SOCKS 2.0 voor €44,95. Gratis verzending.*
- **Kop onder de kaarten:** *Gripsokken voor rugby* (per sport) · **CTA:** Shop nu.
- **Namen:** `c8_carrousel-rugby`, `c8_carrousel-voetbal`, `c8_carrousel-tennis`, `c8_carrousel-padel`.
- **Doelgroep:** de creative doet de selectie: elke sportcarrousel spreekt alleen die sporter aan. Of ze in één brede set draaien of per sport een eigen set krijgen, beslist de Ads Agent (budget per set is klein).
- **Volgorde kaarten:** vast (opbouw beweging, product, kleur, aanbod). Advantage+ creative-verbeteringen uit.
- Actie "Verdubbel je order (x2)" alleen noemen als die op de dag van livegang nog loopt [CHECK].

## Hoe we weten of het werkt

- **Link-CTR per sportcarrousel** (doel 2,5% uit het ROAS-plan), **CPC**, **winkelwagens**: welke sport reageert het best. Input voor de beachhead-keuze (tennis/padel, voetbal of rugby).
- **Klikken per kaart**: haken mensen af na kaart 2, dan de reeks inkorten tot 3 kaarten (TikTok-playbook: 3 kaarten werken vaak goed).
- Naast een video (C1 of C6) in dezelfde set, niet als vervanger.

## Stappen en wie

1. **Lars:** akkoord op deze opbouw, koppen en fotobrief, of aanpassen.
2. **Design Agent:** zoekt per kaart 2 tot 3 kandidaten (rugby via de catalogus; voetbal, tennis en padel eerst catalogiseren), één contactvel per sport.
3. **Lars:** kiest per kaart.
4. **Ads Agent:** bevestigt koppen en primaire tekst; prijzen tegen het feitenbestand.
5. **Design Agent:** bewerkt de foto's (uitsnede 4:5, voet op dezelfde plek, grading), bouwt de kaarten in één sjabloon; zelfcontrole met de [[Creatieve loop]] en het vangnet (claim, leesbaar op klein scherm, HÏ Grip met trema).
6. **Lars:** eindoordeel en online zetten. Niets wordt door een agent gepubliceerd.

## Niet gecontroleerd

- Of er per sport een foto is met zwart en wit samen (kaart 4); anders twee foto's naast elkaar op één kaart.
- Padel: 32 foto's op de Drive, mogelijk te weinig voor 4 kaarten.
- Tennis en padel hebben geen eigen landingspagina.
- Toestemming van de sporters in beeld voor betaald gebruik: nodig vóór livegang [CHECK Social].

> Map: [[07 Design Agent — Index]]
