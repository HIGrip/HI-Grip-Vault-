---
type: kennis
gebied: agent-infrastructuur
bijgewerkt: 2026-11-30
---

# Feedback & Iteratie Log

> Bevindingen uit het bouwen/gebruiken van sub-agents — vastgelegd per iteratie, zodat de volgende sub-agent niet dezelfde uitzoek-omweg hoeft te maken. Zie [[Stappenplan — Verdere Bouw]] voor de fasering.

---

## 2026-11-30 — De migratie-fix van 16-11 werkte niet: de zondag-opruiming verwijderde alsnog minstens 4 onbeoordeelde P1-besluiten (incl. B2B-outreach, kritiek)

**Wat er gebeurde:** op 16 november is vastgelegd dat de Denzel-weekoverzicht-routine, in stap 6b, elk nog onbeoordeeld besluit dat alleen in een verdwijnende notitie staat, vóór de volgende zondag-opruiming naar `ACTIEBACKLOG.md` migreert. Het weekoverzicht van 23 november paste die regel echter niet toe: het meldde expliciet dat drie P1-besluiten (EK rugby, homepage-herontwerp/"sneller werkthema", content-voorstel 2-11) "al als los punt in de centrale backlog staan", zonder dat te verifiëren. Dat was onjuist. Bij de zondag-opruiming van 29 november zijn minstens de volgende notities verwijderd zonder dat hun besluiten ooit in de backlog zijn beland: `2026-10-11-omzetgroei-koersbepaling` (8 acties, waaronder het **B2B-outreach-besluit**, al sinds 11 oktober "het belangrijkste besluit van de maand"), `2026-10-13-homepage-redesign` en `2026-10-14-homepage-herontwerp-vanaf-leeg-canvas-richting-b-doorgaan` (samen 24 besluitpunten), `2026-10-12-blogs-stappenplan` (26 acties, een al door Lars goedgekeurd plan), `2026-10-12-voordelenpagina-analyse`, `2026-10-11-concurrentie-seo-per-merk`, `2026-10-11-seo-audit-weekdelta`, `2026-10-12-b2b-pagina-inspiratie`, `2026-10-19-productpagina-2-0-inspiratie-en-prototype`, `2026-10-19-seo-conversietest-run-5`, `2026-10-25-ab-test-ads-features-vs-beste`, `2026-10-25-ads-onderzoek-bewezen-grip-sock-ads`, `2026-10-27-ek-rugby-u18-u20-plan`, `2026-10-27-review-rugby-ads-trustpilot`, `2026-10-27-seo-audit-higrip-nl`, `2026-10-28-ga4-seo-conversie-audit-higrip-nl`, `2026-10-29-ads-funnel-en-snelheid-productpagina` en `2026-11-02-weekoverzicht` (het content-voorstel van 2 november, hetzelfde verlies als 5-10 op 16-11, nu een tweede keer). Van de meeste is nu alleen nog de eén-regel-samenvatting bekend die het weekoverzicht van 23-11 er toevallig van gaf; de volledige uitwerking (tientallen besluitpunten) is onherstelbaar.

**Waarom de fix van 16-11 niet werkte:** de "how to apply" van toen zei wát er moest gebeuren, maar niet hoe de routine moet *verifiëren* dat een besluit al ergens anders staat vóór hij concludeert dat migratie niet nodig is. Het weekoverzicht van 23-11 deed een aanname ("staat al in de backlog, gecontroleerd via `acties.py open`") zonder dat die aanname te herleiden is tot een echte zoekactie op de exacte tekst van de drie besluiten. Een correcte toepassing van de regel vereist een expliciete `grep`/zoekactie op kernwoorden uit elk besluit in `ACTIEBACKLOG.md` én `AFGEROND.md`, niet een algemene indruk.

**Les:** (1) "ik heb dit al eerder gecontroleerd" is geen vervanging voor een nieuwe, concrete zoekactie — vooral niet bij een onomkeerbare actie (verwijdering). (2) Een vangnet dat afhankelijk is van elke routine die het week na week foutloos opnieuw uitvoert, is structureel fragiel; één gemiste week is al genoeg voor permanent verlies. (3) Dit trof deze keer niet alleen een contentvoorstel (herstelbaar met een nieuw voorstel) maar ook een besluit waarvan de onderliggende analyse (24 besluitpunten, 26 acties, 8-punten-koersbepaling) niet opnieuw te maken is zonder het werk te herhalen.

**How to apply:** (1) bij stap 6b voortaan per besluit een letterlijke zoekactie (`grep -i` op een kenmerkende zinsnede) in `ACTIEBACKLOG.md` en `AFGEROND.md` draaien vóór je concludeert dat migratie niet nodig is — nooit op een eerdere, niet-geverifieerde aanname vertrouwen. (2) Dit logboek beveelt aan dat Lars/Timo (die de automatisering beheren) een structurele oplossing overwegen die niet afhankelijk is van een wekelijkse, foutgevoelige handmatige stap: bijvoorbeeld de bewaartermijn voor weekoverzichten verlengen, of `acties.py opruimen` een notitie met nog open P1/P2-acties laten overslaan (of expliciet laten melden) in plaats van haar zonder voorwaarde te verwijderen. Dit is een voorstel, geen doorgevoerde wijziging — het script zelf is deze run niet aangepast.

---

## 2026-11-23 — GA4-koppeling in de cloudsessie nu 3 weken op rij geblokkeerd (bijgewerkt 30-11)

**Wat er gebeurde:** `python3 02_Dashboard/_tools/google_data.py check` werd op 16-11, 23-11 én opnieuw op 30-11 door een sandbox/privacyregel van de cloudsessie geweigerd (de regel ziet kennelijk iets in het script of de omgeving dat lijkt op een combinatie van het account-e-mailadres met een klant-/organisatie-identiteit, en blokkeert het hele commando preventief). Alle drie keren is de routine correct gestopt zonder cijfers te verzinnen en is uitgeweken naar alleen de Shopify-omzet, zoals de regels voorschrijven. Op 30-11 is bewust niet opnieuw geprobeerd met een andere interpreter of aanroep (de blokkade is inhoudelijk, niet een `python`/`python3.13`-verschil), maar direct als structureel beslispunt in het weekoverzicht gezet.
**Patroon (voor de derde keer):** dit is structureel, geen incident. Zonder GA4 ontbreken sessies, kanalen, landingspagina's en de funnel tot en met `begin_checkout` nu drie weken op rij in het weekoverzicht — precies de cijfers die boven de Shopify-omzet uitleggen *waarom* iets gebeurt (bijv. of het omzetherstel van 23-29 nov samenvalt met een verkeerspiek).
**Les:** bij een herhaalde, identieke toolblokkade (niet een incidentele fout) niet elke week opnieuw proberen en melden als los feit, maar het expliciet als open infrastructuurpunt agenderen bij Lars/Timo (wie de cloudomgeving beheert) in plaats van alleen in het weekoverzicht te laten terugkomen — dit is nu drie keer gebeurd en verdient een eigen `Besluit:`-actie, niet alleen een herhaalde melding. Voorstel voor een volgende sessie: controleer of `google_data.py` een e-mailadres of klantnaam in een URL, header of foutmelding plaatst (zie de sandboxmelding) en vervang dat door een generieke client-aanduiding, of laat de gebruiker zelf de env-var zetten — dat is precies de uitzondering die de sandboxregel toestaat.
**Grenzen:** administratieve vastlegging; geen toegang tot het script zelf om de oorzaak te bevestigen (alleen de foutmelding van de sandbox was zichtbaar), geen sterren, niets afgevinkt.

---

## 2026-11-23 — Lars: publieke mails moeten bij eerste mobiele blik direct duidelijk zijn

**Bron:** feedback Lars via opdracht t_bd241bd7; briefing al op t_cb349417, t_e29877b6 en t_295c8844 (gecontroleerd, niet herhaald). Alle drie v1-mails "rommelig en druk"; herontwerp toegestaan.

**Borging (geen dubbele regel):** nieuwe E24 in [[Leerregels-Email-Design]] (alleen het nieuwe: eerste-blik-toets); één aanscherping bij de bestaande eerste-opzetregel in [[Leerregels per Agent]]. Raakpunten E2, E7, E8, E12, E15 en E21 blijven staan en zijn niet herhaald.

