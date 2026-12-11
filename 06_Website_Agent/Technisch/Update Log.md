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

## 2026-12-11 — Ledenpas-popup vervangt de SendWILL-popup (LIVE)

Op akkoord van Timo: thema `206497972551` gepubliceerd, welkomstmail aan, SendWILL-popup uit. Details: [[2026-12-08 Ledenpas-popup en app]].

## 2026-12-10 — Productpagina 2.0: flits maatadvies weg (LIVE)

Melding Timo: bij doorklikken naar de productpagina flitste kort een maatschema. Oorzaak: het paneel `#hiPdpSizeDr` in `hi-pdp-buy` stond alleen met `transform` buiten beeld; tijdens laden was het even zichtbaar. Fix: inline `<style>` vóór de scrim, `.hi-pdp .drawer` krijgt `visibility:hidden` (met vertraagde visibility-transitie) en pas `visible` met `.on`. Commit `e1d680b5`, gepubliceerd met akkoord van Timo. Flits zelf niet te testen met screenshots; 1.0-pagina (Horizon-template) niet aangepast.

## 2026-12-10 — Shoppagina ronde 5 en 6: tikken, infoblok, Trustpilot-strook (LIVE)

Feedback Timo: foto's tikken werkte slecht, kop "Gripsokken kopen bij HÏ Grip" brak lelijk af, infoblok en Trustpilot-strook matig (oude beige kleur, slecht uitgelijnd), maattekst bij de 1.0 weg. Alles gepubliceerd met akkoord van Timo (commits `173ccbcc`, `d2fe9a0f`, `0817ad50`).
- Oorzaak tikprobleem: op touch maakte de eerste tik de (lege) hoverfoto zichtbaar in plaats van de link te volgen. Fix: in `hi-shop.css` onder `@media (hover: none)` hover-effecten uit en `img.hi-s-alt` verborgen.
- `hi-shop-4`: opgebouwd als cijferregel (+95%, bron Apps et al. 2022), korte lead (f6) en twee keuzerijen 1.0/2.0 met pijlknop; nieuwe velden `stat_big`, `stat_txt`, `p10_t/d`, `p20_t/d`. Oude velden f7 t/m f15 bestaan nog maar worden niet meer getoond. Kop: vaste spatie tussen HÏ en Grip.
- `hi-shop-5`: nieuwe opmaak `hi-s-tp`, wit met lijn, twee gelijke blokken met scheidingslijn; sectie-achtergrond op #ffffff.
- `hi-shop-2`: maattekst 1.0 (f25) leeg en verborgen; knoppen onderaan uitgelijnd (`hi-s-card__body` flex, voet `margin-top:auto`). Losse "r" in de CSS (sed-fout ronde 4) verwijderd.
- Engels bijgewerkt via `translationsRegister` (f6 en de nieuwe velden; f25 verwijderd).
- Les: de sandbox-`sed` zet `\r` in een vervanging om naar de letter r; gebruik `$(printf '\r')`. En `sed '1,/\*\//d'` op `collection.json` maakte het bestand leeg, omdat de sandboxversie geen commentaarkop heeft; hersteld vóór de commit.
- Gecontroleerd: screenshots nl desktop en mobiel, en mobiel. Tikken op echte telefoon niet getest.

## 2026-12-10 — Shoppagina ronde 4: telefoonweergave (LIVE)

Opdracht Timo: introtekst weg, voordelen naast elkaar op telefoon, vergelijkregel en knop netter. Commit `65e0e119` op `206448394567`, gepubliceerd met akkoord van Timo.
- `hi-shop-1`: intro en teller alleen tonen als ze gevuld zijn; in `collection.json` leeggemaakt. Engelse vertalingen van die twee velden verwijderd.
- `hi-shop-3`: onder 900 px drie kolommen naast elkaar, icoon boven de tekst, gecentreerd.
- `hi-shop-2`: onder 640 px vergelijkvraag links en knop rechts op één regel; subregel verborgen.
- Engels label 2.0 "Ultimate performance" werd op telefoon afgekapt, nu "Peak performance".
- Gecontroleerd: screenshots nl desktop en mobiel, en mobiel.

