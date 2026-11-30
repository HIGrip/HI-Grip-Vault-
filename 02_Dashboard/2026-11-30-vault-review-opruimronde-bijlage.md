---
id: 2026-11-30-vault-review-opruimronde-bijlage
titel: "Bijlage vault-opruimronde 30-11: alle bevindingen per map"
datum: 2026-11-30
bron: los
routine: ""
categorie: Techniek
status: nieuw
prioriteit: P3
samenvatting: "Volledige bevindingentabel bij 2026-11-30-vault-review-opruimronde: 119 rijen, per map, met soort, voorstel en zekerheid. Niets is nog gewijzigd; uitvoering pas na akkoord van Lars."
gerelateerd: [2026-11-30-vault-review-opruimronde]
vervangt: []
bronbestand: ""
deadline: ""
---
# Bijlage vault-opruimronde 30-11: alle bevindingen per map

> Map: [[Waar staat wat]]

## In het kort
Tabel bij de hoofdnotitie `2026-11-30-vault-review-opruimronde`. Soort: 1 dubbel, 2 tegenspraak, 3 verouderd, 4 onnodig, 5 structuur, 6 gebroken. Een rij kan meer soorten hebben. Telling per soort (rijen): Dubbel 26, Tegenspraak 26, Verouderd 44, Onnodig 20, Structuur 31, Gebroken 20. Geen persoonsgegevens: waar contactgegevens van derden staan, staat alleen dat ze er staan.

