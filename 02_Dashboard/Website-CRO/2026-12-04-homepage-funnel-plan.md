---
id: 2026-12-04-homepage-funnel-plan
titel: "Detailplan homepage funnel (13 secties, bouwen in werkthema 206120517959)"
kerntitel: "Homepage in 13 secties gebouwd in het werkthema; koop-test geslaagd, live ongewijzigd"
datum: 2026-12-04
bron: los
routine: ""
categorie: CRO
status: nieuw
prioriteit: P1
samenvatting: "Plan van de Website Agent voor fase 2. Werkthema 206120517959 is een kopie van live 205814956359. Besluiten: hp-04 geen social-sectie, 3D is de live 360-reeks, hp-06 blijft disabled in het thema. Koop-CTA's in sectie 2 en 6, carrousel als lokale video's met link naar de post."
gerelateerd: [2026-12-04-homepage-funnel-opzet, 2026-12-04-homepage-insta-carrousel-selectie]
vervangt: []
bronbestand: ""
deadline: ""
---
# Detailplan homepage funnel

> Map: [[Waar staat wat]]

Opzet: [[2026-12-04-homepage-funnel-opzet]]. Volgorde volgens Lars (4-12, 13 secties). Niets gebouwd in fase 1.

## Wijzigingen v2 (correctie 1)
Punt uit de correctieopdracht -> wat er nu staat (regelnummer in dit bestand).

| # | Punt | Wat er nu staat | Regel |
|---|------|-----------------|-------|
| 1 | Sectie 2 kleur, maat, pack, variant-ID | Kleurkeuze zwart/wit via `product_b`; variant-ID uit maatchip i van het product van de gekozen kleur, plus pack en bundel | r58 |
| 2 | Sectie 6 verkoopt 2.0, kleur, maat, pack | 2.0, zwart/wit, maat, pack 1/3/5; witte reeks blijft bij zwart met "Getoond in wit" (PDP doet dat al: zelfde frames in beide kleursets); zwarte reeks als P3 | r77 |
| 3 | hp-koop.js zelfstandig | Eigen root `[data-hp-koop]`, dataset, FR/frameSrc/loadFrames en fillForm beschreven | r105 |
| 4 | Na "In winkelwagen" | Cartlade opent (thema `cart_type: drawer`, auto-open), zoals PDP | r60 |
| 5 | Sectie 4-CTA | Naar sectie 6 `#koop-3d` | r71 |
| 6 | Reviews bron | Zes reviews hardcoded in `hi-pdp-reviews.liquid`, platform onbekend: apart blok en bronregel, "4,6 op Trustpilot" zonder aantal | r68 |
| 7 | Carrousel | Posters onder toestemmingscheck, P1 edits aanleveren, criterium 6 pas na aanlevering, slide 1 9:16 na snijden, nieuwe kop | r95 |
| 8 | Mobiel meetbaar | Tikdoel 44 px, scrollWidth 390, `touch-action: pan-y`, 360 px hoog, sticky koopbalk, Lighthouse max 5 punten onder live | r114 |
| 9 | Meting | Geen dataLayer/gtag: geen events bouwen, melden, P3 | r126 |
| 10 | Fase 2 en commits | `shopify theme list` vóór elke push als stap 0; 3 commits | r130 |
| 11 | Open vragen | Alle acht gesloten (ja/nee of keuze) met standaard | r144 |

## Stand fase 1
- Werkthema `206120517959` "Homepage funnel 04-12-2026", unpublished, kopie van live `205814956359` "Live Website 1-12-26". Preview: `https://hi-grip.myshopify.com?preview_theme_id=206120517959`. Live niet aangeraakt (theme list 4-12: live nog `205814956359`).
- Lokale kopie met git: `C:\Users\lars\Werk\theme-homepage-funnel` (3 commits). De eerdere run had de map maar zonder sections en templates; die zijn nu volledig gepulld uit het werkthema.
- Nu in `templates/index.json` (volgorde): hp_01, 02, 03, 04, 06, 07, 08, 14, 09, 10, 11, 12. `hp-05-features` staat niet in de template.

## Toets aannames
- **(a) Social media-sectie:** `hp-04-fotoraster` is het niet. Het zijn vier sportfoto's die doorlinken, zonder Instagram. Er bestaat geen social-sectie (alleen links in de footer). Besluit: sectie 11 wordt nieuw (`hp-17-social-carrousel`); hp-04 gaat uit.
- **(b) 3D:** de live 360-reeks uit `hi-pdp-zones` (69 frames `hi-pdp-360-s*.webp`, canvas, zeven kenmerken), niet het GLB uit 205342998855. De reeks toont de witte sok; de kleurkeuze in de koopknop blijft zwart of wit. Een zwarte reeks bestaat niet (open vraag P3).
- **(c) hp-06-brandvideo:** staat nu aan in de template. Besluit: `"disabled": true`, uit de volgorde naar achteren, bestand en instellingen blijven. Het videopatroon (bestandskiezer of mp4-url, poster, laadt pas dichtbij) is de basis voor de videovelden in 1 en 7. Hp-04 krijgt dezelfde behandeling.

