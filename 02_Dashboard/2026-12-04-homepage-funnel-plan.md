---
id: 2026-12-04-homepage-funnel-plan
titel: "Detailplan homepage funnel (13 secties, bouwen in werkthema 206120517959)"
kerntitel: "Per sectie funnelrol, bron, nieuw of hergebruikt, copy, CTA, mobiel en meting; bouwvolgorde voor fase 2"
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

## Stand fase 1
- Werkthema `206120517959` "Homepage funnel 04-12-2026", unpublished, kopie van live `205814956359` "Live Website 1-12-26". Preview: `https://hi-grip.myshopify.com?preview_theme_id=206120517959`. Live niet aangeraakt (theme list 4-12: live nog `205814956359`).
- Lokale kopie met git: `C:\Users\lars\Werk\theme-homepage-funnel` (2 commits). De eerdere run had de map maar zonder sections en templates; die zijn nu volledig gepulld uit het werkthema.
- Nu in `templates/index.json` (volgorde): hp_01, 02, 03, 04, 06, 07, 08, 14, 09, 10, 11, 12. `hp-05-features` staat niet in de template.

## Toets aannames
- **(a) Social media-sectie:** `hp-04-fotoraster` is het niet. Het zijn vier sportfoto's die doorlinken, zonder Instagram. Er bestaat geen social-sectie (alleen links in de footer). Besluit: sectie 11 wordt nieuw (`hp-17-social-carrousel`); hp-04 gaat uit.
- **(b) 3D:** de live 360-reeks uit `hi-pdp-zones` (69 frames `hi-pdp-360-s*.webp`, canvas, zeven kenmerken), niet het GLB uit 205342998855. De reeks toont de witte sok; de kleurkeuze in de koopknop blijft zwart of wit (open punt: zwart-reeks bestaat niet).
- **(c) hp-06-brandvideo:** staat nu aan in de template. Besluit: `"disabled": true`, uit de volgorde naar achteren, bestand en instellingen blijven. Het videopatroon (bestandskiezer of mp4-url, poster, laadt pas dichtbij) is de basis voor de videovelden in 1 en 7. Hp-04 krijgt dezelfde behandeling.

## Nieuwe en aangepaste bestanden
`hp-15-social-proof`, `hp-16-koop-3d`, `hp-17-social-carrousel`, `hp-18-slot` (nieuw); `hp-01-hero`, `hp-02-kies-je-paar`, `hp-08-over-ons` (aangepast: video of koop). Rest ongewijzigd. Stijl: bestaande `hp-base`, `hp-home.css`, `hp-pill`; geen nieuw design. Uiterlijk-vragen gaan naar de Design Agent.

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

**10 Zakelijk** (keuze, B2B). Bron `hp-10-zakelijk`, ongewijzigd, gratis sample als CTA. Let op: de tekst noemt "vanaf 6 paar", Feiten noemt voor teamorder 5 paar; mogelijk twee verschillende aanbiedingen, in fase 2 nagaan en melden, niet zelf aanpassen. Meting: `hp_cta_click` (sectie 10).

**11 Social media** (vertrouwen, sfeer). Nieuw `hp-17-social-carrousel`, na sectie 10, voor FAQ.
- Kop (nieuw, past bij gedempte video; "klinkt" vervalt): "Zo ziet HÏ Grip er op het veld uit." Regel: "Volg ons op Instagram." Concept voor Copy; Lars bevestigt (open vraag P2).
- Bron: [[2026-12-04-homepage-insta-carrousel-selectie]] (Social Agent, kaart t_857eb166): max 5 slides, volgorde 1 Wie doorzet (38 s), 3 en 4 HÏ LIGHTS, 5 Malta pitchdag, 6 This was Malta; 7 en 2 vallen af tot toestemming. Elke slide: poster, overlay max 6 woorden (uit de selectie), link "Bekijk op Instagram" naar de postlink.
- Techniek: lokale mp4 via Shopify Files (zelfde patroon als hp-06); geen Instagram-embedscript, geen externe app. Scroll-snap carrousel, `preload="none"`, poster in webp (max 30 KB, lazy), video laadt pas bij tik of bij beeld, één video tegelijk, gedempt, `playsinline`. Gewicht: eerste lading max 150 KB (alleen posters), per fragment max 4 MB (20 s, 720x1280, ca. 1,5 Mbps), totaal max 20 MB, nooit samen geladen.
- Geblokkeerd voor plaatsing met echte video: fragmenten snijden (Design), muziekrechten, wie in beeld is, Mike Hansen. Fase 2 bouwt de sectie met posters en lege videoslots; zonder video blijft de slide een poster met link naar de post.
- Mobiel: 1,3 slide zichtbaar, 9:16, swipe. Meting: `hp_carousel_play` (slide), `hp_social_click` (post).

