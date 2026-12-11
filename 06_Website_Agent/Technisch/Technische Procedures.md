---
type: kennis
gebied: website-agent
bijgewerkt: 2026-10-29
---

# Technische Procedures — Website Agent

> Hoe de agent daadwerkelijk in Shopify-code werkt. Voor wie dit mag beoordelen/goedkeuren: zie [[Agents Website Agent]] en [[Goedkeuringsworkflow]]. Voor hoe de toegang tot stand kwam (en wat NIET werkte): zie [[API & Tool Connections]] in 01_Agent_Infrastructuur/Beheer.

---

## Harde regel — theme-ID's (nooit negeren)

> **Toegevoegd 2026-12-11 (ledenpas, op opdracht van Timo):** live is nu **`206497972551` "Ledenpas test 10-12-2026"**. `206448394567` is unpublished en dient als terugval. Let op: werkthema's die vóór 11-12 van live zijn gekopieerd, missen de ledenpas (`sections/hi-ledenpas.liquid`, `sections/footer-group.json`, `locales/en.default.json`).
>
> **Toegevoegd 2026-12-10, later (Admin API):** live is nu **`206448394567` "Shop op collectie 09-12-2026"**, gepubliceerd door Timo. `206420508999` is unpublished.
>
> **Toegevoegd 2026-12-10 (landkiezer, op opdracht van Timo):** nieuw werkthema **`206490763591` "werkthema van Shop op collectie 09-12-2026"** (unpublished, kopie van live `206448394567`). Bedoeld voor een duidelijkere land- en taalkiezer in de header; nog niets aangepast. Nu 20 thema's (maximum). Zie [[2026-12-10-landkiezer-taal-internationale-markt]].

> **Toegevoegd 2026-12-10 middag (themalijst via Admin API, landkiezer):** live (rol MAIN) is nu **`206448394567` "Shop op collectie 09-12-2026"**; `206420508999` "Live website 9-12-26" is unpublished. Er staan 19 thema's (max 20, dus nog één kopie mogelijk). Algemeen werkthema blijft `206448230727` "werkthema 9-12-26". Protect live altijd op rol.

> **Toegevoegd 2026-12-10 (`shopify theme list`, zakelijke sectie):** live is nu **`206420508999` "Live website 9-12-26"**. **Werkthema van de nieuwe homepage blijft `206120517959` "Homepage funnel 04-12-2026"** (lokale kopie met git: `<gebruikersmap>\Werk\theme-homepage-funnel`, secties hp-01 t/m hp-19). Daar staat de nieuwe zakelijke sectie `sections/hp-19-zakelijk-bento.liquid` (na hp_09; hp_10 uitgezet met `"disabled": true`). Let op: `206448230727` "werkthema 9-12-26" is níet het homepagethema; de sectie stond daar eerst per ongeluk en is daar weer van de homepage gehaald (sectiebestand `hp-15-zakelijk-bento.liquid` staat er nog, ongebruikt). Kies het thema op project, niet op datum. Protect live altijd op rol.
>
> **Toegevoegd 2026-12-09 (survey, op opdracht van Timo):** live is nu **`206420508999` "Kopie van Live Website 1-12-26"** (kopie van `205814956359` van 9-12 14:28 UTC, plus de survey met codegenerator). `205814956359` staat nog als unpublished thema, ongewijzigd. Werkende route als `theme_publish` op live weigert (`changed_on_shopify`) en de code-editor niet plakt: live dupliceren in de admin, wachten tot de kopie klaar is (±8 min), de bestanden met `theme_bash` in de kopie zetten (de MCP leest een nieuwe kopie vers in), checken dat live intussen niet veranderd is (`updatedAt`) en dan de kopie publiceren. Zie [[Update Log]].
>
> **Toegevoegd 2026-12-07 (themalijst via Admin API, cookiebanner):** live is nog **`205814956359` "Live Website 1-12-26"**; er staan 20 thema's (het maximum, dus geen nieuwe kopie mogelijk). Cookiebanner-CSS staat in werkthema `205342998855`: nieuw `snippets/hi-cookiebanner-css.liquid` en één regel `{%- render 'hi-cookiebanner-css' -%}` in `layout/theme.liquid` (in de head, na `hi-perf.css`). Naar live: alleen de snippet en die ene regel overzetten (live gebruikt `hi-inline-css` in de head), nooit de hele `theme.liquid` van het werkthema. **Live sinds 7-12 (op opdracht van Timo):** in live `205814956359` staat dezelfde snippet en in `layout/theme.liquid` regel 46 de render-regel direct na `hi-inline-css`. Gezet via de code-editor van de admin, omdat `theme_publish` weigerde (`changed_on_shopify`, de MCP-kopie van live loopt 29 bestanden achter). Zie [[2026-12-04 Cookiebanner ontwerp en CSS]].

> **Toegevoegd 2026-12-04 (`theme list`, homepage funnel):** nieuw werkthema **`206120517959` "Homepage funnel 04-12-2026"** (unpublished, kopie van live `205814956359` "Live Website 1-12-26"; lokale kopie met git: `<gebruikersmap>\Werk\theme-homepage-funnel`). Plan: [[2026-12-04-homepage-funnel-plan]]. Live blijft `205814956359`; protect live altijd op rol.