## Nieuwe en aangepaste bestanden
`hp-15-social-proof`, `hp-16-koop-3d`, `hp-17-social-carrousel`, `hp-18-slot`, `assets/hp-koop.js` (nieuw); `hp-01-hero`, `hp-02-kies-je-paar`, `hp-08-over-ons` (aangepast: video of koop). `hi-pdp.js` blijft ongewijzigd. Rest ongewijzigd. Stijl: bestaande `hp-base`, `hp-home.css`, `hp-pill`; geen nieuw design. Uiterlijk-vragen gaan naar de Design Agent.

## Per sectie
**1 Hero video** (aandacht). Bron `hp-01-hero`. Nieuw: velden `video_d`, `video_m` (Shopify-bestand of mp4-url) en `poster`; zonder video blijft de foto staan (huidige IMG_3844). Video start na load, gedempt, loop, uit bij `prefers-reduced-motion` en data-besparing. Copy blijft "Performance gripsokken voor sporters". CTA "Shop gripsokken" wordt anker naar sectie 2 (`#kies-je-paar`, één scroll naar kopen) in plaats van `/pages/collection`. Mobiel: video staand, poster 540 px. Meting: `hp_cta_click` (sectie 1).

**2 Product** (keuze en koop). Bron `hp-02-kies-je-paar` (kaarten 1.0 en 2.0). Nieuw per kaart: maatkeuze, pack en knop "In winkelwagen" (standaard 3 paar, zoals de PDP) naast "Bekijk product".
- Kleur: kaart 2.0 heeft twee producten (zwart `performance-gripsokken-2-0-zwart`, wit `performance-gripsokken-2-0-wit`; index.json r128 wijst nu alleen naar zwart). Nieuw blokveld `product_b` (wit) en kleurkeuze zwart/wit met twee staaltjes; de kaart kent al `data-color` en beeld zwart/wit. Kaart 1.0 (`performance-gripsokken`) is één product: geen kleurkeuze, wel maat en pack. Of 1.0 meer kleuren heeft is niet gecontroleerd; dan geldt dezelfde aanpak met `product_b`.
- Variant-ID per combinatie (zelfde regel als `hi-pdp-buy` r185-195 en `fillForm` r131-141): per kaart twee verborgen formulieren (`product-form-component`, één per product, `data-color`). Maatchips komen uit `product.variants` van het zwarte product; chip i hoort bij `variants[i]` van beide producten (zelfde maatvolgorde, zoals de PDP aanneemt; fase 2 test dat per maat). Gekozen kleur bepaalt het actieve formulier; `id` = variant-ID van chip i in dat product, `quantity` = pack (1, 3 of 5), `properties[__section_store_bundle]` = `{bundle_id, bundle_option_id}` uit `hi-pack-data` voor het product-ID van die kleur en dat pack. Uitverkochte maat in de gekozen kleur: chip disabled.
- Prijzen komen uit het product en de bundel (`hi-pack-data`), niet uit de sectie.
- Na "In winkelwagen": zelfde als de PDP. Het formulier gebruikt `product-form-component` met `on:submit="/handleSubmit"`; thema-instelling `cart_type: drawer` en `auto_open_cart_drawer: true` (config/settings_data.json r71, r73): de cartlade opent, geen doorsturen. Fase 2 test dat de lade op de homepage-preview opent.
- Zonder maat geen winkelwagen: de klik stopt met "Kies eerst je maat" (zoals PDP).
- Script: kaartlogica in `hp-koop.js` (gedeeld met sectie 6).
- Mobiel: kaarten onder elkaar, maatchips min 44 px, knop volle breedte. Meting: `hp_add_to_cart` (sectie, product, pack, maat).

**3 Tussensectie social proof** (vertrouwen). Bron `hp-03-bewijsbalk`, ongewijzigd: 3500+, 4,6 (Trustpilot), "Binnen 1 werkdag verzonden". Check in fase 2: het cijfer 4,6 draagt het label Trustpilot. Mobiel: loopt door. Geen CTA.

