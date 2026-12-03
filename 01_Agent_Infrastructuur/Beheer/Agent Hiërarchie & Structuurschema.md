---
type: kennis
gebied: agent-infrastructuur
bijgewerkt: 2026-12-03
---

# Agent Hiërarchie & Structuurschema

> Hoe het agent-systeem in elkaar zit: wie onder wie hangt, hoe een agent-bestand is opgebouwd en waar dingen staan. Wie Team HÏ Grip is, wie wat beslist en de basisregels voor iedere agent: [[user]]. Samenwerking met het dashboard: [[Agents en het dashboard]]. Stand 25-10-2026.

**Interactief:** de stamboom staat op https://claude.ai/artifact/CB7kPsG8rXxGKZ2JEUpChf. De vault blijft de bron van waarheid.

## De lagen

```mermaid
flowchart TD
    T["Team HÏ Grip<br/>Lars · Tigo · Timo<br/><i>beslist; zet altijd zelf de laatste stap:<br/>live, publiceren, versturen, geld, contracten</i>"]
    D["Denzel — alleen orchestrator<br/><i>routeert, bewaakt kwaliteit, één aanspreekpunt,<br/>krijgt kopie van elk QA-verdict; geen eigen sub-agents</i>"]
    T --> D

    D --> S["Social Agent"]
    D --> W["Website Agent"]
    D --> DE["Design Agent"]
    D --> O["Operations Agent"]
    D --> A["Ads Agent<br/><i>adviserend, voert nooit zelf uit</i>"]

    S --> S1["Content Strategie & Planning<br/>Caption & Copy<br/>Content Maker<br/>Socials Analyzer<br/>Content-QA"]
    W --> W1["SEO<br/>Website Copy<br/>Conversie & Analyse<br/>E-mail Marketing<br/>Website-QA"]
    DE --> DE1["Visuele uitwerking Social, Website, e-mail, ads<br/>Video-editing (besluit Lars 2-12-2026)<br/>QA: nog voorstel"]
    O --> O1["Stafchef<br/>Vooruitblik-agent"]
    A --> A1["Ads-analyse<br/>Ads-QA<br/><i>geen Ads-creator</i>"]

    classDef team fill:#2a2a2a,stroke:#B8B8B8,color:#e0e0e0
    classDef denzel fill:#2a2418,stroke:#C9A040,color:#e0e0e0
    classDef social fill:#2a1f24,stroke:#C46A88,color:#e0e0e0
    classDef website fill:#1c222c,stroke:#5F86C4,color:#e0e0e0
    classDef design fill:#221e2a,stroke:#8A70B8,color:#e0e0e0
    classDef ops fill:#2a221a,stroke:#C7834A,color:#e0e0e0
    classDef ads fill:#2a1c1d,stroke:#B85A60,color:#e0e0e0
    class T team
    class D denzel
    class S,S1 social
    class W,W1 website
    class DE,DE1 design
    class O,O1 ops
    class A,A1 ads
```

Kleuren in het schema = de agentkleuren uit de bestandenlijst en de grafiek. Details per agent: het `Agents`-bestand van die agent.

Met het Ads-besluit van Lars (30-10-2026, `t_f53d0c76`) bevat de structuur Denzel plus zes hoofdagents. Sub-agents werken binnen hun hoofdagent. De onderstaande historische groepschatlimiet van zes deelnemers botst hiermee: technische aansluiting van Ads is niet ingericht en vraagt een besluit, niet stilzwijgend een ruimere limiet.

## Ads Agent: vastgesteld mandaat, runtime nog niet ingericht

**Harde grens vóór implementatiehulp:** uitsluitend adviserend/read-only. Geen beeld-/videocreatives of kant-en-klare advertenties maken (dat doet de Design Agent, besluit Lars 16-11-2026); advertentietekst (copy, captions, varianten) mag de Ads Agent wel schrijven. Geen Ads-creator. Nooit advertenties/campagnes aanmaken of wijzigen, uploaden, inplannen of publiceren, budget/accountrechten/instellingen aanpassen of andere externe handelingen. Ook een goedgekeurd advies voert altijd een mens uit.