> **Toegevoegd 2026-12-04 (PageSpeed-fixes homepage, `theme list`):** live is **`205814956359` "Live Website 1-12-26"**. Testthema **`206121042247` "PageSpeed fixes 04-12-2026"** (unpublished; lokale kopie met git: `<gebruikersmap>\Werk\theme-pagespeed`, gedeeld met de PDP-sessie). Wijzigingen homepage: vier kleine CSS-bestanden inline via `snippets/hi-inline-css.liquid`; geluidsknop hp-06 standaardlabel; footerkoppen type_preset `custom` met exact de h4-opmaak (rendert `<p>`, kopvolgorde klopt); hp-02 scrollscript leest eerst en schrijft daarna (geen forced reflow) en de vergelijkbalk zakt mee met de kaarten (tikdoelen); 7 ongebruikte secties en 2 blocks verwijderd (styles.css −11%). Uitgeprobeerd en teruggedraaid: hp-home.css splitsen (rest async gaf dubbele stijlberekening). Beelden bewust niet opnieuw gecomprimeerd (Lars: scherpte mag niet veranderen; de CDN comprimeert elke upload opnieuw). **Meten:** vergelijk altijd ongepubliceerd met ongepubliceerd; controlethema `206124220743` = ongewijzigde live-kopie. Uitkomst 8 runs: FCP 3,62→3,33 s, LCP 6,35→6,21 s, TBT 584→541 ms, toegankelijkheid 87→97. **Live 4-12 (op opdracht van Lars):** inline CSS, overflow-list inline en het verwijderen van de 9 ongebruikte secties/blocks via de PDP-sessie; footerkoppen live als `<p>` met preset h4 (die aanpak volstaat, de `custom`-variant uit het testthema is niet nodig); `assets/hp-home.css` en `assets/hp-home.js` (hp-02-fix) door de homepage-sessie. Daarmee staat al het homepage-PageSpeed-werk live.

> **Toegevoegd 2026-12-04 (PageSpeed productpagina 2.0 en head-CSS, live op go van Lars):** in live `205814956359` gezet, alleen losse bestanden: `snippets/hi-srcset.liquid` (nieuw; responsieve srcset via CDN-`&width=` met stappen 360/480/640/760/900/1200, origineel blijft de grootste stap, dus geen scherpteverlies), `sections/hi-pdp-buy/-sports/-proof/-reviews/-end.liquid` (srcset, kleine thumbs via `&width=`, width/height op logo's en foto's, maatlade en sticky balk `inert`), `assets/hi-pdp.js` en `assets/hi-pdp.css` (`--ink-mute` #6b6b6d voor contrast), `layout/theme.liquid` (geen `product-improvements.css` op template `performance-grip-socks-2`; vier kleine hi-*.css vervangen door `snippets/hi-inline-css.liquid`), `snippets/stylesheets.liquid`, `snippets/overflow-list-css.liquid` (overflow-list.css inline in de shadow root; Horizon-kernbestand `snippets/overflow-list.liquid` aangepast, na een Horizon-update opnieuw doen), footerkoppen `<p>`. Verwijderd van live, na controle zonder verwijzingen: blocks disclosures en popup-link; sections collection-links, featured-product, hg-pd-deals, hg-pd-hero, layered-slideshow, product-hotspots en quick-order-list (terug te halen uit git `4461df1`). PSI mobiel PDP: vooraf 74–75; daarna 76–81 (één uitschieter 88), LCP 4,5–4,6 s, FCP 2,1–2,6 s, toegankelijkheid 92 → 100, agentisch 4/4. Het plafond ligt nu bij Horizons `compiled_assets/styles.css`, dat Shopify zelf laadt: de LCP-foto is na 30 ms binnen maar wordt pas ~2 s later getekend. PSI meet nooit een previewthema en schommelt 5–10 punten per run; meet daarom altijd meerdere runs.

> **Toegevoegd 2026-12-04, later (PDP 2.0 foto's na laden, live op go van Lars):** in live `205814956359` alleen `sections/hi-pdp-buy.liquid`, `sections/hi-pdp-end.liquid` en `assets/hi-pdp.js`. Galerijfoto's na de eerste, de thumbs en het 360-beeld staan in de HTML met `data-src`/`data-srcset`; `hi-pdp.js` zet de bron na `load` (idle) of bij de eerste aanraking van de galerij. Minireview-, sticky- en eindpakketfoto laden lazy. Daardoor laden vóór de LCP 9 foto's (89 KB) in plaats van 16 (149 KB); geldt voor wit en zwart (zelfde sectie). Onderzocht en uitgesloten: de view-transition-render-blocker (wordt bij een eerste bezoek direct weggehaald) en inline `hi-pdp.css` in de head (geen winst, teruggedraaid). Het resterende plafond zijn Shopify-scripts (perf-kit, wpm, privacy-banner, shop-js). Lokale Lighthouse-metingen op deze pc zijn te onrustig om kleine verschillen te bewijzen (taken pauzeren tot 1 s), en previewthema's zijn altijd trager dan live; meet het effect met PSI op live, meerdere runs. Een nieuwe themakopie maken faalde (waarschijnlijk maximum aantal thema's bereikt). Bron: `<gebruikersmap>\Werk\theme-pagespeed`, commit `bb521a0`.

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
