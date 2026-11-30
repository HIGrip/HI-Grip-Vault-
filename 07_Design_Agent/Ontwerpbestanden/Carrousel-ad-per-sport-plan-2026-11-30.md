---
type: plan
gebied: design-agent
status: voorstel v4 (wacht op akkoord Lars op de fotobrief)
bijgewerkt: 2026-11-30
---

# Plan: carrousel-ad per sport

Een productcarrousel in Meta met één kaart per kernsport en een aanbodkaart. Gekozen door Lars (30-11) op basis van [[2026-11-30-bewezen-carrousel-slideshow-ads|het onderzoek naar bewezen carrousels]]: wat aantoonbaar werkt zijn productcarrousels in één sjabloon, met prijs op elke kaart en een eigen link per kaart, geen raadsel- of verhaalcarrousel. Hoort bij het [[2026-11-29-meta-roas-3-plan|Meta ROAS 3-plan]] (uitwerking van C8).

**Eerdere versies (niet meer gebruiken):** v1 rustig verhaal van 15 s (te lang, niet boeiend), v2 per ongeluk video, v3 raadselcarrousel (geen bewijs dat dat werkt).

## Waarom dit werkt (en wat we uit eigen lessen meenemen)

- **Elke kaart staat op zichzelf.** Een voetballer stopt bij de voetbalkaart, een padelspeler bij padel. Niemand hoeft tot het einde te swipen; elke kaart is een eigen reden om te klikken.
- **Eén sjabloon, alleen foto, kop en accentkleur wisselen** (Ello-casestudie: "template consistency").
- **Reden vóór prijs.** Uit het eigen Ads Bouwboek: een kale prijs zonder reden werkt slecht, en de winnaars lijken niet op productinformatie. Daarom staat er per kaart een korte zin over de beweging in die sport, en de prijs klein eronder.
- **Geen sportlabel** (leerregel 2): de foto en de zin laten de sport al zien. Wel de accentkleur van de sport als klein element ([[Logo & Kleurenpalet]]: elke kernsport heeft zijn eigen accent).

## Format

| | Keuze |
|---|---|
| Type | Meta-carrousel, 5 kaarten: 4 sporten + aanbod |
| Formaat kaart | 4:5 (1080x1350) |
| Sjabloon (alle 4 sportkaarten gelijk) | foto vult de kaart · kop boven in een rustig vlak (Poppins Black Italic, wit) · onderin een dunne lijn in het sportaccent en de regel "3 PAAR €44,95" · logo klein linksboven |
| Kleur | wit en zwart dragen de kaart; sportaccent alleen als lijn, nooit als vlak; CTA (kaart 5) als pill met chevron, wit op zwart |
| Link per kaart | eigen sportpagina (zie tabel) |
| Maken | HTML/CSS per kaart, headless Chrome (bestaande Ads-Workflow-tools) |

## Fotobrief en tekst per kaart

Zo moet het beeld eruitzien. **Pas na jouw akkoord ga ik zoeken** en leg ik per kaart 2 tot 3 kandidaten voor ([[Fotokeuze]], route B). Voor alle sportkaarten geldt: echte actiefoto van die sport, sok goed zichtbaar, voet in de onderste helft (overal ongeveer op dezelfde plek, zodat de kaarten bij elkaar horen), rustig vlak boven voor de kop. Tekst is een voorstel; de Ads Agent bevestigt.

