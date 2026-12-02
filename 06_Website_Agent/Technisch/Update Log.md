---
type: kennis
gebied: website-agent
bijgewerkt: 2026-11-18
---

# Update Log — Website Agent

> Datumgewijze log van daadwerkelijk doorgevoerde wijzigingen aan Shopify-thema's. Voor de procedure zelf: zie [[Technische Procedures]]. Voor de inhoudelijke checklist erachter: zie [[Conversie Optimalisatie Checklist]].

---

> **Werkthema (5-10-2026, lars): alleen `201133490503` "AI website workspace 2.0".** Eerdere werkthema's (`200269168967` en ouder) zijn niet meer in gebruik en staan hieronder alleen als historie. Live is `201132507463`; check altijd `shopify theme list`, ID's schuiven. De entries van 21-09 t/m 02-10 zijn op 5-10 achteraf bijgewerkt uit de vaultnotities (Agent Werk & Kwaliteit Overzicht, [[Sportlanding-systeem (21-9-2026)]], [[Technische Procedures]]). Kleinere wijzigingen daartussen staan er niet bij, want de theme-map is geen git-repo.

---

## 2026-12-02 (laat) — 3D-sok volledig gegenereerd, scan alleen als referentie (TERUGGEDRAAID)

> Afgekeurd door Lars ("10x zo slecht"). Werkthema terug op de versie "glad en in productfoto-houding". Les: een zelf getekende textuur op de scan haalt het productfoto-niveau niet.


Lars: "maak het volledig AI, houd de scan er alleen bij als je twijfelt wat waar zit". Geen AI-3D-dienst beschikbaar (betaalde externe koppelingen voegen we niet toe), dus het model is in code gegenereerd. In werkthema `205342998855` (niet live):
- textuur volledig opnieuw getekend: schone witte stof met ribbels op het been, ademende mesh-zone op de wreef, driehoekengrip (7,8 mm, witte lijnen) op zool en hielkom, HÏ Grip-embleem op het been en de wreef, "HÏ GRIP" bovenaan, R op de teen;
- plekken en maten gemeten uit de scan (embleem been 17 tot 20 cm hoog, wreef-embleem 4 tot 9 cm, tekst bovenste 2,5 cm, grip zool + hiel tot 7 cm);
- vorm: de gladde, rechtgezette scanvorm (productfoto-houding). Model 2,8 MB.
- Scripts: `06_Website_Agent/Technisch/3d-sok/` (raster.py, paint.py, settex.mjs).

## 2026-12-02 (avond) — 3D-model sok 2.0 glad en in productfoto-houding

Feedback Lars: "nog te lelijk, maak de sok helemaal smooth" en "de vorm moet zijn net zoals op een productfoto". In werkthema `205342998855` (niet live):
- stof volledig egaal wit, vorm sterk gladgestreken (60 Taubin-rondes); geen scanruis of ribbels meer, logo en grip blijven;
- houding als de productfoto's: het been stond 20,6 graden scheef en is nu verticaal (5 graden naar voren), sok staat op de grond;
- zones meegedraaid, camera richt vanuit het midden van de sok; startbeeld is het zijaanzicht van de productfoto (teen rechts, logo op het been, grip bij de hiel).
- Model 1,1 MB. Scripts: `06_Website_Agent/Technisch/3d-sok/`.

## 2026-12-02 (eind middag) — 3D-model sok 2.0 naar studio-look

Op verzoek ("combineer met het model op de productpagina"): het live-"model" in de sectie kenmerken is een 360°-reeks van 69 studiofoto's (`hi-pdp-360-s*.webp`, geen 3D). Die oogt strak, de scan klopt in vorm en zones. Combinatie in werkthema `205342998855` (niet live):
- textuur naar studio-look: stof egaal wit met subtiel breiwerk, zwarte print alleen waar een echt zwarte kern zit (scanschaduw aan rand en teen wordt stof), vloeiende printranden, glansvlekken in de grip dicht;
- vorm licht gladgestreken (Taubin, sok krimpt niet), beenopening open;
- licht als de foto's: commerce, neutraal, exposure 0.92, volle schaduw. Model nu 1,7 MB.
- **Grens:** logo en tekst "HÏ GRIP" op het been blijven wat rafelig; de scan heeft die te laag in resolutie. Scherper kan alleen met een betere scan, een 3D-artiest, of door de 360-foto's als beeld te gebruiken met de zones uit de scan.
- Script: `06_Website_Agent/Technisch/3d-sok/` (`studio.py`, `build.mjs`).

## 2026-12-02 (middag) — 3D-model sok 2.0 verbeterd