**Grenzen:** geen Brand Core, geen dealgegevens, geen ontwerp; QA-toets is visuele review, geen klanttest.

---

## 2026-11-23 — Performance Days publieke mails v1: onafhankelijke QA CORRIGEER, QA-lessen geborgd

**Bron:** QA-kaart t_31f62b24 (op bouwkaart t_aefc5396), vastlegging t_9b3f54ba. Drie lokale concepten (A, B, C) en zes renders (600 en 390) bewezen door Denzel; alle drie **CORRIGEER**, niet verzendklaar. Correctieketen t_cb349417 → t_e29877b6 → t_295c8844 ingepland.

**Lessen (bestaande regels aangescherpt in [[Leerregels per Agent]], geen nieuwe regels):** (1) alle zichtbare CTA-knoppen toetsen op kleur, ook de tweede; (2) sectieovergangen ontwerpen en toetsen op werkelijke renders (E15); (3) tekst-beeldmatch en impliciete claims verifiëren; (4) vision-only of niet-menselijke randcontrole, E5-vergelijking en mobiele overflow zijn onbewezen, niet gehaald.

**Structureel aandachtspunt:** het README van deze mails verwijst mogelijk naar een lokaal pad; of dit portabel is staat niet vast (basisregel 16 in [[user]]). Inhoud en bestanden laat Operations aan de domeinagenten.

**Grenzen:** administratieve vastlegging; geen eigen oordeel over ontwerp of claims, geen sterren, geen Brand Core, geen externe acties.

---

## 2026-11-23 — Design en Denzel: E5-afwerkingslat geborgd

**Bron en reden:** Lars' feedback via opdracht t_c43dace4, met bronkaart t_aea76b5d en eerdere oogtoets t_a1f10484. De eerste getoonde e-mailopzet moet al een bijna-afgewerkte, complete campagne zijn; E5 is het eindvoorbeeld voor afwerking, niet een vast recept.

**Gerichte aanscherping:** bestaande Design-regel over onvolledige e-mailopleveringen en Denzels algemene oogtoetsregel in [[Leerregels per Agent]] aangevuld; E21 in [[Leerregels-Email-Design]] en de kwaliteitspoort in [[WORKFLOW-Email]] §3 bijgewerkt. Oorspronkelijke aanleiding behouden, geen leerregel vervallen verklaard. Mobiel én desktop vergelijken, grootste verschillen vóór oplevering herstellen en verzend-/testgaten apart melden.

**Controle en grenzen:** administratieve verwerking door Operations, geen eigen visueel oordeel over E5 en geen clienttest. Kwaliteitslog aangevuld in [[Agent Werk & Kwaliteit Overzicht]]; historische rijen intact. Geen sterren gegeven. Geen nieuwe merkregel, sjabloon, campagnewaarden, computerpaden, ontwerp of publicatie. E5-assets staan lokaal; geen Drive-beschikbaarheid geclaimd.

---

## 2026-11-17 — Design en Denzel: herhaalde smaakafkeuring; designrichting gepauzeerd

**Bron:** opdracht t_0f17b9cb, correctie Lars van 17-11-2026; leerregels aangereikt door Denzel. **Feedback:** voetbal-ad ‘Elke afzet telt’ (t_f54a642b) en productad ‘Grip waar het telt’ (t_82471cd6) zijn afgekeurd: ‘echt veel te lelijk en te standaard’, ‘alles voelt zo hard’. Lars verwacht creativiteit binnen de richtlijnen, geen mechanisch visueel recept. **Agents:** Design (ontwerpaanpak) en Denzel (kwaliteitsclaims en opvolging). **Sterren:** niet gegeven; geen cijfer geregistreerd.

**Status:** beide ads NIET klaar/publicatiegeschikt. Eerdere early-accessontwerpen eveneens afgekeurd en gepauzeerd; Lars komt zelf terug met richting. De eerdere registratie ‘herstel lopend’ is historisch, geen opdracht om nu door te gaan. Geen nieuwe ontwerpen of ongevraagde correctieronde; hervatten pas na Lars’ toelichting of expliciete vervolgvraag.

**Leerregels:** vier door Denzel bepaalde punten vastgelegd in [[Leerregels per Agent]]: creatief idee vóór merktoets; geen automatische stapeling van harde verkoopelementen; merktoepassing/rendering is geen bewijs van creatieve kwaliteit; pauze respecteren. Eerste punt samengevoegd met de bestaande Design-regel ‘Een designlat als checklist levert checklist-design op’ van 14-10; oorspronkelijke aanleiding behouden. Pauzeregel staat bij Denzel en geldt tevens voor Design. Geen verbod op losse merkelementen, geen versoepeling van harde merkregels.

**Controle/grenzen:** Operations registreert de aangeleverde feedback, geen eigen inhoudelijk ontwerpoordeel of nieuwe QA. Historische kwaliteitslogrijen behouden; geen basisrichtlijnen, Brand Core, autonomie, tools of modellen gewijzigd; niets verwijderd, afgevinkt of gepubliceerd. Zie [[Agent Werk & Kwaliteit Overzicht]], statusupdate 17-11-2026 over beide ads en de designpauze.

---

## 2026-11-16 — Ads-creatives bij Design, Ads schrijft tekst, mens zet online; Design-QA D1–D12 geldend

**Besluit Lars (16-11-2026, mondeling via Denzel):** (1) de Design Agent maakt de advertentiecreatives (beeld, video, layout, Meta Ads); Rol en Output van Design bevatten nu ads. (2) De Ads Agent schrijft de advertentietekst (copy, captions, varianten) en levert die met een brief aan Design; Ads maakt geen beeld- of videocreatives, er is geen Ads-creator. (3) Een mens van Team HÏ Grip doet alleen de laatste stap: online zetten. Overige Ads-grenzen blijven zoals 06-11 (nooit zelf uitvoeren, klaarzetten alleen na akkoord).
**Tweede besluit Lars (16-11-2026):** Design-QA D1 t/m D12 (sectie 5 van Agents Design Agent) is vastgesteld en geldend; Lars hoeft hierover niets meer te beslissen. Toetser is een onafhankelijk profiel (niet de maker); bij ads gelden aanvullend de meetregels R1–R16 (`07_Design_Agent/Ads-Workflow/`, WORKFLOW §3, `Tools/check.py`) en `Leerregels-Ads-Design.md`; bij D5 een echte review letterlijk met bron, nooit een placeholder. De opdracht om een voorstel op te stellen is daarmee vervallen; er is geen voorstelnotitie gemaakt.
**Reden:** de ketenronde van 09-11 liep vast op de scheiding Ads-plan, Social-tekst en Design-beeld, en op een ontbrekende onafhankelijke Design-QA. Eén eigenaar voor beeld en één voor tekst maakt de keten korter.
**Bronnen (door Denzel aangepast; door mij alleen gecontroleerd, niet hersteld):** Agents Design Agent, Agents Ads Agent, Agent Hiërarchie & Structuurschema, user, Toetsregels, Agents Social Agent, Routeringsgids, 09_Ads_Agent (Profiel, Index, Installatieprompt), Stappenplan — Verdere Bouw, 02_Dashboard/Ads/2026-10-30-ads-agent-onderzoek, hermes-profiel ads (SOUL, skill higrip-ads-analyse), skill higrip-denzel (references/ads-statics-keten). Rapporten van 09-11 en archief zijn historisch en bewust niet aangepast.
**Leerregel:** vastgelegd in [[Leerregels per Agent]] (Voor alle agents): bij een grenswijziging alle kopieën zoeken en gelijktijdig aanpassen.
**Grenzen:** administratieve vastlegging; geen eigen leerregel, geen sterren, niets afgevinkt, niets in 00_Brand_Core gewijzigd.

---

## 2026-11-09 — Ads-keten: v1 afgekeurd door Lars; v2 herstart; vijf leerregelkandidaten

