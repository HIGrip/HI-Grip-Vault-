---
type: kennis
gebied: website-agent
bijgewerkt: 2026-10-29
---

# Technische Procedures — Website Agent

> Hoe de agent daadwerkelijk in Shopify-code werkt. Voor wie dit mag beoordelen/goedkeuren: zie [[Agents Website Agent]] en [[Goedkeuringsworkflow]]. Voor hoe de toegang tot stand kwam (en wat NIET werkte): zie [[API & Tool Connections]] in 01_Agent_Infrastructuur/Beheer.

---

## Harde regel — theme-ID's (nooit negeren)

> **Toegevoegd 2026-12-04 (`theme list`, homepage funnel):** nieuw werkthema **`206120517959` "Homepage funnel 04-12-2026"** (unpublished, kopie van live `205814956359` "Live Website 1-12-26"; lokale kopie met git: `<gebruikersmap>\Werk\theme-homepage-funnel`). Plan: [[2026-12-04-homepage-funnel-plan]]. Live blijft `205814956359`; protect live altijd op rol.

> **Toegevoegd 2026-12-04 (PageSpeed-fixes, `theme list`):** live is nog steeds **`205814956359` "Live Website 1-12-26"**. Nieuw testthema **`206121042247` "PageSpeed fixes 04-12-2026"** (unpublished, kopie van live op 4-12; lokale kopie met git: `<gebruikersmap>\Werk	heme-pagespeed`). Wijzigingen: vier kleine CSS-bestanden (hi-sale-price, hi-headings, hi-app-fixes, hi-perf) inline via `snippets/hi-inline-css.liquid`; op de homepage `hp-home.css` gesplitst in `hp-home-top.css` (tokens + hero, blokkerend) en `hp-home-rest.css` (secties 02 t/m 14, async); geluidsknop hp-06 krijgt een standaardlabel. Let op: wie `hp-home.css` opnieuw bouwt (build.py), moet de split ook opnieuw maken (regel 1–264 = top). Beelden bewust niet opnieuw gecomprimeerd (Lars: scherpte mag niet veranderen; de CDN comprimeert elke upload opnieuw). Livegang alleen op opdracht van Lars, losse bestanden overzetten. **Aanvulling 4-12 middag (productpagina 2.0):** `snippets/hi-srcset.liquid` (nieuw; responsieve srcset via CDN-`&width=`, origineel blijft de grootste stap, dus geen scherpteverlies), `sections/hi-pdp-buy/-sports/-proof/-reviews/-end.liquid` (srcset, kleine thumbs via `&width=`, width/height op logo's en foto's, maatlade en sticky balk `inert`), `assets/hi-pdp.js` (inert wisselen; 360-frames op mobiel 900px), `assets/hi-pdp.css` (`--ink-mute` #8a8a8c → #6b6b6d voor contrast), `layout/theme.liquid` (`product-improvements.css` niet meer op template `performance-grip-socks-2`, gebruikt er geen klasse uit), `sections/footer-group.json` (footerkopjes `<h4>` → `<p>`, zelfde stijl via type_preset). PageSpeed Insights kan een previewthema niet meten (laadt altijd live), dus de score is pas na livegang te meten. **Live gezet 4-12 ca. 14:30 op go van Lars** (alleen deze PDP-bestanden; in `theme.liquid` en `footer-group.json` alleen de eigen regels, niet de homepage-wijzigingen). Daarna nog fijnere srcset-stappen (360/480/640/760/900/1200) en `sizes` 84vw voor productfoto's met witrand, ook live. PageSpeed mobiel productpagina 2.0 wit, 14:35: prestaties 75 → 88 (LCP 5,0 → 3,9 s), toegankelijkheid 92 → 100, praktische tips 100, SEO 100, agentisch 3/4 → 4/4. Rest: render-blokkerende CSS (Horizon `compiled_assets/styles.css` 56 KB en de vier kleine hi-*.css die in het testthema al inline staan maar live nog niet).

> **Toegevoegd 2026-12-02 (`theme list`, 3D-sectie):** live is nu **`205814956359` "Live Website 1-12-26"** (was op 30-11 nog het unpublished thema "PDP 2.8 test 30-11-2026"). `205415153991` "BLACK FRIDAY werkthema" is unpublished. Werkthema blijft `205342998855`; de 3D-sectie staat daar (lokale kopie: `<gebruikersmap>\Werk\theme-3d-sok`). De live-rij in de tabel hieronder loopt achter: protect live altijd op rol.

> **Toegevoegd 2026-11-30 (SEO-audit, `theme list`):** live is nog steeds **`205415153991` "BLACK FRIDAY werkthema 24-11-2026"**. Nieuw testthema **`205822394695` "SEO-audit fixes 30-11-2026"** (unpublished, kopie van live op 30-11; lokale kopie met git: `<gebruikersmap>\Werk\theme-seo-audit`) met de SEO-fixes uit [[2026-11-30-seo-geo-sitemap-audit]]. Ook `205814956359` "PDP 2.8 test 30-11-2026" bestaat (unpublished).

> **Bijgewerkt 2026-11-26 (`theme list`):** live is nu **`205415153991` "BLACK FRIDAY werkthema 24-11-2026"**. `204874187079` "Live website 23-11-2026" en `205362889031` "Kopie van Live website 23-11-2026" zijn unpublished.

> **Toegevoegd 2026-11-24 (Lars, in chat: "het werkthema black Friday"):** Black Friday-werk gebeurt in **`205415153991` "BLACK FRIDAY werkthema 24-11-2026"** (unpublished, gezien met `theme list` op 24-11; lokale kopie met git: `<gebruikersmap>\Downloads\theme-bf-2411`). `205342998855` blijft het algemene werkthema. Live: `204874187079` "Live website 23-11-2026".

> **Bijgewerkt 2026-11-23 (lars, in chat):** nieuw werkthema is **`205342998855`** (editor: https://admin.shopify.com/store/hi-grip/themes/205342998855/editor), "Bijgewerkte kopie van Bijgewerkte kopie van Live website 04-11-2026", unpublished (gezien via Admin API op 23-11). Opvolger van `204029296967`; live blijft `204874187079`.
>
> *Vorige stand — bijgewerkt 2026-11-05 (lars, in chat):* werkthema was **`204029296967`** (editor: https://admin.shopify.com/store/hi-grip/themes/204029296967/editor). Eerder werkthema was `203461034311` (daarna `203928076615` "Live website 04-11-2026"). Controleer rol en naam eerst met `shopify theme list`; de live-regel in de tabel hieronder kan achterlopen.
>
> *Vorige stand — bijgewerkt 2026-10-29:* werkthema is nu **`203461034311` "WERKTHEMA"**; live is `202669916487` ("Live HÏ Grip WEBSITE + contactpagina"), beide gezien met `shopify theme list` op 29-10. Snelheidswerk van 29-10 (lokale kopie `<gebruikersmap>\Werk\theme-snelheid\werkthema`, git) staat in dit thema: zie [[2026-10-29-ads-funnel-en-snelheid-productpagina]]. Let op: de lazy-load-fix in `snippets/product-media-gallery-content.liquid` is een Horizon-kernbestand en moet na een Horizon-update opnieuw.
>
> *Vorige stand — bijgewerkt 2026-10-26 (lars, bevestigd in chat):* nieuw werkthema is **`202669916487` "Live HÏ Grip WEBSITE + contactpagina"** (unpublished; bevat o.a. de A/B-templates `page.ab-a`, `product.ab-a`, `product.ab-b`). Live is nu **`202667458887`** ("Live HÏ Grip WEBSITE", rol `live`, geverifieerd met `shopify theme list` op 26-10). `202398040391` en `202394272071` zijn unpublished. Op 26-10 is in `202398040391` ook de fotogrootte-slider aan `gripsocks2-photo` toegevoegd (onschadelijk, default = oude grootte).
>
> *Vorige stand — bijgewerkt 2026-10-12 (lars):* nieuw werkthema is **`202398040391` "Bijgewerkte kopie van AI website workspace 2.0"** (opvolger van `201133490503`). Live is intussen `202394272071` ("Live HÏ Grip WEBSITE", rol `live`, geverifieerd met `shopify theme list --json` op 12-10). `201132507463` is nu unpublished. Zie de tabel hieronder.
>
> *Vorige stand — bijgewerkt 2026-09-21 (lars):* nieuw werkthema is **`201133490503` "AI website workspace 2.0"** (opvolger van `200269168967`). Live is intussen door lars gewisseld naar `201132507463` ("Bijgewerkte kopie van HÏ Grip WEBSITE", geverifieerd met `shopify theme list --json`); het schema-herstel van 21-09 (WebSite + FAQPage + Breadcrumb) is daar meegekomen. `200269398343` is nu unpublished en daarmee ook geen werkthema. Zie de tabel hieronder.
>
> *Vorige stand — bijgewerkt 2026-09-17 (Denzel, werkthema bevestigd door lars):** werkthema is nu `200269168967`, live is `200269398343` — beide geverifieerd met `shopify theme list --json` (live = rol `main`). Live werd rond 7-9 gewisseld; sindsdien ontbreken WebSite/Breadcrumb/FAQPage-schema op live (zie [[Update Log]]). **Agents beschermen live voortaan op rol (`live`/`main`), niet op nummer** — zie Design Agent-grenzen in `Website Agent/Identiteit <Agent>.md`.
>
> *Vorige stand 2026-08-30:* werkthema `199980286279` — opvolger van `199814873415`, dat weer de opvolger was van `198505464135`. Zowel het werkthema- als het live-ID krijgen periodiek een nieuw nummer, dus: **draai vóór elke theme-actie `shopify theme list --store hi-grip.myshopify.com`** en lees het actuele `[live]`-ID en het werkthema-ID af; neem nooit "een" unpublished theme aan.
>
> **Dit is de enige plek waar de ID's staan** — [[Shopify App Stack]] en [[Goedkeuringsworkflow]] verwijzen hiernaar, dupliceren ze niet.

| Theme | ID | Rol | Mag de agent bewerken? |
|---|---|---|---|
| **Werkthema (sinds 23-11)** | `205342998855` (aangewezen door lars) | unpublished (check met `theme list`) | **Ja** — enige werkkopie |
| Vorig werkthema (5-11 t/m 23-11) | `204029296967` | unpublished | Nee, vervangen door `205342998855` |
| Live op www.higrip.nl (Horizon 4.5.0, "Bijgewerkte kopie van Live website 04-11-2026") | `204874187079` (18-11 gepubliceerd op opdracht van de gebruiker, gezien met `theme list`; was `203954520391`, nu unpublished als terugvaloptie; lokale kopie met git: `<gebruikersmap>\Werk\theme-snelheid\update-45`) — **altijd `theme list` checken** | **live** | **NOOIT, onder geen enkele voorwaarde** |
| Vorig live-thema ("Live website 04-11-2026", WERKTHEMA 02, Horizon 4.3.0) | `203928076615` (4-11: unpublished, terugvaloptie; git: `<gebruikersmap>\Werk\theme-snelheid\werkthema-02`) | unpublished | Nee |
| Ouder live-thema ("WERKTHEMA") | `203461034311` (4-11: unpublished) | unpublished | Nee |
| Ouder live-thema ("Live HÏ Grip WEBSITE + contactpagina") | `202669916487` (2-11: unpublished) | unpublished | Nee |
| Alle overige — oude werkthema's (`202398040391` "Bijgewerkte kopie van AI website workspace 2.0", `201133490503` "AI website workspace 2.0", `200269168967`, `200981578055` "AI website workspace", `198505464135` — bestaat niet meer, `199814873415`, `199980286279`), oude live-ID's (`202667458887`, `202394272071`, `201132507463`, `198094127431`, `199039975751`, `200269398343`), Horizon-duplicaten, SEO TEST, Kopie/Test-versies, WK Campagne (×2) | overige | unpublished | **Nee** — geen actieve werkkopie |

Vóór elke theme-actie (pull/push) het actuele ID uit `shopify theme list` halen — vertrouw nooit blind op een hier genoteerd nummer.

> **Toegevoegd 2026-10-12:** werkthema `202398040391` = "Bijgewerkte kopie van AI website workspace 2.0" (unpublished); live = `202394272071`. De lokale map `<gebruikersmap>\ai-workspace-2.0` hoort bij het vórige werkthema — altijd vers pullen van `202398040391`.
>
> *Toegevoegd 2026-09-21:* werkthema `201133490503` = "AI website workspace 2.0" (unpublished); live = `201132507463`. De lokale map **`<gebruikersmap>\ai-workspace-2.0`** vervangt de verouderde `shopify-ai-workspace-theme*`-mappen.
>
> **Echte product-handles:** `performance-gripsokken-2-0-wit` en `performance-gripsokken-2-0-zwart` (dus `/products/performance-gripsokken-2-0-wit|zwart`) — **niet** `performance-grip-socks-2-0-*`.
>
> Sportlandingspagina's: zie [[Sportlanding-systeem (21-9-2026)]].

**Publiceren naar live gebeurt nooit door de agent**, ook niet na inhoudelijke goedkeuring — lars kopieert zelf over. Zie [[Goedkeuringsworkflow]]. Dit geldt onverkort, ook al is bewerken van het AI Workspace-thema nu "zelf doen"-niveau.

---

## Toegang — hoe het werkt

Geen Admin API-token, geen custom app. Het Starter-Shopify-abonnement blokkeert dat spoor volledig (zie [[API & Tool Connections]] voor de volledige uitzoekgeschiedenis). Wat wél werkt: **Shopify CLI met normale merchant-login**.

**Eenmalig al geregeld op lars' machine:**
- Shopify CLI globaal geïnstalleerd (`npm install -g @shopify/cli`)
- Officiële VS Code-extensie `Shopify.theme-check-vscode`
- PowerShell execution policy op `RemoteSigned` (`CurrentUser`-scope) — anders blokkeert Windows de npm-gegenereerde `shopify.ps1`-wrapper
- Login gebeurt via device-code + browser (`shopify theme list --store hi-grip.myshopify.com` triggert dit vanzelf als er nog geen sessie is) — **moet door lars zelf in een zichtbare terminal**, de agent kan geen interactieve browser-login starten
- Eenmaal ingelogd blijft de sessie lokaal bewaard en is hij ook bruikbaar vanuit de agent's eigen (niet-interactieve) commando's op dezelfde Windows-gebruiker — geen nieuwe login per keer nodig

---

## Werkwijze per wijziging

1. **Pull** het AI Workspace-thema lokaal (map: `<gebruikersmap>\ai-workspace-2.0`; de oude `shopify-ai-workspace-theme*`-mappen zijn verouderd). Vul het actuele werkthema-ID in (zie tabel hierboven, nu `202669916487` — verifieer met `theme list`):
   ```
   shopify theme pull --store hi-grip.myshopify.com --theme 202669916487
   ```
2. **Bewerk** de relevante bestanden lokaal (Liquid/JSON) — inhoud altijd baseren op wat er echt in de theme-bestanden staat (bv. `templates/index.json` voor sectie-content, `config/settings_data.json` voor instellingen als logo), niet op aannames of een verouderde site-audit.
3. **Lint** vóór het pushen:
   ```
   shopify theme check
   ```
   Let op: bij lange output via een niet-interactieve shell kan de voortgangsbalk de tekst verminken — bij twijfel de output naar een bestand redirecten (`> check.txt 2>&1`) en daar doorheen zoeken i.p.v. vertrouwen op wat er direct in de terminal verschijnt.
4. **Push** — altijd expliciet het theme-ID meegeven, en waar mogelijk scopen tot alleen de gewijzigde bestanden:
   ```
   shopify theme push --store hi-grip.myshopify.com --theme 202669916487 --only <bestand> --only <bestand>
   ```
   **Nooit** `--live` of een publish-commando gebruiken.
5. **Verifiëren** op de preview-URL (niet zomaar aannemen dat het werkt):
   ```
   https://hi-grip.myshopify.com?preview_theme_id=202669916487
   ```
   Check op "Liquid error" in de pagina-inhoud en dat de bedoelde wijziging (bv. een nieuw `application/ld+json`-blok) er echt staat. Live fetches op `www.higrip.nl` zelf geven vaak 429 (rate-limited door een bot-check) — de `.myshopify.com`-preview-URL werkt hiervoor betrouwbaarder.
6. **Presenteren aan lars** (preview-link + wat er veranderd is) — pas na zijn goedkeuring kopieert hij het zelf naar live. De agent publiceert nooit.

---

## Precedent: Organization/WebSite + FAQPage schema (2026-08-02)

Eerste keer dat deze procedure is toegepast — zie [[Conversie Optimalisatie Checklist]] voor de volledige inhoud/context. Kort:
- Nieuwe bestanden: `snippets/organization-schema.liquid`, `snippets/faq-schema.liquid`
- Gewijzigd: `layout/theme.liquid` (rendert beide snippets, alleen op `template == 'index'`)
- FAQ-tekst en logo kwamen 1-op-1 uit `templates/index.json` en `config/settings_data.json` — niet verzonnen
- Social-links (`sameAs`) bewust leeg gelaten, want nergens in de theme-instellingen ingevuld — code pakt ze automatisch op zodra lars ze wel invult
- Getest: `theme check` schoon (geen nieuwe offenses tov de 38 al bestaande, ongerelateerde), preview-URL bevestigd zonder Liquid-errors

---

## Gerelateerde bestanden

- [[Agents Website Agent]] — Wie dit mag beoordelen/goedkeuren
- [[Goedkeuringsworkflow]] — Hoe een wijziging van test-theme naar live gaat
- [[Conversie Optimalisatie Checklist]] — Inhoudelijke checklist die deze procedure uitvoert
- [[Shopify App Stack]] — Overige technische basis (nog te vullen)
- [[Update Log]] — Datumgewijze log van doorgevoerde wijzigingen

> Map: [[06 Website Agent — Index]]