Close-ups waren lelijk: de sok was grijs (wit stond op ~65% helderheid in de scantextuur), de details waren wazig, bovenaan zat een grijze dop (de scanner had de beenopening dichtgemaakt) en bij de teen zaten vlekken. Nieuw model gepusht naar werkthema `205342998855` (niet live):
- textuur schoongemaakt: wit (mediaan nu ~220), diepzwarte grip, kleurruis eruit, breiwerk verscherpt; volle 4096 px;
- twee keer zoveel detail (135k vlakken), dop van de beenopening verwijderd;
- licht op `tone-mapping="commerce"` (echte productkleuren), zachtere schaduw;
- camera zoomt bij een zone minder in en richt tussen zone en midden van de sok; geen kijkhoek recht van boven meer.
- Model is nu 2,8 MB (was 0,87 MB). Laadt pas als de sectie bijna in beeld is, dus geen effect op de laadsnelheid van de pagina zelf.
- Script en stappen: `06_Website_Agent/Technisch/3d-sok/`.

## 2026-12-02 — 3D-sectie Performance Grip Socks 2.0 in werkthema `205342998855`

Nieuwe sectie **Gripsocks 2.0 — 3D** (`sections/gripsocks2-3d.liquid`, `assets/gripsocks2-3d.css/.js`, `assets/higrip-sok-2-0.glb`) toegevoegd aan `templates/product.performance-grip-socks-2.json`, direct na de foto-anatomie. Alleen naar het werkthema gepusht, niet live. Live (`205814956359`) niet aangeraakt.
- **Model:** de Artec-scan `Sockhighres.obj` (19 MB, 277k vlakken) is omgezet naar een GLB van 0,87 MB: 69k vlakken, Draco-compressie, textuur 2048 px, rechtop gezet, in meters (AR op ware grootte). Bron en GLB (`higrip-sok-2-0-web.glb`) staan op de Drive in `Content - HÏ Grip/Productfoto's/PERFORMANCE GRIP SOCKS 2.0/`. Het conversiescript staat in `06_Website_Agent/Technisch/3d-sok/build.mjs` (voor een latere scan van de zwarte sok). De andere twee OBJ's (`Sockwithoutleg`, `sockOptimized`) hebben geen UV's en zijn dus zonder textuur onbruikbaar.
- **Werking:** de 7 zones uit de foto-anatomie zijn hotspots op het model. Klik je op een zone of hotspot, dan draait de camera ernaartoe. Het model draait langzaam rond tot iemand het aanraakt. Op een telefoon verschijnt de knop "Bekijk in je ruimte" (AR). model-viewer en het model laden pas als de sectie bijna in beeld is, dus geen effect op LCP. Het podium heeft een vaste beeldverhouding, dus geen CLS. Met prefers-reduced-motion staan rotatie en animatie uit.
- **Wit/zwart:** het model is de witte sok. Op een product met "zwart" in de handle verschijnt de sectie alleen als er een zwart model is ingevuld (instelling). Waar de 3D-sectie zichtbaar is, wordt de foto-anatomie verborgen (instelling, standaard aan). Op zwart blijft die dus staan.
- **Gecontroleerd op de preview:** model laadt, 7 hotspots, camera draait per zone, geen Liquid-fouten, theme check gelijk aan de basislijn (9 errors / 121 warnings, allemaal bestaand). Zwart: geen 3D, wel foto-anatomie.
- **Live zetten:** beslist een mens. Kopieer de 4 bestanden plus het template-blok naar het live-thema of naar een verse kopie van live.

## 2026-11-18 — Horizon 4.5.0 `204874187079` live gezet

Op uitdrukkelijke opdracht van de gebruiker in de chat ("zet maar live"). Eerst `theme list`: `203954520391` stond live en de update-kopie `204874187079` stond unpublished. Daarna live opnieuw opgehaald en vergeleken met de stand van 16-11: één wijziging, de app-embed Essential A/B Testing was op live aangezet. Die instelling is in de kopie overgenomen (`config/settings_data.json` is daarna identiek aan live), zodat de lopende A/B-test doorloopt. Toen `shopify theme publish`. Nu is `204874187079` live en staat `203954520391` unpublished als terugvaloptie.
- **Vóór publicatie hersteld in de kopie:** 14 templates teruggezet uit live (12 paginatemplates, `blog.json`, `article.json`); de update had er main-page, main-blog en main-blog-post in gezet.
- **Na publicatie op de live site gecontroleerd:**
  - geen JS- of Liquid-fouten op 12 pagina's, telefoon en desktop;
  - één H1 per pagina en In winkelwagen op de A/B- en productpagina's;
  - 3-pack 2.0 zwart in de winkelwagen (€44,95), de lade opent en Afrekenen opent de Shopify-checkout (geen bestelling geplaatst);
  - quick add op /collections/all met maat 40-46 komt goed in de winkelwagen.
- **Details:** zie [[2026-11-16-horizon-4-5-update-check]].
- **Bij de volgende update controleren:** alle templates (ook blog en artikel) en de app-embeds in settings_data.

## 2026-11-04 — Horizon 4.4.0 `203954520391` live gezet