**12 FAQ** (keuze, drempel weg). Bron `hp-11-faq`, ongewijzigd, FAQ-schema blijft.

**13 Ga door waar anderen stoppen** (koop). Nieuw `hp-18-slot`: reuzenregels en bewegingen uit `hp-12-slogan` ("Ga door waar anderen stoppen."), met de kaart uit `hi-pdp-end` (pack-foto, "3 paar, gratis verzonden, 30 dagen retour"). CTA "Kies je maat" scrolt naar sectie 6 (`#koop-3d`): geen tweede koopformulier, dus geen dubbele CTA. Mobiel: kaart onder de kop, knop volle breedte. Meting: `hp_cta_click` (sectie 13).

## Template en volgorde
`index.json` order: hp_01, hp_02, hp_03, social_proof (hp-15), hp_14, koop_3d (hp-16), hp_08, hp_07, hp_09, hp_10, social_carrousel (hp-17), hp_11, slot (hp-18), daarna hp_04 en hp_06 met `"disabled": true`. `hp-12-slogan` blijft als bestand bestaan maar valt uit de volgorde (zelfde aanpak: disabled, niet verwijderd).

## Meting
Er staat geen `gtag` of `dataLayer` in `layout/theme.liquid`; GA4 loopt vermoedelijk via het Shopify-kanaal. Fase 2 controleert eerst op de preview of `window.dataLayer` of `gtag` bestaat; zo niet, dan meldt ik dat en push ik de events niet blind. Add-to-cart zelf meet Shopify al.

## Bouwvolgorde fase 2
1. Template: volgorde, hp-04 en hp-06 uit. 2. `hp-15-social-proof` (lage kans op fouten). 3. `hp-16-koop-3d` met `hp-koop.js` en CTA-test (pack 1, 3, 5 in winkelwagen, korting door app zichtbaar). 4. Koop in `hp-02`. 5. `hp-18-slot`. 6. Videovelden in hp-01 en hp-08. 7. `hp-17-social-carrousel` met posters. 8. Meting. 9. Screenshots 390 en 1280 px, naast de PDP-bron voor secties 4, 6 en 13; Theme Check; push alleen naar `206120517959` (nooit `--live`).

## Risico's
- **Snelheid:** 360-frames, video's en carrousel; lazy-load en poster-first houden de eerste lading klein. Meten met Lighthouse mobiel vóór en na (live als nulmeting).
- **Dubbele CTA's:** koop staat in 2 en 6; 13 verwijst door. Hero verwijst naar 2.
- **Packkorting:** komt van Section Store in de winkelwagen; `hi-bundle` is alleen weergave. Prijzen niet dupliceren in de sectie.
- **PDP-script op home:** `hi-pdp.js` hangt aan `#hiPdp`; daarom een eigen `hp-koop.js`.
- **Persoonsbeelden:** reviews met naam komen van de PDP; atleten en teamvideo's alleen na toestemming.

## Niet te testen in fase 2
Echte videoweergave (video's niet af), Instagram-weergaven (Buffer-token verlopen), live betaling (geen checkout), GA4-ontvangst zonder GA4-toegang, Gmail- of in-app-browser gedrag.

## Open vragen voor Lars
- [ ] P1 · Mag het atletenblok (Mike Hansen, Vikas Meijer) mee op de homepage? Standaard uit.
- [ ] P2 · Hero-CTA naar het productblok in plaats van `/pages/collection`: akkoord?
- [ ] P2 · Sectie 7: knop "Volg ons op Instagram", "Ons verhaal" als tweede link: akkoord?
- [ ] P2 · Carrousel: bevestig of vervang de selectie, Design snijdt de fragmenten.
