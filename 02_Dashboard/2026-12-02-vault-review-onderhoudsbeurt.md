---
id: 2026-12-02-vault-review-onderhoudsbeurt
titel: "Vault-onderhoudsbeurt 2 december 2026 — wat is gedaan, wat Lars moet beslissen"
kerntitel: "Vault op orde: 16 notities herplaatst, 3 logs gesplitst, links hersteld; 6 besluiten voor Lars"
datum: 2026-12-02
bron: los
routine: ""
categorie: Techniek
status: nieuw
prioriteit: P2
samenvatting: "Operations heeft de vault nagelopen (alle notities in 00 t/m 09 en de root), 16 notities in nieuwe submappen gezet, drie logs letterlijk gesplitst naar _archief en 15 dode links hersteld; vault_nav geeft 0 wijzigingen. Verwijderd is niets door mij, behalve twee verlopen onderzoeksnotities via de weekopruiming (één daarvan is hersteld); de verwijderkandidaten staan hieronder voor Lars."
gerelateerd: []
vervangt: []
bronbestand: ""
deadline: ""
---

# Vault-onderhoudsbeurt 2 december 2026

> Map: [[Waar staat wat]]

## In het kort

Opdracht van Lars (2-12-2026): de vault nalopen, genoeg mapjes?, weer helemaal top. Uitgevoerd door de Operations Agent volgens `vault-herstructurering.md` (Opruimronde, Dashboard opruimen) en het mandaat in `Agents Operations Agent.md` regel 89. Eerst gemeten met een read-only scan (463 notities in 00 t/m 09 en de root, prototype- en themamappen uitgesloten), daarna uitgevoerd in 6 kleine commits, daarna opnieuw gemeten. De navigatie klopte al grotendeels: elke notitie heeft één juiste `> Map:`-regel. De winst zit in indeling van twee volle mappen, drie logs en dode links. Wat niet veilig kon (paden in skills, SOUL-bestanden, Brand Core) staat als voorstel hieronder.

## Kerncijfers

- **0** · `vault_nav.py --dry-run` wijzigingen na afloop · was 5
- **43** · kapotte wikilink-doelen · was 47 (verwijzingen 146 → 128), geen enkel nieuw doel
- **60 → 64** · wezen volgens `vault_nav`; alle 64 zijn bewuste of verwachte gevallen (routine-prompts, `_geheugen`, themamappen in 02, tool-output, CLAUDE.md/AGENTS.md); geen echt wees in 00 en 03 t/m 09 buiten tool-output. De stijging komt door de 2 weekopruiming-verplaatsingen en een herstelde notitie in 09, die geen eigen inkomende link hebben (themamap-notities tellen altijd als wees).
- **23 → 14** · losse notities in `04_Social_Agent/Visuele Productie/` (9 naar `Video-productie/`)
- **12 → 5** · losse notities in de root van `07_Design_Agent/` (7 naar `Merk-en-stijl/` en `Werkwijze/`)
- **31 → 12** · notities in de inbox (root) van `02_Dashboard/` na de weekopruiming
- **78 → 80** · notities groter dan 15 KB. Let op: dit stijgt omdat de drie archiefbestanden zelf groot zijn (27, 18 en 16 KB). De drie logs zijn wel kleiner: Werk & Kwaliteit 133 → 118 KB, Feedback & Iteratie Log 57 → 30 KB, Update Log Website 34 → 16 KB. Het doel "alles onder 15 KB" is dus niet gehaald (zie besluit 3).
- **80 → 80** · notities zonder frontmatter (14 in `_geheugen`, 13 in `09_Ads_Agent/Kennis` (overgenomen skillkopieën), de rest in AB-test-uitvoer van 04); niets aangepast
- **22 → 22** · notities met computerpad; alle 22 zijn bronverwijzingen (`bronbestand:`-regels, `C:\Users\Test`), mediapaden naar `HiGripMedia` of een installatiehandleiding; niet aangepast (zie Bevindingen)
- **0** · lege mappen om te hergebruiken (`find -type d -empty` binnen 00 t/m 09)

## Acties