Op uitdrukkelijke opdracht van de gebruiker in de chat ("Ja, zet live"). Eerst `theme list`: `203928076615` (WERKTHEMA 02) stond live en de update-kopie stond unpublished. Daarna de instellingen en templates van live (76 bestanden) vergeleken met WERKTHEMA 02: geen wijzigingen sinds de kopie. Toen `shopify theme publish`. Nu is `203954520391` live en staat `203928076615` unpublished als terugvaloptie.
- **Vóór publicatie hersteld in de kopie:** 12 paginatemplates (de update had er main-page in gezet; op ab-a/ab-b verving die de productsectie) en de productgrid in `snippets/product-information-content.liquid` (`2fr 1fr` in plaats van `minmax(0, …)`).
- **Na publicatie op de live site gecontroleerd:**
  - geen JS- of Liquid-fouten op 10 pagina's, telefoon en desktop;
  - één H1 per pagina en In winkelwagen op de A/B-pagina's;
  - de winkelwagenlade opent, met snelle betaalknoppen;
  - de knop Checkout opent de Shopify-checkout (geen bestelling geplaatst).
- **Details:** zie [[2026-11-04-horizon-4-4-update-check]].
- **Bij de volgende update controleren:**
  - de paginatemplates;
  - predictive-search.js, scripts.liquid en product-information-content.liquid.

## 2026-11-04 — WERKTHEMA 02 `203928076615` live gezet (snelheid + eigen winkelwagen)

