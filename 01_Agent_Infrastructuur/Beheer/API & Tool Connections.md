---
type: kennis
gebied: agent-infrastructuur
bijgewerkt: 2026-12-02
---

# API & Tool Connections

> Technische tool-regels die voor meerdere agents (kunnen) gelden — niet gebonden aan één hoofdagent. Agent-specifieke tool-afspraken (bv. het IG-zoekscript) blijven in het `Soul <Agent>.md` van die agent staan; hier komt het pas bij zodra een regel breder relevant wordt.

---

## Browser-automatisering — Chrome-kill regel

**Regel:** nooit alle Chrome-processen killen. Alleen het PID bijhouden van een door de agent zelf gestarte Chrome-instantie, en uitsluitend dat proces sluiten.

**Why:** een eerdere poging killte alle openstaande Chrome-vensters, inclusief die lars zelf open had staan — dat mag nooit meer gebeuren.

**Geldt nu voor:** Partnership Agent / Influencer & Creator Agent (IG-zoekscript). Van toepassing op elke toekomstige agent die zelf een browser aanstuurt.

---

## Tool-valkuilen voor sub-agents (testrun 17-9)

- **`higrip-vault` `search_files` mist bestaande bestanden** ("No matches found" op bestanden die er wel zijn). Agents zoeken vault-bronnen daarom met Glob op `**/Naam.md`. Alle 11 agents hebben hiervoor `Glob` gekregen en een vindregel in hun agent-bestand.
- **`[[wikilinks]]` zijn geen paden.** In de testrun meldden 3 agents bestaande, gevulde bronnen (Content Pillars, Tekst-overlay Gids, Content Strategie) als "bestaat niet" en gingen daarna gokken. Oorzaak: zelf een pad geraden uit de link.
- **Buffer:** eerst `get_account` voor het organisatie-ID (HÏ Grip = `69b6d476e4bc4b63e1f6854d`); een geraden ID geeft "Organization not found". Content Strategie- en Caption-agent hebben `get_account` + `list_channels` gekregen.
- **PageSpeed Insights-API zonder key → HTTP 429.** Vereist een gratis Google Cloud API-key van lars; nog niet aangemaakt.
- **Skills/plugins** zijn alleen aanroepbaar met de `Skill`-tool. Tot 17-9 had alleen de Design Agent die — de plugin-laag van de andere agents werd daardoor nooit echt gebruikt.

---

## Overpass API — lokale bedrijfsdata (gratis, actief)

**Status:** getest en werkend 2026-09-17. Geen API-key, geen account, geen kosten.

**Waarvoor:** de B2B Klanten Agent bouwt hiermee lokale lijsten van tennis-, padel-, rugby- en voetbalclubs en sportwinkels (kernsporten) uit OpenStreetMap-data. Pilates/sportscholen zijn gestopt (17-9).

**Endpoint:** `https://overpass.kumi.systems/api/interpreter` (mirror). De hoofdserver `overpass-api.de` is regelmatig overbelast en geeft dan "server is probably too busy" — de kumi-mirror werkte tijdens de test wel.

**Twee valkuilen die een lege response geven:**
1. **Zonder eigen User-Agent → HTTP 406.** Stuur altijd `-A "HiGrip-LeadResearch/1.0 (info@higrip.nl)"` mee.
2. **Hoofdserver overbelast → geen JSON maar een XML-foutpagina.** Val terug op de mirror.

**Limieten:** ~10.000 requests/dag, ~1 GB/dag, ~2 gelijktijdige queries per IP. Ruim voldoende voor on-demand leadonderzoek.

**Testresultaten (17-9):** beachhead-query (tennis/rugby/voetbal) in regio Rotterdam gaf **103 clubs — 77 voetbal, 19 tennis, 1 rugby — 43 met website**. Eerdere technische test op sportscholen: 71 resultaten. **Mirror is traag en wisselend:** zelfde query slaagde één keer en liep een andere keer na 50 s in een time-out — gebruik `--max-time 180` en probeer opnieuw bij een lege response. Rugby staat dun in OSM; aanvullen met websearch. Volledige query staat in Agents Partnership Agent van de Partnership Agent, sectie B2B Klanten Agent.

**Wat OSM niet geeft:** e-mailadressen, reviews, ratings. E-mail ophalen gaat via de `website`-URL uit het resultaat, met WebFetch.

**Licentie:** ODbL — bronvermelding "Data from OpenStreetMap" verplicht zodra een lijst extern gedeeld wordt.

**Tool-vereiste:** de `b2b-klanten-agent` heeft hiervoor de `Bash`-tool gekregen (17-9), uitsluitend voor deze queries.

