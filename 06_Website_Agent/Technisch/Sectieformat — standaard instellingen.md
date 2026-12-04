---
status: voorstel
datum: 2026-12-04
eigenaar: Website Agent + Design Agent
---

# Sectieformat — standaard instellingen (voorstel)

> Map: [[06 Website Agent — Index]]

**Status: voorstel, nog niet vastgesteld.** Na akkoord van Team HÏ Grip wordt dit de vaste regel voor elke sectie die de Website Agent of Design Agent in Shopify zet.

## Waarom

De homepage-secties (`Homepage-prototype/shopify/specs/sNN.py`) zijn al instelbaar in de thema-editor, maar elke sectie anders:

| Instelling | Nu aanwezig in |
|---|---|
| Kopniveau (h1/h2/h3) | 11 van 14 secties |
| Focuspunt foto | 4 secties (01, 04, 07, 14) |
| Uitlijning tekst (links/midden/rechts) | 2 secties (01, 08) |
| Verhouding foto | 1 sectie (09) |
| Verbergen op mobiel/laptop | 2 secties (01, 13) |
| Kleurkiezers | 228 stuks, vrije kleur overal |
| Knopstijl | 11 instellingen per knop (incl. vrije kleuren en afronding) |

Gevolg: wie een foto wil centreren of groter wil maken, weet niet of het kan, en de vrije kleurkiezers maken het makkelijk om buiten de huisstijl te gaan. Dit format maakt elke sectie voorspelbaar: **zelfde panelen, zelfde volgorde, zelfde namen.**

## Principes

1. **Altijd dezelfde panelvolgorde:** Inhoud · Media · Tekst · Knop · Indeling · Sectie · Animatie. Een paneel dat niet van toepassing is, valt weg.
2. **Mobiel en laptop apart** bij alles wat met maat, positie of uitsnede te maken heeft. Standaard = ontwerpwaarde.
3. **Keuzelijst boven vrije invoer.** Kleuren kies je uit het merkpalet, niet met een kleurkiezer. Zo kan niemand per ongeluk buiten de huisstijl gaan.
4. **Standaard ziet het eruit als het ontwerp.** Een nieuwe sectie toevoegen zonder iets aan te passen geeft het goedgekeurde ontwerp.
5. **Herhaalbare dingen zijn blokken** (kaarten, vragen, foto's, logo's): toevoegen, verwijderen en verslepen in de editor.

## De standaardset

### 1. Media (elke foto of video)

| Instelling | Type | Opties / bereik |
|---|---|---|
| Foto laptop | afbeelding | uit Shopify Bestanden |
| Foto mobiel | afbeelding | optioneel, leeg = foto laptop |
| Alt-tekst | tekst | leeg = alt van het bestand |
| **Grootte** (breedte van de foto) | schuif, mobiel + laptop | 20–100 % van de kolom |
| **Uitlijning foto** | keuze, mobiel + laptop | links · midden · rechts |
| **Verhouding** | keuze, mobiel + laptop | origineel · 1:1 · 4:5 · 3:4 · 16:9 · 21:9 · schermvullend |
| **Uitsnede** | keuze | vullen (bijsnijden) · passend (hele foto zichtbaar) |
| **Focuspunt** | 2 schuiven, mobiel + laptop | 0–100 % horizontaal en verticaal |
| Hoekafronding | keuze | geen · klein · groot |
| Donker verloop over foto | keuze + schuif | geen · onder · boven · overal; sterkte 0–90 % |
| Positie naast tekst | keuze, mobiel + laptop | links · rechts · boven · onder |

Video krijgt daarnaast: bestand laptop/mobiel, startbeeld (poster), automatisch afspelen (altijd zonder geluid), herhalen, geluidsknop tonen.

### 2. Tekst

| Instelling | Type | Opties / bereik |
|---|---|---|
| Kop | tekst | |
| Kopniveau | keuze | h1 · h2 · h3 (maar één h1 per pagina) |
| Kopgrootte | keuze, mobiel + laptop | S · M · L · XL (vaste typografieschaal) |
| Accentwoord in kop | tekst + keuze | welk woord, in welke merkkleur |
| Subtekst | richtext | |
| **Uitlijning tekst** | keuze, mobiel + laptop | links · midden · rechts |
| Maximale tekstbreedte | keuze | smal · normaal · breed |
| Verticale positie (op een foto) | keuze, mobiel + laptop | boven · midden · onder |

