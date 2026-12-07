---
id: 2026-11-30-vault-review-opruimronde
titel: "Vault-opruimronde 30-11-2026: dubbel, tegenspraak, verouderd en onnodig"
kerntitel: "Partnership-resten, 68 MB tool-output en tegenstrijdige feiten maken de vault zwaar"
datum: 2026-11-30
bron: los
routine: ""
categorie: Techniek
status: in-uitvoering
prioriteit: P1
samenvatting: "De vault telt 464 notities (561 .md inclusief .claude) en 7.837 bestanden (685 MB); de grootste winst zit in tool-output uit git halen, de vervallen Partnership Agent overal opruimen, contactgegevens van derden verwijderen en vijf te grote logs splitsen. Er is niets opgeruimd: opruimen gebeurt pas na akkoord van Lars, in kleine commits per soort."
gerelateerd: [2026-11-30-vault-review-opruimronde-bijlage, 2026-12-02-automatiseringsplan-handwerk, 2026-12-03-dashboard-controle-gedaan-verlopen-dubbel]
vervangt: []
bronbestand: ""
deadline: ""
---
# Vault-opruimronde 30-11-2026: dubbel, tegenspraak, verouderd en onnodig

> Map: [[Waar staat wat]]

## In het kort
Volledige ronde over 00 t/m 09, 03_Denzel, `.claude/agents`, `.claude/skills` en de root. 119 bevindingen (tabel in `2026-11-30-vault-review-opruimronde-bijlage`). Per soort (een bevinding kan meer soorten hebben): 1 dubbel 26 · 2 tegenspraak 26 · 3 verouderd 44 · 4 onnodig 20 · 5 structuur 31 · 6 gebroken 20. Automatische scan daarnaast: 55 wezen volgens `vault_nav.py`, 38 notities met computerpaden, 85 notities boven 15 KB, 117 .md zonder frontmatter. Niets verwijderd, verplaatst of samengevoegd; Brand Core en het feitenbestand niet aangeraakt. Wel gewijzigd: `vault_nav.py` zette 2 automatische indexregels bij (Waar staat wat, Design-index) en de kerntitel van `2026-11-30-ad-landingspaginas-ab-test` is ingekort omdat die de build brak.

## Kerncijfers
- **464** · Notities volgens vault_nav.py
- **685 MB** · Bestanden in git (7.837)
- **119** · Bevindingen
- **55** · Wezen volgens vault_nav.py