---

## Apify — afgewezen (betaald)

**Status:** geïnstalleerd en weer verwijderd op 2026-09-17, op verzoek van lars.

**Waarom eruit:** Apify rekent **per run** af. Lars wil geen betaalde koppeling in de infrastructuur — alle andere koppelingen (GA4, Buffer, Shopify Dev, vault) zijn gratis.

**Wat het gekost zou hebben aan functionaliteit — en wat niet:**
- **B2B-leads: niets verloren.** De Apify-skill `apify-local-business-leads-osm` was feitelijk een betaalde wrapper om precies dezelfde OpenStreetMap-data die Overpass hierboven gratis levert.
- **Influencer-data: wél een gat.** `apify-influencer-brand-collabs` (branded-content-historie) en `apify-creator-emails` zijn niet gratis te vervangen — Instagram geeft engagement- en samenwerkingsdata niet vrij via een open API. De Influencer & Creator Agent blijft daarom op het eigen `ig_find_creators.py`-script draaien.

**Heroverwegen wanneer:** het volume aan influencer-outreach groot genoeg wordt dat handmatig profielen controleren meer kost dan een Apify-abonnement. Nu niet aan de orde.

---

## Shopify — Dev MCP (docs/Liquid-validatie)

**Status:** klaargezet 2026-08-01, wordt actief na herstart van de sessie/MCP-verbinding (zelfde patroon als de higrip-vault-fix).

- Wrapper: `<gebruikersmap>\.claude\shopify-dev-mcp.cmd` → `npx -y @shopify/dev-mcp@latest`
- Geregistreerd in `<gebruikersmap>\.claude\mcp.json` onder de naam `shopify-dev`
- Geen authenticatie nodig — alleen documentatie/GraphQL-schema/Liquid-validatie, **geen** toegang tot echte storedata of theme-bestanden

## Shopify — Admin API (theme-bewerking, nog niet actief)

**Status:** wachten op input van lars, kan niet door de agent zelf opgezet worden (vereist zijn Shopify-adminlogin).

**Waarom geen kant-en-klare MCP-server:** de bekendste community-server (GeLi2001/shopify-mcp) ondersteunt alleen producten/klanten/orders/metafields/inventory/tags — geen theme-assets.

**Correctie 2026-08-01 (2x):**
- Eerste poging (custom app via Dev Dashboard, OAuth client ID/secret) bleek onnodig omslachtig — tokens verlopen na 24 uur, scopes zitten verstopt in de "Versions"-pagina.
- Tweede doodlopend spoor: het "App-automatiseringstoken" (App Automation Token) uit de Dev Dashboard — dat is uitsluitend voor Shopify CLI om app-code/extensies te deployen, geeft geen store-/thema-data-toegang.
- **Uiteindelijke, simpele weg: de officiële Shopify App Store-app "Theme Access".** Geen Dev Dashboard, geen OAuth, geen scopes-scherm.

**Wat lars moet doen (eenmalig, ±2 min):**
1. Shopify App Store → zoek "Theme Access" → App toevoegen → installeren op de higrip.nl-store (gewone app-install)
2. In de app: "Create theme password" → genereert een token (`shptka_...`), scope is standaard `write_themes` (bevat ook read)
3. Token **niet** in vault/chat plakken — als lokale environment variable zetten, bv. `[Environment]::SetEnvironmentVariable("SHOPIFY_THEME_TOKEN","shptka_xxx","User")`, daarna sessie herstarten
4. Shop-domein (`iets.myshopify.com`) en het theme-ID van het duplicate/testtheme (Horizon 4.1.3) doorgeven — theme-ID staat in de URL van de Theme Editor

Deze token werkt zowel als `X-Shopify-Access-Token`-header voor directe Admin REST Asset API-calls als voor Shopify CLI (`SHOPIFY_CLI_THEME_TOKEN`) — geen verval zoals bij de OAuth-route hierboven. De eerder aangemaakte custom app in de Dev Dashboard is niet meer nodig, mag blijven staan of verwijderd worden.

**Root cause gevonden 2026-08-02: geblokkeerd door het Shopify-abonnement, niet door het token.** HÏ Grip staat op het **Starter-abonnement** (goedkoopste tier). Getest met 2 verse Theme Access-tokens, zowel via directe Admin REST-calls als via de officiële Shopify CLI — allebei gaven exact dezelfde 401 "invalid access token", ook al was de app correct geïnstalleerd en het wachtwoord correct via de e-maillink onthuld. Shopify-docs bevestigen: op Starter is maar één thema (**Spotlight**) volledig bruikbaar en is er geen volledige thema-personalisatie/API-toegang — Shopify blokkeert dit blijkbaar met een generieke auth-fout i.p.v. een duidelijke "niet beschikbaar op je plan"-melding. Het huidige concept-thema **Horizon 4.1.3** valt hier dus buiten.