| # | Sport (accent) | Wat moet er te zien zijn | Kop op de kaart | Kop onder de kaart (Meta) | Link |
|---|---|---|---|---|---|
| 1 | **Voetbal** (Volt) | Draai of afzet met standbeen, sok en schoen in beeld, gras | JE DRAAIT. JE VOET NIET. | Gripsokken voor voetbal | `/pages/gripsokken-voetbal` |
| 2 | **Rugby** (Tangerine) | Afzet of duel met de voet vol op de grond, sok groot | JE SCRUM STAAT. JE VOET OOK. | Gripsokken voor rugby | `/pages/gripsokken-rugby` |
| 3 | **Tennis** (Pumpkin) | Zijwaartse stop of split-step op de baan, sok zichtbaar | ELKE STOP. JE VOET BLIJFT. | Gripsokken voor tennis | `/pages/performance-gripsokken` |
| 4 | **Padel** (Royal Blue) | Snelle richtingverandering bij het glas, sok zichtbaar | ELKE DRAAI. JE VOET BLIJFT. | Gripsokken voor padel | `/pages/performance-gripsokken` |
| 5 | **Aanbod** | Geen sportfoto: de sokken (zwart en wit) of de gripzool, effen zwart | 3 PAAR €44,95 · €14,98 PER PAAR · GRATIS VERZENDING · pill "Shop nu" | 3 paar voor €44,95 | `/pages/performance-gripsokken` |

Alle links met `?ad=` en de UTM uit het ROAS-plan.

**Voorkeur bij de keuze:** liever geen herkenbaar gezicht en geen merk van een ander groot in beeld; niet verboden, wel melden. Alleen echte foto's van de gedeelde Drive; geen AI-beelden.

## Advertentie in Meta (voorstel, Ads Agent beslist)

- **Primaire tekst:** *Voetbal, rugby, tennis of padel: in elke sport begint je beweging bij je voet in je schoen. Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17, 95% meer grip (Apps et al. 2022, Journal of Sports Sciences). 3500+ sporters gingen je voor. 3 paar PERFORMANCE GRIP SOCKS 2.0 voor €44,95. Gratis verzending.*
- **CTA:** Shop nu · **Naam:** `c8_carrousel-per-sport`.
- **Volgorde:** Meta mag de best presterende kaart vooraan zetten (elke kaart staat op zichzelf); zo zien we ook welke sport het best aanslaat. Advantage+ creative-verbeteringen uit.
- Actie "Verdubbel je order (x2)" alleen noemen als die op de dag van livegang nog loopt [CHECK].

## Hoe we weten of het werkt

- **Klikken per kaart** (Meta toont dit per kaart): welke sport trekt het meest. Dat is meteen input voor de beachhead-keuze (tennis/padel, voetbal of rugby).
- **Link-CTR** (doel 2,5% uit het ROAS-plan), **CPC**, **winkelwagens**; naast een video (C1 of C6) in dezelfde set, niet als vervanger (onderzoek: carrousel plus video wint van elk apart).

## Stappen en wie

1. **Lars:** akkoord op de fotobrief en de koppen, of aanpassen.
2. **Design Agent:** zoekt per sport 2 tot 3 kandidaten op de Drive (rugby via de catalogus; voetbal, tennis en padel nog niet gecatalogiseerd), één contactvel.
3. **Lars:** kiest per kaart.
4. **Ads Agent:** bevestigt koppen en primaire tekst; prijzen tegen het feitenbestand.
5. **Design Agent:** bewerkt de foto's (uitsnede 4:5, voet op dezelfde plek, grading), bouwt de 5 kaarten in één sjabloon; zelfcontrole met de [[Creatieve loop]] en het vangnet (claim, leesbaar op klein scherm, HÏ Grip met trema).
6. **Lars:** eindoordeel en online zetten. Niets wordt door een agent gepubliceerd.

## Niet gecontroleerd

- **Padel heeft weinig foto's** op de Drive (32, tegen 265 tot 401 bij de andere sporten); mogelijk geen sterke actiefoto met zichtbare sok. Dan: padel en tennis samen op één kaart, of padel later.
- Tennis en padel hebben geen eigen landingspagina; ze gaan naar de algemene performance-pagina.
- Toestemming van de sporters in beeld voor betaald gebruik: nodig vóór livegang [CHECK Social].

> Map: [[07 Design Agent — Index]]
