---
id: 2026-11-24-lessen-uit-claude-code-export
titel: "Lessen uit 2 maanden Claude Code-gesprekken voor Denzel en de hoofdagents"
kerntitel: "Claude Code werkte beter door zelf uitvoeren, zelf kijken en kleine scope"
datum: 2026-11-24
bron: los
routine: ""
categorie: Techniek
status: nieuw
prioriteit: P1
samenvatting: "Claude Code werkte beter omdat het in één sessie zelf uitvoerde, het resultaat zelf bekeek (screenshot mobiel en desktop) en eerlijk meldde wat niet getest was; de Hermes-ketens geven wachttijd, koude workers zonder leerregels en self-reports. Denzel werkt vanaf nu met een vaste werklat, een korte route voor uitvoerbare taken en een 5x kleinere routeringsskill."
gerelateerd: [2026-12-02-automatiseringsplan-handwerk]
vervangt: []
bronbestand: "C:\\Users\\lars\\Documents\\Hermes_Export\\00_INDEX.md"
deadline: ""
---
# Lessen uit 2 maanden Claude Code-gesprekken

> Map: [[Waar staat wat]]

## In het kort
Bron: export van 91 Claude Code-sessies (11-10 t/m 24-11-2026, 940 berichten van Lars, ±6.500 toolacties). Claude Code deed het werk vooral zelf: Bash 2.761x, Read 1.225x, browser/Playwright ±1.000x, maar maar 83x een sub-agent en 63x een skill. Het leverde bestanden, screenshots en preview-links en meldde in bijna elk antwoord wat wel en niet gecontroleerd was. De correcties van Lars gaan bijna allemaal over dezelfde vijf dingen: te veel aangepast, eigen stijl verzonnen, niet zelf gekeken, verkeerd thema/pagina, "klaar" gemeld zonder bewijs.

## Kerncijfers
- **91** · sessies geanalyseerd (5 parallelle leesagenten, alleen-lezen)
- **6 KB vs 66 KB** · Denzel-skill in Claude Code vs Hermes (nu teruggebracht naar 13 KB)
- **~70-78k tokens** · per sub-agent bij /denzel in Claude Code (sessie 036), terwijl echte voortgang uit directe uitvoering kwam

## Acties
- [ ] P1 · Besluit: mag Denzel uitvoerbaar werk (fix, push naar werkthema, kleine mailaanpassing) zelf in de hoofdsessie doen met de hoofdagent-skill geladen, zoals Claude Code /website-agent deed? Nu blijft dat bij één kaart voor de hoofdagent.
- [ ] P2 · Besluit: kaartworkers mogen in unattended modus geen scripts/browser draaien en kunnen dus niet zelf een screenshot maken; ruimer zetten (alleen browser/Playwright) of zo laten?
- [x] P2 · Stafchef: leerregels uit de tabel hieronder bij de juiste agent vastleggen.
- [ ] P3 · higrip-vault-skill (24 KB, laadt bij elke taak in alle profielen) op dezelfde manier inkorten.

## Bevindingen

### Waarom Claude Code beter werkte
1. **Eén sessie, live tools, geen overdracht.** /website-agent in Claude Code draaide in hetzelfde gesprek met Shopify CLI, Playwright en de vault. Hermes stuurt naar een koude worker in een ander profiel, die Lars' correcties uit het gesprek niet kent.
2. **Zelf kijken.** Screenshots op 390 en 1280-1366 px, push-output lezen, preview-URL openen. Doorbraken kwamen telkens nadat Claude zelf ging kijken (Lars: "gebruik de playwright MCP dan kan je dit zelf allemaal zien", sessie 050).
3. **Kleine scope, per opmerking één wijziging,** versienummers op dezelfde link, goede versies bewaard.
4. **Bron eerst:** bestaande mails, goedgekeurde hero, echte shootfoto's. AI-generatie gaf "AI-slop" (086).
5. **Eerlijk opleveren:** resultaat eerst, per opmerking wat er nu staat, gecontroleerd / niet getest, "live niet aangeraakt", één vraag.
6. **Lichte context:** CLAUDE.md 7 KB, denzel-skill 6 KB, plus de skill shopify-design (10x gebruikt), die de Hermes-profielen niet hadden.