- Hoofdagent: analyse bundelen, verbeter- en optimalisatievoorstellen, Meta Ads-plannen en menselijke implementatie-instructies/checklists. Geen account-/datagebruik, proef, tools of kosten zonder aparte expliciete menselijke vrijgave. Geen nieuwe kanaalkeuze buiten Meta uit dit besluit afleiden.
- **Ads-analyse:** leest alleen vrijgegeven geaggregeerde bronnen; levert definities, berekeningen, beperkingen, hypothesen en meetplan. Geen persoonsgegevens, ontbrekende cijfers invullen, content maken of uitvoering.
- **Ads-QA:** onafhankelijke reviewer, alleen lezen; toetst bron/peildatum, berekeningen, scope, meetvertraging, claims, verboden en menselijke poorten. Levert GOED/CORRIGEER/ESCALEER met bewijs en niet-gecontroleerd. Schrijft/herstelt niets. Verdict naar Ads-hoofdagent, ongewijzigde kopie Denzel en Stafchef. Maximaal twee correctierondes, dan escaleren. GOED verleent geen uitvoerrecht.
- **Meta-QA CORRIGEER-punten (30-10-2026, `t_f336a036`, ronde 1 van max. 2; herkeuring nog open):** (1) *rate-limit*: quota hangen af van account, app en rekenlast, geen universeel quotum; de genoemde 60/9000 punten zijn niet zelf bij de bron nagelopen; (2) *scope*: Social-scope blijft beperkt tot organisch, Ads wijzigt geen landingspagina, tracking of organische strategie; (3) *M5*: deduplicatie via `event_name`/`event_id` staat niet op de genoemde bron, dus onbevestigd tot een juiste bron is aangewezen; (4) *te groot*: de onderzoeksnotitie is 16,4 KB, boven de gewenste 15 KB. Details: [[2026-10-30-ads-agent-onderzoek]].
- Website behoudt tracking/CRO/GA4/Shopify-diagnose; Social organische analyse; Design visueel domein. Ads vraagt alleen analyses via Denzel, geen contentproductie als omweg. Update 16-11-2026 (Lars): Design maakt de advertentiecreatives; een mens zet alleen online.
- Documentroutering: [[Routeringsgids]]. Exact profiel-/skill-/configvoorstel, vrijgavepoorten en testvoorwaarden: [[2026-10-30-ads-agent-onderzoek]]. Nog geen eigen Agents-bestand of Hermes-profiel; daarvoor is een aparte Operations-kaart met pad/doel/index/inhoud vereist. Dit mandaat blijft in deze bestaande structuurbron staan, ook na dashboardopruiming.

## Hoe een agent is vastgelegd

Eén bestand per hoofdagent: `Agents <naam>.md`, in `01_Agent_Infrastructuur/<Agent>/` (Denzel: `03_Denzel/`). Daarin staat alleen hoe de agent werkt:

1. **Hoofdagent:** rol, wat wel en niet, autonomie (zelf doen, voorstellen, altijd overleg), harde grenzen, escalatie, samenwerking.
2. **Sub-agents:** per sub-agent korte regels (taak, input, output, grens).
3. **QA:** de toetslijst van de eigen QA-agent (gedeelde regels: [[Toetsregels]]).
4. **Overdracht:** welke mappen de agent leest en schrijft.

Wat niet in een Agents-bestand staat, staat één keer elders: merkregels en feiten in `00_Brand_Core/`, basisregels en beslissers in [[user]], vakkennis in de map van de agent, werklogs en leerregels in `08_Operations_Agent/`. Een Agents-bestand verwijst, het herhaalt niet.

## Hoe verantwoordelijkheid stroomt