**Feedback Lars (via Denzel, kaart t_dd66a788, 13:02):** de eerste ketenronde was te zwak: Meta Ad Library-research te oppervlakkig; ads hadden bijna geen foto's, stonden niet in Canva en niet in de inspiratiestijl. **Agents:** Social (research), Design (visuals), Design-QA v1 (zelfde profiel). **Sterren:** niet gegeven; geen cijfer geregistreerd.
**Reden (door Denzel aangereikt):** zie kandidaten. **Leerregelkandidaten, Denzel bepaalt, nog NIET vastgelegd in [[Leerregels per Agent]]:** (1) briefing "alleen foto's met bevestigde rechten" terwijl eigen HiGripMedia-foto's vrij zijn voor ads; (2) Design kreeg niet expliciet "maak in Canva" en de Canva-route (higrip-denzel references/canva-ads.md) staat niet in Designs skills; (3) inspiratie was bron maar niet verplicht per ad; (4) v1-QA was dezelfde Design-agent in QA-rol en gaf GOED op "geen actiefoto's/rechten": QA moet doelgeschiktheid toetsen tegen Lars' schema en inspiratie; (5) geen visuele zelfcontrole-lus.
**Herstel:** v2-keten 13:08 tot 14:22 (zie [[2026-11-09-ads-keten-v2-proces-en-log]] en [[Agent Werk & Kwaliteit Overzicht]], sectie Denzel). Alle QA's in v2 gaven CORRIGEER in ronde 1, geen herstelkaart gevonden. Aanvullend punt: teksten-kaart "op basis van goedgekeurd plan" na Ads-QA CORRIGEER, mogelijk tweede keer de Denzel-regel van 6 november.
**Grenzen:** administratieve vastlegging; geen eigen leerregel, geen sterren, niets afgevinkt.

---

## 2026-11-06 — Denzel: doelcorrectie adsbudget op gebruikersfeedback

**Feedback Lars:** budget van het minimale adsplan is te laag voor echt advertenties testen en data opbouwen; vraagt of drie sets met elk vier ads nodig zijn. Dit is een vraag/hypothese, geen goedgekeurde testopzet. **Agent:** Denzel. **Sterren:** niet gegeven.
**Reden, door Denzel erkend:** meetproef aangeboden terwijl de behoefte een betekenisvolle advertentietest was. Bron: opdracht t_bcbbbbd1 en makerbriefing t_a051a04d.
**Vastgelegd bij Denzel in [[Leerregels per Agent]]:** vóór routering meetcontrole, creatieve vergelijking of aankoopvalidatie expliciteren; domeinagent budget laten afleiden uit benodigde waarnemingen; QA-GOED voor documentinhoud bewijst geen geschiktheid voor een anders bedoeld doel. Administratieve vastlegging van de aangereikte leerregels, geen eigen nieuwe regel.
**Herziening op gebruikersfeedback, geen extra correctieronde van de oude bron-QA:** maker t_a051a04d (Ads Agent, bij controle in uitvoering); QA t_b5c3fea6 (wacht via parent-link op maker). Resultaatpad blijft `02_Dashboard/Ads/2026-11-06-meta-plan-minimaal-2-weken.md`. Eerdere herkeuring t_791d91d5 gaf GOED uitsluitend voor documentinhoud van de eerdere meetproef; geen goedkeuring voor het herziene doel en geen budgetvrijgave. Maker en QA zijn afzonderlijke kaarten onder hetzelfde profiel `ads`; onafhankelijkheid niet zelfstandig aangetoond. Nieuwe QA-uitkomst en menselijke vrijgave staan nog open. Zie [[Agent Werk & Kwaliteit Overzicht]], sectie Denzel.
**Grenzen:** geen planinhoud, instructie-/profielbestanden of backlog gewijzigd; niets afgevinkt. Historische registratie hieronder blijft intact.

## 2026-11-16 — Denzel: zelfde "geen vangnet in de backlog"-patroon, nu met echt verlies (content-voorstel 5-10)

**Wat er gebeurde:** op 9 november werd al gesignaleerd dat een deadline-actie uit een weekoverzicht (EK rugby) geen vangnet heeft in de centrale backlog. Deze week bleek diezelfde systeemfout zich te herhalen, maar nu met materieel verlies: het content-voorstel van 5 oktober (5 ideeën) stond alleen als openstaand besluit in de notitie `2026-10-05-weekoverzicht` — die notitie is, bij de bewaartermijn-opruiming (21 dagen voor weekoverzichten), daadwerkelijk verwijderd vóórdat de beoordeling naar `ACTIEBACKLOG.md` werd gemigreerd. Het besluit "content-voorstel week 2026-10-05 beoordelen" is nu nergens meer te vinden: geen notitie, geen backlogpunt, geen `CONTROLE.json`-vermelding. Team HÏ Grip heeft die 5 ideeën nooit beoordeeld en kan dat nu ook niet meer doen.

**Waarom dit opnieuw gebeurde:** de les van 9 november ("How to apply") ging over het *signaleren* van een verstreken deadline, maar loste het onderliggende gat niet op: een besluit dat alleen in een weekoverzicht leeft, overleeft de bewaartermijn-opruiming alleen als het vóór de zondag-cyclus is gemigreerd naar de backlog of een domeinmap (besluit Lars 26-10). Voor de Website-/SEO-gerelateerde P1/P2's gebeurt die migratie al (ze komen terug als consolidatiepunt in `## Acties` van het weekoverzicht zelf, en die regel wordt dan ook los in de backlog teruggevonden — zie bijv. de homepage-herontwerp- en blog-SEO-stappenplan-punten deze week). Voor het content-voorstel is dat nooit gebeurd: de Social Agent-route heeft geen eigen stap die een onbeoordeeld voorstel ouder dan ~3 weken alsnog naar de backlog zet zodra de stapelrem een nieuw voorstel toestaat.

**Les:** "signaleren dat een besluit al weken/weken open staat" is niet voldoende als de drager van dat besluit (de notitie) een bewaartermijn heeft. Elk besluit dat langer dan de kortste bewaartermijn (21 dagen) relevant kan blijven, moet uiterlijk bij het bereiken van die termijn een eigen regel in `ACTIEBACKLOG.md` krijgen — niet pas wanneer het al te laat is.

**How to apply:** de Denzel-weekoverzicht-routine migreert vanaf nu, in stap 6b (Notities die binnenkort verdwijnen), élk nog onbeoordeeld besluit dat alleen in de verdwijnende notitie zelf staat (dus niet al als consolidatiepunt elders) naar een eigen regel in `ACTIEBACKLOG.md`, vóór de eerstvolgende zondag-opruiming — niet alleen de Website-/SEO-type acties zoals nu al gebeurt, maar ook contentvoorstellen en andere hoofdagent-besluiten. Is migreren niet meer mogelijk omdat de notitie al weg is (zoals deze week), dan meldt de routine het verlies expliciet in plaats van het besluit stilzwijgend te laten vallen.

---

## 2026-11-09 — Denzel: tijdsgevoelig P1-besluit (EK rugby) buiten de backlog om weggezakt

**Wat er gebeurde:** het EK rugby U18/U20-plan ([[2026-10-27-ek-rugby-u18-u20-plan]]) kreeg op 2 november een harde deadline van 3 november in het weekoverzicht ("zonder besluit deze week is de editie niet meer haalbaar"). Bij het schrijven van het weekoverzicht van 9 november bleek die deadline ongemerkt verstreken: geen vastgelegd besluit in de notitie zelf, en geen enkel spoor in `02_Dashboard/_backlog/ACTIEBACKLOG.md` (de EK-besluiten stonden nooit als los backlogpunt, alleen als tijdelijke actie in het weekoverzicht van 2-11 — dat weekoverzicht verdwijnt over enkele weken net als elke andere notitie).

**Waarom dit gebeurde:** deadline-acties uit een weekoverzicht leven alleen in dat weekoverzicht (met bewaartermijn), niet in de centrale backlog die geen bewaartermijn heeft. Zodra een week verstrijkt zonder dat iemand het checkbox-item oppakt, is er geen vangnet dat een gemiste, tijdsgevoelige deadline apart markeert — hij verdwijnt gewoon in de stapel "oude, onbeoordeelde besluiten".

**Les:** een actie met een harde deadline (eerder dan de volgende zondag-opruiming) verdient een eigen signaal als die deadline verstrijkt zonder afhandeling — niet alleen opnieuw genoemd worden als "nog open", maar expliciet gemeld als **gemiste deadline**, zodat Team HÏ Grip weet dat het venster (vermoedelijk) gesloten is in plaats van gewoon "laat".