### Wat in Hermes slechter ging
- Lange kaartketens (maker → QA → synthese → Stafchef) voor ook kleine taken: wachttijd, crashes, rate limits.
- Workers mogen geen scripts/browser in unattended modus → QA leest HTML in plaats van een render.
- Denzel laadde bij elke taak 66 KB skill + 24 KB vault-skill met veel uitzonderingsregels.
- Leerregels van Lars gingen niet standaard mee in de kaartbriefing.

### Terugkerende correcties → regel
| Lars (sessie) | Regel |
|---|---|
| "NU HEB JE ALLES GECOPIEERD IK ZEI TOCH ALLEEN ACHTERGROND" (078) | Alleen wijzigen wat genoemd is |
| "dit is toch geen HÏ Grip stijl… geen foto verkeerde lettertype" (022/023) | Bouwen op bestaande mails en Brand Core, niets verzinnen |
| "het is niet goed gepushed ik zie het verschil namelijk niet" (017) | Volledige push-output lezen + preview checken vóór "klaar" |
| "de knop en link werken niet… fix het" (019) | Kernfunctie (CTA, merge-tag) testen in de doelomgeving |
| "jij zegt dat het goed is maar volgens shopify niet" (041) | Bewijzen met de eigen tool (Theme Check) |
| "vul het in het bestand in en geen bestand erbij maken" (045) | Bestaand bestand bijwerken |
| "het word alleen maar slechter" (085/088) | Na 2 mislukte rondes terug naar bron en laatst goedgekeurde versie |
| "je hebt zelf de bestanden gemaakt dan kan je ze toch in shopify zetten" (085) | Eerst eigen tools gebruiken, niet terugleggen bij Lars |
| "dit is heel anders dan dat ik zei maak een prompt" (086) | Letterlijk leveren wat gevraagd is |
| "eyebrows weg halen staat het niet in de vault??? nooit meer" (050) | Leerregels expliciet meegeven aan elke maker |
| "heb jij wel goed geteld????" (084, 047, 057) | Per regel tellen, ontdubbelen, aannames benoemen |

## Wat er is aangepast (24-11-2026, door Denzel)
1. Nieuwe skill `higrip-werklat` (scope-lock, bron eerst, zelf verifiëren, live-grens, opleverformaat, wanneer vragen). Geïnstalleerd bij Denzel en de profielen website, design, content, operations en ads.
2. Skill `higrip-denzel` van 66 KB naar 13 KB: bovenaan de werklat en drie routes (zelf / één kaart + snelle QA-check met screenshots / volledige keten alleen voor plannen, live, geld). Alle oude regels staan ongewijzigd in `references/` (kanban-werkwijze, kosten-en-modellen, telegram-cron-data, communicatiestijl, campagne-en-brainstorm). Back-up in de Hermes-scratchmap.
3. Skills `shopify-design` en `email-marketing` (de HÏ Grip-skills die Claude Code het meest gebruikte) toegevoegd aan de profielen website en design.
4. Kaartbriefings krijgen voortaan standaard: exacte scope, theme-ID, goedgekeurde referentie, leerregels van die agent, verificatie-eis en `skills: higrip-werklat`.

Niet gewijzigd: bevoegdheden, modellen, live-grenzen, approvals-instellingen, Brand Core.

## Wat niet lukte
- De export is per beurt ingekort; sommige feedbackrondes zijn niet volledig te zien.
- Dashboard-artifact niet gepubliceerd (kan alleen vanuit Claude Code).
- Nog niet getoetst op een echte taak: het effect blijkt bij de volgende opdrachten.

## Bronnen
- `C:\Users\lars\Documents\Hermes_Export\` (00_INDEX.md, sessies/001-091)
- Claude Code-skills in `C:\Users\lars\.claude\` (denzel, shopify-design, email-marketing, CLAUDE.md)