## 2026-12-10 — Shoppagina: verbeterpunten (LIVE)

Stand: Timo publiceerde `206448394567` "Shop op collectie 09-12-2026" (nu live, rol MAIN). De oude pagina `collection` is verborgen; 301's voor nl en en werken (getest). Opdracht Timo: "nu de andere punten fixen". Homepagethema en de 1.0/2.0-wissel blijven op zijn verzoek voor later.

Commit `f568e00c` op `206448394567`, gepubliceerd op 10-12 met akkoord van Timo (checksums gelijk aan live):
- `hi-shop-2`: mobiel fotovlak 4:5 met 34 px ruimte boven de sok, zodat het label niet meer over sok en logo valt.
- `hi-shop-2` + `hi-shop.js`: hoverfoto's laden niet op schermen zonder muis; sokfoto's met srcset 450/600/900.
- `hi-shop-2` en `hi-shop-4`: links houden Engelse bezoekers op /en.
- 26 templates: `/collections/all` vervangen door `/collections/gripsokken`.
- Gecontroleerd: screenshots desktop en mobiel; md5 van de overige wachtende bestanden is gelijk aan live, dus er wordt niets teruggedraaid.

Direct live: collectiebeschrijving nl en en van 3000+ naar 3500+, plus het ontbrekende leesteken voor "95%". Engelse teksten van de shoppagina staan sinds 10-12 live (akkoord Timo): 52 velden via `translationsRegister`. Ze hangen aan thema `206448394567` (`OnlineStoreThemeJsonTemplate/collection`); controleer bij overzetten naar een ander thema of ze meekomen en registreer ze anders opnieuw.

## 2026-12-10 — Shoppagina naar /collections/gripsokken (WERKTHEMA, nog niet live)

Opdracht Timo (9-12): de shop en de collectie liepen door elkaar. "Shop" in het menu ging naar `/pages/collection` (template `page.shop`), met de Verdubbel-prijzen €7,48 en €8,98 nog als vaste tekst. Google indexeert `/collections/gripsokken`, maar die had een oude opzet ("3000+", "4.5 / 5", "vanaf €5,50 per paar", oude handles). Twee shoppagina's concurreerden in Google.

Werkthema **`206448394567` "Shop op collectie 09-12-2026"** (kopie van live `206420508999`, commit `a845ff7`):
- `templates/collection.json` = de vijf `hi-shop`-secties uit `page.shop.json` (intro, keuzehulp en reviewslider eruit). Geldt ook voor `/collections/all`, die noindex blijft en doorstuurt.
- `sections/hi-shop-2.liquid`: de prijs komt nu uit het product (`all_products['performance-gripsokken']` en `['performance-gripsokken-2-0-zwart']`, `| money`), zonder doorgestreepte prijs. De vaste tekst is alleen nog een terugval. Geldt ook voor `page.shop`.
- `sections/header.liquid`: de drie regels die `/collections/gripsokken` in het menu vervingen door `/pages/collection` zijn weg. Het menu in de admin wees al naar de collectie.
- `layout/theme.liquid`: `/collections/all` stuurt nu door naar `/collections/gripsokken`.
- Links naar `/pages/collection` omgezet in hp-01, hp-04, hp-13 (footer), cart-drawer, index, vergelijkpagina, survey en FAQ. Er staan nu nul links naar `/pages/collection` in het thema.
- Gecontroleerd in de preview (desktop en mobiel): H1 "Gripsokken", prijzen €14,95 en €17,95, canonical `/collections/gripsokken`, menu "Shop" naar de collectie.