## Bevindingen
### Alle bevindingen
| Map | Bestand(en) | Soort | Wat er mis is | Voorstel | Zekerheid |
|---|---|---|---|---|---|
| root | `output/` (293 bestanden, 64 MB) | 4 | Bouwrestanten (build-scripts, mailblokken, previews, fonts, pdf, `.wrangler`) staan in git; ~15 bestanden met contactgegevens van derden | uit git + `.gitignore`; eindproducten naar Drive, `survey-codegenerator` naar een scriptmap | hoog |
| root | `graphify-out/` (505 bestanden) | 1,4 | Tool-cache in git; `converted/` zijn kopieën van leverancierslijsten met contactgegevens van derden | uit git + `.gitignore` | hoog |
| root | `.playwright-mcp/` (77 bestanden) | 4 | Browserlogs en snapshots in git, deels met contactgegevens van derden | uit git + `.gitignore`, lokaal wissen | hoog |
| root | `.gitignore` | 3,5 | Dekt de drie mappen hierboven niet; regel `05_Research/_data/agenda.json` wijst naar een map die niet meer bestaat, dus `02_Dashboard/_data/agenda.json` staat nu in git (nu leeg, status niet_gekoppeld) | bijwerken; agenda-pad corrigeren vóór de agenda wordt gekoppeld (AVG) | hoog |
| root | `HI-Grip-Assenstelsel.pptx`, `HI-Grip-Hypotheses.pptx` | 5 | Losse binaire bestanden in de vault-root | naar Drive of een themamap | middel |
| root | `Home.md` | 3,5 | 'De 10 blokken' maar 9 getoond, 05 ontbreekt; tabel 'Waar staat wat' beschrijft de Claude Code-tijd met machinepaden van een andere pc | herschrijven (compact), machinepaden weg | hoog |
| root | `CLAUDE.md` §1, `SCHEMA.md` r.25 | 3 | Noemen 05_Partnership_Agent als vakkennis van een agent; 09_Ads_Agent ontbreekt; SCHEMA zegt '00 t/m 08' en 'Stand 25-10' (289 notities) | bijwerken (CLAUDE.md alleen na akkoord Lars) | hoog |
| root | `log.md` | 3,6 | Laatste regel 26-10 terwijl SCHEMA 'log elke wijziging' zegt; 2 kapotte links | vraag Lars: bijhouden of afschaffen (git is het log) | middel |
| 00 | `Performance Grip Socks 2.0.md` vs `Feiten & Actuele Staat.md` | 2 | PGS2.0: 'Klantenaantal 3000+ sporters' (r.30, 193, 260); Feiten: 'Besluit Lars 11-10-2026 ... Overal 3500+' | Feiten wint; PGS2.0 bijwerken (Brand Core: alleen met akkoord Lars) | hoog |
| 00 | `Performance Grip Socks 2.0.md` | 1,2 | Verzending/retour (§1) dubbel met Feiten; noemt #CCFF00 voor tennis/padel terwijl `Logo & Kleurenpalet` Pumpkin aan tennis koppelt; OneDrive-paden | verzending vervangen door verwijzing; kleur: vraag Lars (Canva beslist) | middel |
| 00 | `Feiten & Actuele Staat.md` | 3,6 | Dode paden `05_Research/_backlog/...` en `05_Research/_tools/...`; lopende actie Performance Days eindigt 30-11 23:59; 'laatst-geverifieerd 2026-10-11'; kapotte link naar concurrentienotitie van 11-10 | Lars beslist; voorstel: paden naar 02_Dashboard, actie per 1-12 weg, wijzigingslog >2 weken naar `_archief` | hoog |
| 00 | `Beachhead Strategie.md`, `Strategische Keuzes.md` | 3,6 | Dode map `03_Website_Agent/Content/Sportgidsen/`; link naar 'Concurrentieanalyse' bestaat niet | bijwerken (met akkoord Lars) | hoog |
| 00 | `Strategische Keuzes`, `Brand Identity Overview`, `Brand Voice`, `Doelgroep & Persona's` | 5 | Secties 'Gerelateerde bestanden' met 6-8 links, tegen de mindmapregel; links naar Partnership-notities | inkorten (met akkoord Lars) | middel |
| 01 | `Agents Ads Agent.md`, `user.md`, `Agent Hiërarchie & Structuurschema.md`, `Routeringsgids`, `09 Ads Agent — Index` | 1,2 | Ads-status spreekt elkaar tegen ('niet aangemaakt' / 'niet geactiveerd' / 'actief als alleen-lezen analyse-agent'); het Ads-mandaat staat 4x bijna letterlijk | Agents Ads Agent (27-11) wint; elders één verwijsregel | hoog |
| 01 | `Agents Operations Agent.md` (r.79, 113-114), `Agents Social Agent.md`, `Agents en het dashboard.md`, `Toetsregels.md` | 3 | Partnership nog als actieve agent ('Partnership levert aan', CRM-pipelines); links naar `Agents Partnership Agent` (bestaat niet) | bijwerken naar 'geen agent, Denzel legt voor aan Lars' | hoog |
| 01 | `Claude Code installeren — prompt.md` | 3,5 | Noemt nog 4 Partnership-agents; bevat een machinepad en noemt de privémap bij naam | lijst opschonen, pad weg | hoog |
| 01 | `user.md`, `Opdrachtprotocol.md`, `Agents Website/Social Agent` | 3 | Verwijzen naar vervangen `Identiteit <Agent>.md`; user.md zegt 'Denzel én de 3 hoofdagents' | bijwerken naar `Agents <naam>.md` en het echte aantal | hoog |
| 01 | `Agent Hiërarchie & Structuurschema.md` | 3 | 'Denzel plus zes hoofdagents' (r.30) telt Partnership nog mee (vervallen 20-11; nu vijf incl. Ads); 'Design Agent (nieuw, nog uit te werken)'. Geen echte tegenspraak met r.58 (correctie na Operations-QA) | bijwerken | hoog |
| 01 | `Agents Design Agent.md` r.110 | 3 | Zegt dat 'Agents Design Agent' ontbreekt; het bestand bestaat | regel schrappen | hoog |
| 01 | `01 Agent Infrastructuur — Index` | 3,5 | Titel '01Agent'; noemt identiteit/soul/werkplek en routine-prompts; extra 'Terug naar Home'-link naast de Map-regel | bijwerken | hoog |
| 01 | `CLAUDE.md` §3/§9, `user.md`, `AGENTS.md`, `Opdrachtprotocol`, `Agents Website/Social/Ads` | 1 | Regels over gedachtestreepjes, Poppins, Brand Core-toestemming en de copywriting-alinea staan 3-6x | één plek (CLAUDE.md of user.md), elders verwijzen | middel |
| 01 | `Agents Website Agent` (17 KB), `Agents Social Agent` (15,7 KB) | 5 | Boven ~15 KB | inkorten na de opschoning hierboven | middel |
| 01 | Alle `Agents <naam>.md` (7) | 5 | Geen `> Map:`-regel, wel eigen Brand Core-regel | bewuste uitzondering (vault_nav.py); laten staan | hoog |
| 03 | `03 Denzel — Index` | 3,5 | Tabel 'Onder Denzel' mist de Ads Agent; status concept | bijwerken | hoog |
| 03 | `Kwaliteitslog Overzicht.md` | 4 | 'concept, nog niet in gebruik' sinds 02-10, 'Nog leeg'; noemt Content Agent | archiveren of vraag Lars | middel |
| 03 | `_archief/Huidig gebruik van Denzel` | 6 | Frontmatter heeft 2x `status:` | één sleutel | hoog |
| 01/03 | `Toetsregels`, `Mediabibliotheek`, `Routeringsgids`, Agents-bestanden | 3 | Status concept of 'ter beoordeling' sinds okt/nov terwijl ze in gebruik zijn | vraag Lars: op actief | middel |
| 02 | `_build/PROCEDURE.md` | 3,2 | Routine-prompts in `01_Agent_Infrastructuur\Routines\` (nu 02_Dashboard/Routines/); vault-pad 'Werk\HI-Grip-Vault-'; 'zonder uitzondering' terwijl acties.py sinds 30-11 notities met open P1/P2 vasthoudt; Video-ideeën ontbreekt; 20 KB | bijwerken en inkorten | hoog |
| 02 | `Routines/README.md` vs `PROCEDURE.md` C1 en `CLAUDE.md` §7.6 | 2 | README: ook 'de Stafchef van Denzel' mag afvinken; PROCEDURE/CLAUDE.md: alleen actiecontrole of een mens | vraag Lars, daarna alle drie gelijk | hoog |
| 02 | `Routines/Denzel-weekoverzicht.md`, `Routines/README.md`, `Routines/Productradar.md` | 3 | Stap '2b. Partnership: kandidaten beoordelen' en links naar `Agents Partnership Agent.md`; weekoverzicht 30-11 draaide nog zoekacties Lijn A/B; Productradar leest 05/Strategie | vraag Lars, daarna bijwerken | hoog |
| 02 | `Routines/Denzel-weekoverzicht.md` r.85 | 1 | Echte ordernummers en bedragen als voorbeeld in een prompt | voorbeeld neutraal maken | middel |
| 02 | `Weekoverzichten/Denzel Weekoverzicht — Routine.md` | 1,3,5 | Routinebeschrijving in een notitiemap; overlapt met Routines/Denzel-weekoverzicht; verouderde tijden en publish-uitleg | archiveren | hoog |
| 02 | `Routines/Denzel — aanpassen op info@.md`, `Routines/Denzel-weekoverzicht — origineel tot 2026-09-25.md` | 3,4 | Eenmalige, uitgevoerde instructie; origineel heeft 5 dode paden | archiveren | hoog |
| 02 | `Waar staat wat.md` | 3,2 | Bijgewerkt 02-10; noemt `01_Agent_Infrastructuur\Routines\`; verwijst naar 'CLAUDE.md §15' (er zijn 9); rijen over lokale .claude-mappen van één pc | herschrijven, machinerijen weg | hoog |
| 02 | `_geheugen/README.md` r.1 | 2 | 'Lees eerst ... ACTIEBACKLOG.md' tegenover 'nooit volledig lezen' (Routine-basisregels, CLAUDE.md §7.1) | 'zoek in' van maken | hoog |
| 02 | `_geheugen/actiecontrole.md` (117 KB), `seo.md` (33 KB), `growth-radar.md` (32 KB) | 5 | Ver boven ~15 KB, elke run gelezen | actueel + `_archief` | hoog |
| 02 | `Routines/SEO.md` (18 KB), `Routines/Denzel-weekoverzicht.md` (17,6 KB) | 5 | Boven ~15 KB, elke run gelezen | inkorten | middel |
| 02 | `Routines/Actiecontrole.md` r.93, `Routines/Routine-basisregels.md` | 3 | 'opruimen' zou alleen backlogpunten verplaatsen (sorteert en verwijdert ook notities); 'ACTIEBACKLOG 47 KB' (nu 67 KB) | bijwerken | hoog |
| 02 | `Routines/README.md` statustabel | 3 | SEO, Uitvoerder, Verbanden op 'Nog aanmaken op info@' terwijl SEO-notities binnenkomen; bijgewerkt 01-10 | vraag Lars, daarna bijwerken | middel |
| 02 | `_geheugen/strategie-maand.md` | 4 | Leeg; README noemt de routine 'Vervallen' | archiveren, README-rij weg | hoog |
| 02 | `_uitvoer/2026-10-11-live-fixes/`, `2026-10-12-blogs/`, `2026-10-19-beleidspaginas-concepten/` | 4 | Restanten van oktober (themabackup, dubbele blog-HTML); nog genoemd in backlog/OPDRACHTEN | vraag Lars, daarna archiveren | middel |
| 02 | Root: 2x leveranciers-xlsx, notities van 24-11 en 25-11 | 5 | Staan na de zondag-opruiming van 29-11 nog in de inbox | nagaan of de opruiming draaide | middel |
| 02 | Notities met links naar opgeruimde notities | 6 | `ruim_verwijzingen_op` schoont alleen frontmatter, niet wikilinks in de tekst | acties.py uitbreiden of laten staan (historie) | laag |
| 02 | `01_Agent_Infrastructuur/Beheer/vault_nav.py` | 5 | Telt onderzoeksnotities in themamappen als wezen (alleen `02_Dashboard/2*` uitgezonderd) en print geen lijst: 55 'wezen', waarvan 21 onderzoeksnotities en 7 in graphify-out/output | uitzondering voor themamappen + lijst printen | hoog |
| 04 | `Visuele Productie/` campagnemappen (Performance-Days, Meta-batch, Funnel v1/v2, Campagne-, Losse-ads, Rugby-checklist, Ads AB-test; ~130 MB) | 4,5 | Advertentiemateriaal en werkbestanden (render, py, html, json) in de Social-map; ads zijn sinds 16-11 Design (beeld) en Ads (tekst) | afgerond naar `_archief`, beeld naar Drive, lopend werk naar 07/09 | hoog |
| 04 | Performance-Days-2026-11 (20 .md) + `2026-11-05 Performance Days socialadvies` | 3 | Actie eindigt 30-11 | uitkomst (OORDEEL) in Ads Bouwboek, daarna archiveren | hoog |
| 04 | AB-ronde3/ronde1 (9x), BRIEF, SHORTLIST, PROMPT(S) (3x), AB-teens/CONCEPTEN | 4 | Tussenstappen; vier > 15 KB | archiveren, OORDEEL bewaren | hoog |
| 04 | `Ads Bouwboek — bewezen elementen` + 3x COPY.md + 2x Ontwerpfilosofie.md | 1 | Bouwboek vat die al samen; lessen uit Funnel-v2, Meta-batch, AB-teens ontbreken; 15,0 KB | COPY/Ontwerpfilosofie archiveren, nieuwe lessen in deelnotitie | hoog |
| 04 | `AB-claude/COPY` vs `ronde1/04_klant_scepticus` | 2 | 'Los betaal je €107,70' tegenover 'het anker is opgeblazen' | scepticus wint (eerlijk anker), regel naar Bouwboek | hoog |
| 04 | Funnel-v2, Rugby-checklist, Meta-batch COPY/UGC vs OORDEEL en Creatieve brief | 2 | '30 dagen retour' in ads tegenover 'pas gebruiken als /policies/refund-policy gelijk is' (zegt nog 14 dagen) | vraag Lars | hoog |
| 04 | `Caption Gids`, `Copy Bank`, `Testimonials & Social Proof` | 2 | '3000+ sporters' tegenover Feiten '3500+' | Feiten wint; getal weg, verwijzen | hoog |
| 04 | `Editing Stijl Gids Video`, `Tekst-overlay Gids` | 1,2 | 'Neon Geel #CCFF00 en Oranje' voor elke sport, 'Poppins Bold' voor koppen, tegen Logo & Kleurenpalet | merkregels weg, verwijzen naar Logo & Kleurenpalet | hoog |
| 04 | `Video Productie Checklist`, `Editing Stijl Gids`, `Video-agent Nulmeting` vs `Productieproces video ChatCut` | 2,3 | Drie montageroutes (Premiere, ffmpeg, ChatCut) | vraag Lars; waarschijnlijk ChatCut | middel |
| 04 | `Content Pillars`, `Platform Richtlijnen`, `Caption Gids`, `Content Strategie`, `CTA Bibliotheek` | 1,2 | Planningstabel letterlijk dubbel; drie indelingen naast elkaar (3 Buffer-tags, 4 types, 5 pilaren) | samenvoegen in Platform Richtlijnen / Caption Gids; indeling: vraag Lars | hoog |
| 04 | `Content Pillars`, `Campagneplan`, `CTA Bibliotheek`, `Content Strategie`, `Platform Richtlijnen` | 1 | Buffer-tag-ID's en handle buiten het feitenbestand; typfout en gedachtestreepje in CTA | weghalen, verwijzen | hoog |
| 04 | `Content Pillars`, `Losse-ads-2026-11-15/COPY` | 6 | Dood pad 'Content Agent/Soul Content Agent.md'; link naar niet-bestaande homepagenotitie | bijwerken | hoog |
| 04 | 36 campagne-.md | 5 | Geen frontmatter; CREATIEVE-RICHTING (43 KB), UGC-pakket (31 KB) | lost zich op met archiveren | hoog |
| 04 | Fonts en logo-kopieën (Meta-batch/fonts, Ads AB-test/fonts, _logo) | 1 | Kopieën van Poppins en logo die ook in 07 staan | één gedeelde assetmap | hoog |
| 04 | ~14 notities (Brand Sound, Editing, Tekst-overlay, Stock, Muziek & Licenties) | 3 | 'gebied: content-agent', 'via de Content Agent', bijgewerkt 01-10 | naar social-agent | hoog |
| 04 | `Testimonials & Social Proof`, `Template Overzicht`, `Emoji Gids` | 3,4 | Sinds augustus 'nog te vullen'/'nog invullen'; verwijst naar brandbook hfst. 05 | archiveren of sjabloon | hoog |
| 04 | `Creatieve brief — Grip-demo rugby`, `TikTok-referenties e-mail en copy`, `Bron - Copywriting video's` | 3,5 | Ads-test in Social; e-maildeel hoort bij Design; status concept vs 'v1.0 definitief' | verplaatsen / status bijwerken | middel |
| 05 | Hele map `05_Partnership_Agent/` (27 notities) | 3 | Agent vervallen 20-11; index beschrijft nog een actieve kennisbank | vraag Lars: kennismap zonder agent, submap onder Denzel of archief | hoog |
| 05 | `Voorbeelden Gevonden Organisaties (B2B Klanten)` en `(Events)` | 6,2 | Contactgegevens van derden; link naar `Agents Partnership Agent` kapot; >15 KB | persoonsgegevens eruit, daarna archiveren of verplaatsen | hoog |
| 05 | `Influencers_Creators/Zoek Script — broncode (back-up).md` (99 KB) | 4 | Code-back-up van vervallen agent; code staat op GitHub | archiveren | hoog |
| 05 | `Merk & Bedrijf Database`, `Retailer Database`, `Pipeline Tracker`, `Actieve Samenwerkingen (Events/B2B)` | 4 | Leeg of alleen instructie, 'Nog te bevestigen met lars' sinds augustus | archiveren | hoog |
| 05 | `Strategie/Overzicht`, `Doelen`, `Aanpak` | 3 | Geschreven voor de Partnership Agent; stand 01-10 | archiveren | hoog |
| 05 | `Strategie/2026-09-21-beachhead-rugby.md` | 2 | Adviesprijs '€ 17,99' tegenover Feiten (webshop €17,95, advies €19,95) | kopregel 'prijspeil sep-2026'; is onderzoek | middel |
| 05 | `Strategie/financieel-plan`, `upfront-bestelvolume` | 5 | Onderzoek, geen partnershipkennis; machinepad | verplaatsen (02_Dashboard of strategie), Agents Operations r.49 bijwerken | middel |
| 05 | `Partnership Voorwaarden Template.md` | 6 | Link naar `Agents Partnership Agent` kapot | verwijzing naar user.md | hoog |
| 08 | `Agent Werk & Kwaliteit Overzicht.md` (130 KB) | 5,6 | Index en soul zeggen 53 KB; sectie Partnership; links naar verwijderde weekoverzichten en audits | per agent splitsen, oud naar `_archief`, kapotte links platte tekst | hoog |
| 08 | `Agent Werk & Kwaliteit Overzicht.md` (enkele rijen) | 6 | Contactgegevens van derden en vermelding van minderjarige spelers; lokale xlsx-paden en thema-ID's | opschonen naar organisatienamen en totalen (AVG) | hoog |
| 08 | `2026-09-07-compliance-todo.md` en `Compliance To-Do Lijst.md` | 1 | Dezelfde lijst 2x (37 en 32 KB); machinepad van een andere gebruiker; `gebied: brand-core` | samenvoegen in Compliance To-Do Lijst, onderzoeksversie archiveren | middel |
| 08 | `Leerregels per Agent.md` (41 KB) | 3,1,5 | Sectie Partnership vervallen; regel 'analyseperiode t/m vandaag' bij Denzel én Ads; thema-ID in leerregel; intro noemt niet-bestaande sectie | Partnership naar `_archief`, dubbel samenvoegen | hoog |
| 08 | `Feedback & Iteratie Log.md` (57 KB) | 5,6 | Niet chronologisch; entries aug/sep; dood pad naar oud Partnership-identiteitsbestand | ouder dan oktober naar `_archief` | hoog |
| 08 | `Stappenplan — Verdere Bouw.md` | 3,2 | 'leidend', stand 19-10, profiel partnership, 'Operations: nog geen profiel' | archiveren en compact opnieuw | hoog |
| 08 | `Vault-controle/2026-11-25.md`, `2026-11-05-briefing-performance-days.md` | 3 | Concept; vraagt naar Partnership-instructies; Partnership-QA-kaart | afsluiten / archiveren | middel |
| 08 | `05`- en `08`-index | 5 | 05 beschrijft actieve agent; 08 noemt verkeerd formaat | bijwerken na besluiten | hoog |
| 06 | `Technisch/Technische Procedures.md` | 2,5 | Blok 30-11: 'live is nog steeds 205415153991'; tabel: live = 204874187079; 9 lagen 'Vorige stand' | tabel = laatste `theme list`, historie naar `_archief` | hoog |
| 06 | `Update Log`, `Conversie Optimalisatie Checklist`, SEO-audit 15-09, conversietest run-1, werkdossiers; skill `shopify-seo` | 1,3 | Oude thema-ID's buiten Technische Procedures | logs laten staan, elders verwijzen | hoog |
| 06 | `Analyse/Stand van Zaken — Werkdossier 2026-09-04` + `2026-09-04-werkdossier-stand-van-zaken` | 1,3 | Bijna gelijk; '2.000+' en 'besteldeadline 22:00' tegen Feiten | samenvoegen en archiveren | hoog |
| 06 | `Analyse/2026-09-03-analytics-kpi-meetgat.md` | 1,4 | Afgeleide kopie van `Analytics & KPI Dashboard`; machinepad | archiveren | middel |
| 06 | `Homepage Copy & Structuur`, `Conversie Optimalisatie Checklist`, `SEO Strategie & Keywords` | 2,3 | Open vraag 'homepage 2.000+, productpagina 1500+'; Feiten besliste 3500+ (11-10) | bijwerken, vraag sluiten | hoog |
| 06 | SEO-findings 25-09 (sxo, schema, geo, content, ecommerce), `Claude SEO Plugin` | 2 | 'vóór 22:00', '25% restocking fee', '€30 vs €35' tegen Feiten | kopregel 'achterhaald, zie Feiten' of archiveren | hoog |
| 06 | SEO-plannen: Strategie & Keywords, Claude SEO Plugin, audit 15-09, map SEO-audit 2026-09-25 (14), audit 30-11 | 1,3 | Drie generaties audits; Sitemap-notitie noemt 16-09 als 'volledige audit' | 15/16-09 archiveren, verwijzen naar 30-11 | middel |
| 06 | Blog SEO-plan (02-10), Blog uitrol (05-11), Blogonderwerpen extra, Blogplan briefs | 1 | Vier blogplannen; uitrol 'wijkt af van plan 2-10' | één blogplan, 2-10 archiveren | middel |
| 06 | `Strategie/Website Structuur & Sitemap.md` | 3 | Noemt `/products/hi-grip-gripsokken-1` als live; volgens Feiten een redirect | bijwerken | hoog |
| 06 | `E-mail Marketing/emails/` (23x rapport.md, _BRIEFING V1-V4) | 1,3 | V4 'geldt naast de eerdere'; rapporten concept 24-11 terwijl V3/V4 de bouw veranderden | V1-V3 archiveren, rapporten bundelen | middel |
| 06 | `emails/_upload`, `_build/render`, `screenshots/` (~107 MB) | 4 | Build-output in de notitiemap | naar Drive; scripts houden zonder machinepaden | middel |
| 06 | `E-mail Marketing/orderbevestiging/README.md` + `emails/orderbevestiging/` | 1,2 | Status 'voorstel, niet in Shopify' tegenover 'door Lars in Shopify gezet'; twee mappen | status bijwerken, samenvoegen | hoog |
| 06 | Performance Days / early access: drie-copyversies v1, v2, 4 early-access-notities, meetplan 05-11 | 3 | Concept, 'wacht op QA'; actie eindigt 30-11 | v1 archiveren, rest na evaluatie | hoog |
| 06 | `Productpagina-prototype` v1.0, v2.0-v2.7 (~85 MB) | 4 | v2.8 is actueel; oude versies met gekopieerde COPY/CRO/SEO.md en 18 machinepaden | naar Drive of archief | middel |
| 06 | `Landingspaginas-ads` v1.2-v1.7, `Homepage-prototype/v1.35` | 4 | Tussenversies (shopify-README werkt met v1.8 en v1.36) | naar Drive of archief | middel |
| 06 | `Homepage-prototype/shopify/README.md`, `v1.35/contract/RULES.md` | 6 | Map-regel naar '03 Website Agent — Index' (bestaat niet); verwijzing naar `~/.claude/CLAUDE.md` | bijwerken | hoog |
| 06 | Gebroken links (werkthema-vs-live 12-10, Week 2026-09-14, blogs-stappenplan, ads-funnel 29-10, seo-audit-weekdelta) | 6 | Doelen opgeruimd of hernoemd | platte tekst of nieuwe naam | middel |
| 06 | Update Log (28 KB), GEO Plan (28 KB), SEO-audit content (37 KB), `_build/README` (26 KB) en 8 andere | 5 | Boven ~15 KB | Update Log actueel + `_archief`, rest per hoofdstuk | hoog |
| 06 | Gedateerde onderzoeksnotities in 06 (SEO 2026-09-1x, werkdossiers, mailnotities) | 5 | Onderzoek hoort in 02_Dashboard | vraag Lars: verplaatsen | middel |
| 07 | `Ads-Workflow/Leerregels-Ads-Design.md` vs `Design DNA.md` | 2 | Leerregel keurt halftone en 'elke ad een eigen look' af; Design DNA (30-11) maakt halftone de handtekening | Design DNA wint; leerregels markeren als vervangen | hoog |
| 07 | `Leerregels-Ads-Design.md` vs `_archief/Leerregels-Ads-Design (vóór Design DNA)` | 1 | Twee even oude versies, actieve zonder vervangingskop | actieve inkorten tot vangnet | middel |
| 07 | `Leerregels-Ads-Design` r.10 vs `Logo & Kleurenpalet` | 2 | Rood accent voor rugby afgekeurd; palet: Tangerine #E10600 = Rugby | vraag Lars | middel |
| 07 | `Design Elementen.md` r.171-180 | 2,3 | Performance Days-uitzondering verloopt 30-11; 'oranje (pumpkin/tangerine)' terwijl Tangerine rood is; 'licht sjabloon royal' vs 'accent van de sport' | uitzondering archiveren; kleuren: palet wint; royal: vraag Lars | hoog |
| 07 | `07 Design Agent — Index`, `Ads-Workflow/README`, `Agents Design Agent` §4/§5 | 3 | 'Eerst Ads-Workflow lezen' en R1-R16 terwijl Creatieve loop + Design DNA sinds 30-11 leidend zijn; 'Referenties/ nog aanmaken' | bijwerken | hoog |
| 07 | `Ontwerpbestanden/Early-access-*` (5 versies) | 4 | Geen definitieve versie vastgelegd; v4 verworpen | archiveren; beeld naar Drive | hoog |
| 07 | `Early-access-E5-dubbel-OVERDRACHT-Claude.md`, `-VOORSTEL.md` | 4,2 | Kladje + voorstel met '1+1/3+3' terwijl Feiten 'x2, niet 1+1' zegt; actie voorbij | archiveren | hoog |
| 07 | `Email-Workflow/Performance-Days-publiek-mails-README` + `-v2-README` | 1,6 | v2 vervangt v1; machinepaden; geen frontmatter | v1 archiveren, paden weg | hoog |
| 07 | `Email-Workflow/README.md` vs Operations-log 17-11 | 2 | 'goedgekeurd (Super)' tegenover 'afgekeurd en gepauzeerd' | vraag Lars | middel |
| 07 | Poppins-ttf in 5 mappen (22 kopieën) | 1 | `_assets` mist juist BlackItalic | BlackItalic in `_assets`, rest archiveren | middel |
| 07 | `Inspiratie/Ontwerp-analyse.md` (21,5 KB) | 5,3 | Concept terwijl Design DNA haar 'Basis' noemt; > 15 KB | status bijwerken, splitsen | middel |
| 09 | `Rapporten/2026-11-23-campagnerapport/` (html + 17 jpg) | 5 | 09 hoort geen rapporten te hebben; notitie staat al in 02_Dashboard/Onderzoek | naar 02_Dashboard/Ads, jpg naar Drive | hoog |
| 09 | `Profiel/Ads Profiel — SOUL.md`, `Profiel/Ads Koppeling — Meta alleen-lezen.md` | 3,5,6 | 'nog niet live getest' (27-11 wel getest); dood pad naar ads-onderzoek; koppelingsnotitie in Profiel/ | bijwerken, naar Koppeling/ | hoog |
| 09 | Kennis: Ad Library-analyse (32 KB), Lessen media buyers (16,9 KB), Referentie meta-audit (18,6 KB) | 5 | Boven ~15 KB | splitsen | hoog |
| .claude | `.claude/agents/{b2b-klanten,influencer-creator,partnerships-events}-agent.md`, `.claude/skills/partnership-agent` | 3 | Horen bij vervallen Partnership Agent; verwijzen naar niet-bestaand bestand | na besluit Lars archiveren | hoog |
| .claude | `.claude/skills/denzel`, `website-agent` | 2,3 | '5 hoofdagents incl. Partnership', routering naar /partnership-agent; Design als sub-agent | bijwerken | hoog |
| .claude | `.claude/skills/shopify-design`, `video-productie` | 1,6 | Bevatten zelf kleuren/font; verwijzen naar `00_Brand_Core/Identiteit/Logo & Kleurenpalet.md` (staat in 07_Design_Agent) | kleuren eruit, juiste verwijzing | hoog |
| .claude | `.claude/skills/email-marketing`, `shopify-copy`, `shopify-cro` | 1,6 | Eigen toon- en merkregels, 'B2B-nurture via Partnership Agent', dode link | alleen verwijzing naar Agents Website Agent | middel |
| .claude | `.claude/agents/email-marketing-agent.md` + 3 QA/Ops-agentbestanden | 6,5 | Oude naam `Identiteit Website Agent.md`; machinepaden; enkele bestanden met eigen grenzen | bijwerken, grenzen naar Agents-bestand | middel |
| .claude | `.claude/skills/content-agent`, `design-taste-frontend-v1`, `prompt-master-patterns/-templates` | 1,4 | Alias, bewaarde oude versie, opgeknipte skill | archiveren / samenvoegen | hoog |
| .claude | ~25 generieke third-party skills (taste-, ui-, higgsfield-, imagegen-, caveman ...); 7 verwijzen naar niet-bestaand `product-marketing-context.md` | 4,6 | Geen HÏ Grip-inhoud; 9 > 15 KB met eigen fonts (Inter) die botsen met Poppins | vraag Lars: gedeelde vault of eigen ~/.claude | laag |
| alle | 38 notities met computerpaden (schijfletter plus gebruikersmap, of ~/.claude) (lijst: scan) | 5 | Tegen regel Lars 05-11 | pad vervangen door vault-relatief of plaatshouder | hoog |
| alle | 117 .md zonder frontmatter (vooral .claude 37, 04 36, 02 20, 09 14) | 6 | Grotendeels werkbestanden (COPY.md, README) en geheugen; geen fout voor routines | alleen bijwerken waar het een kennisnotitie is | laag |
