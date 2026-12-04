---
status: vastgesteld
datum: 2026-12-04
eigenaar: Website Agent + Design Agent
---

# Sectieformat — standaard instellingen

**Vastgesteld door Lars op 4-12-2026.** Vaste regel voor de Website Agent en de Design Agent. Geldt alleen voor **nieuwe secties**. De bestaande homepage-secties (`hp-01` t/m `hp-14`) blijven zoals ze zijn (besluit Lars, 4-12-2026).

## Waarom

Bij bijna elke sectie die in Shopify kwam, moest Lars achteraf vragen om iets alsnog instelbaar te maken. Dit format bundelt alles wat in eerdere sessies werd gevraagd (oktober t/m december 2026), zodat een nieuwe sectie het **meteen** heeft. Wat Lars letterlijk vroeg, staat onderaan bij [Herkomst](#herkomst).

## Principes

1. **Alles wat je in een standaard Shopify-sectie kunt aanpassen, kan hier ook.** Tekst, tekstgrootte, uitlijning, breedte, H1/H2/H3, kleuren, afbeeldingsgrootte, ruimte. Het is een echte sectie in de thema-editor, geen generator.
2. **Altijd dezelfde panelvolgorde:** Inhoud · Media · Tekst · Knop · Items · Indeling · Achtergrond · Sectie · Animatie. Een paneel dat niet van toepassing is, valt weg.
3. **Telefoon en laptop volledig los van elkaar.** Elke instelling die het uiterlijk bepaalt, heeft een eigen waarde voor telefoon en voor laptop: grootte, uitlijning, positie, ruimte, kleur, verhouding, focuspunt, aantal per rij, zichtbaarheid. Zo kan de telefoonversie er helemaal anders uitzien dan de laptopversie. Standaard = de ontwerpwaarde per apparaat.
   - In het paneel staan ze als paar: eerst **Telefoon**, dan **Laptop**.
   - Ook inhoud mag per apparaat verschillen: eigen foto, eigen kop en eigen knoptekst voor de telefoon (leeg = dezelfde als laptop).
   - Elk onderdeel (kop, tekst, foto, knop, item) kun je per apparaat tonen of verbergen.
4. **Elke schuif werkt echt.** Een instelling die niets zichtbaar verandert, is een fout (zie Controle).
5. **Kleuren uit het merkpalet.** Je kiest kleur uit een lijst (wit, zwart, grijs, merkaccenten uit [[Logo & Kleurenpalet]]), niet met een vrije kleurkiezer.
6. **Herhaalbare dingen zijn blokken** (features, kaarten, vragen, foto's, logo's): toevoegen, verwijderen en verslepen.
7. **Standaard ziet het eruit als het goedgekeurde ontwerp.** De atleet of de sok staat in beeld centraal.

## De standaardset

Alle instellingen hieronder bestaan **twee keer: voor telefoon en voor laptop**, behalve bestanden, links en alt-teksten.

### 1. Media (elke foto of video)

| Instelling | Opties / bereik |
|---|---|
| Foto laptop / foto telefoon | telefoon leeg = foto laptop |
| Alt-tekst | leeg = alt van het bestand |
| **Grootte afbeelding** (schuif) | 20–100 % van de kolom |
| **Uitlijning afbeelding** | links · midden · rechts |
| **Verhouding** | origineel · 1:1 · 4:5 · 3:4 · 16:9 · 21:9 |
| **Uitsnede** | vullen (bijsnijden) · hele foto, volle breedte |
| **Focuspunt** | 0–100 % horizontaal en verticaal |
| **Fotozijde** (naast de tekst) | links · rechts · boven · onder |
| **Overlap** | hoeveel de tekst of het formulier over de foto valt, 0–200 px |
| **Gloed / verloop over de foto** | geen · zwart · wit; richting onder · boven · overal; sterkte 0–90 % |
| Hoekafronding | geen · klein · groot |

Video daarnaast: bestand laptop/telefoon, startbeeld, automatisch afspelen zonder geluid, herhalen, geluidsknop tonen.

### 2. Tekst

| Instelling | Opties / bereik |
|---|---|
| Kop, subtekst | richtext waar opmaak nodig is; eigen telefoonversie optioneel |
| **Kopniveau** | H1 · H2 · H3 · H4 · H5 · H6 · gewone tekst (één H1 per pagina) |
| **Kopgrootte, subtekstgrootte** | schuif in px |
| **Tweede deel van de kop in andere kleur** | tekst + kleur uit palet |
| **Kleur per tekstonderdeel** | kop, subtekst, labels: kleur uit palet |
| **Tekstuitlijning** | links · midden · rechts |
| **Positie van het tekstblok** | links · midden · rechts. Verschuift het hele blok, niet alleen de regels binnen het blok |
| **Verticale positie op een foto** | boven · midden · onder |
| **Maximale tekstbreedte** | schuif in px of smal · normaal · breed |

### 3. Knop

| Instelling | Opties |
|---|---|
| Knop tonen | aan/uit |
| Knoptekst + link | eigen telefoontekst optioneel |
| **Knopstijl** | zwart op wit · wit op zwart |
| **Knopuitlijning** | links · midden · rechts |
| **Knopgrootte** | normaal · groot |
| Volle breedte | aan/uit (meestal alleen telefoon aan) |
| Tweede link (tekstlink) | optioneel |

Vast: pill met chevron, nooit gevuld met een accentkleur. Hover volgt automatisch uit de stijl.

### 4. Items (features, punten, kaarten, logo's)

| Instelling | Opties / bereik |
|---|---|
| **Items als blokken** | toevoegen, verwijderen, verslepen |
| **Naast elkaar of onder elkaar** | naast elkaar · onder elkaar · swipe-carrousel |
| **Aantal per rij** | 1–6 |
| **Uitlijning items** | links · midden · rechts |
| **Labelgrootte en tekstgrootte items** | schuif in px |
| **Scheidingslijn tussen items** | geen · lijn (`\|`) in wit of zwart |
| **Achtergrond item** | geen · wit · zwart · grijs |
| **Icoon per item** | keuze uit de vaste iconenset ([[Iconografie]]) |
| Logo's (logostrook) | in kleur of grijs, logohoogte |

### 5. Indeling en ruimte

| Instelling | Opties / bereik |
|---|---|
| **Ruimte tussen de onderdelen** | kop ↔ tekst, tekst ↔ items, items ↔ knop, slotregel ↔ items: elk een eigen schuif in px |
| Ruimte tussen items | schuif in px |
| **Hoogte sectie** | automatisch · halve scherm · volledig scherm · eigen px |

### 6. Achtergrond

| Instelling | Opties |
|---|---|
| Achtergrondkleur | uit merkpalet |
| Achtergrondfoto | optioneel, met focuspunt en gloed zoals bij Media |
| Driehoekpatroon (merkmotief) | aan/uit, zichtbaarheid 0–100 % |
| Lichtvlek | aan/uit, kleur uit palet, sterkte |

### 7. Sectie (altijd)

| Instelling | Opties / bereik |
|---|---|
| **Breedte** | smal · pagina · volledige breedte |
| Ruimte boven / onder | schuif in px |
| Tonen op | telefoon aan/uit, laptop aan/uit (sectie en elk onderdeel) |
| Anker-ID | voor links als `#teamorder` |

### 8. Animatie

Aan/uit per sectie en per apparaat, en per effect (inschuiven, zoom, Ken Burns). Volgt altijd de apparaatinstelling "beperk beweging".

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

- [ ] Elke instelling op een andere waarde gezet: de sectie verandert zichtbaar, en een telefooninstelling verandert alleen de telefoon (en andersom) (zoals `test/settings_test.js` bij de homepage).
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
| 4-12 | Verschil tussen laptop en telefoon: per ding helemaal anders kunnen instellen | Principe 3 |

## Besluiten

- 4-12-2026: format vastgesteld, alleen voor nieuwe secties (Lars).
- 4-12-2026: telefoon en laptop per instelling volledig apart in te stellen (Lars).
- Kleuren alleen uit het merkpalet, geen vrije kleurkiezer.

> Map: [[06 Website Agent — Index]]