Op uitdrukkelijke opdracht van de gebruiker in de chat ("Ja, zet 02 live"). Eerst `theme list`: `203461034311` stond live, 02 unpublished. Vlak voor publicatie gecontroleerd dat instellingen en templates van live sinds de kopie (3-11) niet waren gewijzigd. Daarna `shopify theme publish`; nu is `203928076615` live en `203461034311` unpublished (terugvaloptie).
- Inhoud: zie [[2026-11-03-snelheid-werkthema-02]] (apps na interactie, eigen winkelwagen in Section Store-stijl, foto's na hero, Poppins via Shopify, shoplinks naar /pages/collection, fix kleurknoppen hi-shop.js, snelle betaalknoppen in de winkelwagen).
- Na publicatie op de live site gecontroleerd (zonder preview): 10 pagina's op telefoon en desktop zonder JavaScript- of Liquid-fouten; pakketprijzen en kortingscode in de winkelwagen kloppen; betaalknoppen zichtbaar.
- De homepage-build (`06_Website_Agent/Homepage-prototype/shopify`) geeft dezelfde bestanden als dit thema.
- Volgende stap: Horizon-update (thema staat op 4.3.0) in een kopie, WERKTHEMA 03.

## 2026-11-02 — Live `203461034311`: bundler-foto's scherp op mobiel

Op opdracht van de gebruiker direct live gepusht (`--only snippets/hi-bundle.liquid`, na `theme list`). De `image_tag` gaf alleen een `srcset` van 70w, terwijl de weergave 64px is; op een 3x-scherm was dat te weinig. Nu `widths: '70,140,210'` en `sizes: '64px'`. In de live HTML gecontroleerd: zwart en wit hebben elk 3 varianten.
- Daarna is dezelfde fix toegepast op de kleurkeuze (`snippets/hi-color-switch.liquid`): `widths: '60,120,180'`, `sizes: '60px'`. Ook deze is live gepusht op opdracht van de gebruiker.

## 2026-11-02 — Werkthema `203461034311` live gezet + Engelse vertalingen

Op opdracht van de gebruiker, na een check in de chat. Eerst `theme list` gedraaid: `202669916487` stond live. Daarna `shopify theme publish`; nu is `203461034311` live en `202669916487` unpublished (terugvaloptie).
- Vóór publicatie zijn 1.109 Engelse vertalingen (`translationsRegister`, locale `en`) geregistreerd op het werkthema. Het gaat om de beleidspagina's, header, product, contact, FAQ, shop, ab-a/ab-b, vergelijken, missie, visie, de vier sportpagina's, teamorder en zakelijk. 173 velden zijn bewust niet vertaald (namen, codes, quiz-waarden, ankers, Liquid).
- De oude live-tekst "€30" en "before 10 PM" is gecorrigeerd naar €35 en "binnen 1 werkdag verzonden".
- Een scan van 21 live /en-pagina's vond na publicatie nog één regel in het Nederlands: `faq_link_text` op de 4 sportpagina's. Die regel is direct vertaald; een tweede scan vond 0 treffers.
- Open punt: "3.500+ sporters" (ab-b, onze-missie, sportpagina's) controleren tegen [[Feiten & Actuele Staat]].

## 2026-10-30 — Werkthema `203461034311`: snelheidsfixes homepage (niet live)

Uit [[2026-10-30-snelheid-code-audit-homepage]]. Gepusht met `--only` na `theme list` (rol unpublished); live niet aangeraakt.
- `assets/hg-deelcode.js` + script-tag in `layout/theme.liquid`: werkthema liep achter op live.
- `assets/hp-home.js`: secties starten pas binnen anderhalf scherm (`initIn` + IntersectionObserver); daardoor ook de carrouselkopieën van hp-07 en hp-09 pas bij naderen. hp-06 zet de poster pas in `load()`.
- `hp-06-brandvideo`: `poster` naar `data-poster`. `hp-04` en `hp-08`: zelfde breedteladder `500,1000,1500,2000`.
- Buildbron (`Homepage-prototype/shopify/src`) mee aangepast. Let op: hp-06, hp-08 en hp-base zijn in het thema al met de hand gewijzigd, dus `build.py` niet blind opnieuw draaien.
- Preview gecontroleerd (Playwright, 30-10): geen Liquid-fouten, geen console-fouten; bij laden 0 kopieën en 10 foto's, na scrollen 8 + 12 kopieën en 32 foto's.

## 2026-10-30 — LIVE `202669916487` + werkthema `203461034311`: e-mailpopup op mobiel gecentreerd, op expliciet verzoek

**Wat:** de EcomSend-popup stond op telefoons rechts en liep rechts van het scherm af. Oorzaak zit in de CSS van de app zelf: `.react-responsive-modal-modal.pp-modal` krijgt `max-width: 100%`, en een mobiele regel zet daar met `!important` 1rem marge naast. Samen is de popup 100% breed plus 16px naar rechts geschoven. Fix: nieuw bestand `assets/hi-app-fixes.css` (`max-width: calc(100% - 2rem)`, met de container-klasse erbij omdat de app-CSS na het thema laadt) en in `layout/theme.liquid` één regel onder `hi-headings.css` die dat bestand laadt.

**Hoe:** eerst in werkthema `203461034311` gezet en getest, daarna op verzoek naar live. Voor live is de actuele `layout/theme.liquid` van live gepulld en alleen die regel toegevoegd; gepusht met `--only`, CSS eerst. Getest op 375 px: popup links en rechts gelijk (was 32 px / 0 px), pagina niet breder dan het scherm. Let op: de Poppins-override voor de popup staat niet in het thema maar in het custom-CSS-veld van de EcomSend-app.

**Terugzetten:** de regel `{{ 'hi-app-fixes.css' | asset_url | stylesheet_tag }}` uit `layout/theme.liquid` halen; het bestand zelf kan blijven staan.

---

## 2026-10-23 — `202669916487` "Live HÏ Grip WEBSITE + contactpagina" (niet gepubliceerd): homepage 1.36 als 14 aanpasbare secties

**Wat:** het homepage-prototype v1.36 als 14 eigen secties (`sections/hp-01-hero` … `hp-14-teamorders`), `snippets/hp-base` en `hp-img`, `assets/hp-home.css` en `hp-home.js`, een nieuwe `templates/index.json` en in `layout/theme.liquid` alleen de `faq-schema`-render op de homepage eruit (de FAQ-sectie levert nu zelf FAQPage-data, anders stond hij er dubbel). Elke tekst, kleur, foto, link, maat (mobiel en laptop apart), ruimte, uitlijning, knopstijl inclusief hover en elke animatie staat in de thema-editor. Standaard is elke sectie pixelgelijk aan het prototype (getest op 9 schermformaten van 360 tot 1920 px).

**Hoe:** gebouwd en getest in `06_Website_Agent/Homepage-prototype/shopify/` (zie de README daar), geüpload met `themeFilesUpsert` via Shopify's tijdelijke uploadopslag. Na de upload komen alle 20 bestanden byte voor byte overeen met de lokale versie (md5). Het live-thema `202667458887` is niet aangeraakt en er is niets gepubliceerd.

**Terugzetten:** `templates/index.json` en `layout/theme.liquid` van vóór de upload staan in `06_Website_Agent/Homepage-prototype/shopify/backup/`.

**Herstel 12:25:** sectie HÏ 12 · Slogan gebruikte voor de instelling "Grootte" dezelfde CSS-variabele (`--hp-12-k`) als de scrollanimatie van de knop, waardoor de titel bij scrollen meekromp en -groeide. Hernoemd naar `--hp-12-title-k`; alleen `sections/hp-12-slogan.liquid` en die ene regel in `assets/hp-home.css` opnieuw geüpload, `templates/index.json` niet aangeraakt. Getest met beweging aan op vier scrollposities: gelijk aan het prototype.

**Features in Kies je paar (12:48, op verzoek van Timo):** per productkaart een strakke featurelijst met vinkje, korte kop en op laptop een uitleg (op mobiel alleen de koppen, instelbaar). 1.0: siliconen grip · vanaf €10,99 per paar (5-pack; 3-pack €35,95) · voor elke training. 2.0: grip + 15–20 mmHg compressie · 30% Coolmax® · naadloos met versterkte hiel. Alle claims uit [[Feiten & Actuele Staat]] en [[Performance Grip Socks 2.0]]. Geüpload: `sections/hp-02-kies-je-paar.liquid`, `assets/hp-home.css` (alleen regels voor `.hp-02`) en `templates/index.json`, waarin alleen `hp_02` is aangepast (de rest is de editorstand van 12:29, kopie in `shopify/backup/`). Let op: dit zet de punten op mobiel terug, die Lars op 20-10 (versie 1.20) daar had weggehaald; uit te zetten met "Features tonen op mobiel".

**Kleurwissel 2.0 (13:03, op verzoek van Timo):** bij een kleurwissel veegde de witte foto over de zwarte en schemerde de zwarte door (multiply). Nu schuift de huidige foto links weg en de nieuwe van rechts in (480 ms). Alleen 6 regels voor `.hp-02-media__prod` in `assets/hp-home.css`; sectie en `templates/index.json` niet aangeraakt.

**Open:** de testafbeelding `assets/hp-urltest.webp` in dit thema mag weg (Shopify-koppeling mag geen themabestanden verwijderen; via Code bewerken). Live zetten alleen na akkoord van lars.

**Wie:** cloudsessie 23-10, op verzoek van Timo.

---

## 2026-10-11 — LIVE `201132507463`: 4 bestanden + EN-vertalingen + paginameta, op expliciet verzoek van lars

**Wat (thema, via Shopify CLI in de cloudsessie):** `snippets/faq-schema.liquid` (3 sporters; "binnen 1 werkdag verzonden" in plaats van 22:00), `templates/page.ons-verhaal.json` (3 sporters, rij Luuk eruit, demoteksten vervangen door sport en quote uit de founders-sectie van /pages/over-ons), `templates/page.retourbeleid.json` ("ongeopend" en 25% herbevoorrading eruit), `templates/product.performance-grip-socks-1.json` (EN social-proof 3,500+). Eerst in werkthema `201133490503` gezet en door lars gecontroleerd.

**Hoe:** live opnieuw gepulld, alleen tekstvervangingen met `02_Dashboard/_uitvoer/2026-10-11-live-fixes/thema-patch.py`, dan `shopify theme push --only … --nodelete --allow-live`. Prijzen, links en overige instellingen van live zijn niet aangeraakt. Back-up van de 5 bestanden vóór de push: `02_Dashboard/_uitvoer/2026-10-11-live-fixes/backup/live-thema-voor-push/`.

**Geweigerd:** `templates/collection.json` (USP "3000+ sporters gingen je voor" → 3500+). Shopify weigert het bestand om een bestaande ongeldige instelling (`button_border_thickness` < 1), niet om de tekstwijziging. Lars past de USP aan in de thema-editor.

**Via de Admin API (niet het thema):** EN-vertalingen bijgewerkt voor de aankondigingsbalk (3500+), shop-meta EN (zonder 10 PM en "Fewer injuries"), chip "Shipped within 1 business day" op de drie sportpagina's, levertijd en verzendkosten (€35) op de 2.0-productpagina, collectie-USP EN (3500+). Meta description /pages/over-ons NL en EN: 3 gedreven sporters.

**Open bij lars:** beleid plakken (Instellingen → Beleid, tekst in `02_Dashboard/_uitvoer/2026-10-11-live-fixes/beleid-plakken.md`; de koppeling mist `write_legal_policies`), homepage-meta 3000+ → 3500+ (Online Store → Voorkeuren), collectie-USP in de thema-editor.

**Wie:** cloudsessie 11-10, op verzoek van lars. Zie [[2026-10-11-seo-audit-weekdelta]].

---

## 2026-10-02 — LIVE `201132507463`: 9 bestanden, op expliciet verzoek van lars

**Wat:** `assets/hi-headings.css` (kopstijl h1-h3), `assets/hi-faq-hero.css`, `sections/faq-geo.liquid`, `sections/sport-guide.liquid`, `layout/theme.liquid`, `templates/page.sport-tennis.json`, `page.sport-padel.json`, `page.sport-voetbal.json` en `page.veelgestelde-vragen.json`. In de drie sportpagina-templates is de 22:00-verzendbelofte vervangen door "Binnen 1 werkdag verzonden". De sportpagina-templates zijn gebouwd uit de live-template plus alleen de FAQ-sectie uit het werkthema, zodat de live-foto's behouden bleven.

**Hoe:** `shopify theme push` met `--only`, `--nodelete` en `--allow-live`, alleen die 9 bestanden. Back-up van de volledige live-stand van vóór de push: `<gebruikersmap>\live-backup-0210`; het gepushte pakket staat in `<gebruikersmap>\live-push`. Terugdraaien = die 9 bestanden uit de back-up terugpushen (de nieuwe `hi-*.css`, `faq-geo` en `sport-guide` mogen blijven staan).

**Niet mee:** de rest van het werkthema (o.a. 14 `ai_gen`-blocks, gripsocks2-secties, collection-, index- en product-templates, `ss-*`-secties).

**Open:** Engelse vertalingen van de nieuwe secties ontbreken (`/en` toont Nederlandse tekst in koopgids en FAQ). Overige 22:00-plekken staan nog op live: `shop-intro`, `sport-hero`, `sport-proof`, `faq-schema`. Het werkthema is al gecorrigeerd.

**Wie:** hoofdsessie, op verzoek van lars. Zie ook [[Agent Werk & Kwaliteit Overzicht]] (rijen 2-10).

---

## 2026-10-02 — Werkthema `201133490503`: kopstijl, FAQ-pagina en sport-gids

**Waar:** alleen het werkthema; niets live tot de push hierboven.

**Wat:**
- **Kopstijl:** `assets/hi-headings.css`, h1-h3 in Poppins 800, schuin, -0.04em, HOOFDLETTERS. Een regressie (woorden plakten aan elkaar) is opgelost met `word-spacing: .1em` en `overflow-wrap`; door Design Agent en Denzel op tennis mobiel gecontroleerd.
- **Sport-gids:** `sections/sport-guide.liquid` herontworpen voor tennis, padel en voetbal: koopgids en sport-FAQ samengevoegd, uitklapbaar, FAQPage met 11 vragen, foto bij "Kort antwoord", nummering, accent-CTA. Mobiele tabel bijgewerkt met de `visually-hidden`-class.
- **FAQ-pagina:** hero met grotere foto en witte gradient (`assets/hi-faq-hero.css`); logo-slot (TennisNation) in de sport-CTA.
- 22:00-belofte in het werkthema gecorrigeerd naar "binnen 1 werkdag".

**Controle:** Design Agent liep alle paginatypes langs (desktop en mobiel), geen horizontale overflow. `shopify theme check` geeft 14 errors in andere bestanden (o.a. `ss-comparison-table-6`), los van deze wijzigingen.

**Open voor lars (design-keuzes):** heros op `/pages/ontdek-jouw-sport`, `/pages/zakelijk` en `/pages/over-ons` hebben donkere tekst op een donkere foto; homepage-FAQ-vragen staan in hoofdletter-italic; de cart-drawer-titel is oranje; de cookiebanner heeft een eigen kopstijl.

**Wie:** Design Agent (via `/denzel` → Website Agent) en de hoofdsessie.

---

## 2026-09-21 — Nieuw werkthema `201133490503` en sportlanding-systeem

**Waar:** theme `201133490503` "AI website workspace 2.0" (unpublished; lokaal `<gebruikersmap>\ai-workspace-2.0`), opvolger van `200269168967`. Lars wisselde live intussen naar `201132507463`; het schema-herstel van 21-09 (WebSite, FAQPage en Breadcrumb) is daar meegekomen.

**Wat:** sportlanding-systeem: secties `sport-hero`, `sport-proof`, `sport-story`, `sport-product`, `sport-faq`, `sport-related`, `sport-teaser`, stijl `assets/sport-landing.css`, templates `page.sport-{tennis,rugby,voetbal,padel}.json` en een homepage-teaser. Alle `ai_gen_*`-blocks en `gripsocks2-hero` kregen de setting `heading_tag` (H1-H4); de verborgen H1 in de header werd een `<p>`, zodat er precies één H1 per pagina is. Details: [[Sportlanding-systeem (21-9-2026)]].

**Wie:** Website Agent / Design Agent, op verzoek van lars.

---

---

## 2026-09-04 — Werkdossier doorgevoerd in theme `200269168967` (inmiddels vervangen door `201133490503`)

**Waar:** theme `200269168967` ("Bijgewerkte kopie van Bijgewerkte kopie van HÏ Grip WEBSITE", unpublished), op verzoek van lars. Lokale werkkopie: `<gebruikersmap>\higrip-theme-ai2`. Bron van het werk: [[Stand van Zaken — Werkdossier 2026-09-04]].

**Live was op dat moment `199814873415` (historisch: het live-ID is sindsdien gewisseld; de actuele stand staat alleen in [[Technische Procedures]]). Daar is niets naartoe gegaan en gaat ook nooit iets naartoe zonder expliciete opdracht.**

**Kwaliteitscontrole:** `shopify theme check` vóór en na. Baseline van het onaangeraakte thema: 44 offenses over 23 bestanden. Na de wijzigingen: 43 over 22. Eén minder, nul nieuwe — de vier nieuwe bestanden zijn schoon. Alle 120 JSON-templates opnieuw gevalideerd na de tekstwijzigingen.

### Structured data

- **WebSite + SearchAction** toegevoegd (`snippets/hi-website-schema.liquid`, alleen op de homepage). Ontbrak volledig.
- **FAQPage op de homepage aangezet.** `snippets/faq-schema.liquid` bestond al maar werd nergens gerenderd. Eerst geverifieerd dat de acht vragen nog exact overeenkomen met de accordeon-blokken in `templates/index.json` (block-id's `jYYdma`/`rJzNEW`/`zGKLfa`/… ongewijzigd sinds 02-08).
- **BreadcrumbList** toegevoegd (`snippets/hi-breadcrumb-schema.liquid`) voor product-, collectie-, artikel-, blog- en paginapagina's. Bevinding H8. Alleen structured data, geen zichtbare breadcrumb — zo raakt geen bestaand ontwerp van slag.
- **Organization-node gerepareerd** in `sections/header.liquid`: `url` wees naar de *huidige* pagina in plaats van naar de shop-URL, `@context` stond op `http`, en `sameAs` ontbrak. Nu Instagram, TikTok, Facebook, LinkedIn en Trustpilot. Dit is beslispunt 14 — dat kon níet in de Theme Editor, zie de correctie in het werkdossier.
- **`snippets/product-schema.liquid` ontwapend** (bevinding H11). Het snippet werd nergens gerenderd maar bevatte harde fallbacks van 4,5 sterren en 7 reviews op metafields die niet bestaan; wie het ooit aanzette publiceerde verzonnen reviews. De `aggregateRating` is eruit, met een kopcommentaar dat uitlegt waarom het snippet bewust ongebruikt blijft (Horizon zet zelf al Product-schema neer via `structured_data`).
- **`snippets/organization-schema.liquid` gemarkeerd als vervangen** — het zou dubbele Organization- en WebSite-nodes geven.

### Canonical en indexering

- **Beslispunt 8 doorgevoerd** in `snippets/meta-tags.liquid`: `/collections/all` en `/collections/frontpage` krijgen een canonical naar de hub `/collections/gripsokken`. **De regel activeert zichzelf pas zodra de hub producten bevat** — staat de hub nog leeg (beslispunt 1), dan blijft de eigen canonical staan en sturen we geen verkeer naar een lege pagina.
- **Beslispunt 9 doorgevoerd:** `/blogs/intern` krijgt `noindex, follow`.

### Toegankelijkheid en HTML

- **Bevinding K2 opgelost.** Horizon zette op de homepage een verborgen `<h1>` met alleen de merknaam neer; samen met de hero-H1 waren dat er twee, met het merk als eerste. Gedegradeerd naar `<p>`, zodat de zichtbare hero-H1 de enige is.
- **Zes niet-beschrijvende "Klik hier"-links vervangen** door tekst die los van context werkt (WCAG 2.4.4), in `index.json`, `page.veelgestelde-vragen.json` en `product.product-gratis-verzending.json`. Meteen ook de absolute interne link naar `https://www.higrip.nl/…` in `index.json` relatief gemaakt.
- **`og:locale` toegevoegd**, `og:image` van `http:` naar `https:`, de lege `theme-color` gevuld, en de Engelse titelsuffixen ("tagged", "Page N") vertaald.

### Performance

- **30 KB ongebruikte blocking CSS weg.** Zes secties (`gripsocks2-hero`, `gripsocks2-products-trio`, `gripsocks2-proof`, `shop-features-strip`, `shop-hero`, `shop-size-row`) laadden `padel-page.css` terwijl dat bestand uitsluitend `.padel-*`-selectors en `--padel-*`-tokens bevat, en geen van die secties er één van gebruikt. Geverifieerd over alle assets, secties, snippets én templates vóór het verwijderen. De padelpagina laadt het bestand zelf, die blijft ongemoeid.

### Merkkleuren

- **`--hi-*` bestaat nu écht.** Het werkdossier noteerde dat de merkkleuren nergens als CSS-variabele bestonden en elk sectie-CSS-bestand zijn eigen tokens definieerde. Nieuw bestand `assets/hi-brand-tokens.css` (als eerste stylesheet geladen) met alle `--hi-*`-kleuren en de spacing-schaal. Tien CSS-bestanden zijn erop aangesloten via hun eigen tokendeclaratie, met de oude hex als fallback — dus puur additief, geen zichtbare kleurverandering. Onder meer `anniversary-banner.css` gebruikte al `var(--hi-yellow, #CCFF00)` terwijl die variabele nergens gedefinieerd was; die valt nu niet meer terug.

### Overgezet uit het SEO-werkthema

De drie bestanden die op `200249901383` waren gebouwd staan nu ook hier: `sections/collection-faq.liquid`, `assets/collection-faq.css` en `templates/collection.gripsokken.json` (de hub met H1 "Gripsokken voor elke sport."). Alle vereiste secties bestaan in dit thema. De FAQ-sectie bouwt zijn FAQPage-schema uit dezelfde blokken als de zichtbare tekst, dus die twee kunnen niet uit elkaar lopen.

### Tweede ronde dezelfde dag — de tegenspraken rechtgetrokken

Ik had de tegenspraken weggezet als bedrijfsbeslissingen. lars corrigeerde dat: het zijn achterstallige waarden, geen keuzes. Na bevestiging van de juiste waarde staan ze nu overal gelijk in dit thema.

- **Besteldeadline → 22:00** in `index.json`, `page.veelgestelde-vragen.json`, `product.product-gratis-verzending.json` (2×), `collection.gripsokken.json`, `faq-schema.liquid`, `padel-faq.liquid` (2×), `padel-usp-bar.liquid` (2×), en de afwijkende 17:00 in `product-schema.liquid`.
- **Retourtermijn → 30 dagen** in `page.json` (3×), `page.veelgestelde-vragen.json`, `product.product-gratis-verzending.json`.
- **Verzenddrempel → €35** in `page.veelgestelde-vragen.json`, `product.json`, `product.performance-grip-socks-2.json`.
- **Vierde beoordelingscijfer weg:** de schema-default `"4.8/5 op Trustpilot"` in `hi-wk-promo.liquid` naar 4,6 — de waarde die er werkelijk staat.

Daarna nog een volledige sweep over `templates/`, `sections/` en `snippets/`: geen enkele `16:00`, `17:00`, `14 dagen` of `€30` meer over. Geverifieerd op de preview: homepage en FAQ tonen 22:00, 30 dagen en €35, zonder Liquid-fouten. Theme check bleef op 43.

**Bij het natrekken kwam er nog een valse alarm uit:** de link `https://www-higrip-nl.myparcel.me/returns/create` in de FAQ ziet er kapot uit maar klopt — koppeltekens horen in dat MyParcel-subdomein. Niet aangeraakt.

### ⚠️ Hieruit volgt één ding dat alleen in Shopify Admin kan

De **officiële policies** onder `/policies/` lopen nu achter op de site. Verzendbeleid zegt nog "vóór 16:00", retourbeleid "binnen 14 dagen", terwijl de site 22:00 en 30 dagen belooft. Dat is de gevaarlijke richting: ruimer adverteren dan de policy dekt. Beide moeten in Shopify Admin → Instellingen → Beleid worden bijgewerkt. Let op dat `page.verzendbeleid.json` en `page.retourbeleid.json` *themapagina's* zijn die de policies dupliceren — die stonden al goed en zijn niet dezelfde tekst.

### Wat hier bewust níet is gedaan

- **De typografie-instellingen omdraaien.** `type_body_font` staat op `poppins_n8` (800) en `type_heading_font` op `poppins_n4` (400), met paragraafgrootte 14px — nagemeten in de gerenderde CSS: `--font-body--weight: 800` tegen `--font-heading--weight: 400`. Dat is omgekeerd aan de merkregels (body 400 op 15–16px, koppen 700–800 UPPERCASE). Site-breed zichtbare wijziging → wacht op akkoord van lars. Voorstel: Body → Poppins 400, Heading → Poppins 800, paragraaf → 16px; Subheading 700 en Accent 500 blijven.
- **De testimonials-sectie staat nog op 4,5** terwijl Trustpilot 4,6 op 17 reviews toont. Dat is zichtbare copy op de pagina, geen schema-default — even bevestigen voor ik het aanpas.
- **Verzend- en retourgegevens in het productschema** (bevinding H7). Horizon genereert het Product-schema met de `structured_data`-filter; daar valt niets in te injecteren. Dit kan alleen door het native schema te vervangen door een eigen versie — een grotere ingreep die eerst een besluit vraagt.

**Status:** staat op de preview-URL `hi-grip.myshopify.com?preview_theme_id=200269168967`. Niet gepubliceerd.

**Wie:** Website Agent, via Shopify CLI (zie [[Technische Procedures]]).

---

## 2026-11-26

**Wat:** drie ad-landingspagina's live (voetbal, rugby, product) voor de 9 Meta-ads, op opdracht van de gebruiker ("graag pushen naar live, en ook naar Kopie van Live website 23-11-2026"). Volledig aanpasbaar in de editor; koopblok via `hi-bundle` + Horizon-productformulier.

**Waar:** live `205415153991` en `205362889031`. Nieuwe bestanden `sections/hi-adl-*.liquid`, `snippets/hi-adl-*.liquid`, `assets/hi-adl.css/js`, `templates/page.ad-*.json`; in de Kopie ook `snippets/hi-pack-data.liquid` (ontbrak). Pagina's `gripsokken-voetbal`, `gripsokken-rugby`, `performance-gripsokken` met `seo.hidden`. 30 foto's in Bestanden (`adl-*`). Details: `Landingspaginas-ads/shopify/README.md`.

**Status:** live, getest op 375 en 1440 (Kopie) en live: noindex, juiste kop per `?ad=`, winkelwagen met bundelkorting.

**Wie:** Website Agent, via Shopify CLI en Admin API.

---

## 2026-08-02

**Wat:** Organization/WebSite structured data + FAQPage structured data toegevoegd op de homepage.

**Waar:** theme `198505464135` ("HÏ Grip website AI Workspace", unpublished — nooit live). Nieuwe bestanden `snippets/organization-schema.liquid` en `snippets/faq-schema.liquid`, gerenderd via `layout/theme.liquid`.

**Status:** live op de preview-URL (`hi-grip.myshopify.com?preview_theme_id=198505464135`), nog niet door lars naar het live theme gekopieerd.

**Wie:** Website Agent, via Shopify CLI (zie [[Technische Procedures]] voor hoe).

---

## Gerelateerde bestanden

- [[Technische Procedures]] — De procedure die deze wijzigingen mogelijk maakt
- [[Stand van Zaken — Werkdossier 2026-09-04]] — Het dossier waar de wijzigingen van 04-09 uit voortkomen
- [[Conversie Optimalisatie Checklist]] — Volledige checklist waar dit uit voortkomt
- [[Goedkeuringsworkflow]] — Hoe dit richting live gaat

> Map: [[06 Website Agent — Index]]