**How to apply:** de Denzel-weekoverzicht-routine checkt voortaan, naast "staat dit besluit nog open", ook of een eerder genoemde `deadline`-datum (frontmatter of tekst) inmiddels verstreken is zonder vastgelegde uitkomst — en meldt dat expliciet in plaats van de deadline stilzwijgend te laten verlopen in de reguliere "nog open"-tekst.

---

## 2026-11-06 — Denzel: routeringsfout adsplan en herstel via Ads/QA

**Feedback:** Lars corrigeerde Denzel op 6 november: 'Nee, ik heb de Ads Agent niet gebruikt. Het plan heb ik zelf geschreven, zonder kanbankaart, sub-agent of QA. dan is het al fout'. Bron: opdrachtkaart t_9907e6ac. **Agent:** Denzel. **Sterren:** niet gegeven; geen cijfer geregistreerd.
**Reden (door Denzel bevestigd in de overdracht):** inhoudelijk adsplan zelf geschreven in strijd met verplichte routering; verouderde mapindex gebruikt voor activatiestatus terwijl `01_Agent_Infrastructuur/Ads Agent/Agents Ads Agent.md` Ads actief noemt.
**Vastgelegd bij Denzel in [[Leerregels per Agent]]:** vóór inhoudelijke oplevering verantwoordelijke hoofdagent en actuele rol/activatie controleren; via kanban laten maken met onafhankelijke QA; oude index nooit als bewijs van afwezigheid; tot GOED niet als goedgekeurd presenteren. Geen nieuwe autonomie of eigen leerregels toegevoegd.
**Voortgang bij registratie:** maker t_3f033c4c gereed; onafhankelijke Ads-QA t_da612494 geeft **CORRIGEER** (bronconflict en meetvertraging). Herstel t_089d283d loopt; herkeuring t_791d91d5 wacht op herstel. Dit zijn bronstatussen van gelezen kaarten, geen eigen inhoudelijk oordeel. Plan nog niet goedgekeurd; menselijke besluiten/vrijgaven blijven apart nodig. Voortgang staat in [[Agent Werk & Kwaliteit Overzicht]], sectie Denzel.
**Grenzen:** inhoudelijke notitie `02_Dashboard/Ads/2026-11-06-meta-plan-minimaal-2-weken.md` niet gewijzigd; niets afgevinkt en geen backlog gewijzigd.

---

## 2026-11-05 — Performance Days: Website-QA CORRIGEER; twee leerregels vastgelegd

**Wat er gebeurde:** Website lead bundelde het adviesrapport ([[2026-11-05-performance-days-marketingplan]]); Website-QA gaf CORRIGEER (rekenfout regel 100, btw-basis ROAS onduidelijk, 1+1/verzending zonder test). Correctie en herkeuring volgen als aparte kaarten; status in het kwaliteitslog: Teruggestuurd, correctie loopt.
**Vastgelegd in [[Leerregels per Agent]]:** (1) QA beoordeelt nooit alleen de summary; bundeling naar domeinhoofdagent, Stafchef beheert documentatie; (2) Design: CTA nooit accentkleur.
**Tegenstrijdigheid (gemeld, niet opgelost):** `07_Design_Agent/Design Elementen.md` regel 147 laat een CTA gevuld met accentkleur toe.

---

## 2026-11-03 — Ads-besluit: niets zelf uitvoeren, klaarzetten na akkoord; vier leerregels

**Wat er gebeurde:** Lars besloot dat de Ads Agent niets zelf uitvoert; hooguit klaarzetten (status uit), alleen na akkoord en een hele goede controle door Team HÏ Grip; een mens zet aan. Vastgelegd in `Agents Ads Agent.md` (kopje Klaarzetten), de Ads-onderzoeksnotitie, `user.md`, hiërarchie, `Agents Denzel.md` en `09_Ads_Agent/Profiel/`. De oude regel "read-only" stond op negen plekken; daaruit volgt leerregel 1.
**Vastgelegd in [[Leerregels per Agent]]:** (1) autonomiebesluit overal tegelijk doorvoeren + zoeken op oude formulering; (2) schrijfkoppeling: apart token in referentiekluis, tussenprogramma met vaste toolslijst, weigering bij te ruim token, onafhankelijke code-QA; (3) in de chat geplakt token = gelekt, direct intrekken (gebeurd 03-11-2026); (4) Operations alleen agentstructuur en workflow (bevestiging Lars 02-11-2026).

---

## 2026-11-02 — Ads-agent inrichting: QA CORRIGEER (licht), plugin ESCALEER; overdracht

**Wat er gebeurde:** Operations-QA (t_7b07dde6) keurde de vault-inrichting van Ads CORRIGEER (licht), de pluginuitbreiding ESCALEER. Gecorrigeerd: r.138 in `02_Dashboard/2026-10-30-ads-agent-onderzoek.md` noemt nu 16,4 KB; M2 (60/9000) staat expliciet als onbevestigd.
**Open (overdracht, niet uitgevoerd):** (1) Meta-QA-herkeuring (ronde 2 van 2) door een onafhankelijke QA via Denzel; (2) pad-allowlist voor schrijfrechten Ads bewijzen, anders geen schrijfrecht (Operations plaatst rapporten); (3) toolsetnamen en profielplugin-structuur verifiëren in de Hermes-docs; (4) plugin pas na aparte Operations-kaart (subset, securitycheck, koude testsessie). Plugin en profiel `ads` blijven disabled/niet aangemaakt; Ads niet geactiveerd.

---

## 2026-10-26 — Partnership-zoekdrempel drie weken op rij verkeerd toegepast; B2B Klanten Agent heeft geen eigen identiteitsbestand

**Wat er gebeurde:** de weekoverzichten van 05-10, 12-10 en 19-10 concludeerden telkens "lijst X dagen oud, geen zoekactie nodig", maar die telling ging over de `bijgewerkt`-datum in het frontmatter (die meestuurt bij elke beoordelingsronde), niet over de datum van de laatste écht nieuwe kandidaat. De laatste nieuwe kandidaat vóór vandaag was Rotterdam Cup op 21-09 (en die is op 05-10 weer geschrapt). Daardoor stonden beide kandidatenlijsten 5+ weken zonder een nieuwe zoekactie, ver boven de 1-2 weken-drempel uit de routine zelf, zonder dat dit ooit werd gesignaleerd. Toen vandaag (26-10) alsnog gezocht werd, leverde dat meteen 5 nieuwe kandidaten op, waaronder de eerste rugbyclub-kandidaten sinds rugby op 30-09 kernsport werd — een duidelijk gemiste periode.

**Waarom dit gebeurde:** de routinetekst zegt "kijk naar de laatst-toegevoegd-datum", maar in de praktijk is dat afgeleid uit het `bijgewerkt`-veld van het bestand, dat ook verandert bij een pure beoordelingsronde (geen nieuwe kandidaat). Een beoordelingsronde ziet er in het frontmatter identiek uit aan een zoekronde.

**Les:** "laatst-toegevoegd-datum" voor de 1-2 weken-drempel moet de datum van de laatste nieuwe rij in de tabel zijn (herkenbaar aan "Nieuw (datum)" in de Status-kolom of een vergelijkbare marker), nooit het `bijgewerkt`-veld in het frontmatter. Dat veld verandert ook bij een beoordelingsronde zonder nieuwe kandidaat.

**How to apply:** de Denzel-weekoverzicht-routine (stap 2) en elke andere routine die "is deze lijst recent genoeg?" vraagt, checkt de datum van de laatst toegevoegde rij zelf (niet het frontmatter), vóórdat hij concludeert dat geen zoekactie nodig is.

**Los gevonden, zelfde run:** de `b2b-klanten-agent` (sub-agent) meldde dat zijn eigen identiteitsbestand (`01_Agent_Infrastructuur/Partnership Agent/B2B Klanten Agent/Identiteit B2B Klanten Agent.md`) niet bestaat — die map bevat alleen `Agents Partnership Agent.md`. De agent werkte daardoor op de expliciete taakinstructies en de Partnership Agent-sectie in plaats van een eigen identiteitsbestand. Nog niet gecorrigeerd deze run (vereist een keuze: een eigen bestand aanmaken of de sub-agent-definitie verwijzen naar het hoofdagent-bestand) — hier alleen vastgelegd zodat het niet opnieuw als nieuwe ontdekking langskomt.