**4 Social proof** (vertrouwen). Nieuw `hp-15-social-proof`, ontworpen als `hi-pdp-reviews`, kop "De keuze van 3500+ sporters."
- Bron van de zes reviews: hardcoded in `sections/hi-pdp-reviews.liquid` (Adri N., Priscilla V., Dick, Lydia, Rox, Sharon B.; data 8 mei 2025 tot 13 jan 2026). Het platform staat nergens in het bestand of de vault; dat het Trustpilot-reviews zijn is niet aantoonbaar. Daarom niet als één geheel met "21 reviews op Trustpilot": blok 1 = score en link ("4,6 op Trustpilot", zonder aantal); blok 2 daaronder apart met kop "Wat klanten zeggen", de zes reviews (zelfde tekst, naam, datum) en bronregel "Klantreviews van onze productpagina", zonder platformnaam.
- Het getal 21 is van 5-11 (Feiten). Fase 2 telt live op Trustpilot opnieuw; lukt dat niet, dan blijft "4,6 op Trustpilot" zonder aantal.
- Atletenblok (Mike Hansen, Vikas Meijer) standaard uit: toestemming Mike Hansen staat niet in de vault (carrouselnotitie), voor Vikas Meijer niet gecontroleerd. Geen `aggregateRating` in schema.
- Mobiel: horizontale rij met snap, 1,2 kaart zichtbaar. CTA: één link "Naar het product" naar sectie 6 (`#koop-3d`), niet naar sectie 2. Meting: `hp_trustpilot_click`.

**5 Team order** (keuze, B2B-light). Bron `hp-14-teamorders`, ongewijzigd (Tot € 6 goedkoper, één link, gratis verzonden). CTA "Bestel als team" naar `/pages/teamorder#samenstellen`. Meting: `hp_cta_click` (sectie 5).

**6 Product 3D-model + koop** (koop). Nieuw `hp-16-koop-3d`, anker `id="koop-3d"`. Verkoopt Performance Grip Socks 2.0, hetzelfde product als de PDP.
- Links de 360-reeks met zeven kenmerken uit `hi-pdp-zones` (kop "Zeven kenmerken van deze gripsok."), rechts of eronder het koopblok: kleur zwart/wit, maat, pack 1, 3 of 5, "In winkelwagen". Velden `product_zwart` en `product_wit`; variant-ID, bundel en formulieren exact als in sectie 2 en `hi-pdp-buy`.
- 360 en kleur: de reeks is wit (`hi-pdp-360-s000` t/m `s408`, 69 frames). Gecontroleerd op de PDP: de 360-figuur in `hi-pdp-buy` r84 gebruikt in beide kleursets dezelfde witte frames; kleur wisselen verandert de reeks daar niet. Hier hetzelfde: bij zwart blijft de witte reeks staan, met onder de reeks de regel "Getoond in wit" (de regel is nieuw, de PDP heeft hem niet). Zwarte reeks bestaat niet: open vraag P3.
- December-actie 2+1 en andere acties komen uit de bestaande app/bundel; ik wijzig niets aan prijs of korting.
- Na "In winkelwagen": zelfde als de PDP, cartlade opent (zie sectie 2).
- Script: `assets/hp-koop.js`, zie "hp-koop.js: opbouw". Eerste frame laadt direct, de rest pas bij bereiken (IntersectionObserver, marge 600 px).
- Mobiel: 360 boven, vaste hoogte 360 px, kenmerkchips scrollbaar, koopbalk onderin de sectie (zie "Mobiel meetbaar"). Meting: `hp_360_interact`, `hp_add_to_cart` (sectie 6).

**7 Over ons video + link naar social** (vertrouwen). Bron `hp-08-over-ons`. Nieuw: videoveld in het fotovak (zelfde patroon als sectie 1), nu nog huidige foto. De pill-knop krijgt "Volg ons op Instagram" naar `https://www.instagram.com/higrip.nl/` (handle uit Brand Core); "Ons verhaal" blijft als tweede, kleinere link. Geen carrousel hier. Mobiel: 390 px staand vak, beide links onder elkaar. Meting: `hp_social_click` (sectie 7).

**8 Sporten** (keuze). Bron `hp-07-kies-je-sport`, ongewijzigd, links naar de sportpagina's. Meting: `hp_sport_click` (sport).

**9 Tussensectie zakelijk social proof** (vertrouwen). Bron `hp-09-logoband` ("Clubs, winkels en studio's gingen je voor"), ongewijzigd. Alleen logo's die al live staan.

**10 Zakelijk** (keuze, B2B). Bron `hp-10-zakelijk`, ongewijzigd, gratis sample als CTA. Let op: de tekst noemt "vanaf 6 paar" (index.json r903 en r918, kaart Sportwinkels); Feiten noemt voor teamorder 5 paar. Dat zijn verschillende aanbiedingen (winkels versus teams): in fase 2 alleen controleren dat de context klopt en melden, niet aanpassen. Meting: `hp_cta_click` (sectie 10).