### 3. Knop

| Instelling | Type | Opties |
|---|---|---|
| Knop tonen | aan/uit | |
| Knoptekst + link | tekst + link | |
| Knopstijl | keuze | zwart op wit · wit op zwart |
| Volle breedte op mobiel | aan/uit | |
| Tweede link (tekstlink) | tekst + link | optioneel |

De vorm ligt vast: pill met chevron, nooit gevuld met een accentkleur. Hover-kleuren volgen automatisch uit de stijl. Dit vervangt de 11 losse knopinstellingen.

### 4. Indeling (secties met kaarten, raster of lijst)

| Instelling | Type | Opties / bereik |
|---|---|---|
| Kolommen laptop | schuif | 1–6 |
| Kolommen mobiel | keuze | 1 · 2 · swipe-carrousel |
| Tussenruimte | keuze | klein · normaal · groot |
| Volgorde en aantal | blokken | slepen in de editor |

### 5. Sectie (altijd)

| Instelling | Type | Opties / bereik |
|---|---|---|
| Achtergrond | keuze | wit · zwart · lichtgrijs · merkaccent (palet uit [[Logo & Kleurenpalet]]) |
| Tekstkleur | keuze | automatisch (volgt achtergrond) · zwart · wit |
| Breedte inhoud | keuze | volledig · container · smal |
| Ruimte boven / onder | keuze, mobiel + laptop | geen · S · M · L · XL |
| Tonen op | keuze | overal · alleen mobiel · alleen laptop |
| Anker-ID | tekst | voor links als `#teamorder` |

### 6. Animatie

| Instelling | Type |
|---|---|
| Animatie aan/uit | aan/uit (respecteert altijd "beperk beweging" van het apparaat) |
| Soort | keuze uit wat de sectie kan (inschuiven, zoom, Ken Burns) |

## Bewust niet instelbaar

- **Font**: altijd Poppins.
- **Vrije kleuren**: alleen keuze uit het merkpalet. Trustpilot-groen alleen in review-sterren, nooit als keuze.
- **Knopvorm en knopkleuren buiten zwart/wit.**
- **Losse pixelmaten per tekstregel**: grootte gaat via de typografieschaal (S/M/L/XL), zodat alles op de site bij elkaar past.

Uitzondering mag, maar alleen met reden in de oplevering (bijvoorbeeld de tijdlijn van de brandvideo in sectie 06).

## Hoe de agents het in Shopify zetten

1. Bouwen alleen in het werkthema (ID: [[Technische Procedures]]), nooit live; altijd eerst `shopify theme list`.
2. Elke sectie krijgt de standaardset via vaste helpers in `gen.py` (voorstel: `media()`, `text()`, `cta()`, `layout()`, `section_basics()`, `motion()`), zodat elke sectie automatisch dezelfde panelen krijgt.
3. `test/settings_test.js` controleert dat elke instelling de sectie echt verandert, op mobiel en laptop.
4. Oplevering bevat: previewlink, welke panelen de sectie heeft en eventuele uitzonderingen op dit format.

## Aanvraagformat (wat je de Website Agent geeft)

```
Pagina / sectie:      (bv. homepage, teamorder, nieuwe landingspagina)
Nieuw of aanpassen:
Doel van de sectie:   (wat moet de bezoeker doen of weten)
Inhoud:               kop, tekst, knop + link
Beeld:                welke foto/video (Drive-map of Shopify Bestanden)
Moet zelf aan te passen zijn: (extra's bovenop de standaardset, anders leeg)
Deadline:
```

## Te beslissen

- [ ] Akkoord op de standaardset en de vaste panelvolgorde
- [ ] Vrije kleurkiezers vervangen door keuze uit merkpalet (raakt bestaande homepage-secties)
- [ ] Bestaande 14 homepage-secties ombouwen naar dit format, of alleen nieuwe secties