Ronde 2 (10-12, Timo: "vergelijkblok en gratis verzending/snel in huis zien er lelijk uit"), commits `d019ac4` en `d2695a7`:
- Vergelijkblok: geen zwarte balk meer (`compare_bg` #ffffff, `compare_text` #000000 in `collection.json` en `page.shop.json`). Wit met 2 px zwarte lijn boven, kop schuin, vet en in hoofdletters (26 px, mobiel 22), zin in grafiet eronder en een zwarte pill met chevron.
- Voordelen (`hi-shop-3`): lijn-iconen van 28 px, zwart en zonder gele bollen (Iconografie: line-art, geen vlakken). Titels niet meer in hoofdletters en geen tussenlijnen.
- CSS onderaan `assets/hi-shop.css`, met `.hi-shop` ervoor (de oude regels hadden die prefix en wonnen anders).

Ronde 3 (10-12, Timo: "de gele accenten zijn wel leuk om erbij te hebben"), commit `60eef73`: de iconen staan weer in gele cirkels (40 px, lijn-icoon zwart erop) en het laatste woord van de vergelijkkop ("2.0?") krijgt een gele markeerbalk (`.hi-s-mark`, via Liquid in `hi-shop-2`). De rest van ronde 2 blijft: witte strook, kop in huisstijl, geen tussenlijnen.

**Bij live zetten (alleen op go):** eerst `theme list`. De live-kopie is van 9-12, dus controleer of live sindsdien gewijzigd is. Dan publiceren. In de admin: pagina `collection` verbergen en een URL-omleiding maken `/pages/collection` → `/collections/gripsokken` (301). Daarna de live site controleren.

## 2026-12-09 — Survey (flitsinterview) terug met codegenerator (LIVE)

Opdracht Timo ("zet het klaar op het livethema, dit moet echt werken").

Probleem: het live thema van 1-12 (en al sinds het thema van 4-11) draaide een oude `hg-survey` zonder codegenerator. De surveymail stuurt alleen `?sport=` mee (geen code), dus na invullen kreeg de klant alleen een code als SendWILL-popup 379247 nog werkte. De Cloudflare Worker `higrip-codes` zelf werkte wel.

Nieuw live thema `206420508999` "Kopie van Live Website 1-12-26" = kopie van live `205814956359` van 9-12 14:28 UTC plus vier bestanden uit de vault-versie (laatste stand van `output/survey-pagina`, git `9b952c29^`), md5 gecontroleerd:
- `sections/hg-survey.liquid` (82f2d0fb…), `assets/hg-survey.js` (607a9858…), `assets/hg-survey.css` (11902690…): 5 vragen, stijl avond, codegenerator met Turnstile.
- `templates/page.survey.json`: zoals de vault-versie, met `code_endpoint` `https://higrip-codes.higrip.workers.dev/code`, de Turnstile site key, en `team_image` `shopify://shop_images/fi39-team.jpg` (het asset `hg-survey-team.jpg` stond niet op het thema).
- Voorvertoning en live gecontroleerd: pagina rendert zonder Liquid-fouten, endpoint en sleutel staan erin, Worker antwoordt op CORS (204).
- Niet getest: een echte code ophalen (de botcheck moet een mens doorlopen).
- Oud live `205814956359` staat nog als unpublished thema, ongewijzigd (terugval).
- Getest door Timo: werkt. Daarna (zelfde dag, LIVE) vraag 2 verbeterd, omdat je op mobiel niet zag dat er onder de knoppenbalk meer opties staan. Zolang er opties onder de balk vallen: vervaging boven de balk en de knop "Scroll voor meer opties" met pijltje (tik = halve scherm omlaag) in plaats van de teller. Nieuwe sectie-instelling `more_label`. Bestanden: `sections/hg-survey.liquid` (ba24aba1…), `assets/hg-survey.js` (3ea3c7d0…, functie `moreCheck`), `assets/hg-survey.css` (6f2385fc…, blok onderaan). Getest op 375×812: hint aan bij start, uit met teller terug onderaan de opties.
- Daarna (zelfde dag, LIVE): Timo meldde dat Verstuur en de knoppen na versturen traag reageren. Oorzaak: versturen herlaadt de hele pagina via het Shopify-contactformulier, en pas daarna starten de Turnstile-botcheck en de Worker. Aanpassing in `assets/hg-survey.js` (437bfe32…) en `assets/hg-survey.css` (0c19c0d9…): Verstuur toont direct een laadrondje (`is-busy`); vanaf vraag 4 draait de botcheck al op de achtergrond (`presolve`, token in sessionStorage `hg-survey-ts`, max. 4,5 min geldig) en het bedankscherm stuurt dat token meteen naar de Worker. Is het token weg, verlopen of geweigerd, dan volgt de gewone botcheck. Gecontroleerd: script live, botcheck start bij vraag 4. Of het token op een echte telefoon binnenkomt, is nog niet getest (de testbrowser wordt door Turnstile niet doorgelaten).

## 2026-12-04 — Homepage funnel in 13 secties (WERKTHEMA)

Werkthema `206120517959` "Homepage funnel 04-12-2026", lokaal `Werk	heme-homepage-funnel` commit `f1913fa`. Nieuw: `snippets/hp-buy.liquid`, `assets/hp-funnel.css/js` en de secties `hp-15-social-proof`, `hp-16-koop-360`, `hp-17-instagram` en `hp-18-slot`. Aangepast: `hp-01` (videoveld), `hp-02` (koopsheet), `hp-08` (videoveld en Instagram-link) en `templates/index.json`. hp-04, hp-06 en hp-12 staan op disabled. De koop-test (4 add-to-carts, wit en zwart, pack 1/3/5) en de cartlade werken. Live is niet aangeraakt. Details: [[2026-12-04-homepage-funnel-plan]] (Stand bouw).

## 2026-12-04 — Teamorder-weergave: korting in % en losse prijs als anker (WERKTHEMA)

Opdracht Timo, onderbouwing in [[2026-12-04-teamorder-staffel-kortingsgevoel]] (bevinding 4 en 8).

Werkthema `206109671751` "Teamorder weergave 04-12-2026" (kopie van live van 4-12 09:45 UTC), via Shopify MCP `theme_bash` + `theme_commit`, commit `e90dd5ca`:
- `assets/to-teamorder.js`: hulpfuncties `toPct`, `toTop`, `toPctAt`, `toWa` na `unit()`. Staffelbalk krijgt een rij `.to-tlx__p` met het % van de duurste sok; winkelwagenregel toont de losse prijs in `<s>`; totaal vult `tnorm` (Normaal) en zet in `save` een pill `.to-pct` met het %; nudge-teksten krijgen `[k]` (%) en `[a]` (aantal paar van de volgende stap); staffeltabel krijgt `.to-pc` met het % per sok; deeltekst vervangt `[max]`, `[laag]` en `[los]`.
- `sections/to-03-samensteller.liquid`: in `.to-tot` een verborgen regel `tnorml`/`tnorm` vóór de korting, `dt.to-sv` voor het kortingslabel; nieuwe instelling `l_list` ("Normaal"); standaard `l_save` nu "Teamkorting"; standaard WhatsApp-tekst met `[max]`, `[laag]`, `[los]`.
- `assets/to-teamorder.css`: blok "teamorder weergave 04-12-2026" achteraan (5 rijen in de balk, pill zwart met volt via `--to-nd-bg`/`--to-nd-ac`).
- `templates/page.teamorder.json`: hero `sub` "Tot 33% teamkorting. Vanaf 5 paar, altijd gratis verzonden.", `l_save` "Teamkorting", `n_start` "Nog [n] paar tot [k] teamkorting.", `n_next` "+[n] paar en je krijgt [k] korting op alle [a] paar."
- Getest in de preview (desktop en mobiel) bij 3, 10, 15 en 50 paar, 2.0 en 1.0 gemengd; geen consolefouten. Afrekenen en kortingscodes ongewijzigd.

Nog niet live. Live zetten kan door dit werkthema te publiceren (het bevat alles van live op 4-12 09:45 UTC) of door de vier bestanden in het live thema te zetten.

## 2026-12-04 — Teamorder-staffel naar 5 stappen van €0,50 (LIVE)

Besluit Timo, onderbouwing in [[2026-12-04-teamorder-staffel-kortingsgevoel]].

Live thema `205814956359` "Live Website 1-12-26":
- `templates/page.teamorder.json`, sectie `samensteller`: staffelblokken `staffel_7` (20+), `staffel_9` t/m `staffel_12` (30+ t/m 45+) verwijderd; `off` van 10+ naar 4,50, 15+ naar 5,00, 25+ naar 5,50. 5+ (4,00) en 50+ (6,00) ongewijzigd. Alleen instellingen, geen code: balk en staffeltabel bouwen zich uit de blokken op.
- Zelfde bestand, sectie `faq`, blok `qa_1`: zin over de staffel vervangen door "Bij 10, 15, 25 en 50 paar zakt de prijs per paar telkens met 50 cent."
- Opgeslagen in de code-editor van de Shopify-admin. De Shopify MCP had een verouderde kopie van het live thema (bestanden van vóór 4-12 07:47) en weigerde te publiceren ("changed_on_shopify"); niets overschreven.
- Kortingscodes: TEAM10 €4,50, TEAM15 €5,00, TEAM25 €5,50; TEAM20, TEAM30, TEAM35, TEAM40, TEAM45 verlopen.
- Getest: balk, staffeltabel, winkelwagen bij 10, 15 en 25 paar en de checkout met TEAM15.

Ook bijgewerkt (niet live): werkthema's `205897498951` "Teamlink test 01-12-2026" en `206054293831` "Snelheid 3-pack test 03-12-2026". Oudere thema's met de oude staffel: niet publiceren zonder dit template.

## 2026-12-04 — Homepage-FAQ: link "Bekijk onze gripsokken" naar de productpagina

Aanleiding: striking-distance-meting [[2026-12-03-seo-striking-distance]]. De NL-homepage rankt zelf voor "grip sokken" (432 vertoningen in 90 dagen, positie 11,6) in plaats van de productpagina. Een interne link met het zoekwoord in de linktekst wijst Google de winnaar aan.

In testthema `206054293831` "Snelheid 3-pack test 03-12-2026" (unpublished, gekozen door Lars; niet live):
- `templates/index.json`, sectie `hp_11` (Veelgestelde vragen), blok `faq_1` "Wat zijn gripsokken?": `l1_label` = "Bekijk onze gripsokken", `l1_url` = `/products/performance-gripsokken`. Alleen instellingen, geen code.
- Gecontroleerd in de preview (`?preview_theme_id=206054293831`): link staat in de DOM, geen Liquid error.
- Live overzetten: in de editor van het live thema dezelfde twee velden invullen bij die FAQ-vraag. Niet het hele index.json kopiëren.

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

---

---

---

---

---

---

---

## 2026-11-26

**Wat:** drie ad-landingspagina's live (voetbal, rugby, product) voor de 9 Meta-ads, op opdracht van de gebruiker ("graag pushen naar live, en ook naar Kopie van Live website 23-11-2026"). Volledig aanpasbaar in de editor; koopblok via `hi-bundle` + Horizon-productformulier.

**Waar:** live `205415153991` en `205362889031`. Nieuwe bestanden `sections/hi-adl-*.liquid`, `snippets/hi-adl-*.liquid`, `assets/hi-adl.css/js`, `templates/page.ad-*.json`; in de Kopie ook `snippets/hi-pack-data.liquid` (ontbrak). Pagina's `gripsokken-voetbal`, `gripsokken-rugby`, `performance-gripsokken` met `seo.hidden`. 30 foto's in Bestanden (`adl-*`). Details: `Landingspaginas-ads/shopify/README.md`.

**Status:** live, getest op 375 en 1440 (Kopie) en live: noindex, juiste kop per `?ad=`, winkelwagen met bundelkorting.

**Wie:** Website Agent, via Shopify CLI en Admin API.

---

---

## Ouder archief

Secties van vóór 2026-10-26 staan in [[Update Log — archief tot 2026-10-26]] (onderhoudsbeurt 2026-12-02, letterlijk verplaatst).

---

## Gerelateerde bestanden

- [[Technische Procedures]] — De procedure die deze wijzigingen mogelijk maakt
- [[Stand van Zaken — Werkdossier 2026-09-04]] — Het dossier waar de wijzigingen van 04-09 uit voortkomen
- [[Conversie Optimalisatie Checklist]] — Volledige checklist waar dit uit voortkomt
- [[Goedkeuringsworkflow]] — Hoe dit richting live gaat

- 2026-12-04 Homepage funnel fase 2 tussenstand in werkthema 206120517959: secties 15-18 en koopblokken gebouwd, test en screenshots nog open (zie plan, Stand fase 2).

> Map: [[06 Website Agent — Index]]