- **Delegeren (naar beneden):** een hoofdagent zet een sub-agent in zodra een taak binnen diens specialisme valt.
- **Escaleren (naar boven):** een sub-agent escaleert via zijn hoofdagent, nooit rechtstreeks naar Denzel of Team HÏ Grip. Alles op "Altijd overleg vooraf" gaat via Denzel naar Team HÏ Grip.
- **Tussen hoofdagents (besloten 25-10-2026):** de zes agents (Denzel + vijf hoofdagents) overleggen onderling in een groepschat (maximaal 6 deelnemers). Met Ads (zesde hoofdagent, 30-10-2026) is dat historisch: of Ads in de groepschat komt is een open besluit; tot dan loopt Ads via Denzel en bestanden. Alleen Denzel praat met Team HÏ Grip. Afspraken en overdracht staan altijd ook in een bestand, zodat er een spoor is. De technische inrichting van de groepschat is nog niet vastgelegd.
- **Toetsen:** elke hoofdagent met sub-agents heeft een eigen QA-agent (Ads: Ads-QA, alleen lezen, voorgesteld zoals hierboven beschreven). Het verdict gaat naar die hoofdagent en altijd als kopie naar Denzel. De hoofdagent handelt GOED en CORRIGEER af en mag een verdict niet aanpassen of tegenhouden; Denzel grijpt in bij ESCALEER, een grensschending of een patroon.
- **Administratie:** de Operations Agent, met de Stafchef die briefings schrijft, houdt het kwaliteitslog en de [[Leerregels per Agent]] bij, maakt de weekoverzichten, onderhoudt het dashboard en vinkt in het dashboard af wat met bewijs af is.
- **Wie een taak oppakt:** de taakregel in [[user]] (de eerste die oppakt wordt gekoppeld).

## Wie doet wat in de content-keten

| Stap | Wie |
|---|---|
| Idee bedenken en in Buffer zetten, met pillar-tag en globale beschrijving | Content Strategie & Planning Agent |
| Kiezen welk idee wordt uitgevoerd | Team HÏ Grip, in Buffer |
| Productieplanning: wanneer filmen, monteren en af | Content Strategie & Planning Agent |
| Productielijst, edit-instructies, montage, sound en cover | Design Agent (video-editing, besluit Lars 2-12-2026) |
| Visuele uitwerking van het idee (gevoel en uitstraling) | Design Agent (nieuw, nog uit te werken) |
| Filmen | Team HÏ Grip |
| Foto's bewerken, cover en AI-beeld maken | Content Maker |
| Caption, CTA en hashtags | Caption & Copy Agent |
| Toetsen | Content-QA, verdict naar de Social Agent, kopie naar Denzel |
| Plaatsen | Altijd een mens |
| Bereik, volgers en klikken meten en advies geven | Socials Analyzer, via de Social Agent |

## Waar draaien de agents

Alle agents worden gebouwd in **Hermes** (besloten 12-10-2026). Een paar agents roepen Claude aan om iets echt te bouwen, zoals een websitesectie. Schrijfwerk (captions, sitecopy, mails) doet Team HÏ Grip waarschijnlijk via de chat met Claude; dat is nog niet definitief. De `Agents <naam>.md`-bestanden zijn de bron en tegelijk de back-up voor Hermes; Claude kan ze ook lezen. De Claude Code-laag staat in de setup-repo `HIGrip/HI-Grip-claude-setup`; een `agents/*.md` daar verwijst alleen naar het bestand in de vault.

## Een nieuwe agent toevoegen

1. Voorstel aan Lars en Timo (zij beslissen over de AI-structuur).
2. Maak `Agents <naam>.md` volgens het model hierboven in `01_Agent_Infrastructuur/<Agent>/`. Mapnaam en bestandsnaam met hoofdletters exact gelijk aan de naam, want cloudsessies zijn hoofdlettergevoelig.
3. Voeg de agent toe aan dit schema en aan [[user]] (sectie De agent-structuur).
4. Geef de agent een sectie in [[Leerregels per Agent]].
5. Draai `01_Agent_Infrastructuur/Beheer/vault_nav.py` zodat de indexen kloppen.

## Gerelateerde bestanden

[[Opdrachtprotocol]] · [[Goedkeuringsworkflow]] · [[API & Tool Connections]] · [[03 Denzel — Index]]

> Map: [[01 Agent Infrastructuur — Index]]