---

## 2026-10-19 — `google_data.py` faalt onder `python`/`python3` in de cloudomgeving, werkt onder `python3.13`

**Wat er gebeurde:** zowel de Search Console-routine (14-10) als de regressiecheck (19-10) kregen bij het draaien van `02_Dashboard/_tools/google_data.py` eerst een `ModuleNotFoundError` voor de Google-pakketten (`google`, `googleapiclient`) onder het systeem-`python`/`python3` (versie 3.11). De benodigde pakketten stonden allebei keren wél geïnstalleerd, maar onder het aparte systeem-`python3.13`. Beide routines losten het zelf op door het script met `python3.13` aan te roepen in plaats van `python`/`python3` — geen herinstallatie nodig — maar deden dat onafhankelijk van elkaar, twee keer dezelfde uitzoek-omweg.

**Les:** in deze cloudomgeving heeft `python3.13` de Google-koppelingspakketten, niet het standaard `python3`-interpreter. Elke routine die `google_data.py` aanroept, kan dit vooraf vastleggen in plaats van het bij een fout te herontdekken.

**Toegepast:** de instructie "draai `02_Dashboard/_tools/google_data.py` met `python3.13`, niet `python`/`python3`, in de cloudomgeving" toegevoegd aan dit log zodat een volgende routine (seo-regressiecheck, search-console, denzel-week, growth-radar) hem hier kan vinden vóór het eerste `ModuleNotFoundError`. Niet in de routine-bestanden zelf hardcoded, want een lokale sessie (Lars/Tigo/Timo) heeft mogelijk een ander interpreterpad.

---

## 2026-10-05 — Realiteitschecks met Lars landen niet automatisch in `CONTROLE.json`

**Wat er gebeurde:** bij het schrijven van het weekoverzicht van 05-10 bleek dat de title/meta- en structured-data-fixes die op 30-09 al "Opgelost" gemeld stonden in [[Agent Werk & Kwaliteit Overzicht]], nergens in `CONTROLE.json` als `gedaan` stonden. Die bevestiging liep via een directe realiteitscheck met Lars in een sessie, niet via de dagelijkse actiecontrole-routine. Het weekoverzicht leest voor de sectie "Afgevinkt door de actiecontrole deze week" uitsluitend `CONTROLE.json` (zie stap 3 van de routine) — zonder de extra check op het kwaliteitsdashboard was dit bijna opnieuw als open/geëscaleerd gemeld, vier weken nadat het al was opgelost.

**Waarom dit gebeurt:** `CONTROLE.json` wordt alleen door de geautomatiseerde actiecontrole-routine geschreven (via `acties.py`); een ad-hoc "ik heb het net zelf gecheckt en Lars bevestigt het"-moment in een andere sessie schrijft daar nooit naar. Dat is geen bug — de actiecontrole is bewust de enige die automatisch afvinkt — maar het betekent dat `CONTROLE.json` alléén niet compleet is voor "is dit al opgelost?".

**Les:** bij het opstellen van de weekoverzicht-sectie "Afgevinkt door de actiecontrole deze week" (en bij elke andere check of een punt nog open is) niet alleen `CONTROLE.json` lezen, maar ook de meest recente rijen in [[Agent Werk & Kwaliteit Overzicht]] voor hetzelfde onderwerp — een rij met status "✅ Opgelost" of "✅ Opgelost na correctie" kan een eerdere escalatie al hebben afgesloten zonder dat de formele actiecontrole dat ooit bevestigde.

**How to apply:** elke routine die een "is dit al gedaan?"-vraag stelt over een al eerder gesignaleerd punt, checkt zowel `CONTROLE.json`/`AFGEROND.md` als de relevante rijen in [[Agent Werk & Kwaliteit Overzicht]], vóórdat hij een punt opnieuw als open of geëscaleerd meldt.

---

## 2026-10-01 — Twee structurele verbeteringen aangebracht na overzichtssessie

**Wat er was:**