**Consequentie:** programmatische thema-bewerking via API/CLI zit vast totdat het abonnement wordt geüpgraded (Basic of hoger). Tot die tijd: checklist-content (title-tag, JSON-LD, alt-teksten, FAQ-schema) moet handmatig door lars in de Shopify Theme Editor/code-editor geplakt worden — die blijft wel gewoon werken, alleen de 3rd-party Admin API/CLI-route niet.

**Doorbraak 2026-08-02: native CLI-login werkt wel.** Niet via een Theme Access-apptoken, maar via `shopify theme list --store hi-grip.myshopify.com` zonder `--password`-flag — dit triggert een normale device-code browserlogin als lars zelf (`shopify auth login`-stijl), geen appinstallatie nodig. Dat spoor werd NIET geblokkeerd door het Starter-abonnement (in tegenstelling tot de Theme Access-app). Voorwaarden om dit te laten werken:
- Shopify CLI globaal geïnstalleerd (`npm install -g @shopify/cli`) — gedaan
- Officieel Shopify Liquid VS Code-extensie (`Shopify.theme-check-vscode`) — gedaan
- PowerShell execution policy stond op Restricted, blokkeerde de npm-gegenereerde `shopify.ps1`-wrapper — opgelost met `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- Login gebeurt interactief via device-code + browser, moet dus door lars zelf in zijn eigen zichtbare terminal (niet iets wat de agent zelf non-interactief kan draaien)

> ⚠️ **Verouderd (17-9):** de ID's hieronder kloppen niet meer. Actueel (12-10): werkthema `202398040391`, live `202394272071` — zie [[Technische Procedures]], de enige plek voor actuele ID's.

**Thema-lijst opgehaald (2026-08-02) — zie [[Technische Procedures]] voor de volledige, dwingende regel:** de store heeft 10 thema's. Alleen **#198505464135 "HÏ Grip website AI Workspace"** mag bewerkt worden. Live (**#198094127431**, nooit aanraken) en de overige 8 oude/duplicate thema's zijn allemaal uitgesloten.

**Belangrijke beperking:** Shopify kent geen "alleen theme X"-scope — een token met `write_themes` kan technisch elk theme bewerken, ook het live theme. De grens "nooit live, altijd apart theme" blijft dus afspraak/discipline (zie [[Technische Procedures]] en [[Goedkeuringsworkflow]]), geen technische restrictie van Shopify zelf.

## Google Analytics 4 (GA4) — ✅ ACTIEF sinds 2026-08-30

> Koppeling `analytics-mcp` draait en is getest (`/mcp`: connected). Runbook + from-scratch-stappen: `analytics-mcp-setup.md` in de HI-Grip-claude-setup repo. De uitzoekgeschiedenis hieronder blijft staan als context.

**Eindopzet (2026-08-30):**

| Onderdeel | Waarde |
|---|---|
| Server | `analytics-mcp` 0.7.0 (officiële `google-analytics-mcp` van Google), via `pipx` → `<gebruikersmap>\.local\bin\google-analytics-mcp.exe` |
| Wrapper | `<gebruikersmap>\.claude\analytics-mcp.cmd` (zet `GOOGLE_APPLICATION_CREDENTIALS` + `GOOGLE_CLOUD_PROJECT`) |
| Config | geregistreerd in **`<gebruikersmap>\.claude.json`** (dat leest de VS Code-extensie) én in `<gebruikersmap>\.claude\mcp.json` (CLI/SDK) |
| Auth | **service account** `ga4-mcp@higrip-analytics.iam.gserviceaccount.com`, key op `<gebruikersmap>\.claude\ga4-mcp-key.json` (secret — niet in vault/repo), toegevoegd als Viewer op de GA4-property |
| Cloud project | `higrip-analytics` — API's aan: `analyticsdata.googleapis.com`, `analyticsadmin.googleapis.com` |
| GA4 property | `www.higrip.nl` = `properties/476032345` |
| Tools | `run_report`, `run_realtime_report`, `run_funnel_report`, `run_conversions_report`, `get_account_summaries`, `get_property_details`, `get_custom_dimensions_and_metrics`, `list_google_ads_links`, `list_property_annotations` |

**macOS (Mac van Timo, ingesteld en getest 02-12-2026):**
- **Eigen sleutel per apparaat.** Elke computer krijgt een eigen JSON-sleutel van hetzelfde serviceaccount `ga4-mcp`: zelfde rechten, zelfde data. Raakt een computer weg, dan trek je alleen die sleutel in en blijven Lars en de routines werken. Google geeft een sleutel maar één keer af, dus kopiëren tussen computers is niet nodig. Sleutel van de Mac van Timo: ID begint met `3c5e12dfe771` (aangemaakt 02-12-2026). Een sleutel-ID is niet geheim; de sleutel zelf nooit in de vault, mail, Drive of chat.
- **Sleutel maken** (door iemand met toegang tot project `higrip-analytics`): Google Cloud, IAM en beheer, Serviceaccounts, `ga4-mcp`, tabblad Sleutels, Sleutel toevoegen, Nieuwe sleutel maken, JSON. Bestaande sleutels laten staan.
- **Plek:** `~/.claude/ga4-mcp-key.json`, alleen leesbaar voor de eigen gebruiker (`chmod 600`). `02_Dashboard/_tools/google_data.py` zoekt daar ook vanzelf.
- **Python:** macOS heeft Python 3.9, `analytics-mcp` vraagt 3.10 of hoger. Zonder beheerdersrechten: `python3 -m pip install --user uv`, daarna `~/Library/Python/3.9/bin/uv tool install --python 3.12 analytics-mcp` (zet `analytics-mcp` in `~/.local/bin`).
- **Registreren** (gebruikersscope): `claude mcp add --scope user analytics-mcp -e GOOGLE_APPLICATION_CREDENTIALS=<gebruikersmap>/.claude/ga4-mcp-key.json -e GOOGLE_CLOUD_PROJECT=higrip-analytics -- <gebruikersmap>/.local/bin/analytics-mcp`. Controle: `claude mcp list` toont `analytics-mcp` als Connected; `get_account_summaries` toont property `476032345` met `can_edit: false`. Start op de Mac in ongeveer 2 seconden.

**Afwijkingen van het oorspronkelijke plan:**
- **Geen `gcloud auth application-default login`** (stap 3 van de oude checklist). Google blokkeert de scope `analytics.readonly` voor de gedeelde gcloud client-ID ("deze app is geblokkeerd"). Daarom een **service account met JSON-key** — omzeilt de scope-blokkade en is robuuster voor een achtergrond-MCP (geen token-verval).
- **Nieuwe MCP-servers moeten in `~/.claude.json`**, niet (alleen) in `~/.claude/mcp.json` — de VS Code-extensie leest `~/.claude.json`. Kostte een extra herstart-ronde om te vinden.
- Server start traag (~15-20s door z'n ADK-framework); bij connect-timeout `MCP_TIMEOUT=60000`.

**Datagat ontdekt bij de eerste test:** de GA4-property is niet nieuw — er zit data in van **~2025-03-13 t/m 2025-12-31** (~250 sessies/mnd), daarna **dood vanaf ~2026-01-01** (tag verdween, waarschijnlijk door een thema-republicatie / app-wijziging) tot heropgekoppeld op 2026-08-30 via de Shopify Google & YouTube-integratie. Lars' waarneming "geen data over 28 dagen" klopte dus. Verse data van 30-8 verschijnt pas na 24-48u in de standaardrapporten (realtime werkte meteen: 2 users). Kanaalmix mrt–dec 2025: Direct 1083 / Organic Search 829 / Organic Social 360 / Referral 258 sessies — hoge Direct-share = vermoedelijk untagged social/influencer (raakt het kanaal→identiteit-gat uit [[Website Doel & KPI's]]).

**Aanvullend: Microsoft Clarity** (via de gratis "Microsoft Clarity: AI Insights" Shopify-app) is los hiervan opgezet als kwalitatieve laag (sessierecordings, heatmaps, AI-frictiesamenvattingen) en gekoppeld aan GA4. Vervangt GA4 niet — het is de "waarom"-laag naast GA4's "wat". Cookies (`_clck`, `_clsk`) → moet in de cookiebanner / achter consent (AVG).

---

### Uitzoekgeschiedenis (context, afgerond)

**Status 2026-08-02:** al gedaan door de agent (geen login voor nodig): `pipx` geïnstalleerd, **Google Cloud CLI (`gcloud`)** geïnstalleerd via winget.

**Nog te doen door lars zelf (browser-login, kan niet door de agent):**
1. `gcloud init` — inloggen, Google Cloud-project kiezen/aanmaken
2. In dat project 2 API's enablen: **Google Analytics Admin API** + **Google Analytics Data API**
3. `gcloud auth application-default login --scopes=https://www.googleapis.com/auth/analytics.readonly,https://www.googleapis.com/auth/cloud-platform` — print een **"Credentials saved to file: ..."**-pad, dat heeft de agent nodig
4. In GA4 zelf (Beheer → Property Access Management) checken dat lars' Google-account minimaal Viewer is op de higrip.nl-property
5. GA4 **Property-ID** opzoeken (Beheer → Property-instellingen)