## Acties
- [x] P1 · Besluit: akkoord op het opruimvoorstel in deze notitie en de bijlage, of per soort aanpassen (besluit Lars 7-12-2026: akkoord op het hele voorstel; uitvoeren volgens de aanbevelingen in de bijlage)
- [x] P1 · Besluit: wat gebeurt met 05_Partnership_Agent (kennismap zonder agent, B2B-submap onder Denzel of archief), inclusief de 3 Partnership-agentbestanden en skill in .claude en stap 2b in het Denzel-weekoverzicht (gedaan 7-12-2026: 05 is kennismap zonder agent, lege databases, oude strategie en script-back-up naar 05/_archief, kapotte links hersteld, stap 2 en 2b uit het Denzel-weekoverzicht, de 3 agentbestanden en de skill partnership-agent naar .claude/_archief met toestemming van Lars)
- [x] P1 · Besluit: output/, graphify-out/ en .playwright-mcp/ uit git en in .gitignore; welke Drive-map voor de eindproducten (gedaan 7-12-2026: output/ en graphify-out/ uit git en in .gitignore, .playwright-mcp/ stond al in .gitignore en niet in git; niets van de schijf verwijderd. De Drive-map voor eindproducten is een apart besluit, zie Open)
- [x] P1 · Contactgegevens van derden (ook van minderjarige spelers) uit Agent Werk & Kwaliteit Overzicht en de twee notities Voorbeelden Gevonden Organisaties halen; alleen organisatienamen en totalen (gedaan 7-12-2026: namen, handles, e-mailadressen, telefoonnummers en straatadressen weg; geen rij gewist)
- [x] P1 · Besluit: Brand Core Performance Grip Socks 2.0 bijwerken (klantenaantal 3000+ naar 3500+ volgens Feiten, verzending en retour als verwijzing, kleur tennis) (gedaan 7-12-2026: 3500+ en verzending en retour als verwijzing naar Feiten; kleur tennis blijft open, Canva beslist)
- [ ] P2 · Besluit: feitenbestand bijwerken (dode paden 05_Research naar 02_Dashboard, verlopen Performance Days-actie per 1-12 weg, wijzigingslog ouder dan 2 weken naar archief)
- [x] P2 · .gitignore: regel 05_Research/_data/agenda.json omzetten naar 02_Dashboard/_data/agenda.json voordat de agenda gekoppeld wordt (AVG)
- [ ] P2 · Besluit: Partnership-verwijzingen bijwerken (CLAUDE.md alleen met akkoord van Lars) in CLAUDE.md, SCHEMA.md, Home.md, Agents Operations Agent, Agents Social Agent, Agents en het dashboard, Toetsregels, Claude Code installeren-prompt en .claude/skills/denzel (deels gedaan 7-12-2026: SCHEMA.md, Agents Operations Agent, Agents Social Agent, Toetsregels, de installatieprompt en Routines/README; Home.md had geen verwijzing; CLAUDE.md met toestemming van Lars. Open: .claude/skills/denzel kan een gedeelde sessie niet bewerken (beschermde map); die routeert nog naar /partnership-agent, dat nu in .claude/_archief staat. Agents en het dashboard bewust niet aangeraakt, want Lars bouwt een nieuw dashboard)
- [x] P2 · Ads-status gelijktrekken in user.md, Agent Hiërarchie, Routeringsgids en 09-index; Agents Ads Agent is leidend
- [ ] P2 · Besluit: grote logs splitsen in actueel plus _archief met behoud van alle rijen (harde grens: nooit een rij uit het kwaliteitslog wissen): Agent Werk & Kwaliteit Overzicht (130 KB), _geheugen/actiecontrole (117 KB), Feedback & Iteratie Log (57 KB), Leerregels per Agent (41 KB), _geheugen/seo en growth-radar
- [ ] P2 · PROCEDURE.md, Waar staat wat, Routines/README, _geheugen/README, Actiecontrole.md en Routine-basisregels gelijktrekken (routinepad, bewaartermijn met vasthouden open P1/P2, backlog 67 KB, Video-ideeën)
- [ ] P2 · Besluit: mag de Stafchef in het dashboard afvinken (Routines/README) of alleen de actiecontrole en een mens (PROCEDURE, CLAUDE.md)
- [ ] P2 · Technische Procedures: tabel gelijk aan de laatste theme list, historie naar _archief; oude thema-ID's elders vervangen door een verwijzing, ook in skill shopify-seo
- [ ] P2 · Klantenaantal 2.000+ en 3000+ vervangen door een verwijzing naar Feiten in Caption Gids, Copy Bank, Testimonials, Homepage Copy, Conversie-checklist, SEO Strategie en werkdossier
- [ ] P2 · Besluit: oude versies en build-output naar Drive (Productpagina-prototype v1.0 t/m v2.7, Landingspaginas-ads v1.2 t/m v1.7, Homepage v1.35, mailscreenshots, renders en _upload, campagnemappen in 04, Early-access in 07), en naar welke map
- [ ] P2 · Design-tegenspraak oplossen: Leerregels-Ads-Design markeren als vervangen door Design DNA, Editing Stijl Gids en Tekst-overlay Gids laten verwijzen naar Logo & Kleurenpalet, Performance Days-uitzondering in Design Elementen archiveren
- [ ] P2 · Besluit: krijgt rugby het rode accent uit het palet, en is het lichte sjabloon royal of het accent van de sport
- [ ] P2 · Besluit: mag 30 dagen retour in ads zolang /policies/refund-policy nog 14 dagen en 25% zegt
- [ ] P3 · Na akkoord archiveren: Denzel aanpassen op info@, Denzel-weekoverzicht origineel tot 2026-09-25, Weekoverzichten/Denzel Weekoverzicht Routine, _geheugen/strategie-maand, Kwaliteitslog Overzicht, Stappenplan Verdere Bouw, lege 05-databases, Zoek Script back-up, dubbel werkdossier, 2026-09-07-compliance-todo, SEO-audits 15 en 16-09, blogplan 2-10, Early-access-E5-kladjes, design-taste-frontend-v1 en content-agent-skill
- [ ] P3 · Computerpaden weghalen in de 38 notities uit de scan
- [ ] P3 · vault_nav.py: onderzoeksnotities in de themamappen van 02_Dashboard niet als wees tellen en de wezenlijst printen
- [ ] P3 · Kapotte wikilinks herstellen of platte tekst maken (Agents Partnership Agent, verwijderde weekoverzichten en audits, Concurrentieanalyse, 03 Website Agent Index)
- [ ] P3 · Nagaan waarom de zondag-opruiming van 29-11 de inboxnotities van 24 en 25-11 en twee xlsx niet sorteerde
- [ ] P3 · CONTROLE.json en UITVOERBAAR.json opschonen: de build meldt 440 en 431 id's van opgeruimde notities (via acties.py, niet met de hand)
- [ ] P3 · Besluit: generieke third-party skills in .claude/skills in de gedeelde vault houden of naar ieders eigen ~/.claude
- [ ] P3 · Besluit: log.md bijhouden of afschaffen, en mogen concept-statussen van agentbestanden, Toetsregels en Routeringsgids op actief