- [ ] P2 · Besluit: wie levert de voormalige Partnership-bijdrage aan het weekoverzicht? (`Agents Operations Agent.md` regel 79 en 113-114 spreken regel 41 en 68 tegen)
- [ ] P2 · Besluit: verwijderkandidaten uit de lijst hieronder goed- of afkeuren (Lars)
- [ ] P2 · Besluit: moet `2026-10-30-ads-agent-onderzoek` permanent in `09_Ads_Agent/Kennis/` blijven? Negen kerndocumenten verwijzen ernaar en de bewaartermijn had het verwijderd
- [ ] P3 · Besluit: `Leerregels per Agent.md` (47 KB) splitsen per hoofdagent, of laten staan en alleen vervallen regels archiveren
- [ ] P3 · Padverwijzingen in skills, SOUL-bestanden en `.claude/` aanpassen zodat 16 resterende losse notities in 04 en 07 kunnen verhuizen (Hermes-beheer, buiten de vault)
- [ ] P3 · Besluit: submappen `Referenties/` (07) en `Analyses/` (04, KPI's) pas aanmaken zodra er inhoud is (git volgt geen lege mappen)

## Bevindingen

### 1. Navigatie, frontmatter en indexen
- **Gevonden:** 5 bestanden met een achterlopende index of `> Map:`-regel (`02_Dashboard/Waar staat wat`, indexen 04 en 08, Update Log, Vault-controle 2026-12-02). Alle 463 gescande notities hebben precies één `> Map:`-regel, behalve de bewuste uitzonderingen (`Agents <naam>.md` met eigen Brand Core-regel, CLAUDE.md, AGENTS.md, SCHEMA.md, Home.md, log.md).
- **Uitgevoerd:** `vault_nav.py` gedraaid; commit `ca54a5fa`. Daarna na elke verplaatsing opnieuw; laatste dry-run: 0 wijzigingen.
- **Niet gedaan:** 80 notities zonder frontmatter (zie kerncijfers), want dat zijn bewuste bronkopieën of uitvoer; geen voorstel nodig, wel melden.

### 2. Submappen en herplaatsen
- **Gevonden:** `07_Design_Agent/` had 11 losse notities naast 8 mappen; `04_Social_Agent/Visuele Productie/` had 23 losse notities. Geen lege mappen van Lars om te hergebruiken.
- **Uitgevoerd** (commit `8a81f9ea`, `git mv`, `> Map:` blijft de index van het blok, 0 padverwijzingen verbroken buiten de graphify-cache):
  - 04 → `Visuele Productie/Video-productie/`: Brand Sound, Editing Stijl Gids Video, Reel & TikTok Format Gids, Stock Bronnen, Tekst-overlay Gids, Template Overzicht, Video Productie Checklist, Video-agent Nulmeting, Vragenlijst Edit-presets ChatCut.
  - 07 → `Merk-en-stijl/`: Brand Symbolen, Design DNA, Iconografie, Fotografie & Art-Direction. → `Werkwijze/`: Creatieve loop, Regelvoorstel Design DNA, Verbeterplan Design Agent.
- **Bewust laten staan, met reden** (pad staat letterlijk in een skill, SOUL of agentbestand; voorstel P3):
  - 04: Ads Bouwboek (CLAUDE.md en `.claude/agents/content-maker-agent.md`), Boodschappenlijst, Edit-presets, Edittechnieken, Geluidseffecten, Productieproces ChatCut (`.claude/skills/video-productie`), Muziek & Licenties en Recept atleet-welkomstreel (Hermes-profiel `content`), TikTok-referenties e-mail en copy (skill `higrip-copywriting`).
  - 07: Smaakkompas (`higrip-email-design-build`, profiel `design`), Fotokeuze (SOUL design), Logo & Kleurenpalet en Design Elementen (e-mailbriefing, `teken.js` en `orderbevestiging/README`).
  - `09_Ads_Agent/Kennis/` (23 platte bestanden): Hermes-skill `higrip-ads-analyse` en `.claude/agents/ads-agent.md` verwijzen naar de map; niet gesplitst. Mogelijke indeling later: Referentie / Skill / Template.
  - `08_Operations_Agent/` (10 notities in de root) en `01_Agent_Infrastructuur/Mediabibliotheek HiGripMedia.md` (22 verwijzingen, o.a. skill `higrip-vault`): laten staan.
  - `2026-12-04 Reel…`, `2026-12-15 Productexplainer…`, `Explainers voetproblemen`, TikTok-referenties edit: wel zonder skillverwijzing maar alleen één notitie per nieuwe map, dus geen submap aangemaakt (zou een eenzame submap zijn).
- **Voorstel:** Lars koos eerder zelf voor `Referenties/` (07) en `Analyses/` (04); er is nog geen inhoud en git volgt geen lege mappen. Maak ze aan zodra er een eerste notitie is; in 07 is `Inspiratie/` het natuurlijke thuis.

### 3. Grote logs (>15 KB)
- **Gevonden:** `Agent Werk & Kwaliteit Overzicht` 133 KB, `Feedback & Iteratie Log` 57 KB, `Leerregels per Agent` 47 KB, `Update Log` (Website) 34 KB. Daarnaast 74 notities >15 KB die onderzoek, bronkopieën of agentbestanden zijn (o.a. `_geheugen/actiecontrole` 123 KB, ACTIEBACKLOG 67 KB: bewust niet aangeraakt).
- **Uitgevoerd** (commit `5c0d6120`; per bestand bewezen dat alle regels nog ergens staan: 0 ontbrekende regels; elk hoofdbestand heeft nu een verwijzing naar het archief):
  - Werk & Kwaliteit: 28 afgesloten rijen (status ✅ of ⏹, datum vóór 01-11-2026) naar `08_Operations_Agent/_archief/Agent Werk & Kwaliteit Overzicht — archief tot 2026-11-01.md`. Rijen met ⏳, 🔁, 🚩 of open staan nog in het hoofdbestand, ook die van de opgeheven Partnership Agent (13 rijen met ⏳).
  - Feedback & Iteratie Log: 9 secties van 05-10 en ouder naar `_archief/Feedback & Iteratie Log — archief tot 2026-10-06.md`.
  - Update Log Website: 7 secties van 23-10 en ouder naar `06_Website_Agent/Technisch/_archief/Update Log — archief tot 2026-10-26.md`.
- **Niet uitgevoerd, besluit voor Lars:** `Leerregels per Agent.md` is een geldend regelbestand, geen log: een regel archiveren is een besluit van Denzel/Team HÏ Grip. Paden naar dit bestand staan in `CONTROLE.json` en in de skill `higrip-denzel`. Opties: (a) laten staan; (b) per hoofdagent splitsen (Design alleen al 14 KB, Denzel 10 KB) met dit bestand als stub; (c) regels van de opgeheven Partnership Agent (ca. 1 KB) archiveren.
- **Voorstel:** een Stafchef-kaart om `Agent Werk & Kwaliteit Overzicht` rij voor rij te herzien (40 KB-blok "routeringsfout en minimaal adsplan" bevat nog open rijen van 06-11 die waarschijnlijk achterhaald zijn); dat is inhoudelijk en niet mijn oordeel.

### 4. Kapotte wikilinks
- **Gevonden:** 47 kapotte doelen, 146 verwijzingen. Bijna alle wijzen naar onderzoeksnotities die door de bewaartermijn zijn verwijderd (weekoverzichten, audits) en staan in notities die zelf binnenkort verlopen, in Brand Core (niet aangeraakt: `Concurrentieanalyse`, `2026-10-11-concurrentie-seo-per-merk`), in archiefkopieën of in het kwaliteitslog (rijen niet aanpassen). Vier zijn vals alarm door een `\|`-alias in tabellen.
- **Uitgevoerd** (commit `5aa02dcd`): 15 links in 8 bestanden van 01 en 06 omgezet naar platte tekst, waar het doel bewezen niet meer bestaat: `Agents Partnership Agent` (6, opgeheven 20-11), `Week 2026-09-14`, `2026-10-12-blogs-stappenplan` en drie growth-radar-notities.
- **Meting na afloop:** 43 doelen (was 47), 128 verwijzingen (was 146), nieuw: 0. Dat de weekopruiming `2026-10-30-ads-agent-onderzoek` verwijderde gaf even een nieuw doel (11 verwijzingen); zie 8.
- **Voorstel:** de rest verdwijnt vanzelf met de bewaartermijn; Brand Core-links vraagt toestemming van Lars per wijziging.

### 5. Computerpaden
- **Gevonden:** 22 notities met een pad als `C:\Users\…`. Negen buiten 02: `bronbestand:`-regels in 05, 06 en 08 (`C:\Users\Test\…`, herkomst), `Home.md` regel 42 (twee `C:\Users\Test\.claude`-paden), `Claude Code installeren — prompt` (vault-pad), en mediapaden naar `HiGripMedia\_Output` in twee Design-README's. De overige 13 staan in onderzoeksnotities in 02 en verlopen.
- **Uitgevoerd:** niets; het zijn herkomst- of mediapaden (de eerdere schoonmaak van 16-11 liet ze ook staan).
- **Voorstel:** `Home.md` regel 42 omzetten naar een omschrijving zonder pad (Home is geen Brand Core). Alleen na akkoord.

### 6. Resten van de opgeheven Partnership Agent
- **Gevonden:** 19 notities buiten `05_Partnership_Agent/`, 02 en archieven noemen de agent nog (58 vermeldingen). De meeste in `Agent Werk & Kwaliteit Overzicht` (16), `API & Tool Connections` (8), `Agents en het dashboard` (5), `Agents Website Agent`, `Agents Social Agent`, `Agents Operations Agent`, `user.md` (2), `Toetsregels`, `E-mail Lijst Strategie`, `Conversie Optimalisatie Checklist`. Plus de tegenspraak uit `Vault-controle/2026-12-02.md`.
- **Uitgevoerd:** alleen de dode links naar `Agents Partnership Agent` omgezet (zie 4). Geen inhoud aangepast.
- **Besluit voor Lars (niet opgelost):** wie levert voortaan de voormalige Partnership-bijdrage aan het weekoverzicht? `Agents Operations Agent.md` regel 79 en 113-114 noemen nog de Partnership Agent als aanleveraar; regel 41 en 68 zeggen dat die agent is opgeheven. Ik wijs geen eigenaar aan.
- **Voorstel:** een Operations-kaart om de overige vermeldingen één voor één te beoordelen nadat dit besluit er is (instructiebestanden vragen vooraf een goedkeuring van Lars).

### 7. Dubbele inhoud
- **Gevonden:** (a) `07_Design_Agent/Ads-Workflow/Leerregels-Ads-Design.md` en `07_Design_Agent/_archief/Leerregels-Ads-Design (vóór Design DNA).md` zijn inhoudelijk identiek (spaties genegeerd); (b) `08_Operations_Agent/2026-09-07-compliance-todo.md` (36 KB, dashboard-notitie met actie-id's) en `Compliance To-Do Lijst.md` (32 KB) bevatten dezelfde lijst; (c) rond 19 notities noemen `Agents <naam>`-bestanden dezelfde basisregels; niet nagelopen.
- **Uitgevoerd:** niets.
- **Voorstel:** zie verwijderkandidaten; (b) kan niet weg zolang de acties in het dashboard staan (id's in `UITVOERBAAR.json`).

### 8. 02_Dashboard-weekopruiming
- **Uitgevoerd** (commit `19e70ea7`; eerst `acties.py notities --droog`): 19 notities in themamappen gesorteerd (nieuwe map `Dashboard-en-vault/`), 2 verlopen notities verwijderd (`2026-10-30-ads-agent-onderzoek`, `2026-10-30-growth-radar-social`), 3 verwijzingen opgeschoond, 4 vastgehouden (open P1/P2). `build_register.py --check`: OK, 129 notities, 40 backlog-items (de waarschuwingen over onbekende id's in de JSON's bestonden al en zijn niet aangeraakt).
- **Herstel:** de verwijderde `ads-agent-onderzoek` is de bron van de vrijgavepoorten van de Ads Agent en wordt genoemd door `Agents Ads Agent`, `Agent Hiërarchie & Structuurschema`, `user.md`, de Ads-index en twee Ads-koppelingsnotities (9 notities). Ik heb hem uit de git-historie teruggezet naar `09_Ads_Agent/Kennis/2026-10-30-ads-agent-onderzoek.md` met `> Map:` naar de Ads-index (geland in obsidian-git-commit `0aa0d7b7`). Zo verdwijnt hij niet bij de volgende opruiming. Besluit voor Lars: laten staan of terug naar `02_Dashboard/Ads/` (dan verwijdert zondag hem weer).
- **Niet gedaan:** `acties.py opruimen` (alleen de notitie-opruiming was gevraagd); stap B van PROCEDURE (dashboard → vault) en publicatie (A5) vragen de claude.ai-Artifact en zijn niet beschikbaar in deze run.

### 9. Tool-output in git en `.gitignore`
- **Gevonden:** `output/` (293 bestanden, 62 MB) en `graphify-out/` (505 bestanden, 4,8 MB) staan getrackt in de root; ook `HI-Grip-Assenstelsel.pptx` en `HI-Grip-Hypotheses.pptx`. `.playwright-mcp/` is al genegeerd. `.gitignore` bevatte nog `05_Research/_data/agenda.json`, terwijl `02_Dashboard/_data/agenda.json` getrackt wordt (AVG: agenda-titels kunnen klantnamen bevatten).
- **Uitgevoerd** (commit `19e70ea7`): de oude mapnaam in `.gitignore` bijgewerkt naar `02_Dashboard/_data/agenda.json`. Dit werkt pas voor nieuwe bestanden; het bestand blijft getrackt zolang het niet uit de index is gehaald.
- **Voorstel/besluit:** zie verwijderkandidaten 1 tot 3.

### 10. Lege of bijna lege notities
- **Gevonden:** drie notities onder 400 bytes: `02_Dashboard/_geheugen/productradar.md`, `_geheugen/strategie-maand.md` (anti-herhalingsgeheugen: laten staan) en `05_Partnership_Agent/B2B_Samenwerkingen/Lijn B - Samenwerkingen/Actieve Samenwerkingen (Events).md`.
- **Voorstel:** alleen de laatste is een kandidaat (zie lijst).

## Verwijderkandidaten (niets is verwijderd; Lars keurt goed of af)

| # | Wat | Reden | Risico of voorwaarde |
|---|---|---|---|
| 1 | `output/` (293 bestanden, 62 MB) en `graphify-out/` (505 bestanden, 4,8 MB) uit git halen (`git rm --cached`, in `.gitignore`) | Tool-output, geen vaultinhoud; maakt de repo zwaar en vervuilt zoekresultaten en padchecks | `output/` bevat o.a. `build_survey*.py` en `survey-codegenerator/`; eerst kiezen wat naar Drive of een domeinmap moet |
| 2 | `02_Dashboard/_data/agenda.json` uit de git-index halen (`git rm --cached`) | `.gitignore` bedoelt dit bestand uit te sluiten wegens AVG (klantnamen in agenda-titels) | Het dashboard leest het lokaal; de routine schrijft het opnieuw |
| 3 | `HI-Grip-Assenstelsel.pptx` en `HI-Grip-Hypotheses.pptx` (vault-root) naar een domeinmap of Drive | Binaire bestanden in de root; geen notitie | Eerst vragen waar ze gebruikt worden |
| 4 | `07_Design_Agent/_archief/Leerregels-Ads-Design (vóór Design DNA).md` | Inhoudelijk identiek aan `Ads-Workflow/Leerregels-Ads-Design.md`; een archiefkopie zonder verschil is overbodig | Controleer of de levende versie bewust ongewijzigd is gebleven |
| 5 | `08_Operations_Agent/2026-09-07-compliance-todo.md` of `Compliance To-Do Lijst.md` | Twee kopieën van dezelfde 32 tot 36 KB lijst | Niet verwijderen zolang de acties in het dashboard staan; eerst één bron kiezen |
| 6 | `05_Partnership_Agent/B2B_Samenwerkingen/Lijn B - Samenwerkingen/Actieve Samenwerkingen (Events).md` (388 bytes) | Vrijwel leeg en hoort bij de opgeheven agent | Eerst kijken of het blok 05 als geheel naar `_archief/` moet (27 notities, o.a. Zoek Script 102 KB) |
| 7 | `05_Partnership_Agent/Influencers_Creators/Zoek Script — broncode (back-up).md` (102 KB) | Eerder besloten apart te archiveren; script van opgeheven agent | Controleer of het script elders draait |

## Wat niet lukte of niet is gedaan

- `Leerregels per Agent.md` niet gesplitst (geen log; besluit, zie 3).
- Brand Core, CLAUDE.md, AGENTS.md, SCHEMA.md, de vier JSON's, de zeven dubbele routinenamen en de prototype- en themamappen onder 06 niet aangeraakt of gescand.
- Voorstel voor SCHEMA.md/CLAUDE.md: noem de nieuwe submappen (`Video-productie`, `Merk-en-stijl`, `Werkwijze`, `Dashboard-en-vault`); ik wijzig die bestanden niet.
- Geen onafhankelijke QA gedaan: die volgt via Denzel.

## Bronnen

- Scripts en metingen: scratch-map van het operations-profiel, `scan_vault_onderhoud_2026-12-02.py`, `padrefs_onderhoud_2026-12-02.py`, `verifieer_split_onderhoud_2026-12-02.py` (voor- en nameting in `scan_onderhoud_voor.json` en `scan_onderhoud_na2.json`).
- Commits: `ca54a5fa` (navigatie), `8a81f9ea` (submappen), `5c0d6120` (logs), `5aa02dcd` (links), `19e70ea7` (weekopruiming en .gitignore), `0aa0d7b7` (herstel Ads-onderzoek, door obsidian-git vastgelegd).
- Recept: `vault-herstructurering.md` (Principes, Opruimronde, Dashboard opruimen); `08_Operations_Agent/Vault-controle/2026-12-02.md` (bekende tegenspraak).