Zodra lars project-ID, credentials-pad en Property-ID doorgeeft: agent registreert de `analytics-mcp`-server (pipx-package, zelfde `mcp.json`-patroon als `shopify-dev`) en de koppeling is actief.

**Doel:** dit voedt de diagnostische KPI-laag uit [[Website Doel & KPI's]] (funnel-drop-off, cart-abandonment, etc.) — los van maar aanvullend op de Shopify-thema-toegang in [[Technische Procedures]].

**Correctie 2026-08-21 — het alternatief "gewoon Shopify's eigen orderdata/reports gebruiken" bleek geen shortcut:**
- De eerder genoemde `shopify store execute`/`shopify store auth` bestaat niet (meer) — het juiste commando is **`shopify app execute`**, en dat vereist een geregistreerde custom app met scopes, geïnstalleerd op de store (dezelfde soort custom-app-setup als de afgevallen OAuth-poging hierboven, niet de simpele native theme-login).
- Shopify's eigen Reports/ShopifyQL-API (`shopifyqlQuery`) — die de Analytics-rapporten (sessies, funnel, top-pagina's) programmatisch zou kunnen ontsluiten — vereist naast de `read_reports`-scope ook **"Level 2 access to protected customer data"**: hetzelfde goedkeuringsproces bij Shopify als voor `read_orders`/`read_customers`. Geen garantie op snelheid of uitkomst.
- lars stelde voor om Shopify's Analytics-dashboard (in de Admin, zelf aan te klikken: sessies per pagina, funnel) gewoon handmatig te exporteren (CSV) i.p.v. een API-koppeling te bouwen — dat werkt, maar is niet automatisch.
- Onderzocht: betaalde Shopify-reporting-apps (bv. Better Reports, €5–30/mnd) kunnen wél automatisch een CSV mailen op schema — reële, terugkerende kosten, en vereist nog een stap om die e-mail bij de agent te krijgen.
- **Beslissing 2026-08-21 (lars):** toch GA4 opzetten (zie hieronder) — vermoedelijk de goedkoopste échte automatische route, want de Google Cloud-"betaalstap" is naar verwachting een kaart-op-bestand-vereiste zonder echte kosten bij dit gebruiksniveau, niet een abonnement.

## Buffer (social planning + ideeën) — ✅ ACTIEF sinds 2026-09-01

> MCP-koppeling `buffer` staat en is getest (token geverifieerd, `get_account` gaf het HÏ Grip-account terug). Wordt volledig actief in Claude Code na een herstart (zelfde patroon als GA4 / `shopify-dev`); tot die tijd bereikbaar via directe JSON-RPC-calls naar de endpoint.

**Waarvoor de Content Agent Buffer gebruikt:**
- **Planning / inplannen** — de échte contentkalender staat hier, niet in de vault (zie [[Content Kalender Template]]). Posts plannen en herschikken per kanaal.
- **Ideeën wegzetten** — losse content-ideeën in de idea-kolommen (idea groups), optioneel met tags.
- **Vastleggen wat een idee nodig heeft** — per idee noteren welke copy / beeld / video nog gemaakt moet worden voordat het ingepland kan worden.
- **Analytics uitlezen** — geaggregeerde post-metrics per kanaal over een periode (feedbackbron, zie kwaliteitsreview 25-08).

**Eindopzet (2026-09-01):**

| Onderdeel | Waarde |
|---|---|
| Server | `buffer` — HTTP MCP-transport, endpoint `https://mcp.buffer.com/mcp` (officiële Buffer MCP-server, gelanceerd 27 mei 2026, werkt op elk abonnement incl. gratis) |
| Auth | **API-key als Bearer-token** (aangemaakt op `https://publish.buffer.com/settings/api`). Opgeslagen als `headers.Authorization` in `<gebruikersmap>\.mcp.json` én `<gebruikersmap>\.claude\mcp.json`, en als env `BUFFER_ACCESS_TOKEN` in `<gebruikersmap>\.claude\settings.local.json`. Secret — **niet in vault/repo**. |
| Config | geregistreerd als `buffer` in beide `mcp.json`-bestanden (zelfde patroon als `shopify-dev` / `analytics-mcp`). Als de VS Code-extensie 'm niet oppikt: ook in `<gebruikersmap>\.claude.json` zetten (zoals bij `analytics-mcp` bleek). |
| Account | HÏ Grip (`info@higrip.nl`), org-id `69b6d476e4bc4b63e1f6854d`, tijdzone Europe/Amsterdam, week start maandag |
| Planlimieten | 3 kanalen, 10 geplande posts, 3 tags, 100 ideeën |
| Tools | `get_account`, `list_channels`, `get_channel`, `list_posts`, `get_post`, `create_post`, `edit_post`, `delete_post`, `list_idea_groups`, `list_ideas`, `create_idea`, `get_aggregated_post_metrics`, `list_post_templates` + `get_` / `create_` / `update_` / `delete_post_template`, `introspect_schema`, `execute_query`, `execute_mutation` |

**Grens:** publiceren blijft **"altijd overleg vooraf"** — de Content Agent mag posts/ideeën opstellen, plannen en analytics lezen, maar zet nooit zelf de publiceer-stap (zie [[Agents Social Agent]]). `create_post` als directe publish-actie en `delete_post` alleen na akkoord van lars.

**Sluit twee bekende blockers:**
- "Buffer ✗" uit de kritische kwaliteitsreview van 25-08 → nu de 2e van de 3 ontbrekende feedbackbronnen dicht (GA4 ✅ / Buffer ✅ / volledige Shopify-data ✗).
- De reden waarom Content Agent's contentkalender-automatisering niet gebouwd kon worden (zie [[Stappenplan — Verdere Bouw]]) — de routine kan nu wél zien wat er al gepland staat. De inhoudelijke reden (lars wil eerst intern afstemmen) staat los daarvan nog open.

---

## Bigin (B2B CRM) — 🟡 KLAARGEZET 2026-09-02 (lars regelt de MCP-koppeling zelf)

> Voor de B2B-tak wordt **Bigin by Zoho CRM** gebruikt. De Partnership Agent / sub-agent **B2B Klanten Agent** (Lijn A) krijgt hier toegang toe zodat hij ziet wat het team met de aangedragen leads doet. Lars zet de MCP-koppeling zelf op; deze notitie legt het rechtenmodel en de sloten vast.

**Waarvoor de Partnership Agent Bigin gebruikt:**
- **Meelezen** — contacten, bedrijven, pipeline/deals + stages, taken, events, calls, notities. Voedt o.a. de wekelijkse pipeline-rapportage aan lars (zie Agents Partnership Agent sectie E).
- **Prospects toevoegen** — nieuwe potentiële klanten aan het **begin van de funnel** aanmaken (nieuw contact / bedrijf / pipeline-record in de eerste stage van de intake-pipeline).

**Rechtenmodel — lezen alles, aanmaken alleen top-of-funnel, verder niets:**

| Actie | Mag |
|---|---|
| Alle B2B-data lezen | ✅ |
| Nieuw contact / bedrijf / pipeline-record aanmaken (eerste stage intake-pipeline) | ✅ |
| Bestaand record bewerken, van stage veranderen, notitie/activiteit aanpassen | ❌ |
| Iets verwijderen, converteren, bulk-updaten | ❌ |

**Drie sloten (laag 1 is de echte grendel; met 1 + 2 is 3 overbodig):**

1. **Bigin custom-profiel** voor de gekoppelde gebruiker (bv. "MCP Prospecting"): Contacts / Companies / Pipelines = **View + Create aan, Edit + Delete uit**; alle overige modules (Notes, Activities, Dashboards, Settings) = **alleen View**. Create/Edit/Delete/View zijn per module los instelbaar in Bigin — Bigin weigert dan zelf elke bewerking/verwijdering, ongeacht welke tool het probeert.
2. **Tool-selectie in de Zoho MCP-server** — alleen de ophaal-tools + "Create Contact / Create Company / Create Pipeline record" toevoegen; géén update-/delete-/convert-/stage-tools. De server mist dan de mogelijkheid om te bewerken.
3. *(optioneel, alleen met een eigen mini-MCP-server i.p.v. de Zoho-portal)* **OAuth-scopes** = `ZohoBigin.modules.{contacts,accounts,deals}.CREATE` + `.READ`, en `.READ` op de rest — nergens `.WRITE` / `.UPDATE` / `.DELETE` / `.ALL`. De officiële Zoho MCP-portal geeft geen scope-keuze (all-or-nothing per gebruiker), dus laag 3 vereist maatwerk.

**Kosten:** Zoho MCP zit in élke Bigin-editie inclusief de gratis; geen aparte kosten, loopt binnen de bestaande API-limieten. Geen plan-blokkade zoals bij Shopify.

**Wat lars doet (regelt hij zelf):**
1. Custom-profiel + koppel-gebruiker in Bigin aanmaken volgens slot 1.
2. Op het Zoho MCP-portaal een MCP-server bouwen, service = Bigin, alleen de tools uit slot 2 aanvinken, autoriseren met die gebruiker.
3. MCP Server-URL doorgeven (zit er een token in: als env-var, niet in vault/chat — zelfde patroon als Buffer/GA4).

**Wat de agent daarna doet:**
- Registreren als `bigin` in `<gebruikersmap>\.claude.json` én `<gebruikersmap>\.claude\mcp.json` (HTTP MCP-transport, zelfde patroon als `buffer`).
- OAuth-autorisatie via `/mcp` in een **interactieve** Claude Code-sessie (kan niet non-interactief), daarna herstart → actief.

**Open beslissing — waar landen agent-prospects:**
- **A (aanbeveling)** — aparte pipeline "Prospecting" / "Nieuwe leads", zodat agent-invoer gescheiden blijft van deals waar het team aan werkt.
- **B** — eerste stage van de bestaande B2B-pipeline.
- Bepaalt de exacte profiel-config en de instructie in de Agents Partnership Agent.

**Gedragsregel** (staat ook in de Agents Partnership Agent): altijd eerst zoeken, alleen aanmaken als geen duplicaat; nieuwe records altijd in de eerste stage; nooit bestaande records aanraken. Sluit aan op de bestaande grens "outreach versturen = overleg vooraf".

---

## Watch-skill (video-analyse) — ✅ ACTIEF sinds 2026-09-16

> Claude Code-plugin `claude-video` (bradautomates/claude-video), geeft de Content Agent het `/watch`-commando: een video-URL of lokaal bestand + vraag erbij, Claude analyseert 'm frame-voor-frame + transcript.

**Waarvoor de Content Agent dit gebruikt:**
- Concurrent-/trend-video's (TikTok/Reels) analyseren op hook, opbouw, tekst-overlays, sound-gebruik
- Eigen video's controleren vóór publicatie (klopt de hook, is de tekst leesbaar, timing)
- Losse vragen over de inhoud van een video beantwoorden ("wat gebeurt er rond 0:15", "wat wordt er gezegd")

**Hoe het werkt:** `yt-dlp` (download + ondertitels) → `ffmpeg` (frames extraheren) → Whisper API (Groq/OpenAI) als fallback-transcript wanneer er geen native captions zijn. Alleen de audio gaat naar de Whisper-API, nooit de video zelf; geen platform-login of posting.

**Installatie (2026-09-16):**

| Onderdeel | Waarde |
|---|---|
| Installatiepad | losse Claude Code CLI (`npm install -g @anthropic-ai/claude-code`) — de VS Code-extensie ondersteunt `/plugin`-commando's zelf niet, maar gebruikt wel dezelfde gedeelde plugin-config (`~/.claude/plugins`), dus `/watch` werkt ook daar |
| Marketplace + install | `/plugin marketplace add bradautomates/claude-video` gevolgd door `/plugin install watch@claude-video` |
| Dependencies | `ffmpeg`/`ffprobe` (winget: `Gyan.FFmpeg`) + `yt-dlp` (winget: `yt-dlp.yt-dlp`) — geïnstalleerd |
| Config | `~/.config/watch/.env` (detail-niveau, optionele Whisper-API-key) |

**Open:** Whisper API-key (Groq of OpenAI) nog niet gezet — zonder key werkt `/watch` alleen met native ondertitels; anders frames-only (geen transcript) als die ontbreken.

---

## Claude-SEO plugin (SEO Agent) — ✅ ACTIEF sinds 2026-09-16

> Claude Code-plugin `claude-seo` (AgriciDaniel/claude-seo), geeft de SEO Agent het `/seo`-commando: 24 sub-skills + 18 sub-agents voor technische SEO, content-kwaliteit (E-E-A-T), schema-markup, sitemaps, performance (CWV/INP), GEO/AI-search-optimalisatie, lokale SEO en e-commerce SEO.

**Waarvoor de SEO Agent dit gebruikt:**
- `/seo audit <url>` — volledige site-audit met parallelle subagents + SEO Health Score (0-100)
- `/seo page <url>` — diepe analyse van één pagina
- `/seo schema <url>` — structured data detecteren/valideren/genereren
- `/seo content-brief` — SEO-briefs met doelkeywords, outline, interne links
- `/seo geo <url>` — AI Overviews/ChatGPT/Perplexity-optimalisatie

**Installatie (2026-09-16):** via de terminal-sessie (losse CLI, zelfde reden als bij [[API & Tool Connections#Watch-skill (video-analyse)|de watch-skill]] — `/plugin` werkt niet in de VS Code-extensie zelf, wel gedeeld via `~/.claude/plugins`):
```
/plugin marketplace add AgriciDaniel/claude-seo
/plugin install claude-seo@agricidaniel-claude-seo
/seo setup
```
`claude-seo doctor --json` bevestigt: runtime ready (Python 3.12, Chromium ready).

**Google-koppeling: eigen, nog niet actief.** Deze plugin gebruikt een **eigen** credential-bestand (`~/.config/claude-seo/google-api.json`), los van de al werkende `analytics-mcp`-koppeling (zie hierboven) — hergebruikt die dus niet automatisch. Zonder key/OAuth werken PageSpeed Insights, CrUX, Search Console, Indexing API en GA4-data binnen deze plugin niet; de audit draait dan zonder de `seo-google`-subagent. Optioneel later op te zetten: `google_auth.py --setup` voor instructies, of de bestaande GA4 service-account-key hergebruiken indien de plugin dat toestaat.

**Publiceer-grens:** deze plugin kan in theorie via de Google Indexing API pagina's aanmelden bij Google — dat mag alleen na expliciet akkoord van lars, nooit automatisch tijdens een audit of setup (zelfde "altijd overleg vooraf"-regel als publiceren via Buffer).

---

## Skills uit TikTok-tip "10 Claude skills" — ✅ GEÏNSTALLEERD 2026-12-07

Bron: TikTok-carrousel @artemnovitckii (10 skills). Elke repo gekloond en statisch gecontroleerd vóór installatie: scripts, hooks, netwerkcalls, verborgen Unicode en prompt-injectie. Geen malware gevonden.

| Skill | Repo | Status | Waar |
|---|---|---|---|
| obsidian-markdown, obsidian-bases, json-canvas, defuddle, obsidian-cli | kepano/obsidian-skills (MIT) | geïnstalleerd, alleen Markdown | vault `.claude/skills/` (team + routines) |
| 12 marketingskills: ad-creative, ai-seo, customer-research, influencer-marketing, lead-magnets, referrals, popups, competitor-profiling, marketing-ideas, launch, offers, community-marketing | coreyhaines31/marketingskills (MIT) | geïnstalleerd zonder evals; context via `.claude/product-marketing.md` (verwijst naar vault) | vault `.claude/skills/` |
| unslop | heydamir/unslop (CC BY 4.0) | geïnstalleerd; scripts draaien lokaal (Chrome-snapshot, ffmpeg), geen upload | vault `.claude/skills/` |
| i-have-adhd | ayghri/i-have-adhd (MIT) | geïnstalleerd als skill, niet always-on | `~/.claude/skills/` (Lars) |
| planning-with-files | OthmanAdi/planning-with-files (MIT) | geïnstalleerd; hooks lokaal, alleen actief bij `task_plan.md`; werkbestanden staan in `.gitignore` | `~/.claude/skills/` (Lars) |
| prompt-master, skill-creator | - | stond al | - |
| understand (Understand-Anything) | Egonex-AI | niet geïnstalleerd: dubbel met graphify, trekt veel Python-pakketten | - |
| brag | latent-spaces/brag | niet geïnstalleerd: lanceringsvideo voor softwareprojecten, past niet bij HÏ Grip | - |
| mem-search (claude-mem) | thedotmack/claude-mem | niet geïnstalleerd: achtergrondproces dat alle sessies opslaat, PostHog-analytics en optionele cloudsync (cmem.ai); botst met AVG en "vault boven geheugen" | - |

Bestaande versies van copywriting, copy-editing, content-strategy, co-marketing, events en marketing-psychology wijken af van de repo en zijn bewust niet overschreven.

## Nog aan te vullen

- Overige tool/API-koppelingen zodra ze ontstaan

---

## Gerelateerde bestanden

- [[Agent Hiërarchie & Structuurschema]]
- [[Agent Hiërarchie & Structuurschema]]
- [[Technische Procedures]] — De uiteindelijke werkende procedure (Shopify CLI + native login) die uit dit hele uitzoekproces kwam

> Map: [[01 Agent Infrastructuur — Index]]