## Bevindingen
### Top 10: de meeste opbrengst
1. **Tool-output uit git (soort 4).** `output/` (64 MB), `graphify-out/` (505 bestanden) en `.playwright-mcp/` (77) staan in git, met contactgegevens van derden. Voorstel: uit git, in `.gitignore`, eindproducten naar Drive. Zekerheid hoog. Let op: uit de historie verdwijnt het daarmee niet.
2. **Partnership Agent vervallen (20-11), maar nog actief in ruim 15 bestanden (soort 3).** Het Denzel-weekoverzicht van 30-11 draaide nog Partnership-zoekacties; CLAUDE.md, SCHEMA.md, Home.md, Agents Operations en Social, Toetsregels, de installatieprompt, 3 agentbestanden en 2 skills in `.claude`, Leerregels en de hele map 05. Voorstel: eerst besluit Lars over map 05, dan in één commit bijwerken. Zekerheid hoog.
3. **Persoonsgegevens van derden (soort 6, AVG).** In `Agent Werk & Kwaliteit Overzicht` (ook minderjarige spelers), de twee notities `Voorbeelden Gevonden Organisaties` en de tool-outputmappen. Voorstel: terugbrengen tot organisatienamen en totalen. Zekerheid hoog.
4. **Te grote logs (soort 5).** Werk & Kwaliteit Overzicht 130 KB (soul en index zeggen 53 KB), `_geheugen/actiecontrole` 117 KB, Feedback log 57 KB, Leerregels 41 KB, `_geheugen/seo` en `growth-radar` 32 KB. Elke run of sessie leest hier delen van. Voorstel: actueel plus `_archief`. Zekerheid hoog.
5. **Klantenaantal spreekt elkaar tegen (soort 2).** Feiten: 3500+ (besluit Lars 11-10). Brand Core `Performance Grip Socks 2.0`: 3000+; Social (Caption Gids, Copy Bank, Testimonials) 3000+; Website (Homepage Copy, Conversie-checklist, SEO Strategie, werkdossier) 2.000+ of 1500+. Winnaar volgens CLAUDE.md: het feitenbestand. Brand Core alleen met akkoord van Lars. Zekerheid hoog.
6. **Thema-ID's (soort 2).** `Technische Procedures` zegt in het blok van 30-11 dat `205415153991` live is en in de tabel `204874187079`. Oude ID's staan ook in 5 andere notities en in skill `shopify-seo`. Winnaar: de live `theme list`. Zekerheid hoog.
7. **Oude verzend- en retourwaarden (soort 2).** SEO-findings 25-09 en het werkdossier noemen 22:00, 25% herbevoorrading en €30; het feitenbestand zegt binnen 1 werkdag, 30 dagen zonder kosten, gratis vanaf €35. Daarnaast staat '30 dagen retour' in ads terwijl `/policies/refund-policy` nog 14 dagen zegt (open vraag). Zekerheid hoog.
8. **Oude versies en build-output in notitiemappen (soort 4), samen ongeveer 400 MB.** Productpagina-prototype v1.0 t/m v2.7 (~85 MB, v2.8 is actueel), Landingspaginas-ads v1.2 t/m v1.7, Homepage v1.35, mailscreenshots en renders (~107 MB), campagnemappen in 04 (~130 MB), 5 Early-access-versies in 07. Voorstel: naar Drive of `_archief`. Zekerheid middel (welke versie definitief is, vraagt bevestiging).
9. **Routines en procedure spreken elkaar tegen (soort 2 en 3).** PROCEDURE.md wijst routine-prompts aan in `01_Agent_Infrastructuur\Routines\` (nu `02_Dashboard/Routines/`) en zegt 'zonder uitzondering' terwijl acties.py open P1/P2 vasthoudt; Routines/README laat de Stafchef afvinken, PROCEDURE en CLAUDE.md niet; `_geheugen/README` zegt 'lees eerst de backlog'; het feitenbestand en `.gitignore` wijzen nog naar `05_Research`. Zekerheid hoog.
10. **Design-regels botsen (soort 1 en 2).** `Leerregels-Ads-Design` keurt halftone af, `Design DNA` (30-11) maakt het de handtekening; `Editing Stijl Gids` en `Tekst-overlay Gids` geven eigen kleuren en Poppins Bold; skills `shopify-design` en `video-productie` bevatten kleuren en wijzen naar een pad dat niet bestaat. Winnaar: Logo & Kleurenpalet en Design DNA; rugby-rood en het lichte sjabloon zijn open vragen. Zekerheid hoog.

### Open vragen voor Lars
1. Map 05_Partnership_Agent: kennismap zonder agent, submap onder Denzel, of archief? Stopt het weekoverzicht met de zoekacties voor Lijn A, Lijn B en influencers?
2. Mogen `output/`, `graphify-out/` en `.playwright-mcp/` uit git, en de oude versies en renders naar Drive? Welke Drive-map?
3. Brand Core: mag `Performance Grip Socks 2.0` naar 3500+ en verzending/retour als verwijzing? Mogen de dode paden en de verlopen actie uit het feitenbestand? Let op: het Canva-merkdocument noemt nog 3000+ (Feiten r.150); jouw besluit van 11-10 (3500+) geldt nu, maar Canva hoort dan ook bijgewerkt te worden.
4. Mag de Stafchef in het dashboard afvinken, of alleen de actiecontrole en een mens?
5. Mag '30 dagen retour' in ads zolang `/policies/refund-policy` nog 14 dagen zegt?
6. Rugby rood accent ja of nee; licht sjabloon royal of sportaccent?
7. Welke thema is live: `205415153991` of `204874187079`? (controle met `theme list`)
8. Generieke third-party skills: gedeelde vault of eigen `~/.claude`? En log.md: bijhouden of afschaffen?

### Werkwijze
`vault_nav.py` gedraaid (464 notities, 55 wezen; de run zette 2 automatische indexregels bij, in `Waar staat wat` en de Design-index). Daarna een eigen alleen-lezen scan (links, Map-regel, frontmatter, grootte, computerpaden, feitpatronen) en zeven alleen-lezen subagents per mapgroep. Steekproeven door Denzel zelf: klantenaantal in Brand Core, thema-ID's in Technische Procedures, grootte van de logs, kleuren in Logo & Kleurenpalet, inboxnotities en `.gitignore`. Correctie op een subagent: de accentkleuren blauw en rood bestaan wel, in `07_Design_Agent/.../Logo & Kleurenpalet`; de skill wijst alleen naar een verkeerd pad. Onderzoeksnotities in 02_Dashboard zijn als historie behandeld en niet als dubbel gemeld.

Onafhankelijke QA door Operations (kanbankaart t_6ebbe5c4, alleen lezen): CORRIGEER, klein. Steekproef 15 bevindingen over alle mappen: 13 OK, 2 gedeeltelijk; rangorde, actieformaat en AVG in orde. Verwerkt: samenvatting noemt nu wat wel gewijzigd is, de Partnership-actie en het splitsen van logs zijn besluiten geworden (logrijen nooit wissen), de Hiërarchie-bevinding is bijgesteld en de Canva-kanttekening bij 3500+ staat bij de open vragen. Niet verwerkt: het opnieuw toetsen van leerregels ouder dan 90 dagen en de kanban-naleving vallen onder de Verbeterlus van Operations, niet onder deze ronde.

## Wat niet lukte
Stap A1 (dashboard naar de vault) en A5 (dashboard publiceren) gebruiken claude.ai-Artifact-tools die alleen in Claude Code bestaan; vanuit Hermes niet gedaan. Niet gecontroleerd: inhoud van binaire bestanden en prototypes, live site en Shopify-thema's, Canva-merkdocument, volledige tekst van alle generieke skills en van de grote logs (gericht gelezen). Twee subagents gebruikten een alleen-lezen terminal- of Python-commando voor bestandsgroottes; er is niets gewijzigd.

## Bronnen
- `CLAUDE.md` (rangorde en mindmapregel), `Home.md`, map-indexen, `00_Brand_Core/Feiten & Actuele Staat.md`, `02_Dashboard/_build/PROCEDURE.md`
- `vault_nav.py`-run 30-11-2026 en scan over `git ls-files`
- Bijlage: `2026-11-30-vault-review-opruimronde-bijlage`

## Aantekeningen
- 7-12-2026, uitvoering P1 (akkoord Lars 7-12). Keuze voor map 05: kennismap zonder agent, de minst ingrijpende optie uit de bijlage. Het Denzel-weekoverzicht doet geen eigen B2B- en eventzoekactie meer (oude stap 2 en 2b), maar signaleert kansen met alleen organisatienaam en sport. Wil Lars de zoekactie terug, dan is dat één alinea in `Routines/Denzel-weekoverzicht.md`. Niet verplaatst: het financieel plan en de upfront-schatting blijven in 05/Strategie tot er een vaste plek is; in 02_Dashboard zouden ze onder de bewaartermijn van de zondag-opruiming vallen. Uit de git-historie verdwijnen output/ en graphify-out/ niet.