**11 Social media** (vertrouwen, sfeer). Nieuw `hp-17-social-carrousel`, na sectie 10, voor FAQ.
- Kop (nieuw, past bij gedempte video; "klinkt" vervalt): "Zo ziet HÏ Grip er op het veld uit." Regel: "Volg ons op Instagram." Concept voor Copy; Lars bevestigt (open vraag P2).
- Bron: [[2026-12-04-homepage-insta-carrousel-selectie]] (Social Agent, kaart t_857eb166): max 5 slides, volgorde 1 Wie doorzet (38 s), 3 en 4 HÏ LIGHTS, 5 Malta pitchdag, 6 This was Malta; 7 en 2 vallen af tot toestemming. Elke slide: poster, overlay max 6 woorden (uit de selectie), link "Bekijk op Instagram" naar de postlink.
- Techniek: lokale mp4 via Shopify Files (zelfde patroon als hp-06); geen Instagram-embedscript, geen externe app. Scroll-snap carrousel, `preload="none"`, poster in webp (max 30 KB, lazy), video laadt pas bij tik of bij beeld, één video tegelijk, gedempt, `playsinline`. Gewicht: eerste lading max 150 KB (alleen posters), per fragment max 4 MB (20 s, 720x1280, ca. 1,5 Mbps), totaal max 20 MB, nooit samen geladen.
- Bronbestanden: de gepubliceerde edits staan niet in HiGripMedia. Lars levert de edits (Drive) aan, Design snijdt (open vraag P1). Fase 2 bouwt posters, lege videoslots en links naar de post. Eerlijk: opzet-criterium 6 (echte video's op de homepage) wordt pas gehaald na aanlevering en snijden, niet in fase 2.
- Toestemmingscheck geldt voor video's én posters: alleen frames zonder herkenbare derden of minderjarigen (en zonder Mike Hansen zonder toestemming); anders een neutrale merkposter zonder personen. Design legt per poster het besluit vast.
- Slide 1 (Wie doorzet, 38 s, 4:3): uitsnede 9:16 na snijden door Design; tot dan alleen poster met link naar de post.
- Ook geblokkeerd voor echte video: muziekrechten, wie in beeld is.
- Mobiel: 1,3 slide zichtbaar, 9:16, swipe, tikdoel play min 44 px. Meting: `hp_carousel_play` (slide), `hp_social_click` (post), alleen als er een meetlaag is (zie Meting).

**12 FAQ** (keuze, drempel weg). Bron `hp-11-faq`, ongewijzigd, FAQ-schema blijft.

**13 Ga door waar anderen stoppen** (koop). Nieuw `hp-18-slot`: reuzenregels en bewegingen uit `hp-12-slogan` ("Ga door waar anderen stoppen."), met de kaart uit `hi-pdp-end` (pack-foto, "3 paar, gratis verzonden, 30 dagen retour"). CTA "Kies je maat" scrolt naar sectie 6 (`#koop-3d`): geen tweede koopformulier, dus geen dubbele CTA. Mobiel: kaart onder de kop, knop volle breedte. Meting: `hp_cta_click` (sectie 13).

## hp-koop.js: opbouw
`assets/hp-koop.js` is een eigen script; `hi-pdp.js` blijft ongewijzigd (het stopt zonder `#hiPdp`, r4-5). Het kopieert alleen de benodigde delen en bouwt alles zelf op:
- **Root:** geen `getElementById('hiPdp')`. Het zoekt `document.querySelectorAll('[data-hp-koop]')` (elke koopkaart in sectie 2 en het koopblok in sectie 6) en stopt als er geen is. Per root eigen state `S = { kleur: root.dataset.start, pack: 3, maat: '' }`.
- **Dataset (door Liquid gezet, zoals `hi-pdp-buy` r47-54):** `data-start`, `data-bundle-zwart` en `data-bundle-wit` (bundel-ID, deel 0 van `hi-pack-data` per product-ID), `data-frame="{{ 'hi-pdp-360-s000.webp' | asset_url }}"`. Op elke pack-radio `data-opt-zwart`, `data-opt-wit` (deel 1 van `hi-pack-data`, index 0, 1, 2 voor pack 1, 3, 5) en `data-price`; op elke maatradio `data-zwart` en `data-wit` (variant-ID's) plus `data-zwart-av` en `data-wit-av`. De formulieren staan per kleur in `.bx__form[data-color]`.
- **360 (alleen sectie 6):** `FR` = frames 0 t/m 408 in stappen van 6 (zoals r67-69); `frameSrc(f)` = `root.dataset.frame.replace('s000', 's' + String(f).padStart(3,'0'))`; `loadFrames()` maakt eenmalig `Image`-objecten (module-breed, `FIMG ||= ...`) en wordt gestart door een IntersectionObserver met marge 600 px op de reeks (r337). Het ana-deel (r309-359: `drawP`, `spinTo`, `pick`, chips, lijst, prev/next) wordt gekopieerd, met als stage `[data-ana-stage]` binnen de root van sectie 6 (niet document-breed).
- **Formulier vullen:** kopie van `field()` en `fillForm()` (r123-141): maakt zo nodig hidden inputs aan en zet `id` = `size.dataset[S.kleur]`, `quantity` = `pack.value`, en `properties[__section_store_bundle]` = `JSON.stringify({ bundle_id: root.dataset[bundleWit of bundleZwart], bundle_option_id: pack.dataset[optWit of optZwart] })`. Wordt aangeroepen bij elke change en vlak vóór de klik op `.bb` (capture-listener zoals r227-237: zonder maat `preventDefault`, `stopPropagation` en "Kies eerst je maat").
- **Niet meegenomen:** galerij, dealteller, maatlade, sticky balk en verzenddag van de PDP.
- Test in fase 2: pack 1, 3 en 5 per kleur in de winkelwagen, juiste variant, bundel-eigenschap aanwezig, korting door de app zichtbaar, cartlade opent.

## Mobiel meetbaar (390 px)
Voor secties 2, 4, 6, 11 en 13, gemeten in fase 2 met Playwright op 390 en 1280 px:
- Tikdoelen (knoppen, chips, staaltjes, links, play): min 44 x 44 px; gemeten met `getBoundingClientRect()` op alle `button, a, input[type=radio]+label` in de secties; elke afwijking is een fout.
- Geen horizontale overloop van de pagina: `document.documentElement.scrollWidth === 390` (alleen rijen met `overflow-x` mogen intern scrollen).
- 360-sleep alleen horizontaal: `touch-action: pan-y` op het 360-vak, zodat verticaal swipen de pagina scrolt en horizontaal de sok draait. Wordt in beide richtingen getest.
- Hoogte van de 360-reeks op mobiel: vast 360 px (frames 1200 px, `object-fit: contain`).
- "Koopknop vast onderin de sectie": de koopbalk met "In winkelwagen" is `position: sticky; bottom: 0` binnen sectie 6 (niet `fixed` op het scherm). Hij is zichtbaar zolang sectie 6 in beeld is en verdwijnt met de sectie; zonder gekozen maat staat er "Kies je maat". Hij overlapt geen andere knop en bedekt de cartlade niet (test op 390 px).
- Lighthouse mobiel (performance): werkthema niet meer dan 5 punten onder live. Nulmeting van live in fase 2 vóór de eerste push; zelfde pagina, zelfde profiel, mediaan van drie runs.

## Template en volgorde
`index.json` order: hp_01, hp_02, hp_03, social_proof (hp-15), hp_14, koop_3d (hp-16), hp_08, hp_07, hp_09, hp_10, social_carrousel (hp-17), hp_11, slot (hp-18), daarna hp_04 en hp_06 met `"disabled": true`. `hp-12-slogan` blijft als bestand bestaan maar valt uit de volgorde (zelfde aanpak: disabled, niet verwijderd).

## Meting
Er staat geen `gtag` of `dataLayer` in `layout/theme.liquid`; GA4 loopt vermoedelijk via het Shopify-kanaal. Fase 2 controleert eerst op de preview of `window.dataLayer` of `gtag` bestaat. Ontbreekt het: geen events bouwen, dat melden aan Lars (open vraag P3, standaard niet bouwen) en niets blind pushen. Add-to-cart meet Shopify zelf al. De `hp_*`-events in dit plan zijn dan voorbereid, niet gebouwd.

## Bouwvolgorde fase 2
0. Vóór elke push opnieuw `shopify theme list` (thema-ID en rol `live` controleren, W1); geen ID uit dit plan of uit geheugen overnemen.
1. Template: volgorde, hp-04 en hp-06 uit. 2. `hp-15-social-proof` (lage kans op fouten). 3. `hp-16-koop-3d` met `hp-koop.js` en CTA-test (pack 1, 3, 5 in winkelwagen, korting door app zichtbaar). 4. Koop in `hp-02`. 5. `hp-18-slot`. 6. Videovelden in hp-01 en hp-08. 7. `hp-17-social-carrousel` met posters. 8. Meting (alleen als er een meetlaag is). 9. Screenshots 390 en 1280 px, naast de PDP-bron voor secties 4, 6 en 13; metingen uit "Mobiel meetbaar"; Theme Check; push alleen naar `206120517959` (nooit `--live`).

## Risico's
- **Snelheid:** 360-frames, video's en carrousel; lazy-load en poster-first houden de eerste lading klein. Lighthouse mobiel: werkthema max 5 punten onder live, nulmeting live in fase 2.
- **Dubbele CTA's:** koop staat in 2 en 6; 4 en 13 verwijzen naar 6, hero naar 2.
- **Packkorting:** komt van Section Store in de winkelwagen; `hi-bundle` is alleen weergave. Prijzen niet dupliceren in de sectie.
- **PDP-script op home:** `hi-pdp.js` hangt aan `#hiPdp` en stopt daarna; daarom een eigen `hp-koop.js`.
- **Persoonsbeelden:** reviews met naam komen van de PDP; atleten en teamvideo's alleen na toestemming; posters vallen onder dezelfde check.
- **Maatvolgorde zwart/wit:** variant-koppeling per index veronderstelt gelijke maatvolgorde in beide producten (zoals de PDP); fase 2 test per maat.

## Niet te testen in fase 2
Echte videoweergave (video's niet af), Instagram-weergaven (Buffer-token verlopen), live betaling (geen checkout), GA4-ontvangst zonder GA4-toegang, Gmail- of in-app-browser gedrag.

## Open vragen voor Lars
Alle besluiten zijn gesloten (ja/nee of keuze); de standaard is het Denzel-besluit en omkeerbaar.
- [ ] P1 · Levert Lars de gepubliceerde edits (Drive) aan, zodat Design ze snijdt voor de carrousel? Ja/nee. Standaard: ja; tot aanlevering posters + link, opzet-criterium 6 niet gehaald.
- [ ] P1 · Mag het atletenblok (Mike Hansen, Vikas Meijer) mee op de homepage? Ja/nee. Standaard: nee (uit).
- [ ] P2 · Hero-CTA naar sectie 2 in plaats van `/pages/collection`: akkoord? Ja/nee. Standaard: ja.
- [ ] P2 · Sectie 7: knop "Volg ons op Instagram", "Ons verhaal" als tweede link: akkoord? Ja/nee. Standaard: ja.
- [ ] P2 · Carrouselselectie en kop "Zo ziet HÏ Grip er op het veld uit.": akkoord of vervangen? Standaard: akkoord, Design snijdt.
- [ ] P2 · Zijn de zes PDP-reviews Trustpilot-reviews? Ja/nee/weet niet. Standaard: niet als Trustpilot labelen.
- [ ] P3 · Zwarte 360-reeks laten maken? Ja/nee. Standaard: nee, witte reeks met "Getoond in wit".
- [ ] P3 · Ontbreekt dataLayer/gtag op de preview: geen events bouwen en melden? Ja/nee. Standaard: ja.

## Stand fase 2 (4-12-2026, tussenstand, niet af)
Gebouwd en gepusht naar werkthema 206120517959 (live 205814956359 ongewijzigd, `theme list` voor elke push gecontroleerd): snippet hp-koop-panel, assets hp-koop.js/css, hp-02 met koopblokken (#kies-je-paar), nieuwe secties hp-15 social proof (zes PDP-reviews, niet als Trustpilot gelabeld), hp-16 product 3D + koop (#koop-3d), hp-17 social carrousel (neutrale posters uit thema-assets + postlinks, lege videoslots), hp-18 slot; videovelden in hp-01 en hp-08; sectie 7 "Volg ons op Instagram" + "Ons verhaal"; hero-CTA naar #kies-je-paar; atletenblok niet gebouwd; geen meet-events. Theme Check: 0 errors op eigen bestanden (alleen ExcessiveSettingsCount-warnings op hp-01/02/08).
NIET AF: koop-test per kleur/pack (eerste run gaf lege cart na ATC, oorzaak niet vastgesteld; daarna 429 "Even geduld" door mijn eigen cart-calls en browserverbinding weggevallen), screenshots 390 px en alle secties, Lighthouse, mobiele meetpunten, linktest. hp-02 1280 px: kaarten tonen koopblok, vision-check meldde mogelijk afgesneden packkeuze (nog niet bevestigd).

## Stand bouw (Claude Code)
4-12-2026, tweede bouwronde. De tussenstand van fase 2 hierboven is afgekeurd en vervangen. Werkthema `206120517959` "Homepage funnel 04-12-2026". Preview: https://hi-grip.myshopify.com/?preview_theme_id=206120517959. Live `205814956359` is niet aangeraakt: `shopify theme list` vóór elke push toonde 205814956359 [live] en 206120517959 unpublished. Lokale repo `Werk\theme-homepage-funnel`, commit `f1913fa`.

Aanpak: de nieuwe secties hergebruiken de markup en klassen van de productpagina binnen een `.hi-pdp`-wrapper. `hi-pdp.css` tekent ze dus precies zoals op de PDP. Kop, lead en knoppen in homepage-secties gebruiken `hp-home.css`. Eigen script `assets/hp-funnel.js`; `hi-pdp.js` en de PDP-secties zijn ongewijzigd. Het koopblok (`snippets/hp-buy.liquid`) zet de bundel via `properties[__section_store_bundle]` zoals hi-pdp-buy, met de pack-data uit `hi-pack-data`. Er is niets hardgecodeerd.

Volgorde: hp-01 hero (videoveld telefoon/laptop, foto tot de video er is) → hp-02 kies je paar (kaarten ongewijzigd; de knop opent een koopsheet met kleur, pack 1/3/5, maat en In winkelwagen; onderaan op telefoon, rechts op laptop) → hp-03 bewijsbalk → hp-15 social proof (bewijs "95% meer grip" compact in drie momenten, met bronregel; reviews met score 4,6 en "21 reviews op Trustpilot", live nageteld; de zes reviewkaarten zonder bronlabel, zonder atleten) → hp-14 teamorders → hp-16 360° (69 frames, sleep om te draaien, 7 zones, koopblok zwart/wit, anker #koop) → hp-08 over ons (videoveld + "Volg ons op Instagram") → hp-07 kies je sport → hp-09 logoband → hp-10 zakelijk → hp-17 Instagram (6 eigen posts met link, neutrale posters zonder gezichten, videoslot per kaart, geen embedscript) → hp-11 FAQ → hp-18 slot ("Ga door waar anderen stoppen.", 3-pack-kaart, "Kies je maat" naar #koop, "Alle gripsokken bekijken"). hp-04, hp-06 en hp-12 staan op disabled.

Getest:
- Koop-test op de preview met 4 add-to-carts, alle prijzen correct en met de juiste bundel. Daarna is de winkelwagen leeggemaakt.
  - Wit 3-pack via de sheet: €44,95.
  - Zwart 1-pack: €17,95.
  - Zwart 5-pack via het 360-blok: €69,95.
  - 1.0 3-pack: €35,95.
- De cartlade opent na het toevoegen en toont "3-pack korting".
- Zonder maat blokkeert de knop met "Kies eerst je maat".
- Screenshots van alle secties op 390 en 1280 px. Secties 4, 6 en 13 zijn naast de PDP gelegd.
- Geen horizontale overflow (scrollWidth = viewport).
- Tikdoelen in de nieuwe delen zijn minimaal 44 px.
- Geen Liquid-fouten.
- Theme Check: 0 errors in de eigen bestanden. De 226 errors elders in het thema bestonden al.

Niet getest: echte video's (nog niet aangeleverd), betalen en checkout, Lighthouse/PageSpeed, GA4-events, in-app-browsers.

- [ ] P1 · hp-02 toont nog de x2-dealprijzen (€7,48 / €8,98, doorgestreept €14,95 / €17,95), terwijl de deal op 30-11 is afgelopen. Dit is een prijsinstelling en is daarom niet aangepast; Lars beslist.
- [ ] P2 · Video's aanleveren voor de hero (telefoon/laptop), over ons en de zes Instagram-kaarten. De velden staan klaar in de editor.
- [ ] P3 · De alt-tekst van de Trustpilot-sterren in het thema zegt "4.5"; het feitenbestand zegt 4,6.

Ronde 3 (4-12, feedback Lars: "niet mooi genoeg", sectie 3 klopt niet, atleten en sportersfoto's ontbreken):
- Sectie 4 is opnieuw opgebouwd als fotomuur in homepagestijl (hp-04). Daarin staan:
  - de atleten Mike Hansen en Vikas Meijer met portret en hun PDP-quote;
  - vier actiefoto's uit Shopify (tennis, padel, rugby, voetbal) met een link naar de sportpagina;
  - de zes reviews als losse kaarten.
- Op laptop is de muur een bento van vier kolommen, op telefoon een veegmuur van twee rijen.
- Daaronder staat de bewijsband "95% meer grip dan met een gewone sok", met bronnen.
- Lars koos de atleten nu zelf. Dat vervangt het eerdere besluit "geen atletenblok"; beide staan al live op de PDP.
- Sectie 3 (bewijsbalk): de code is gelijk aan live, alleen groter en met meer ruimte (item 22/34 px).
- Theme commit `fff087b`.
- Geen actiefoto staat naast een review, zodat een foto nooit als de reviewer leest.

Ronde 4 (4-12, feedback Lars: social proof "veel te onoverzichtelijk", atleten eerst en het grootst, daarna quotes met sportfoto's; Instagram en slot beter):
- Sectie 4 (social proof) staat nu op een witte achtergrond en heeft twee delen:
  - eerst de atleten, met dezelfde kaart als op de productpagina (`.ath` uit hi-pdp.css), alleen groter (laptop: portret 240 px, quote 22 px);
  - daarna een dambord van drie reviews (Priscilla, Dick, Sharon) met drie sportfoto's ernaast (tennis, padel, voetbal). Op laptop 3 kolommen, op telefoon 2. De foto's zijn voorbeelden; Lars vervangt ze in de editor.
- De bewijsband 95% staat standaard uit. Volt op wit werkt niet; in het blok kun je hem weer aanzetten.
- Reviews van Adri, Lydia en Rox en de rugbyfoto zijn uit de sectie gehaald; je kunt ze als blok terugzetten.
- Instagram (sectie 11): links een vaste kolom met kop, account en knop met pijlen, rechts reels die doorlopen tot de rand.
- Slot (sectie 13): actiefoto voetbal (Drive VOETBAL IMG_1991) met kop en koopkaart (3-pack, kleur en maat). De kop op laptop is 88 px; bij 112 px liep hij buiten de kolom.
- Fout gevonden en hersteld: het koopblok in het slot werd niet gestart. Daardoor ging het 3-pack voor €53,85 in de winkelwagen, zonder bundel. Na de fix klopt het: 2.0 zwart 39-42, 3 stuks, €44,95, bundel QUUW/nSrL, en de cart-drawer opent. De winkelwagen is weer leeg.
- Controle: theme check zonder nieuwe fouten, geen horizontale overloop op 375 en 1280, en live (205814956359) ongewijzigd.
- Theme commit `a76e29a`.
- Bijwerking: er komen nog 2 atleten bij (besluit Lars). Bij 3 of 4 atleten staan de kaarten op laptop staand naast elkaar (portret 4:5, daaronder quote, naam en positie). Een quote is optioneel. De quotetegels zijn op laptop 4:3 met grotere tekst. Theme commit `f41e108`.
- Slot (sectie 13) is nu een tussensectie, geen koopsectie meer (feedback Lars). De kop en scroll-animatie zijn dezelfde als bij HÏ 12 · Slogan: wit en volt, de regels komen uit hun masker en schuiven uit elkaar. Daaronder staat een gewone pill-knop "Shop gripsokken". Op de achtergrond staat de slotfoto van de productpagina (hi-pdp-rb-zwart-veld.jpg) op 50%. Theme commit `4344a6e`.
- Instagram (sectie 11) is nu een compacte tussensectie (besluit Lars). Bovenaan staat één balk met de kop (40 px), het account en de knop, op laptop met pijlen. Daaronder een strook kleine reels: 200 px op laptop, 44% op telefoon. Hoogte: 580 px op laptop, 508 px op telefoon. Theme commit `983f943`.

## 11-12-2026 · verbeterpunten Lars (gepusht naar 206120517959, commit e80f32d in theme-homepage-funnel)
- Social proof: kop op laptop op één regel; bij 4+ atleten staan ze naast elkaar met reviews eronder. Blokken Daan van der Avoird en Mees Voets staan er **uitgeschakeld** in: geen portret op de Drive en geen quote. Aanzetten in de editor zodra foto + letterlijke quote er zijn (Mees: na aankondiging).
- 360: nieuwe instelling "Schone weergave" (aan): alleen de sok, geen kenmerk-knoppen, nummer, label, pijlen of uitleg; draait rustig rond (16 s per rondje, pauzeert bij slepen). Achtergrond van de frames maakt Lars zelf wit.
- Over ons: "Standaard geluid aan". Browsers staan geluid pas toe na de eerste klik/tik; daarna gaat het geluid automatisch aan. Video laadt eerder (900px vooruit). Laptopversie is al 1080p en niet bijgesneden; de onscherpte zit in het bronbestand (nachtbeelden, 4,8 Mbps). Fix = scherpere export.
- B2B: titel "HÏ Grip voor je club, winkel of studio."; telefoon-indeling "Catalogus" (Clubs lang links, Winkels en Studio's rechts).
- Instagram: laptop 4 kaarten in beeld (groter), slepen met de muis en scrollwiel schuift de rij; klik op een reel opent hem groot op de site; alleen de volgknop/profiel gaat naar Instagram. Feed-cache 20 min (was 6 uur); Behold zelf ververst de volgers 1x per 24 uur (gratis plan).
- Slot "Ga door waar anderen stoppen": telefoon 56px boven/onder en geen minimale hoogte meer.
- [ ] P2 · Scherpere 16:9-export van de over ons-video (1080p, hogere bitrate) uploaden
- [ ] P2 · Portret + quote Daan van der Avoird aanleveren en blok aanzetten