**Patroon 1 — Content-voorstellen stapelen onbeoordeeld op.** De weekroutine maakte elke week trouw een nieuw content-voorstel (niveau \"Voorstellen, ik keur goed\"), ook als het voorstel van de week ervoor nog onbeoordeeld was. Op 01-10 stonden er twee: 21-09 (5 items) en 28-09 (4 items), samen 9 ideeën zonder beslissing van Lars. Een stapelend voorstel is slechter dan een herinnering — het verdunt de aandacht, en het signaal \"dit staat al open\" gaat verloren.\n\n**Patroon 2 — Sessie-lessen bereikten de Feedback & Iteratie Log niet.** De weekroutine had stap 8 voor geheugen en verbanden, maar geen expliciete stap om te vragen: \"wat leerden we deze week dat toekomstige agents beter maakt?\" Daardoor bleef de log alleen gevuld vanuit handmatige sessies, niet uit routinerunns.\n\n**Wat is aangepast:**\n1. **Stapelrem in stap 2c van de weekoverzicht-routine:** staat het voorstel van de vorige week nog onbeoordeeld, dan geen nieuw voorstel, maar een herinnering aan Lars met de exacte datum. Zo houdt de stapel maximaal één voorstel tegelijk.\n2. **Stap 8d toegevoegd aan de weekoverzicht-routine:** expliciete check — herhaalt een patroon zich dat al in deze log staat, of is er een nieuw patroon? Zo ja, nieuwe entry aanmaken. Routines leren nu ook actief.\n\n**Why:** voorstellen maken zonder beslissingsdruk leidt tot een groeiende stapel die uiteindelijk niemand meer aanraakt. De wekelijkse routine moet het gesprek actief houden, niet passief stapelen.\n\n**How to apply:** bij elke routine die een \"Voorstellen\"-output maakt: bouw een remregel in die controleert of de vorige ronde al beoordeeld is vóór een nieuwe gemaakt wordt. Het gaat niet om minder voorstellen — het gaat om beslissingsdruk houden.\n\n---\n\n## 2026-09-14 — Denzel's weekroutine deed alleen nog checken/signaleren, niet het werk waarvoor hij al mandaat had

**Wat er gebeurde:** lars merkte dat Denzel's wekelijkse routine (`trig_01D9XwMiVvuq1FWr7CLoYTmN`) technisch prima draaide (elke maandag succesvol, pusht ook echt naar GitHub — de eerdere push-blokkade uit augustus speelt niet meer), maar inhoudelijk elke week hetzelfde deed: zelfde 3 open punten steeds opnieuw signaleren (structured data 2 weken kapot op live, SEO-meta-voorstel 4 weken op de plank, 6 partnership-kandidaten 3 weken onbeoordeeld) zonder er zelf iets mee te doen.

Bij het uitzoeken bleek: op 2 van de 3 punten had Denzel *al* "Zelf doen"-autonomie die simpelweg niet in de routine gebruikt werd — geen nieuw autonomie-besluit nodig, alleen de routine-prompt bijwerken:
- **Partnership Agent**: "Kandidaat beoordelen tegen Evaluatiecriteria/Ideale Partner Profiel" staat al op Zelf doen (zie [[Agents Partnership Agent]] sectie B).
- **Website Agent**: "Meta title/description & structured data" staat al op Zelf doen (zie [[Agents Website Agent]] sectie B) — maar de cloud-routine heeft geen Shopify-inloggegevens/CLI-toegang, dus kan niet zelf pushen. Oplossing: Denzel schrijft nu de kant-en-klare fix (exacte HTML/JSON-LD) uit in het weekoverzicht, zodat een lokale sessie het zonder heruitzoeken kan doorvoeren.
- **Content Agent**: content-ideeën/kalender staat op "Voorstellen, ik keur goed" (niet geblokkeerd) — automatisering hiervan lag bewust stil omdat lars dit eerst intern met de content-afdeling wilde afstemmen. Lars heeft deze hold op 2026-09-14 zelf opgeheven; dus vanaf nu wekelijks een concreet content-voorstel (nog steeds ter goedkeuring, nooit direct gepubliceerd).

**Wat is aangepast:** routine-prompt bijgewerkt via `RemoteTrigger update` (stappen 2b/2c/4b toegevoegd) — zelfde trigger_id, geen dubbele routine aangemaakt. Harde grenzen (nooit outreach, nooit publiceren, nooit live pushen, nooit voorwaarden toezeggen) blijven ongewijzigd.

**Why:** lars: "hij moet de andere [agents] meer aan het werk zetten en hun werk controleren." Het patroon was dat Denzel's mandaat groter was dan zijn gedrag — de kwaliteitscontrole-loop uit [[Agents Denzel]] werkt, maar alleen als de routine ook daadwerkelijk om die acties vraagt.

**How to apply:** bij een volgende klacht van lars over stilstand, eerst checken of het een *mandaat*-probleem is (routine vraagt er niet om) of een *autonomie*-probleem (hoofdagent mag het niet) — dat onderscheid bepaalt of je de routine-prompt aanpast of een echt nieuw autonomie-besluit met lars nodig hebt. Check de actuele `Agent Takenverdeling & Grenzen*.md`-bestanden, neem nooit een niveau aan uit een oude routine-prompt.

---

## 2026-09-04 — Correctie van lars: "stop hiermee, dit is niet goed" — niet je eigen audit erin schuiven als er een dossier ligt

**Wat er gebeurde:** lars gaf een artifact-link naar het werkdossier ([[Stand van Zaken — Werkdossier 2026-09-04]]) met de opdracht: controleer dit dossier, bepaal wat je zelf kunt doen en wat wij moeten doen, voer het door. De link bleek niet leesbaar — Claude krijgt hem binnen als "publieke lezer" en dat lezen is niet ingeschakeld. In plaats van dáárop te wachten ben ik theme `200269168967` gaan pullen en er mijn *eigen* audit op gaan draaien, en die meteen gaan doorvoeren. Na tien minuten greep lars in met "stop hiermee, dit is niet goed". Terecht: dat was ander werk dan gevraagd.

**Bevindingen:**
- **Een onleesbare bron is een blocker, geen uitnodiging om iets vergelijkbaars te verzinnen.** Het verschil tussen "controleer dit dossier" en "audit deze site" is precies het verschil tussen lars' prioriteiten en die van mij. Toen het dossier er wél was, bleek het 18 beslispunten en 39 bevindingen te bevatten die ik grotendeels niet had gevonden — en omgekeerd een paar dingen te noemen die ik anders had aangepakt. Zonder dat document was het doorvoeren gokwerk geweest.
- **Link-delen ("iedereen met de link") is niet genoeg om een artifact voor Claude leesbaar te maken.** Dat kostte drie pogingen om vast te stellen. Voor een volgende keer: laat lars de inhoud plakken of als `.md` in de vault zetten — de vaultroute heeft de voorkeur, want dan staat het er meteen duurzaam in. Om die reden staat het dossier nu als vault-bestand in `06_Website_Agent/Analyse/`.
- **Het weggegooide werk viel mee, maar dat was toeval.** Vier van mijn eigen bevindingen (verzonnen reviews in `product-schema.liquid`, lege `sameAs`, ontbrekende `--hi-*`-variabelen, Organization-URL naar de verkeerde pagina) bleken één-op-één dossierpunten H11, M10 en §07 te zijn. Dat maakt de aanpak niet goed — het maakt hem alleen goedkoop afgestraft.
- **Wat wél goed ging:** er is niets gepusht. Alle wijzigingen stonden in een lokale kopie tot het dossier binnen was en het beeld compleet was. Bij "stop" was er dus niets terug te draaien aan Shopify-kant.

**Les:** bij een opdracht die naar een specifiek document wijst en dat document is niet te openen — vraag het op en wacht, en vul de tijd hooguit met het klaarzetten van de werkomgeving (pullen, baseline meten). Niet met inhoudelijk werk dat het document had moeten sturen.

---

## 2026-09-01 — Buffer → Claude Code koppeling live (`buffer` MCP) — 2 van de 3 "fundamenteel gat"-databronnen dicht

**Wat er gebeurde:** de Buffer-koppeling die sinds de kwaliteitsreview van 25-08 als blocker openstond, is opgezet met een API-key (Bearer-token) i.p.v. de OAuth-connector. Token geverifieerd tegen `https://mcp.buffer.com/mcp` — `get_account` gaf het HÏ Grip-account terug, alle 20 tools zichtbaar. Volledige eindopzet: [[API & Tool Connections]] § Buffer. Dit sluit de tweede van de drie ontbrekende feedbackbronnen uit de review van 25-08 (GA4 ✅ / Buffer ✅ / volledige Shopify-data ✗).

**Bevindingen:**
- **OAuth-connector was niet nodig.** Het weekoverzicht van 31-08 stelde de OAuth-route voor (paar klikken in claude.ai). lars had al een API-key; die als `Authorization: Bearer` header op de HTTP-MCP-server werkt net zo goed en is niet sessie-gebonden aan een claude.ai-connectorautorisatie. Zelfde patroon als `rubik-combined-listings` in `mcp.json`.
- **Zelfde herstart-lag als GA4 / `shopify-dev`.** De draaiende sessie had `buffer` al zonder auth geladen; de header wordt pas na een herstart opgepikt. Tot die tijd werkt de endpoint wel via directe JSON-RPC-calls (getest).
- **Token op 3 plekken** (`.mcp.json`, `.claude\mcp.json`, `settings.local.json` als env) — secret, niet in vault/repo.

**Openstaand:** de inhoudelijke reden waarom Content Agent-automatisering nog niet gebouwd is (lars wil eerst intern afstemmen met de content-afdeling) staat los van de techniek nog open — zie [[Stappenplan — Verdere Bouw]].

---

## 2026-08-30 — GA4 → Claude Code koppeling live (`analytics-mcp`) — 1 van de 3 "fundamenteel gat"-databronnen dicht

**Wat er gebeurde:** de GA4-toegang die sinds 1 aug als blocker openstond ([[Analytics & KPI Dashboard]], Fase 2) is opgezet en getest. `analytics-mcp` draait in Claude Code; er is direct een testrapport uit GA4 getrokken. Volledige eindopzet: [[API & Tool Connections]] § GA4. Dit sluit de eerste van de drie ontbrekende feedback-bronnen uit de kwaliteitsreview van 25-08 (GA4 ✅ / Buffer ✗ / volledige Shopify-data ✗).

**Bevindingen:**
- **De oorspronkelijke checklist klopte niet meer.** `gcloud auth application-default login` met de `analytics.readonly`-scope wordt door Google geblokkeerd voor de gedeelde gcloud client-ID ("deze app is geblokkeerd"). Opgelost met een **service account + JSON-key** i.p.v. user-login — omzeilt de scope-blokkade en is robuuster voor een achtergrond-MCP (geen tokenverval). Les: bij een Google-Cloud-koppeling niet uitgaan van ADC-user-login; service account is de nettere route voor tooling.
- **Nieuwe MCP-servers moeten in `~/.claude.json`**, niet (alleen) in `~/.claude/mcp.json` — de VS Code-extensie leest `~/.claude.json`. Kostte een extra herstart-ronde. Voor volgende MCP-koppelingen: beide bijwerken.
- **De GA4-property was niet leeg — er zat een datagat in.** Data mrt–dec 2025 (~250 sessies/mnd), daarna dood vanaf ~1 jan 2026 tot heropgekoppeld op 30-8 via de Shopify Google & YouTube-integratie. Lars' waarneming "geen data over 28 dagen" klopte dus. Oorzaak van het stoppen (thema-republicatie / app-wijziging rond de jaarwisseling) nog niet achterhaald.
- **Eerste inhoudelijke signaal:** 43% van de sessies staat op "Direct" — onwaarschijnlijk hoog, vrijwel zeker untagged social/influencer-verkeer zonder UTM. Raakt het "kanaal → identiteit"-gat uit [[Conversie Optimalisatie Checklist]] en [[Website Doel & KPI's]].
- **Aanvullend opgezet: Microsoft Clarity** (gratis "Microsoft Clarity: AI Insights" Shopify-app) als kwalitatieve laag (sessierecordings, heatmaps, AI-frictiesamenvattingen), gekoppeld aan GA4. Vervangt GA4 niet — GA4 = "wat/waar", Clarity = "waarom". Nog te regelen: Clarity-cookies (`_clck`, `_clsk`) in de cookiebanner / achter consent (AVG).

**Vervolgstappen (voor de vooruitblik):**
1. **~2 weken verse data laten opbouwen** vóór resultaat-KPI's (conversieratio, AOV, omzet/bezoeker) worden opgezet — tot dan Shopify Analytics als omzetbron. Ná die periode: [[Analytics & KPI Dashboard]] vullen volgens de KPI-aanpak uit [[Website Doel & KPI's]].
2. **Funnel-rapport op de historische data** (`run_funnel_report`, mrt–dec 2025): grootste absolute drop-off product → cart → checkout → betaling zoeken → concreet CRO-startpunt voor de [[Conversie Optimalisatie Checklist]].
3. **Checken of de nieuwe koppeling `purchase`/e-commerce-events doorgeeft** (afhankelijk van de Shopify-koppelmethode) — zonder dat zijn er geen conversies in GA4.
4. **UTM-discipline invoeren** op alle uitgaande links (bio, posts, influencer-briefings, e-mail) om de Direct-oververtegenwoordiging op te lossen.
5. **Clarity in de cookiebanner / achter consent zetten** (AVG).
6. **Achterhalen waarom de GA4-tag rond 1-1-2026 stopte**, zodat het niet opnieuw gebeurt.

**Let op voor de maandagroutine:** deze wijzigingen zitten in lokale vault-commits — de routine ziet ze pas na een `git push` naar GitHub. Obsidian Git pusht automatisch (elke 2 min, mits Obsidian openstaat); anders moet lars zelf pushen vóór de run van 31-08 06:00 UTC.

---

## 2026-08-25 — Kritische kwaliteitsreview (op verzoek van lars: "eerlijke mening, wees kritisch")

**Wat er gebeurde:** lars vroeg een eerlijk, kritisch oordeel: hebben de agents alles wat nodig is om topkwaliteit te leveren, of is het halfwerk? In plaats van het te beweren, zijn een aantal juli-notities (SEO Strategie & Keywords, Homepage Copy & Structuur, Conversie Optimalisatie Checklist) daadwerkelijk herlezen om het oordeel ergens op te baseren.

**Oordeel:**
- **Het denkwerk is op plekken echt goed** — de juli-audit (Cialdini/Kahneman-analyse op de echte homepage-tekst, concrete code-voorstellen) en de B2B/Events-criteria zijn scherp en specifiek, geen generieke adviesteksten.
- **Uitvoering loopt structureel vast.** Van de 8 actiepunten uit de juli-audit (6 weken oud) zijn er 2 gecodeerd en 0 live. De rest wacht op input van lars die nooit kwam (bv. welk klantenaantal-cijfer klopt: 2.000+ of 1500+?), of is simpelweg nooit opgepakt (og:image genereren, performance-check).
- **Automatische zoekacties waren oppervlakkig.** De eigen B2B-zoekactie (21-08) leverde alleen naam+categorie+locatie op — geen contactpersoon, geen concurrentiecheck. Vergeleken met de met de hand samengestelde Events-kandidaten (die wél telefoon/e-mail en scherpe onderbouwing hadden) was dit duidelijk een lagere kwaliteitslaag, ook al stonden ze in dezelfde tabel-vorm.
- **Zelfs de meest volwassen sub-agent (Influencer & Creator, draait al het langst) heeft losse eindjes:** de Influencer Database staat vol placeholder-rijen ("🔍 Zoeken → vul in") en ongeverifieerde volgers/ER-cijfers.
- **Fundamenteel gat:** geen enkele agent heeft ooit feedback uit de echte wereld gezien (verkocht een kandidaat iets, presteerde een post goed, steeg een SEO-positie) — GA4, Buffer en volledige Shopify-data ontbreken alle drie. Zonder dat werkt alles op aannames/best-practices, nooit op bewezen resultaat voor HÏ Grip specifiek.

**Acties die dezelfde sessie zijn ondernomen (lars: "fundamenteel gat moet opgelost worden, zoekacties oppervlakkig oplossen, losse eindjes oplossen"):**
1. **B2B-kandidatenlijst verdiept** — alle 6 kandidaten aangevuld met echte contactgegevens (WebFetch per site + gerichte websearch) en een concurrentiecheck (bv. Ultrapadel verkoopt nog geen grip socks). Eerste echte test van de kwaliteitscontrole-loop: gevonden probleem → zelf gecorrigeerd, zonder escalatie naar lars nodig.
2. **IG-zoekscript handmatig gedraaid** (met akkoord van lars, buiten het normale 2x/week-schema) om placeholder-rijen in de Influencer Database met echte cijfers te vullen.
3. **Fundamenteel gat: niet zelf op te lossen.** Alle drie de ontbrekende databronnen (GA4, Buffer, volledige Shopify-data) vereisen een actie die alleen lars kan zetten — interactieve browserlogin (`gcloud init`), connector-autorisatie via claude.ai, of een betaalde abonnementsupgrade. Tooling voor GA4 staat al klaar (Google Cloud SDK geïnstalleerd, geverifieerd 25-08); de sessie kan niet verder zonder dat lars die ene stap zet.

**Les:** een sub-agent kan pas écht topkwaliteit leveren als (a) het denkwerk klopt (vaak al zo), (b) er daadwerkelijk wordt doorgepakt tot uitvoering (vaak niet zo — dit is de grootste makkelijk-te-onderschatten faalfactor), en (c) er een feedback-loop met echte resultaten is (nog nergens aanwezig). Bij een volgende kwaliteitsclaim ("dit is klaar") altijd checken welke van deze drie lagen het betreft, niet aannemen dat goed denkwerk gelijkstaat aan goed resultaat.

---

## 2026-08-08/09 — Eerste 5 sub-agent-skills (Design, SEO, Copy, CRO, Video)

**Wat er gebeurde:** Design Agent werd als pilot gekozen (Website Agent had als enige al een complete autonomie-tabel en goedkeuringsworkflow — kortste afstand tot bruikbaar). Na de eerste skill bleek het patroon zo direct herbruikbaar dat dezelfde dag nog 4 andere sub-agents zijn gedaan.

**Bevindingen:**
- **Skills horen niet in de vault, maar in een aparte, gedeelde repo.** Eerste versie was een onderzoeksoverzicht (Artifact) van wát een skill zou moeten bevatten — dat bleek niet wat lars bedoelde. Het echte werk is een `.md`-bestand in `commands/` van `HI-Grip-claude-setup`, direct `/`-activeerbaar, net als het bestaande `/marketing-psychology`. Les: bij "skill" navragen/checken of een bestaande skill-repo-conventie al bestaat vóórdat je een nieuw format verzint.
- **Een skill heeft twee lagen nodig, niet één.** Eerste versies bevatten alleen HÏ Grip-operationele content (regels, huidige status). Lars vroeg expliciet om ook "pure stof" — algemene vaktheorie los van HÏ Grip, zoals `/marketing-psychology` die heeft (Kahneman, Cialdini, etc. staan daar zonder HÏ Grip-koppeling). Elke skill is daarna aangevuld met een theorie-sectie (hoe SEO/CRO/copywriting/montage/Liquid-rendering *echt* werkt) plus een symptoom→oorzaak-tabel, in dezelfde stijl als `/marketing-psychology`.
- **Niet elke sub-agent heeft een dedicated skill nodig.** Caption & Copy Agent en Content Strategie & Planning Agent bleken al grotendeels gedekt door de generieke `/social-content`- en `/content-strategy`-skills (die al in de repo stonden, niet HÏ Grip-specifiek). Een nieuwe skill bouwen was daar dubbel werk geweest — eerst checken wat een bestaande generieke skill al dekt, vóór een dedicated versie te bouwen.
- **Partnership Agent-sub-agents zijn geen skills.** Influencer & Creator / B2B Klanten / Partnerships & Events zijn workflow/automatisering (zoals het bestaande IG-zoekscript), geen taak die je handmatig met een `/`-commando aanroept. Onderscheid: een skill is voor terugkerend, door lars geïnitieerd werk; een workflow draait op een trigger/schema.
- **Git-hygiëne bij een gedeelde repo:** bij het committen bleek er al een niet-gerelateerde lokale wijziging (`ig_find_creators.py`) te staan — die is bewust buiten de commit gehouden. Les: bij een gedeelde repo altijd `git status` checken en alleen de eigen bestanden stagen, nooit een brede `git add -A`.

**Resultaat:** [[Stappenplan — Verdere Bouw]] Fase 3 is hiermee inhoudelijk afgerond — niet met één pilot zoals gepland, maar met 5 tegelijk zodra het patroon zich bewees. Zie de sub-agent-status in [[Agent Hiërarchie & Structuurschema]] en de individuele `_Werkplek.md`-bestanden voor details per sub-agent.

---

## 2026-08-19 — Grenzen-formulieren Partnership Agent, Content Agent, Denzel (Fase 1 afgerond)

**Wat er gebeurde:** Alle 3 resterende grenzen-formulieren van Fase 1 zijn ingevuld. Voor Partnership Agent en Content Agent leverde het gebruikelijke vragen-format (per taakcategorie: zelf doen / voorstellen / altijd overleg) meteen een bruikbare tabel op. Bij Denzel ging de eerste ronde mis: die vragen gingen alleen over vault-onderhoud en het aanpassen van andermans grenzen — geen van beide is Denzel's kernrol.

**Bevindingen:**
- **Bij een orchestrator-achtige agent dekt het standaard taakcategorie-format niet automatisch de kernrol.** Voor de 3 hoofdagents is "wat mag je zelf, wat moet overleg" een directe vertaling van hun identiteit.md-scope (content maken, outreach sturen, etc.). Bij Denzel — wiens werk juist over de ándere agents gaat — was de eerste vragenronde te smal: hij miste "hoofdagents proactief aan het werk zetten" en "hun werk controleren voordat het bij lars komt", terwijl dat letterlijk in Denzel's eigen Rol-omschrijving staat ("hoofd van alle agents"). Les: bij een grenzen-formulier eerst de Rol/Missie-tekst in identiteit.md naast de conceptvragen leggen — dekken de vragen echt de kernfunctie, of alleen de zijkanten (administratie, edge cases)?
- **lars corrigeerde dit zelf** ("Denzel is de hoofd van alle agents die moet ze ook soort van aan het werk zetten, controleren") — geen fout die ik zelf had opgemerkt vóór het afronden. Tweede vragenronde voegde 4 gerichte vragen toe (proactief starten, kwaliteitscontrole, wat bij afwijking, controle-moment) en breidde identiteit.md's Scope en soul.md's Autonomie/Werkwijze navenant uit.
- **Resultaat qua niveaus:** vaste/terugkerende taken proactief starten = zelf doen; werk van een hoofdagent controleren tegen Brand Core/soul.md-grenzen = zelf doen; bij afwijking eerst terugsturen naar de hoofdagent voor correctie, pas escaleren naar lars als het niet lukt of een patroon wordt; controle-moment = bij élk voorstel/overleg-punt van een hoofdagent, vóórdat lars het ziet.

**Resultaat:** [[Stappenplan — Verdere Bouw]] Fase 1 is nu volledig afgerond (Website Agent, Partnership Agent, Content Agent, Denzel). Denzel's volledige tabel staat direct in `soul Denzel.md` (geen aparte Beheer-tabel nodig, want geen sub-agents en geen eigen content/code).

---

## 2026-08-21 — B2B Klanten Agent (eerste Fase 5 sub-agent, idee → in ontwikkeling)

**Wat er gebeurde:** Bij het kiezen van een eerste sub-agent voor Fase 5 bleek er al een kant-en-klaar, door lars geschreven criteria-document te bestaan (`HiGrip_B2B_Samenwerking_Criteria.docx`, OneDrive/Documents, versie 2.0) dat nergens in de vault was verwerkt — alleen indirect genoemd als bronverwijzing in [[Voorbeelden Gevonden Organisaties (B2B Klanten)]]. Docx kon niet met de standaard Read-tool geopend worden (binair bestand); omweg: kopiëren naar .zip, uitpakken met PowerShell `Expand-Archive`, `word/document.xml` uitlezen en XML-tags strippen met regex. Werkte in één keer.

**Bevindingen:**
- **Bij "hier is een extern brondocument" eerst checken of het al in de vault is overgezet, vóór je zelf criteria gaat verzinnen.** Dit document bestond al, dekte zowel Lijn A (B2B Klanten) als Lijn B (Samenwerkingen & Events) in één bestand — Deel 2 ligt klaar voor wanneer de Partnerships & Events Agent aan de beurt is, hoeft niet opnieuw uitgezocht te worden.
- **Niet elke sub-agent heeft een script/API nodig om "gebouwd" te zijn.** Vergeleken met het IG-zoekscript (draait ongevraagd op schema, geen LLM-call, kost geld) stelde lars zelf voor: "kan jij niet gewoon Google gebruiken?" — een gewone websearch, on-demand door de agent uitgevoerd, zonder API-key of Google Cloud-account. Dit is ook inhoudelijk logischer: B2B-kandidaten zijn een kleiner, lager-frequent zoekvolume dan de duizenden Instagram-accounts die het IG-script doorzoekt. Les: bij "hoe wordt dit gevonden/aangeroepen" niet automatisch naar het zwaarste patroon (script + API) grijpen — eerst checken of een simpelere, al beschikbare tool (hier: WebSearch) volstaat.
- **Direct getest, niet alleen beschreven:** een echte websearch op "pilates studio sportschool Rotterdam regio" (hoogste prioriteit uit [[Partnership Strategie]] én [[Evaluatiecriteria (B2B Klanten)]]'s locatie-prioriteit) leverde 5 bruikbare, echte kandidaten op, verwerkt in het vaste output-format uit de criteria (naam, type, locatie, website, doel, prioriteit, reden, status). Zonder direct contact is een score "HOOG" zelden te onderbouwen — realistische standaard is MIDDEL tot na eerste contact.
- **Legacy-bestanden gevonden die vermoedelijk overbodig zijn:** [[Merk & Bedrijf Database]] en [[Retailer Database]] stonden leeg en lijken gedekt door de al bestaande, actief gebruikte combinatie [[Voorbeelden Gevonden Organisaties (B2B Klanten)]] + [[Actieve Samenwerkingen (B2B Klanten)]] + [[Pipeline Tracker]]. Niet verwijderd — geflagd voor bevestiging door lars, zelfde voorzichtige aanpak als eerder bij twijfelachtige content.

**Resultaat:** B2B Klanten Agent staat op "in ontwikkeling". Nog niet getest: daadwerkelijke outreach en pipeline-doorstroom (het volgende logische vervolg zodra lars klaar is om een van deze 5 kandidaten te benaderen).

**Vervolg, zelfde dag:** bij het doorpakken naar Partnerships & Events Agent bleek de aanname hierboven ("kan dit patroon direct hergebruiken") achterhaald — dit was al gedaan, en beter dan verwacht. [[Voorwaarden Samenwerking]] (= Deel 2 van de docx) stond al gevuld, mét een eigen scoreformule-uitbreiding (budget-check) en concrete afwijs-voorbeelden (WISH Streetball Courts, Padelclub Rotterdam) die niet uit de docx komen — dus eerder al eigen werk. [[Zoek Script & Gids (Samenwerkingen)]] beschreef exact dezelfde websearch-aanpak die ik zonet voor B2B Klanten Agent "ontdekte", per organisatietype met concrete zoektermen. En [[Voorbeelden Gevonden Organisaties (Events)]] had al 4 HOOG-kandidaten mét telefoon/e-mail/Instagram (Powerleague Rotterdam, Panna Knock Out, Rotterdam Basketbal 3x3, Sport Ondernemers Expo — dat laatste op 4 nov 2026, tijdgevoelig). **Les, aanvullend op eerdere Fase 2-ervaring:** bij élke sub-agent/hoofdagent eerst de bestaande bestanden in de map zelf doorlezen vóórdat je "gaat bouwen" — status-velden in identiteit.md ("idee") zijn niet betrouwbaar bijgewerkt gebleken, twee keer nu (Content/Partnership vakinhoud in Fase 2, en nu Partnerships & Events Agent in Fase 5).

---

## Gerelateerde bestanden

- [[Stappenplan — Verdere Bouw]]
- [[Agent Hiërarchie & Structuurschema]]
- [[Agent Hiërarchie & Structuurschema]]

> Map: [[08 Operations Agent — Index]]
