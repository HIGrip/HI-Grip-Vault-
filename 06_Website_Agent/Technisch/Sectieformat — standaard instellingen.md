---
status: voorstel
datum: 2026-12-04
eigenaar: Website Agent + Design Agent
---

# Sectieformat — standaard instellingen (voorstel)

**Status: voorstel, nog niet vastgesteld.** Geldt alleen voor **nieuwe secties**. De bestaande homepage-secties (`hp-01` t/m `hp-14`) blijven zoals ze zijn (besluit Lars, 4-12-2026).

## Waarom

Bij bijna elke sectie die in Shopify kwam, moest Lars achteraf vragen om iets alsnog instelbaar te maken. Dit format bundelt alles wat in eerdere sessies werd gevraagd (oktober t/m december 2026), zodat een nieuwe sectie het **meteen** heeft. Wat Lars letterlijk vroeg, staat onderaan bij [Herkomst](#herkomst).

## Principes

1. **Alles wat je in een standaard Shopify-sectie kunt aanpassen, kan hier ook.** Tekst, tekstgrootte, uitlijning, breedte, H1/H2/H3, kleuren, afbeeldingsgrootte, ruimte. Het is een echte sectie in de thema-editor, geen generator.
2. **Altijd dezelfde panelvolgorde:** Inhoud · Media · Tekst · Knop · Items · Indeling · Achtergrond · Sectie · Animatie. Een paneel dat niet van toepassing is, valt weg.
3. **Mobiel en laptop apart** bij alles wat met maat, positie, uitlijning of uitsnede te maken heeft. Standaard = de ontwerpwaarde.
4. **Elke schuif werkt echt.** Een instelling die niets zichtbaar verandert, is een fout (zie Controle).
5. **Kleuren uit het merkpalet.** Je kiest kleur uit een lijst (wit, zwart, grijs, merkaccenten uit [[Logo & Kleurenpalet]]), niet met een vrije kleurkiezer.
6. **Herhaalbare dingen zijn blokken** (features, kaarten, vragen, foto's, logo's): toevoegen, verwijderen en verslepen.
7. **Standaard ziet het eruit als het goedgekeurde ontwerp.** De atleet of de sok staat in beeld centraal.

## De standaardset

### 1. Media (elke foto of video)

| Instelling | Opties / bereik | Mobiel + laptop apart |
|---|---|---|
| Foto laptop / foto mobiel | mobiel leeg = foto laptop | |
| Alt-tekst | leeg = alt van het bestand | |
| **Grootte afbeelding** (schuif) | 20–100 % van de kolom | ja |
| **Uitlijning afbeelding** | links · midden · rechts | ja |
| **Verhouding** | origineel · 1:1 · 4:5 · 3:4 · 16:9 · 21:9 | ja |
| **Uitsnede** | vullen (bijsnijden) · hele foto, volle breedte | ja |
| **Focuspunt** | 0–100 % horizontaal en verticaal | ja |
| **Fotozijde** (naast de tekst) | links · rechts · boven · onder | ja |
| **Overlap** | hoeveel de tekst of het formulier over de foto valt, 0–200 px | ja |
| **Gloed / verloop over de foto** | geen · zwart · wit; richting onder · boven · overal; sterkte 0–90 % | |
| Hoekafronding | geen · klein · groot | |

Video daarnaast: bestand laptop/mobiel, startbeeld, automatisch afspelen zonder geluid, herhalen, geluidsknop tonen.

### 2. Tekst

| Instelling | Opties / bereik | Mobiel + laptop apart |
|---|---|---|
| Kop, subtekst | richtext waar opmaak nodig is | |
| **Kopniveau** | H1 · H2 · H3 · H4 · H5 · H6 · gewone tekst (één H1 per pagina) | |
| **Kopgrootte, subtekstgrootte** | schuif in px | ja |
| **Tweede deel van de kop in andere kleur** | tekst + kleur uit palet | |
| **Kleur per tekstonderdeel** | kop, subtekst, labels: kleur uit palet | |
| **Tekstuitlijning** | links · midden · rechts | ja |
| **Positie van het tekstblok** | links · midden · rechts. Verschuift het hele blok, niet alleen de regels binnen het blok | ja |
| **Verticale positie op een foto** | boven · midden · onder | ja |
| **Maximale tekstbreedte** | schuif in px of smal · normaal · breed | ja |

### 3. Knop

| Instelling | Opties | Mobiel + laptop apart |
|---|---|---|
| Knop tonen | aan/uit | |
| Knoptekst + link | | |
| **Knopstijl** | zwart op wit · wit op zwart | |
| **Knopuitlijning** | links · midden · rechts | ja |
| **Knopgrootte** | normaal · groot | |
| Volle breedte op mobiel | aan/uit | |
| Tweede link (tekstlink) | optioneel | |

Vast: pill met chevron, nooit gevuld met een accentkleur. Hover volgt automatisch uit de stijl.

### 4. Items (features, punten, kaarten, logo's)

| Instelling | Opties / bereik | Mobiel + laptop apart |
|---|---|---|
| **Items als blokken** | toevoegen, verwijderen, verslepen | |
| **Naast elkaar of onder elkaar** | naast elkaar · onder elkaar · swipe-carrousel | ja |
| **Aantal per rij** | 1–6 | ja |
| **Uitlijning items** | links · midden · rechts | ja |
| **Labelgrootte en tekstgrootte items** | schuif in px | ja |
| **Scheidingslijn tussen items** | geen · lijn (`\|`) in wit of zwart | |
| **Achtergrond item** | geen · wit · zwart · grijs | |
| **Icoon per item** | keuze uit de vaste iconenset ([[Iconografie]]) | |
| Logo's (logostrook) | in kleur of grijs, logohoogte | ja |

### 5. Indeling en ruimte

| Instelling | Opties / bereik | Mobiel + laptop apart |
|---|---|---|
| **Ruimte tussen de onderdelen** | kop ↔ tekst, tekst ↔ items, items ↔ knop, slotregel ↔ items: elk een eigen schuif in px | ja |
| Ruimte tussen items | schuif in px | ja |
| **Hoogte sectie** | automatisch · halve scherm · volledig scherm · eigen px | ja |

### 6. Achtergrond

| Instelling | Opties |
|---|---|
| Achtergrondkleur | uit merkpalet |
| Achtergrondfoto | optioneel, met focuspunt en gloed zoals bij Media |
| Driehoekpatroon (merkmotief) | aan/uit, zichtbaarheid 0–100 % |
| Lichtvlek | aan/uit, kleur uit palet, sterkte |

### 7. Sectie (altijd)

| Instelling | Opties / bereik | Mobiel + laptop apart |
|---|---|---|
| **Breedte** | smal · pagina · volledige breedte | |
| Ruimte boven / onder | schuif in px | ja |
| Tonen op | overal · alleen mobiel · alleen laptop | |
| Anker-ID | voor links als `#teamorder` | |

### 8. Animatie

Aan/uit per sectie, en per effect (inschuiven, zoom, Ken Burns). Volgt altijd de apparaatinstelling "beperk beweging".

## Bewust niet instelbaar

- **Font**: altijd Poppins.
- **Vrije kleurkiezer**: alleen kleuren uit het merkpalet. Trustpilot-groen alleen in review-sterren.
- **Knopvorm en knopkleuren buiten zwart/wit.**

Een uitzondering mag, maar alleen met reden in de oplevering.

## Afspraken bij het bouwen

1. **Werkthema, nooit live.** Thema-ID uit [[Technische Procedures]]; altijd eerst `shopify theme list`.
2. **Bestaande pagina aanpassen, geen nieuwe pagina maken**, tenzij er om een nieuwe pagina is gevraagd.
3. **Elke sectie staat onder "Sectie toevoegen"** (met preset), zodat hij op elke pagina te gebruiken is.
4. **Vertaling werkt.** Alle teksten zijn sectie-instellingen of blokken, zodat ze in Translate & Adapt verschijnen en `/en` geen Nederlandse tekst toont. Labels voor knoppen en schermlezers staan in `locales/`.
5. **Mobiel eerst.** Geen loze ruimte (bij opsommingen, naast foto's), geen tekst die over elkaar loopt, geen zijwaarts scrollen.

## Controle vóór oplevering

- [ ] Elke instelling op een andere waarde gezet: de sectie verandert zichtbaar, op mobiel én laptop (zoals `test/settings_test.js` bij de homepage).
- [ ] Uitlijning getest voor tekst, tekstblok, knop, afbeelding en items, alle drie de standen.
- [ ] Sectie toegevoegd op een andere pagina via "Sectie toevoegen": werkt zonder aanpassen.
- [ ] `/en`-versie gecontroleerd.
- [ ] Theme Check: geen nieuwe meldingen.
- [ ] Oplevering bevat: previewlink, de panelen van de sectie en eventuele uitzonderingen op dit format.

## Aanvraagformat (wat je de Website Agent geeft)

```
Pagina / sectie:      (bv. homepage, teamorder, nieuwe landingspagina)
Nieuw of aanpassen:   (bestaande pagina aanpassen = standaard)
Doel van de sectie:   (wat moet de bezoeker doen of weten)
Inhoud:               kop, tekst, knop + link
Beeld:                welke foto/video (Drive-map of Shopify Bestanden)
Extra instelbaar:     (bovenop de standaardset, anders leeg)
Deadline:
```

## Herkomst

Uit eerdere sessies, in Lars' eigen woorden (samengevat):

| Datum | Gevraagd | Waar in dit format |
|---|---|---|
| 13-10 | Alles bewerkbaar zoals een gewone Shopify-sectie: tekst, tekstgrootte, uitlijning, breedte, volledige pagina of niet, H1/H2/H3. Engelse vertaling moet werken | Principe 1, Tekst, Sectie, Afspraak 4 |
| 14-10 | Ruimte tussen kop/slotregel en blokjes zelf kunnen aanpassen; de schuifjes deden het niet | Indeling en ruimte, Controle |
| 14-10 | Kleur van knoptekst en hoe tekst gecentreerd staat | Tekst, Knop |
| 14-10 | Volledig bewerkbaar: kleur, tekst, knoppen, uitlijnen, grootte afbeelding. Geen nieuwe pagina, bestaande aanpassen | Media, Afspraak 2 |
| 14-10 | Afbeelding op mobiel niet goed uitgelijnd | Media (uitlijning mobiel) |
| 25-10 | Drie eigenschappen naast elkaar, witte strepen ertussen, witte en zwarte gloed over de afbeelding | Items, Media (gloed) |
| 26-10 | Schuifje voor grootte afbeelding; features niet aan te passen in grootte en uitlijning | Media, Items |
| 26-10 | Niet alleen de tekst uitlijnen, maar het hele blok (waar de tekst begint) | Tekst: positie tekstblok |
| 26-10 | Loze ruimte bij de punten | Afspraak 5 |
| 10-11 | Varianten naast elkaar in plaats van onder elkaar | Items |
| 19-11 | Tekst in het midden; foto volle breedte onbesneden op mobiel; formulier over de foto | Tekst, Media (uitsnede, overlap) |
| 24-11 | Alles nog makkelijk zelf kunnen aanpassen | Principe 1 |
| 27-11 | Geen generator, een echte editor | Principe 1 |
| 30-11 | Rechts te veel ruimte naast de foto; atleet of sok altijd centraal | Media (focuspunt), Principe 7 |

## Te beslissen

- [ ] Akkoord op de standaardset
- [ ] Kleuren alleen uit het merkpalet (geen vrije kleurkiezer)

> Map: [[06 Website Agent — Index]]
