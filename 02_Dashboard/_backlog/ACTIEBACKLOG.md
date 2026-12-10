# HÏ Grip — Actiebacklog

> Map: [[Waar staat wat]]

**Dit is het enige bestand dat je dagelijks hoeft te openen.**
De dagrapporten zijn archief; hier staat wat er te doen is.

Laatst bijgewerkt: 10 december 2026 (actiecontrole)
Open: 40 · Afgerond: 21 (1 afgevinkt, wordt zondag verplaatst naar AFGEROND.md)

Zet een `x` tussen de haken als iets af is. De routine ruimt afgevinkte punten elke zondag op en verplaatst ze naar `AFGEROND.md`.

---

## P1 — Deze week

### [ ] 2. Reviewapp koppelen — pas dáárna AggregateRating (herzien 15 sep 2026)
**Waarom:** Sterren in de SERP verhogen de doorklikratio zichtbaar. Maar de volgorde was omgekeerd: `snippets/product-schema.liquid` bevatte al een `aggregateRating` met een hardcoded 4,5 uit 7 beoordelingen, terwijl er geen enkele zichtbare review op de productpagina staat. Dat is precies de overtreding die hieronder gewaarschuwd werd. Bij de audit van 15 september is die node **verwijderd**; het bestand rendeerde nog niet op de remote, dus het is nooit live geweest.
**Waar:** eerst Shopify admin (reviewapp), daarna pas `snippets/product-schema.liquid`
**Wat:** 1) Koppel een reviewapp die echte klantbeoordelingen verzamelt. 2) Zorg dat de beoordelingen zichtbaar op de productpagina staan. 3) Zet dan pas de `aggregateRating` terug, gevoed uit de metafields van die app — nooit met vaste waarden.
**Let op:** Zolang stap 1 en 2 niet af zijn, is dit punt geblokkeerd. Niet vooruitlopen.
**Update 11 okt 2026 (weekonderhoud):** staat sinds 15 sep (26 dagen) zonder beweging op P1 — de drieweken-regel slaat aan. Niet verlaagd naar P2, want de CTR-winst blijft relevant zodra een reviewapp gekoppeld is; wel expliciet als blokkade gemarkeerd: dit punt wacht op een menselijke keuze (reviewapp koppelen) en kan niet door Claude worden opgepakt.
**Effect:** Hogere CTR op je belangrijkste zoekterm zonder dat je positie hoeft te stijgen.
**Inspanning:** Reviewapp een half dagdeel, schema daarna 1 uur

### [ ] 10. Conversions API (CAPI) instellen (herzien 18 sep 2026, aangevuld 25 sep 2026, 9 okt 2026)
**Update 22 nov 2026 (weekonderhoud):** staat sinds 30 okt (23 dagen) zonder beweging op P1 — de drieweken-regel slaat aan. Niet verlaagd naar P2: de advertentiecampagne is inmiddels gestart (besluit 26 okt) en zonder CAPI loopt de meting vanaf dag 1 mis, precies het risico waarvoor dit punt op P1 staat. Wel expliciet als blokkade gemarkeerd: de resterende stap (pixel + CAPI instellen in Meta Events Manager) is mensenwerk, geen Claude-taak — Growth Radar kan dit alleen blijven volgen.
**Update 30 okt 2026 (Growth Radar, Social):** Meta's eigen peak-season-gids (22 okt 2026) geeft het cijfer achter de 0 verkopen uit de lopende A/B-test ([[2026-10-29-ads-funnel-en-snelheid-productpagina]]): een ad set onder de leerdrempel van ~50 conversies/week draait ~28% duurder per aankoop, en de huidige campagne optimaliseert op "Betaalproces starten" — 0 resultaten, dus geen leersignaal (bevestigt het al geplande event-switch naar "Content bekijken" na 3 nov). Blijvende vuistregel voor de herstart: weekbudget ÷ (kosten per resultaat × 50) = het aantal ad sets dat het budget boven de leerdrempel houdt — bij een klein budget dus liever minder, grotere ad sets. Kies bij de Ads Manager-inrichting ook bewust één attributiemodel (standaard/incrementeel/custom) en laat die instelling daarna een maand ongewijzigd: elke wijziging herstart de leerfase.
**Update 26 okt 2026 (besluit Team HÏ Grip, opgewaardeerd naar P1):** de advertentiebudget-beslissing waarop dit punt wachtte is genomen — deze week starten met Ads. CAPI vanaf dag 1 van de eerste campagne inrichten (zie ook punt 24, ChatGPT Ads, zelfde besluit).
**Update 9 okt 2026:** Meta heeft begin maart 2026 click-through-attributie beperkt tot echte linkkliks; likes, shares, saves en video-views van 5+ seconden tellen sindsdien apart mee als "engage-through-attributie", standaard aan met een venster van 1 dag (Search Engine Land). Meenemen bij de Ads Manager-inrichting zodra het budget besloten is: anders telt de gerapporteerde ROAS ook niet-klik-conversies mee.
**Update 25 sep 2026:** Op higrip.nl draait op dit moment géén Meta- of TikTok-pixel. Een nieuw geïnstalleerde pixel zonder advertentieverkeer valt precies in Shopify's Optimized-pauzeprofiel. Zet hem daarom bij installatie meteen op **Always on** (Instellingen → Klantgebeurtenissen → App-pixels). Meta's one-click CAPI (sinds 15 apr 2026) staat in Events Manager.
**Waarom:** Zonder server-side signalen optimaliseert Meta op incomplete data. Relevant zodra je serieus gaat adverteren, niet eerder. Meta verwijderde op 12 januari 2026 de 7- en 28-dagen view-attributievensters uit de Ads Insights API (gerapporteerde conversies daalden 15-40% bij veel adverteerders) en mobiele Safari-pixeltracking is door iOS-privacybeperkingen nagenoeg dood (gaten tot 50-70%). CAPI is daarmee geen latere optimalisatie meer, maar de meetbasis vanaf de eerste advertentie-euro.
**Wachten op:** Een lopende advertentiebudget-beslissing — genomen, zie Update 26 okt 2026 hierboven.
**Let op:** Zodra die beslissing valt, CAPI vanaf dag 1 inrichten — niet pas toevoegen als de eerste campagnes al lopen.
**Inspanning:** half dagdeel (pixel + CAPI), zodra het ads-platform gekozen is

### [ ] Besluit: negatieve voorraad op alle zes 2.0-varianten ondanks InStock-schema (nieuw 16 nov 2026, bevestigd 23 + 30 nov 2026)
**Waarom:** Alle zes 2.0-varianten (zwart en wit, alle drie maten) tonen al minstens sinds 16 november een negatieve voorraad in de Shopify Admin API: PGSZ201 -7, PGSZ202 -28, PGSZ203 -37, PGSW201 -10, PGSW202 -20, PGSW203 -36 (cijfers 30 nov; op 23 nov nog -6/-23/-30/-8/-15/-24 — het tekort loopt op, niet af, passend bij de Black Friday-piek in sessies/orders deze week). Ook de twee "Gratis actiepaar"-producten (verdubbel-app) op de 2.0-varianten staan licht negatief (-1 tot -4). `totalInventory` toont per hoofdproduct nog 0. Tegelijk meldt het Product-schema op de productpagina's nog steeds `InStock` (al los bekend sinds 2 nov) — dat risico op een Google Shopping/Merchant Center-afkeuring (markup zegt op voorraad, werkelijkheid is uitverkocht/backorder) wordt met deze cijfers groter, niet kleiner.
**Waar:** Shopify admin → voorraadbeheer Performance Gripsokken 2.0 Zwart/Wit (+ de twee gratis-actiepaar-producten); Product-schema (`availability`)
**Wat:** Team HÏ Grip bevestigt de echte voorraadstatus (backorder toestaan, bijbestellen, of verkoop pauzeren) en past de voorraad en/of het schema daarop aan. Claude wijzigt geen voorraad of instellingen.
**Gevonden op:** 16 november 2026 (SEO- en conversietest, Shopify-logboek RUN 8 — nooit in de vault geregistreerd), bevestigd en verder verslechterd 23 november 2026 (RUN 9) en 30 november 2026, zie [[2026-11-23-seo-conversietest-run-9]] en [[2026-11-30-seo-conversietest-run-10]]

### [ ] [conversietest] Collectiebeschrijving op /collections/gripsokken: oude versie live, geen interne links, verouderde "3000+ sporters" (nieuw 16 nov 2026, bijgewerkt 30 nov 2026)
**Waarom:** De collectiebeschrijving staat op 30 nov wél weer op `/collections/gripsokken` (circa 190 woorden, bevestigd via `descriptionHtml` én op de live pagina) — dat corrigeert de eerdere melding dat ze "verdwenen" was. Het is echter niet de aangeleverde versie: de tekst mist nog steeds elke interne link naar de sportpagina's (padel, tennis, voetbal, rugby) of de vergelijkingspagina, en bevat het verouderde "3000+ sporters" terwijl de bevestigde waarde sinds 11 okt 3500+ is (de homepage gebruikt zelf al correct 3500+). SEO-titel, meta description en alt-teksten van RUN 2 staan nog overeind; de titel is nog steeds 61 tekens (1 te lang).
**Waar:** `/collections/gripsokken` — Shopify admin, `descriptionHtml` + SEO-titel
**Wat:** Een kant-en-klare conceptbeschrijving (161 woorden, met interne links en 3500+) + kortere titel (57 tekens) staan al in het Shopify-logboek `seo-routine-logboek`, sectie 9.2. `[CHECK]` in dat concept blijft open: een mens kiest en plakt de definitieve tekst in `descriptionHtml`.
**Gevonden op:** 16 november 2026 (SEO- en conversietest, Shopify-logboek RUN 8 — nooit in de vault geregistreerd), bevestigd en verduidelijkt 23 november 2026 (RUN 9) en 30 november 2026, zie [[2026-11-23-seo-conversietest-run-9]] en [[2026-11-30-seo-conversietest-run-10]]
**Update 7 december 2026 (RUN 11):** ongewijzigd — `descriptionHtml` (192 woorden) bevat nog steeds geen interne links naar de sportpagina's en nog steeds "3000+ sporters" in plaats van 3500+. Het concept uit RUN 8 (seo-routine-logboek 9.2) staat klaar om te plakken.

### [ ] [conversietest] Besluit: Waardebalk-blok publiceren of loslaten — voor de derde keer verloren door thema-wissels (nieuw 7 december 2026, eerder bevestigd 24 november 2026)
**Waarom:** Het Waardebalk-blok (`hi-pack-value-bar`: gratis-verzenddrempel + prijs per paar) is af en getest sinds RUN 3 (5 okt 2026). Het is twee keer eerder "verloren" aangetroffen doordat het MAIN-thema en het unpublished testthema steeds door nieuwe kopieën worden vervangen (RUN 7, 9 nov; herbouwd RUN 9, 23 nov; door de actiecontrole bevestigd op 24 nov in thema `204029296967`). Vandaag (RUN 11) bestaat `204029296967` niet meer in de actieve themalijst en staat het blok nergens meer: niet in het huidige MAIN-thema (`205814956359`, "Live Website 1-12-26") en niet in het nieuwste SEO-testthema (`205822394695`, "SEO-audit fixes 30-11-2026"). Sinds 23 nov zijn er minstens 10 nieuwe unpublished thema-kopieën bijgekomen (Black Friday, snelheidstests, teamorder, PageSpeed-tests) die telkens los van elkaar worden gemaakt zonder het blok over te nemen. Opnieuw herbouwen in weer een nieuwe kopie lost het onderliggende probleem niet op.
**Waar:** Shopify-thema's (MAIN en unpublished kopieën); blok bestond laatst in `204029296967`
**Wat:** Team HÏ Grip besluit: (1) het blok publiceren naar het live thema nu het al twee maanden getest en bevestigd is, of (2) bewust loslaten als het niet meer gewenst is. Zonder besluit blijft dit elke paar weken opnieuw "verloren" en "herbouwd" zonder ooit klanten te bereiken.
**Gevonden op:** 7 december 2026 (SEO- en conversietest RUN 11), eerder 9 november en 23 november 2026, bevestigd 24 november 2026 door de actiecontrole

### [ ] Besluit: B2B-outreach weer aanzetten (stil sinds 30 sep 2026) (nieuw 30 nov 2026, gemigreerd uit een verdwenen weekoverzicht-actie — kritiek verlies)
**Waarom:** Dit is sinds de koersbepaling van 11 oktober 2026 herhaaldelijk het belangrijkste openstaande besluit genoemd (o.a. geheugenregel 12-10: "B2B-koersbepaling van 11-10 (83% van de omzet uit B2B, outreach stil sinds 30-09) staat nog open bij Lars — belangrijkste besluit van de maand"). De dragende notitie `2026-10-11-omzetgroei-koersbepaling` (8 open acties) is op 29 november 2026 door de bewaartermijn-opruiming verwijderd zónder migratie naar deze backlog — ondanks dat de Denzel-weekoverzicht-routine van 23 november ten onrechte meldde dat dit al als los backlogpunt stond. Van de 8 oorspronkelijke acties zijn er via het weekoverzicht van 23-11 nog 5 bekend (zie hieronder); 3 andere zijn niet meer te achterhalen.
**Waar:** B2B-outreach (Partnership Agent, Pipeline Tracker)
**Wat:** Team HÏ Grip besluit: (1) B2B-outreach weer aanzetten, met als doel 40 clubs/winkels benaderd vóór 31-12-2026; (2) de 2.0-voorraad van −67 paar in Shopify bevestigen en de datum van de volgende batch; (3) een herhaalorder-ronde bij de 8 bestaande B2B-klanten als voorstel laten uitwerken (Partnership Agent → B2B Klanten Agent); (4) vóór 1-1-2027 één beachhead kiezen op basis van B2B-omzet per sport, niet op marktomvang; (5) de omzetdoelen 2026/2027 in Strategische Keuzes (€100k/€200k) gelijktrekken met het financiële plan. 3 verdere acties uit de oorspronkelijke notitie zijn onherstelbaar verloren.
**Gevonden op:** 11 oktober 2026 (koersbepaling), gemigreerd 30 november 2026 uit [[2026-11-23-weekoverzicht]] en `02_Dashboard/_geheugen/denzel-week.md`, nadat de brondetails al verloren waren

---

## P2 — Deze maand

### [ ] [regressie] `/pages/gripsokken-2-0` en `/pages/gripsokken-2-1` missen meta description en robots-meta (nieuw 2 nov 2026)
**Waarom:** Deze week voor het eerst in de sitemap, zonder `-a`/`-b`-suffix (anders dan de al bekende noindex,nofollow-varianten `/pages/gripsokken-2-0-a` en `-b` uit de audit van 27 okt). Beide nieuwe pagina's hebben hetzelfde H1 ("Performance Gripsokken 2.0 Wit"), dezelfde Product/Brand/Offer/ProductGroup-schema, geen `<meta name="description">` en geen `robots`-meta (dus standaard indexeerbaar) — een duplicate-content-risico tegenover elkaar en tegenover de echte productpagina's. De prijsweergave is correct (€19,95 als doorgestreepte "Normale prijs", €17,95 als echte "Prijs met korting" — besluit 29-10), dat is geen fout. Paid Social ging deze week van 0 naar 139 sessies, deels landend op deze pagina's (`?view=ab-b`, `?eaPreview=true&pb=0`) — vermoedelijk een actieve campagne.
**Waar:** `/pages/gripsokken-2-0`, `/pages/gripsokken-2-1` — Shopify admin
**Wat:** Bevestigen of dit tijdelijke campagnepagina's zijn (dan `noindex,nofollow` zoals de `-a`/`-b`-varianten) of permanent bedoeld (dan unieke meta description per pagina en nagaan of duplicate content t.o.v. elkaar gewenst is). Gerelateerd, niet gewijzigd: `2026-10-27-seo-audit-higrip-nl` (Besluit: doel van de `-a`/`-b`-testpagina's bevestigen).
**Gevonden op:** 2 november 2026 (regressiecheck + SEO-conversietest, onafhankelijk bevestigd)
**Update 9 november 2026:** meta description en robots-meta ontbreken nog steeds (ongewijzigd open). Vooruitgang: beide pagina's hebben inmiddels wél volledig Product/ProductGroup/Offer/Brand-schema (was er bij de vorige check nog niet).

### [ ] [regressie] `/pages/teamorder` mist een meta description (nieuw 2 nov 2026)
**Waarom:** Nieuw in de sitemap deze week. Titel ("Teamorder – HÏ Grip") is aanwezig en correct, maar er is geen `<meta name="description">`.
**Waar:** `/pages/teamorder` — Shopify admin
**Wat:** Meta description toevoegen die aansluit op het doel van de pagina (teambestellingen).
**Gevonden op:** 2 november 2026 (regressiecheck)

### [ ] [regressie] `/blogs/trends/de-twee-grootste-problemen-in-de-sportwereld-het-antwoord-van-4-ondernemende-sporters` geeft nu een directe 404; blog `/blogs/trends` is leeg (nieuw 9 nov 2026)
**Waarom:** Deze URL stond minimaal sinds 28 september elke week in de verplichte regressiecheck-lijst als "nieuwste artikel" en was dus geïndexeerd (sitemap). Hij is nu uit `sitemap_articles_1.xml` verwijderd en geeft 404 in plaats van een 301. De blog `/blogs/trends` zelf bestaat nog maar toont "geen artikelen in deze blog. Kom snel terug." Tegelijk zijn er 4 nieuwe/andere artikelen onder `/blogs/hi-grip` verschenen (lastmod ~5 nov).
**Waar:** `/blogs/trends/de-twee-grootste-problemen-in-de-sportwereld-het-antwoord-van-4-ondernemende-sporters`, `/blogs/trends`
**Wat:** Of het artikel herstellen/verplaatsen met een 301 vanaf de oude URL naar een vervangend artikel of naar `/blogs/hi-grip`, zodat eventuele backlinks en resterende ranking niet verloren gaan; of, als bewust verwijderd, alsnog een 301 zetten.
**Gevonden op:** 9 november 2026 (regressiecheck)

### [ ] [regressie] Homepage: 13× `alt=""` op contentafbeeldingen (nieuw 9 nov 2026)
**Waarom:** Grens is 12; het gaat om echte product-/sfeerfoto's (o.a. `hp-sh-sok-10`, `hp-sh-sok-20-zwart`, `IMG_0269`, `IMG_0231`, `IMG_0252`, `IMG_0258`, elk 2×), waarschijnlijk door een dubbele `<img>/<source>`-render — niet om decoratieve iconen.
**Waar:** Homepage, de 6 betrokken afbeeldingen
**Wat:** Beschrijvende alt-tekst toevoegen (bv. "HÏ Grip gripsokken 2.0 zwart in actie").
**Update 30 nov 2026 (regressiecheck):** telling nu 12× `alt=""` op de homepage — weer binnen de grens. Niet zelf afgevinkt (dat doet de actiecontrole); mogelijk door de Black Friday-campagnewisseling verdwenen in plaats van bewust opgelost.
**Gevonden op:** 9 november 2026 (regressiecheck)

### [ ] [merchant] Merchant Center koppelen aan de servicesleutel (nieuw 2 nov 2026)
**Waarom:** Eerste run van module D (Backlinks & Merchant Center). `google_data.py merchant` geeft geen koppeling: er staat geen `merchant.account_id` in `02_Dashboard/_data/instellingen.json`, en de servicesleutel (`ga4-mcp@higrip-analytics.iam.gserviceaccount.com`) heeft geen toegang in Merchant Center. Zonder koppeling kan deze module nooit productstatussen, afkeuringen of feedfouten meten.
**Waar:** Google Cloud-project `higrip-analytics` (Merchant API aanzetten) + Merchant Center → Instellingen → Mensen en toegang + `02_Dashboard/_data/instellingen.json`
**Wat:** Merchant API aanzetten, de servicesleutel toevoegen als lezer in Merchant Center, en het Merchant Center-account-ID invullen in `instellingen.json`.
**Gevonden op:** 2 november 2026 (Backlinks & Merchant Center)
**Update 7 december 2026:** nog steeds niet gekoppeld (`merchant.account_id` nog `null`).

### [ ] [backlinks] Opname aanvragen in gripsokken-vergelijkingslijstjes (nieuw 7 december 2026)
**Waarom:** Websearch naar `"higrip.nl" -site:higrip.nl` en `"HÏ Grip" OR "HI Grip" gripsokken -site:higrip.nl` (laatste maand) leverde geen vermeldingen of backlinks op — zelfde uitkomst als de eerste run (2 nov). Eén van de gevonden pagina's, `thuisfitness.nl/gripsokken-voetbal/` ("Beste gripsokken voetbal van 2026 – Top 10"), noemt 10 andere gripsokken-merken (Prostec, THR, CALSOVO, FitSockr e.a.) maar HÏ Grip niet — een gemiste kans in een niche-vergelijkingslijst die al op gripsokken rankt.
**Waar:** `thuisfitness.nl/gripsokken-voetbal/` (en vergelijkbare "beste gripsokken"-lijstjes)
**Wat:** Contact leggen met dit soort contentsites om HÏ Grip toe te voegen aan hun vergelijkingslijst; dit is een voorstel, geen verzoek — uitvoeren doet een mens.
**Gevonden op:** 7 december 2026 (Backlinks & Merchant Center)

### [ ] [conversietest] Productbeschrijvingen 1.0 en 2.0 missen padel/tennis/rugby en bevatten een storende `<code>`-tag (nieuw 19 okt 2026)
**Waarom:** Geen van de drie productbeschrijvingen noemt alle kernsporten. De 1.0-beschrijving noemt "padel, voetbal, hockey, fitness en meer" (tennis en rugby ontbreken uit de opsomming); de 2.0-beschrijving (zwart én wit) noemt alleen "tennis, basketbal, fitness en pilates" — padel (de grootste beachhead) en rugby (sinds deze week een eigen sportpagina) ontbreken volledig. Daarnaast staat er, al sinds de nulmeting van 23 sep gesignaleerd maar nooit als apart punt vastgelegd, nog steeds een `<code>`-tag in de 2.0-beschrijving rond "Voetbalsokken met grip, ook perfect voor tennis, basketbal, fitness en pilates" — dat tag rendert doorgaans in een monospace-fallbackfont, in strijd met de harde merkregel "alleen Poppins" (CLAUDE.md §4).
**Waar:** Shopify admin → productbeschrijving van Performance Gripsokken (1.0), Performance Gripsokken 2.0 Zwart en 2.0 Wit
**Wat:** 1.0: "Geschikt voor padel, voetbal, hockey, fitness en meer" → "Geschikt voor padel, voetbal, tennis, rugby, hockey, fitness en meer". 2.0 (zwart én wit): `<code>`-tag verwijderen en de zin aanvullen tot "Gripsok met grip, ook perfect voor padel, tennis, rugby, basketbal, fitness en pilates". Volledige voor/na-HTML in het Shopify-logboek `seo-routine-logboek`, RUN 5.
**Gevonden op:** 19 oktober 2026 (SEO- en conversietest, auditblok B)

### [ ] [conversietest] Productafbeeldingen Performance Gripsokken (1.0): 1 lege alt-tekst + 4× dezelfde keyword-stuffing-alt (nieuw 30 nov 2026)
**Waarom:** Via de Shopify Admin API (`media.alt`) heeft het 1.0-product één lege alt-tekst en vier afbeeldingen met exact dezelfde tekst "HÏ Grip Gripsokken HÏ Grip" (geen beschrijving van de foto, herhaling van de merknaam). Dat steekt schril af tegen de 2.0-varianten (zwart en wit), die wél unieke, beschrijvende alt-teksten per foto hebben (bijv. "Sporter draagt zwarte HÏ Grip gripsokken tijdens het voetballen") — vermoedelijk is de alt-tekstverbetering uit RUN 2 (28 sep) destijds alleen op de 2.0-producten toegepast, niet op het 1.0-product.
**Waar:** Shopify admin → media van het product Performance Gripsokken (1.0, handle `performance-gripsokken`)
**Wat:** Per foto een unieke, beschrijvende alt-tekst schrijven (bv. "HÏ Grip Performance Gripsokken, vooraanzicht", "Sporter draagt HÏ Grip gripsokken tijdens het padellen"), naar het voorbeeld van de 2.0-producten; de lege alt-tekst invullen.
**Gevonden op:** 30 november 2026 (SEO- en conversietest, auditblok B)

### [ ] Besluit: iDEAL als betaalmethode op de productpagina (nieuw 9 nov 2026)
**Waarom:** SEO- en conversietest (auditblok D, conversie): de betaalicoon-rij op de productpagina toont Amex, Apple Pay, Google Pay, Klarna, Maestro, PayPal en Visa — geen iDEAL, geen Wero. Voor een Nederlandse webshop is iDEAL normaal de meest gebruikte betaalmethode; het ontbreken van het icoon (of van de methode zelf) is een gemiste vertrouwenscue op het conversiemoment.
**Waar:** Shopify Payments-instellingen; de betaalicoon-rij op de productpagina (thema)
**Wat:** Vaststellen of iDEAL (en Wero) actief staan in Shopify Payments; zo ja, het icoon toevoegen aan de betaalrij, zo nee, besluiten of dat gewenst is. Dit valt buiten de grens van deze routine (betaalinstellingen zijn mensenwerk).
**Gevonden op:** 9 november 2026 (SEO- en conversietest, auditblok D)

### [ ] [regressie] `/blogs/intern` staat publiek en zonder noindex in de sitemap (nieuw 19 okt 2026)
**Waarom:** Sinds deze week staat `/blogs/intern` (titel "INTERN") in `sitemap_blogs_1.xml` en is hij publiek bereikbaar (HTTP 200, geen `noindex`-meta). De blog bevat nog geen artikelen, maar een blogindex met die naam lijkt bedoeld als intern werkblad en hoort niet voor Google en bezoekers open te staan.
**Waar:** `/blogs/intern` — Shopify admin, blog-instellingen
**Wat:** Nagaan of deze blog bedoeld is als publiek kanaal. Zo niet: op niet-gepubliceerd zetten of een `noindex`-meta toevoegen, zodat hij uit de sitemap en index verdwijnt.
**Gevonden op:** 19 oktober 2026 (regressiecheck)

### [ ] [regressie] `/collections/all` heeft geen meta description
**Waarom:** Lege `<meta name="description">` — al genoteerd in de audit van 15 september, nog niet opgelost.
**Waar:** `/collections/all`
**Wat:** Beschrijving toevoegen via Shopify admin → SEO-instellingen van de collectiepagina.
**Update 11 okt 2026 (weekonderhoud):** stond sinds 15 sep (26 dagen) zonder beweging op P1 — verlaagd naar P2. Blijft een simpele, niet-geblokkeerde taak; duidelijk geen "deze week"-prioriteit gebleken.
**Gevonden op:** 15 september 2026 (regressiecheck)

### [ ] 5. Bouw een bewijspagina rond je eigen meetdata
**Waarom:** De core update van maart/april beloonde webshops met eigen materiaal met ~22% meer zichtbaarheid. Jouw 1.17 wrijvingscoëfficiënt en 95%-claim zijn precies dat — maar ze staan nu alleen in campagnesecties, niet in een pagina die Google kan vinden en AI-modellen kunnen citeren.
**Waar:** Nieuwe pagina, bijv. `/pages/onderzoek` of `/pages/waarom-hi-grip-werkt`
**Wat:** Hoe is er gemeten, waartegen, met welke uitkomst. Grafiek of tabel. Meetmethode benoemen.
**Effect:** Dubbel — organische autoriteit én de citeerbare bron die AI-assistenten nodig hebben om jou aan te bevelen.
**Inspanning:** 1 dag

### [ ] 7. Productvideo van 30–60 seconden op de productpagina
**Waarom:** Meest consistent bewezen CRO-tactiek van 2026: +10 tot 30% conversie. Geen enkele andere losse ingreep haalt dat betrouwbaarheidsniveau.
**Wat:** De sok in actie — slide-out op de padelbaan, close-up van de grip. Geen praatvideo.
**Bonus:** Dezelfde opname is direct TikTok- en Reels-materiaal (zie punt 9).
**Update 30 okt 2026 (Growth Radar, Social):** Meta's "Advantage+ creative"-videogenerator (algemeen beschikbaar sinds Advertising Week NY, 6 okt 2026) maakt binnen Ads Manager automatisch video uit bestaande statische productfoto's — ook die van de lopende A/B-test ([[2026-10-25-ab-test-ads-features-vs-beste]]). Geen vervanging van de geplande eigen opname hierboven, maar een gratis, direct beschikbare tussenstap voor een videovariant in de volgende Ads-testronde.
**Inspanning:** 1 dag opname + montage

### [ ] 8. Perplexity Merchant Program — alleen als je naar de VS verzendt (nieuw 16 sep 2026, uitgebreid 23 sep 2026)
**Update 23 sep 2026:** De VS-vraag gaat nu over drie AI-kanalen tegelijk. ChatGPT Shopping haalt sinds 10 juli 2026 ~65% van de aanbevelingen uit feeds, en Shopify levert die via Agentic Storefronts automatisch aan ChatGPT en Copilot, maar alleen voor winkels die aan Amerikaanse kopers verkopen. ChatGPT Shopping zelf is voorlopig alleen in de VS live. Extra check (5 min): Shopify admin → Verkoopkanalen → **Agentic**: staat het aan, en welke kanalen zijn actief? Sinds 8 sep 2026 staat ook Meta (AI-agent Muse, alleen VS) in die lijst, en producten worden standaard gedeeld. Nog geen VS-verzendbeslissing nemen puur hierom.
**Waarom:** Perplexity's Merchant Program is sinds januari 2026 gratis open voor Shopify-winkels: geen listingkosten, geen commissie, automatische productsynchronisatie voor Amerikaanse Shopify-winkels. "Buy with Pro" biedt gratis verzending betaald door Perplexity zelf. Perplexity meldt 45 miljoen maandelijkse gebruikers en een vijfvoudige stijging in shopping-intentie-zoekopdrachten. Voorwaarde: bedrijven moeten verkopen én verzenden naar de VS.
**Waar:** Perplexity Merchant Program (aanmelding via Shopify-app of Perplexity zelf)
**Wat:** Eerst controleren of higrip.nl momenteel naar de VS verzendt. Zo niet, dit punt geblokkeerd laten staan.
**Effect:** Gratis extra AI-shoppingkanaal zonder commissie, mits geografisch van toepassing.
**Inspanning:** Controle 15 minuten; aanmelding zelf een half dagdeel indien van toepassing.

### [x] 12. Toon prijs per paar naast de pack-selector (nieuw 17 sep 2026, herzien 24 sep 2026)
**Bevestigd:** 10 december 2026 door actiecontrole — https://www.higrip.nl/products/performance-gripsokken-2-0-zwart toont 3x 'class="bo__per" data-per>€X,XX per paar' direct bij de pack-opties (€17,95/€14,98/€13,99 per paar)
**Update 2 okt 2026 (vault-review):** sinds 28-9 weer €14,95 / €41,95 / €64,95 = €14,95 / €13,98 / €12,99 per paar (zie [[Feiten & Actuele Staat]]). Het 3-pack scheelt nu €0,97 per paar (−6%), het 5-pack €1,96 (−13%): een per-paar-prijs tegen het 1-pack werkt weer. De update van 24 sep hieronder is achterhaald.
**Update 24 sep 2026:** Live prijzen zijn nu 1-pack €13,49 (doorgestreept €14,95) / 3-pack €39,95 / 5-pack €61,95 = €13,49 / €13,32 / €12,39 per paar. Het 3-pack scheelt maar €0,17 per paar (−1%): een per-paar-prijs tegen het 1-pack overtuigt dan niet. Twee opties: (a) per-paar-prijs afzetten tegen het ankerbedrag €14,95 ("€13,32/paar — 11% onder normaal"), of (b) eerst de pack-prijsladder zelf herzien (commerciële keuze). De bedragen hieronder zijn achterhaald.
**Waarom:** 2026-onderzoek naar prijsweergave laat zien dat het tonen van de prijs per stuk bij multipacks 5–15% meer conversie oplevert dan alleen de totaalprijs — ankering maakt de korting tastbaar. Jouw pack-structuur (1/3/5) is exact deze bundelvorm, maar de korting per paar staat nergens.
**Waar:** `snippets/product-information-content.liquid`, bij de variant-selector
**Wat:** "€X,XX/paar" tonen onder elke pack-optie, herberekend per gekozen variant — ~~1-pack €14,99/paar, 3-pack €13,99/paar, 5-pack €13,00/paar~~ (achterhaald door prijswijziging, zie update).
**Effect:** Versterkt samen met de gratis-verzendbalk (punt 1) de duw richting het 3-pack.
**Update 12 okt 2026 (werkthema, [[2026-10-12-werkthema-vs-live]]):** prijs per paar staat in het werkthema alleen in de tabel van de nieuwe vergelijkpagina (`vg-2-tabel`), nog niet bij de pack-selector.
**Update 12 okt 2026 (verouderd-check):** beide prijsupdates hierboven zijn achterhaald. Live per paar: €14,95 / €11,98 / €10,99 (1-, 3- en 5-pack via het Section Store bundle-block op de 1.0-pagina). De pack-keuze bestaat alleen op de 1.0; de 2.0 heeft geen packs. De actiecontrole keek op de 2.0-pagina, dus haar bewijs zegt hier niets over.
**Inspanning:** 1-2 uur

### [ ] 15. Bekijk het nieuwe Search Console-rapport voor generatieve AI-impressies (nieuw 22 sep 2026)
**Waarom:** Google heeft het "Prestaties in generatieve AI-functies"-rapport in Search Console op 3 juni 2026 gefaseerd uitgerold en dit is sinds 31 augustus 2026 wereldwijd beschikbaar. Het toont impressies uit AI Overviews, AI Mode en generatieve Discover per pagina, land en datum (nog geen kliks/CTR/zoekterm). Search Console staat al ingericht voor higrip.nl — dit is dus een gratis, direct beschikbare check.
**Waar:** Google Search Console → higrip.nl-property → nieuw AI-rapport
**Wat:** Eenmalig bekijken welke pagina's nu al impressies krijgen in AI-functies. Bepaalt of de vraagpagina's uit punt 6 vanaf nul beginnen of al ergens zichtbaar zijn.
**Effect:** Meetbaarheid — voorkomt dat je blind content bouwt zonder te weten wat al werkt in AI-zoekresultaten.
**Inspanning:** 15 minuten
**Update 23 nov 2026 (Growth Radar, [[2026-11-23-growth-radar-seo-technisch]]):** Google heeft een datalogbug in dit rapport bevestigd voor 9-11 november 2026, die impressies in die dagen kunstmatig liet dalen. Lees een eventuele dip rond die data niet als een echte terugval.

### [ ] 18. "Grip socks" consolideren — vier eigen URL's concurreren om dezelfde term (nieuw 25 sep 2026)
**Waarom:** Search Console-meting: de zoekterm "grip socks" (112 vertoningen/7 dagen, 613/28 dagen) rankt afwisselend via `/en/collections/gripsokken`, `/collections/gripsokken`, `/collections/all` en `/`, zonder dat één pagina domineert. De gemiddelde positie voor de hele term (10,3) is zwakker dan wat de sterkste pagina alleen zou moeten kunnen halen — kannibalisatie.
**Waar:** Canonical tags en interne links tussen de vier genoemde URL's
**Wat:** Bepalen welke pagina primair moet ranken voor "grip socks" (waarschijnlijk `/en/collections/gripsokken` of `/collections/gripsokken`) en de overige pagina's daarnaartoe laten doorverwijzen in interne links/canonical.
**Gevonden op:** 25 september 2026 (Search Console & rankings)
**Update 14 okt 2026 (Search Console & rankings):** hetzelfde patroon geldt nu ook voor de Nederlandse variant "grip sokken" — verdeeld over `/collections/all` (14 vert./7d, positie 19,4), de oude productURL (6 vert.) en `/` (3 vert.). "Grip socks" (EN) zelf is inmiddels over negen eigen URL's verdeeld (28 dagen) in plaats van vier. Zelfde actie, nu voor beide taalvarianten.
**Update 10 nov 2026 (Growth Radar, [[2026-11-10-growth-radar-seo-content]]):** externe context als extra afweging bij de keuze van de primaire URL: een meting van 4.000+ zoekwoorden/40.000 Google-productgrids (Kevin Indig/Growth Memo, maart 2026, nog actueel via Search Engine Roundtable 30 sep 2026) laat categoriepagina's 97% van de grid-plekken innemen tegenover 3% voor productpagina's. Niet NL-bevestigd voor "gripsokken"-achtige termen, maar wijst wel richting `/en/collections/gripsokken` als primaire URL in plaats van de productpagina.
**Update 3 dec 2026 (striking distance, [[2026-12-03-seo-striking-distance]]):** over 90 dagen (2 sep t/m 30 nov) is "grip socks" de grootste kans van de site: 2.414 vertoningen, 4 klikken, positie 10,3, verdeeld over /en (1.247), /en/products/performance-gripsokken (525), /en/collections/gripsokken (390) en / (143). De Engelse homepage is nu de sterkste ranker, niet een collectie. "grip sokken" (667 vert., 1 klik) rankt vooral via de NL-homepage (432). Check vóór de keuze de herkomst per land.

### [ ] 16. Script-tag-apps overzetten vóór 1 maart 2027 — en Bundler-restanten opruimen (nieuw 24 sep 2026)
**Waarom:** Shopify stopt script tags in de Online Store op 1 maart 2027 (developer-changelog, 24 aug 2026). Op higrip.nl laden via script tags nu nog de Bundler-app (`cdn-bundler.nice-team.net`) en drie Trustpilot-scripts. Het projectgeheugen noemt de Bundler-app verwijderd na de WK-actie, maar live staan nog het script plus negen `bundler`-verwijzingen in de HTML — onnodig JavaScript dat ook punt 14 (INP) raakt. Trustpilot is je zichtbare review-proof; die mag niet stilletjes wegvallen.
**Waar:** Shopify admin → Apps (Bundler: nog geïnstalleerd?) en Online Store → Thema aanpassen → App embeds; Trustpilot-app-instellingen.
**Wat:** 1) Bundler-app verwijderen als hij niet meer gebruikt wordt, en eventuele achtergebleven app-blocks uit het thema halen. 2) Bij Trustpilot controleren of er een app-embed-versie is en overstappen. 3) Na afloop: `var urls = [...]` in de paginabron mag leeg zijn.
**Effect:** Voorkomt dat trust-widgets straks zonder foutmelding verdwijnen; minder JS op de productpagina.
**Update 11 okt 2026 (SEO Health Score, [[2026-10-11-seo-audit-weekdelta]]):** nog steeds open. Op mobiel formaat laden de homepage en de 2.0-productpagina nog `bundler.nice-team.net` en `cdn-bundler.nice-team.net`, naast drie Trustpilot-domeinen en Ecomsend; in totaal 273–302 requests per pagina.
**Update 12 okt 2026 (verouderd-check):** de packs op de 1.0-pagina komen van Section Store (bundle-block), niet van Bundler; het Bundler-blok op de pagina is leeg, maar `bundler.js` laadt nog. Test vóór het verwijderen van Bundler of de 3- en 5-pack-korting (€9 en €20) in de winkelwagen blijft werken. Er laden nu 4 Trustpilot-scripts, niet 3.
**Inspanning:** 1 uur

### [ ] 19. [search-console] Titel/meta van `/pages/ontdek-jouw-sport` herschrijven (nieuw 30 sep 2026)
**Waarom:** Search Console-meting (routine "Search Console & rankings", tweede run): de pagina rankt sterk — gemiddelde positie 3,9 over 28 dagen (4,2 over 7 dagen) — maar trok in 28 dagen geen enkele klik op 120 vertoningen (0% CTR). Bij zo'n goede positie wijst 0% CTR op een titel/omschrijving die niet aansluit bij wat de zoeker verwacht, niet op een rankingprobleem.
**Waar:** `/pages/ontdek-jouw-sport` — titel en meta description via Shopify admin
**Wat:** SERP-titel en meta description herschrijven zodat ze de zoekintentie dekken (waarschijnlijk een sportkeuze-/overzichtspagina); nagaan welke zoektermen de vertoningen opleveren voordat je herschrijft.
**Gevonden op:** 30 september 2026 (Search Console & rankings)

### [ ] 27. [search-console] Positieval `/pages/gripsokken-voor-voetbal` (NL) uitzoeken — derde week op rij slechter (nieuw 21 okt 2026)
**Waarom:** Search Console-meting (routine "Search Console & rankings", vijfde run): de gemiddelde positie van deze pagina daalt al drie metingen op rij — 6,4 (7 okt) → 12,2 (14 okt) → 15,7 (21 okt), over steeds vergelijkbaar volume (64-80 vertoningen/7 dagen). Geen kannibalisatie: de zoekterm "gripsokken voetbal" zelf rankt wél nog op de juiste pagina (positie 27,4, maar slechts 14 vertoningen — te weinig voor een zoekterm-conclusie). De daling zit dus in de bredere mix van zoektermen die op deze URL binnenkomen, niet in één specifieke term.
**Waar:** `/pages/gripsokken-voor-voetbal` — paginabron, interne links, en of er onlangs iets veranderd is (de rugbypagina ging 16 okt live; mogelijk is de sportkiezer/navigatie gewijzigd)
**Wat:** Nagaan of er een technische of content-wijziging op of rond deze pagina is geweest die de positie kan verklaren (gewijzigde interne links, ontbrekende sportkeuzetegel, title/H1-wijziging); zo niet, blijven volgen.
**Gevonden op:** 21 oktober 2026 (Search Console & rankings)
**Update 2 november 2026:** positie herstelde naar 11,6 (was 15,7), op vergelijkbaar volume (41 vertoningen/7 dagen). Eerste verbetering na drie weken van verval — nog geen duidelijke oorzaak gevonden, blijft open ter bevestiging volgende week.
**Update 9 november 2026:** positie verbetert een derde meting op rij, naar 9,7 (was 11,6), op afnemend volume (18 vertoningen/7 dagen). Herstel lijkt bevestigd; oorzaak nog niet gevonden. Blijft open, geen nieuwe actie nodig.
**Update 16 nov 2026 (Growth Radar, SEO-technisch):** Google startte 10 nov 2026 een brede kernupdate, naar schatting tot ~24 nov in rollout — de volgende meting van dit herstel valt middenin die periode en is dus extra onzeker (zie [[2026-11-16-growth-radar-seo-technisch]]).
**Update 30 nov 2026 (Growth Radar, SEO-technisch):** de novemberkernupdate is afgerond (10–24 nov 2026, Search Status Dashboard), maar direct erna startte op 24 nov 2026 een nieuwe decemberkernupdate, nog in rollout. Schrijf metingen van de komende weken dus nog steeds niet toe aan een technische oorzaak op deze pagina (zie [[2026-11-30-growth-radar-seo-technisch]]).
**Update 7 dec 2026 (Growth Radar, SEO-technisch):** de decemberkernupdate (gestart 24 nov 2026) loopt volgens het Search Status Dashboard na 13 dagen nog altijd zonder einddatum — langer dan de 11-14 dagen van de drie vorige 2026-kernupdates. Blijf metingen dus nog niet aan een technische oorzaak toeschrijven (zie [[2026-12-07-growth-radar-seo-technisch]]).

### [ ] [search-console] Positieval NL-homepage (`/`) uitzoeken (nieuw 9 nov 2026)
**Waarom:** Search Console-meting (routine "Search Console & rankings", zevende run): de gemiddelde positie van de NL-homepage verslechtert in beide vensters — 7 dagen van 9,1 naar 14,0 (−4,9), 28 dagen van 8,4 naar 11,5 (−3,1) — terwijl de CTR nog steeds hoog is (7,41% resp. 11,38%) en het aantal vertoningen vergelijkbaar blijft (243 resp. 659). Dat wijst op een reëel positieverlies, niet op een meetartefact.
**Waar:** `/` (homepage) — Search Console, positie per zoekterm en pagina
**Wat:** Nagaan of er rond deze periode een technische of content-wijziging op de homepage is geweest (het live thema wisselde begin november van ID, zie de regressiecheck van vandaag) die de positie kan verklaren; zo niet, blijven volgen op de volgende meting.
**Gevonden op:** 9 november 2026 (Search Console & rankings)
**Update 16 nov 2026 (Growth Radar, SEO-technisch):** Google startte 10 nov 2026 een brede kernupdate, naar schatting tot ~24 nov in rollout — overlapt met de volgende meting van deze positieval. Schrijf schommelingen in deze periode niet toe aan een technische oorzaak; wacht met een conclusie tot na de rollout (+1 week, zie [[2026-11-16-growth-radar-seo-technisch]]).
**Update 30 nov 2026 (Growth Radar, SEO-technisch):** de novemberkernupdate is afgerond (10–24 nov 2026, Search Status Dashboard), maar op 24 nov 2026 begon direct een nieuwe decemberkernupdate, nog in rollout. De "wacht tot na de rollout"-conclusie blijft dus nog even uitstaan (zie [[2026-11-30-growth-radar-seo-technisch]]).
**Update 7 dec 2026 (Growth Radar, SEO-technisch):** de decemberkernupdate (gestart 24 nov 2026) loopt volgens het Search Status Dashboard na 13 dagen nog altijd zonder einddatum — langer dan de 11-14 dagen van de drie vorige 2026-kernupdates. De "wacht tot na de rollout"-conclusie blijft dus nog even uitstaan (zie [[2026-12-07-growth-radar-seo-technisch]]).

### [ ] 20. Shopify conversieratio-meetbreuk (21-23 sep 2026) meewegen vóór je volgende CRO-test (nieuw 1 okt 2026)
**Waarom:** Shopify's sessiemeting-update telt sessies en `checkout_started` sinds 21-23 september 2026 anders (geen cutoff meer om middernacht UTC maar bij 30 minuten inactiviteit, sessies zonder pageview tellen nu mee, bot-sessies worden gefilterd). Shopify zelf meldt dat "Reached checkout rate" en "Checkout conversion rate" hierdoor kunnen verschuiven zonder dat bestellingen of klantgedrag veranderen. Dat valt vlak vóór de geplande pack-prijs-/verzenddrempeltest (punt 1/12, zelfde sectie `snippets/product-information-content.liquid`): een voor-/na-vergelijking via Shopify Analytics riskeert de meetbreuk aan te zien voor testeffect.
**Waar:** Shopify Analytics-rapporten (sessies, reached checkout rate, checkout conversion rate) en het testlogboek van de SEO- en conversietest-routine (`seo-routine-logboek`)
**Wat:** Zet bij de volgende voor-/na-meting van punt 1/12 een aantekening dat de periode vóór 21-23 sep niet 1-op-1 vergelijkbaar is met erna; vergelijk waar mogelijk op bestellingen/omzet in plaats van sessie-conversieratio, of meet pas vanaf na de meetbreuk.
**Effect:** Voorkomt een foutieve conclusie ("de test werkte niet" of "de test werkte geweldig") die eigenlijk een meetartefact is.
**Inspanning:** 15 minuten, bij de volgende testmeting
**Gevonden op:** 1 oktober 2026 (Growth Radar, CRO)

### [ ] 13. Onderzoek TikTok Shop Nederland — directe verkoop via Shopify-koppeling (nieuw 18 sep 2026)
**Waarom:** TikTok Shop is sinds 15 juni 2026 officieel live in Nederland en koppelt via een losse app (bijv. SlashCart vanaf $9,99/maand, Optima gratis) rechtstreeks aan Shopify voor productsync, voorraad en orderafhandeling. De hele klantreis — ontdekken, valideren via creators, afrekenen — vindt dan binnen TikTok zelf plaats, met een "Fast Shipping"-badge die conversie verder verhoogt. Platformkosten: 2-8% commissie + $0,30 per transactie, plus optioneel 10-20% creator-affiliate-commissie.
**Waar:** TikTok Seller Center (seller-nl.tiktok.com) + Shopify App Store
**Wat:** Aanmeldprocedure doorlopen (KVK-gegevens, vier stappen, beoordeling 1-2 werkdagen) en beslissen of dit een los kanaal wordt naast higrip.nl of gecombineerd met het creator-plan (punt 9).
**Effect:** Extra verkoopkanaal in de grootste groeimarkt (padel) met lagere aankoopdrempel dan doorklikken naar een externe site — vereist wel bewaking van last-click-attributie, die dit verkeer mist.
**Inspanning:** Verkenning en aanmelding een half dagdeel; app-koppeling en catalogus-setup 1 dag.

### [ ] 28. Check Shopify Catalog-geschiktheid en het agent-kennisbestand na de Fall '26 Edition (nieuw 4 nov 2026)
**Update 18 nov 2026 (Growth Radar, AI-search):** Google's eigen checkout-ervaring (native "direct checkout" binnen Search AI Mode/Gemini, onderdeel van Universal Cart/UCP) is op 4 november 2026 pas uitgebreid naar de tweede markt, Canada, na de VS — Nederland/EU staat er nog niet bij (blog.google, Google Canada). Dat is los van het Shopify-agentkennisbestand hieronder, dat zelf geen VS-beperking kent: alleen de Google-checkout-UI blijft dus voorlopig marktgebonden. Alleen volgen, geen aparte actie.
**Update 11 nov 2026 (Growth Radar, AI-search):** het agent-kennisbestand is bevestigd op Shopify's eigen changelog (26 okt 2026, "Knowledge base is now built into your admin"): het staat nu onder Sales channels → Agentic → Knowledge base, vervangt de losse Knowledge Base-app (die stopt na 15 januari 2027) en heeft een goedkeuringsstap — Shopify zegt zelf "nothing Shopify drafted reaches AI agents until you publish it." Dat bevestigt dat de controle uit dit punt (feiten tegen het feitenbestand checken vóór goedkeuring) ook echt werkt zoals aangenomen, en de app-afschaffing per 15 januari 2027 geeft een harde deadline om dit vóór die datum te doen.
**Waarom:** Shopify's Fall '26 Edition (shopify.com/editions/fall2026, eind oktober 2026) breidt agentic commerce fors uit: een "shop skill" waarmee elke AI-agent (ChatGPT, Claude, Grok, Gemini) kan zoeken en afrekenen met Shop Pay, agentic storefronts die producten tonen in Google Search AI Mode en de Gemini-app, en een nieuw agent-kennisbestand (Sales channels → Agentic controls) waarmee een winkel zelf bepaalt welke feiten (beleid, FAQ) agents te zien krijgen. In tegenstelling tot de eerdere Agentic Storefronts (maart 2026, toen nog alleen voor verkoop aan Amerikaanse kopers) noemt de Fall '26-pagina geen VS-beperking voor deze onderdelen.
**Waar:** Shopify admin `raqds3-tb` → Sales channels → Shopify Catalog (geschiktheidscheck) en Sales channels → Agentic controls (kennisbestand)
**Wat:** Nagaan of higrip.nl in aanmerking komt voor Shopify Catalog, en zo ja, welke feiten het agent-kennisbestand automatisch aan agents zou geven — controleren tegen het feitenbestand (prijzen, verzending, retour) vóórdat je het goedkeurt.
**Effect:** Zonder controle kan een AI-agent verouderde of onjuiste informatie over higrip.nl tonen, bijvoorbeeld de verzend-/retourvoorwaarden die op `/policies/shipping-policy` en `/policies/refund-policy` nog achterlopen op de vastgestelde waarde (zie Feiten & Actuele Staat).
**Inspanning:** 30 minuten, verkennend
**Gevonden op:** 4 november 2026 (Growth Radar, AI-search)

### [ ] [regressie] `/pages/terugbetalingsbeleid` heeft titel "American Express" en geen meta description (nieuw 19 okt 2026)
**Waarom:** De pagina `/pages/terugbetalingsbeleid` (sinds deze week in de sitemap) gaat over het betalingsbeleid (H1: "Betalingsbeleid", met uitleg over betaalmethodes), maar de `<title>` die Google en browsers tonen is simpelweg "American Express" — een betaalmethode, geen paginatitel — en er is helemaal geen meta description. Dat is zowel verwarrend (het lijkt een American Express-pagina) als een gemiste SEO-kans.
**Waar:** `/pages/terugbetalingsbeleid` — SEO-titel en meta description via Shopify admin
**Wat:** Titel vervangen door iets herkenbaars zoals "Betalingsbeleid – HÏ Grip" en een meta description toevoegen die de beschikbare betaalmethodes samenvat.
**Gevonden op:** 19 oktober 2026 (regressiecheck)
**Update 22 nov 2026 (weekonderhoud):** stond sinds 19 okt (34 dagen) zonder beweging op P1 — verlaagd naar P2. Geen blokkade, simpele Shopify-admin-taak die gewoon nog niet gedaan is.

### [ ] [regressie] Nieuwe verzend-/retour-/betalingspagina's zijn onvolledig en spreken de oude beleidspagina's tegen (nieuw 28 sep 2026)
**Waarom:** Deze week verschenen drie nieuwe pagina's (`/pages/verzendbeleid`, `/pages/retourbeleid`, `/pages/terugbetalingsbeleid`) die het besluit van Lars van 25 sep lijken te verwerken, maar dat nog niet volledig doen: `/pages/verzendbeleid` noemt nergens de verzendkosten (€4,50) of de gratis-verzenddrempel (€35); `/pages/retourbeleid` heeft de termijn wel naar 30 dagen gecorrigeerd, maar rekent nog steeds 25% herbevoorradingskosten en eist het product "ongeopend" terug — in strijd met de geest van het besluit en met het juridische risico dat al in de Compliance To-Do Lijst §4.2 staat. Tegelijk bestaan `/policies/refund-policy` (14 dagen, 25%), `/policies/shipping-policy` ("vóór 16:00") en `/policies/terms-of-service` (€4,25) gewoon door met de oude waarden: er zijn nu twee parallelle bronnen voor dezelfde informatie. De vervallen homepage-belofte "vóór 22:00 vandaag verzonden" staat via een gedeelde metafield ook op meerdere van deze pagina's.
**Waar:** `/pages/verzendbeleid`, `/pages/retourbeleid`, `/pages/terugbetalingsbeleid`, `/policies/refund-policy`, `/policies/shipping-policy`, `/policies/terms-of-service`
**Wat:** Eén bron van waarheid kiezen (waarschijnlijk de nieuwe `/pages/*`-pagina's), de oude `/policies/*`-pagina's laten doorverwijzen of bijwerken, de 25%-herbevoorradingskosten en de "ongeopend"-eis uit het retourbeleid halen, verzendkosten/-drempel op `/pages/verzendbeleid` zetten, en de 22:00-metatekst overal vervangen.
**Gevonden op:** 28 september 2026 (regressiecheck)

**Update 12 okt 2026 (werkthema, [[2026-10-12-werkthema-vs-live]]):** in het werkthema zijn alle thema-teksten al "binnen 1 werkdag verzonden" (sport-hero, sport-proof, shop-intro, padel-onderdelen, rugby-template) en staat `page.json` op 30 dagen retour; live nog niet. Het Shopify-beleid zelf loopt via `_uitvoer/2026-10-11-live-fixes/beleid-plakken.md`.
**Update 19 okt 2026 (regressiecheck):** grote voortgang, live. `/pages/verzendbeleid` noemt nu €4,50 en de €35-drempel; `/pages/retourbeleid` heeft geen 25%-herbevoorradingskosten en geen "ongeopend"-eis meer; `/policies/terms-of-service` toont nu ook €4,50. **Nog open:** `/policies/shipping-policy` zegt nog "vóór 16:00" (niet "binnen 1 werkdag"); `/policies/refund-policy` zegt nog "14 dagen" + 25% herbevoorradingskosten. Alleen deze twee oude `/policies/*`-pagina's resten nog. **Update 19 okt 2026 (Hermes, live gecontroleerd):** de twee `/policies/*`-pagina's zijn ook in de **Engelse** versie fout (`/en/policies/shipping-policy`: "before 16:00"; `/en/policies/refund-policy`: 14 dagen + 25% restocking). Beide NL-pagina's gebruiken de u-vorm ("uw"), tegen de tone of voice. `/en/pages/verzendbeleid` en `/en/pages/retourbeleid` zijn **niet vertaald** (inhoud is Nederlands). `/pages/verzendbeleid` en `/pages/retourbeleid` (NL) kloppen. **Wat:** Website Copy Agent schrijft concepten voor de vier policy-pagina's (NL en EN) op basis van [[Feiten & Actuele Staat]] (€4,50, gratis vanaf €35, binnen 1 werkdag, 30 dagen retour, geen herbevoorradingskosten, jij/je); Lars plakt ze in Shopify.
**Update 22 nov 2026 (weekonderhoud):** stond sinds 19 okt (34 dagen) zonder beweging op P1 — verlaagd naar P2. Geen blokkade: het resterende werk (conceptteksten voor de twee oude `/policies/*`-pagina's) kan de Website Copy Agent oppakken, het is alleen nog niet ingepland.

### [ ] [regressie] SEO-schema-thema-wijzigingen gedeeltelijk gepusht, nog niet compleet (bijgewerkt 21 sep 2026)
**Waarom:** Sinds 15 september is een deel van `hi-seo-schema.liquid` kennelijk live gezet: `Organization` en `BreadcrumbList` staan nu overal waar verwacht (vorige week ontbrak `BreadcrumbList` nog op 6 van de 8 URL's). Maar `WebSite` staat alleen op de homepage en de padel-pagina — niet op de productpagina, beide collectiepagina's of de blogpagina's. `ItemList` ontbreekt nog op beide collectiepagina's. `FAQPage` ontbreekt nog op de productpagina (de herschreven `product-schema.liquid` lijkt niet meegenomen). `/pages/gripsokken-voetbal` geeft nog steeds 404.
**Waar:** `C:\Users\Test\higrip-theme` → Shopify test-thema 194761425223
**Wat:** Nagaan welk bestand wél en welk niet is gepusht (vermoedelijk alleen een deel van `hi-seo-schema.liquid`), dan de rest alsnog pushen — inclusief `product-schema.liquid` (FAQPage) en `templates/page.gripsokken-voetbal.json`.
**Gevonden op:** 15 september 2026 (regressiecheck), bijgewerkt 21 september 2026 (regressiecheck)
**Update 19 okt 2026 (regressiecheck):** live, `WebSite` staat nu op alle vier sportpagina's (padel, tennis, voetbal, rugby) naast homepage en `/en/`; ontbreekt nog op de collectie, de drie productpagina's en beide blogindexen. `ItemList` ontbreekt nog op de collectie. `FAQPage` ontbreekt nog op de drie productpagina's — wel inmiddels aanwezig op homepage en `/en/` (nieuw, lost dit punt niet op). De typo-handle `/pages/gripsokken-voetbal` (zonder "voor") geeft nog steeds 404; de echte sportpagina `/pages/gripsokken-voor-voetbal` bestaat en werkt prima.

**Update 12 okt 2026 (werkthema, [[2026-10-12-werkthema-vs-live]]):** ItemList staat in het werkthema alleen in de nieuwe shop- en vergelijksecties (`sh-1`, `vg-1`); Organization.url via `shop.url` in `header.liquid`. WebSite en FAQPage op de productpagina en de voetbaltemplate staan ook in het werkthema nog niet. Niet live.
**Update 12 okt 2026 (verouderd-check):** het pad `C:\Users\Test\higrip-theme` en test-thema 194761425223 zijn verouderd. Het werkthema is nu 201133490503 ('AI website workspace 2.0'), live is 201132507463. Pull altijd vers met `shopify theme pull`.
**Update 22 nov 2026 (weekonderhoud):** stond sinds 19 okt (34 dagen) zonder beweging op P1 — verlaagd naar P2. Geen blokkade: pushen van de resterende schema-bestanden is een reguliere Design Agent-taak, alleen nog niet ingepland.

### [ ] [regressie] `/pages/early-access` en `/pages/early-access-bedankt` missen een meta description (nieuw 23 nov 2026)
**Waarom:** Beide pagina's staan deze week voor het eerst in `sitemap_pages_1.xml` (campagnepagina's voor "HÏ Performance Days", zie de lopende Ads-planning). Titels zijn aanwezig en kloppen ("Early access HÏ Performance Days – HÏ Grip" / "Early access bedankt – HÏ Grip"), maar er is geen `<meta name="description">` en geen `robots`-meta (dus standaard indexeerbaar).
**Waar:** `/pages/early-access`, `/pages/early-access-bedankt` — Shopify admin
**Wat:** Bevestigen of dit tijdelijke campagnepagina's zijn (dan `noindex,nofollow`, zoals de bekende `-a`/`-b`-testpagina's) of dat ze een meta description moeten krijgen voor de duur van de campagne.
**Gevonden op:** 23 november 2026 (regressiecheck)
**Update 7 december 2026 (regressiecheck):** `/pages/early-access-bedankt` staat niet meer in de sitemap en geeft nu een directe 404 (campagne lijkt afgerond). `/pages/early-access` bestaat nog (200) en mist nog steeds de meta description en robots-meta.

### [ ] Besluit: homepage-herontwerp (hero-kop, hoofd-CTA-doel, 360°-sectie, kleur bewijssectie) (nieuw 30 nov 2026, gemigreerd uit een verdwenen weekoverzicht-actie)
**Waarom:** 24 losse besluitpunten over het homepage-herontwerp stonden alleen in de notities `2026-10-13-homepage-redesign` en `2026-10-14-homepage-herontwerp-vanaf-leeg-canvas-richting-b-doorgaan`. Beide notities zijn op 29 november 2026 door de bewaartermijn-opruiming verwijderd zónder dat deze beslissing eerder naar deze backlog was gemigreerd — de 23-11-weekoverzicht-routine meldde ten onrechte dat dit al als los backlogpunt stond. De 24 losse besluitpunten zelf zijn daardoor niet meer te raadplegen; alleen deze samenvatting (uit [[2026-11-09-weekoverzicht]], die zelf over enkele dagen ook verdwijnt) is behouden.
**Waar:** Homepage, werkthema
**Wat:** Team HÏ Grip kiest een richting voor het homepage-herontwerp (hero-kop, hoofd-CTA-doel, 360°-sectie, kleur van de bewijssectie); zonder nieuwe keuze blijft dit punt liggen. Een nieuw prototype moet mogelijk opnieuw opgebouwd worden, omdat de eerdere afwegingen niet meer gedetailleerd beschikbaar zijn.
**Gevonden op:** 13-14 oktober 2026 (Website Agent/Design Agent), gemigreerd 30 november 2026 nadat de brondetails al verloren waren

### [ ] Besluit: Blog-SEO-stappenplan (goedgekeurd 2 okt 2026) alsnog uitvoeren (nieuw 30 nov 2026, gemigreerd uit een verdwenen weekoverzicht-actie)
**Waarom:** 26 concrete acties (redirects, kapotte links, CTA-wijziging) stonden alleen in de notitie `2026-10-12-blogs-stappenplan`, die op 29 november 2026 door de bewaartermijn-opruiming is verwijderd zonder migratie naar deze backlog (zelfde oorzaak als het punt hierboven). Het plan was al door Lars goedgekeurd (2 okt 2026, zie [[Agent Werk & Kwaliteit Overzicht]]); de uitvoering ligt bij Lars/Shopify-kant en is nooit bevestigd als gedaan.
**Waar:** Shopify admin (blog-editor, redirects)
**Wat:** De 26 acties uit het goedgekeurde blog-SEO-plan uitvoeren. De exacte lijst is niet meer te raadplegen (bron verwijderd); alleen het hoofdgids-besluit (`waarom-hi-grip-gripsokken`) en de kernkeuzes staan nog in [[Agent Werk & Kwaliteit Overzicht]], rij 2 oktober 2026. Mogelijk moet de SEO Agent de lijst opnieuw opstellen.
**Gevonden op:** 2-12 oktober 2026 (Website Agent/SEO Agent, goedgekeurd door Lars 2-10), gemigreerd 30 november 2026 nadat de brondetails al verloren waren

### [ ] Besluit: identiteit van de voordelenpagina vastleggen (nieuw 30 nov 2026, gemigreerd uit een verdwenen weekoverzicht-actie)
**Waarom:** Drie besluitpunten (blijft de URL "Wat zijn de voordelen van gripsokken?"; mag "geen blaren" als voordeel-taal blijven staan; sportpagina's alleen linken als ze live staan) stonden alleen in de notitie `2026-10-12-voordelenpagina-analyse`, die op 29 november 2026 door de bewaartermijn-opruiming is verwijderd zonder migratie naar deze backlog (zelfde oorzaak als de twee punten hierboven).
**Waar:** De voordelenpagina (URL en inhoud nog te bevestigen)
**Wat:** Team HÏ Grip bevestigt: (1) blijft de huidige URL/titel "Wat zijn de voordelen van gripsokken?"; (2) mag "geen blaren"/"minder kans op blaren" als voordeel-taal blijven staan; (3) sportpagina's vanaf de voordelenpagina alleen linken zodra ze live staan (rugby gaf destijds nog een 404).
**Gevonden op:** 12 oktober 2026 (Website Agent), gemigreerd 30 november 2026 nadat de brondetails al verloren waren

**Niet gemigreerd, want inmiddels feitelijk afgesloten:** het besluit "EK rugby U18/U20 (Praag)" uit [[2026-11-09-weekoverzicht]] vraagt geen actie meer — het toernooi (7-15 nov 2026) is voorbij en er is nooit een besluit genomen; [[2026-10-27-ek-rugby-u18-u20-plan]] kan als afgesloten beschouwd worden zonder nieuw backlogpunt.

---

## P3 — Op de radar

### [ ] Besluit: `higripsportswear.com` bevestigen als bewust internationaal domein (nieuw 23 nov 2026)
**Waarom:** De regressiecheck van vandaag ontdekte dat `higripsportswear.com` bestaat, live is (Shopify, dezelfde thema-assets `hi-sale-price.css`/`hi-headings.css`/`hi-app-fixes.css` als het hoofdthema) en als hreflang-doel staat voor AT, BE, DE, FR, IT, LU, PL, PT, RO, CH en GB op **elke** higrip.nl-pagina (homepage, producten, collectie). Dit domein staat nergens in het feitenbestand of een eerdere notitie — het is dus of een bewuste Shopify Markets-opzet voor overige EU-landen die nooit is vastgelegd, of een niet-afgestemde test die per ongeluk in de hreflang-tags is gekomen.
**Waar:** `higripsportswear.com` (hele site) en de hreflang-tags op www.higrip.nl
**Wat:** Lars of Timo bevestigt of dit domein bewust en actueel is. Zo ja: vastleggen in [[Feiten & Actuele Staat]] (voorlopig al genoteerd met `[CHECK]`-status) en controleren of prijzen/voorraad daar kloppen. Zo nee: hreflang-tags opschonen en het domein uitzetten of op noindex zetten.
**Gevonden op:** 23 november 2026 (regressiecheck)
**Update 7 dec 2026 (besluit Lars):** naar P3. Nu nog geen prioriteit, in de toekomst wel belangrijk; hoort bij [[2026-11-30-seo-geo-sitemap-audit]], die ook op P3 staat.
**Update 10 dec 2026 (Timo):** het domein is bewust in gebruik als markt EU (Engels, met Nederlands kiesbaar). Zie [[2026-12-10-landkiezer-taal-internationale-markt]]. Prijzen en voorraad daar zijn nog niet gecontroleerd.

### [ ] 23. Handmatige factcheck verplichten voor AI-gegenereerde teksten vóór publicatie (nieuw 13 okt 2026)
**Waarom:** Google's Search Central-documentatie noemt het sinds 1 oktober 2026 "critical" om AI-gegenereerde content handmatig te factchecken op juistheid en betrouwbaarheid vóór publicatie — titels, meta descriptions, structured data en alt-tekst vallen daaronder. Reden: generatieve modellen voorspellen waarschijnlijke woordreeksen in plaats van feiten op te halen, en kunnen daardoor hallucineren. Geen nieuwe rankingfactor of penalty aangekondigd, wel een scherpere verwachting voor wie AI gebruikt bij het schrijven van content.
**Waar:** Elk AI-geschreven of AI-ondersteund stuk content voor higrip.nl: de vraagpagina's/antwoordcapsules uit backlogpunt 6, blogs, en elke tekst die via de contentagents loopt.
**Wat:** Vóór publicatie een mens laten controleren op feitelijke juistheid — sluit aan bij de bestaande formuleringsregel voor grip-claims in [[Feiten & Actuele Staat]] §Claims, maar dan voor elk cijfer/feit in AI-geschreven tekst, niet alleen grip-claims.
**Gevonden op:** 13 oktober 2026 (Growth Radar, SEO-content)

### [ ] 24. Overweeg ChatGPT Ads mee te nemen in de advertentiebudgetbeslissing (nieuw 14 okt 2026)
**Update 26 okt 2026 (besluit Team HÏ Grip):** de advertentiebudgetbeslissing is genomen — deze week starten met Ads. Nu relevant om mee te nemen bij de platformkeuze (zie punt 10, CAPI, nu op P1).
**Waarom:** Beslist.nl draaide begin september 2026 een praktijktest met ChatGPT Ads: in minder dan twee dagen ruim 1.700 advertenties en 61.711 vertoningen, een doorklikratio meer dan 2× hoger dan hun eigen Google Shopping-advertenties, en een kostprijs per klik van ongeveer €0,20 — ver onder de eerder genoteerde schatting van $3–5 (Growth Radar, 23 sep 2026). Beslist zegt dat de ChatGPT-advertenties in deze eerste periode presteren op het niveau van hun eigen Google Search-campagnes.
**Waar:** ChatGPT Ads (zelfbediening, sinds 31 augustus 2026 ook voor Nederlandse adverteerders, productfeed verplicht sinds 4 sep)
**Wat:** Meenemen als losse, goedkope optie zodra er een advertentiebudget-beslissing valt — hangt samen met punt 10 (CAPI) en de kanaalkeuzes uit punt 8/9/13. Niet apart oppakken vóór die beslissing er is.
**Gevonden op:** 14 oktober 2026 (Growth Radar, AI-search), bron: Emerce (8 sep 2026) over de Beslist.nl-test.

### [ ] 9. Padel-creators op prestatiebasis in plaats van vaste vergoeding (herzien 18 sep 2026, aangevuld 25 sep 2026)
**Update 25 sep 2026:** Derde route naast doorklikken en TikTok Shop: Meta's Creator Marketing Hub (wereldwijde uitrol t/m eind 2026) zet een creatorpost met één klik om naar een partnership ad vanaf je eigen account. Werkt pas als punt 10 staat.
**Waarom:** TikTok Shop converteert op 4,7% — meer dan het dubbele van Instagram. 34% van de Nederlandse 18–35'ers kocht al via social. En: 85% van AI-merkvermeldingen komt uit derde partijen, dus creator-content voedt tegelijk je AI-zichtbaarheid. TikTok Shop is sinds 15 juni 2026 live in Nederland — dat opent een tweede route naast doorklikken naar higrip.nl: verkopen direct in de app via dezelfde creator-commissiestructuur. Zie ook punt 13 hieronder.
**Aanpak:** Open plan op 10–12% commissie voor volume en reviews, daarna 18–25% voor de best presterende creators.
**Wachten op:** Punt 7 eerst (eigen videomateriaal) én punt 13 (bepaalt of dit richting higrip.nl, TikTok Shop, of beide wordt ingericht).

---

## Hoe de routine hiermee omgaat

Elke ochtend leest de routine dit bestand voordat hij nieuw onderzoek doet:
- Al opgeschreven punten worden **niet opnieuw voorgesteld** in een andere formulering.
- Nieuwe vondsten worden hier toegevoegd, met prioriteit — niet alleen in het dagrapport.
- Als nieuw onderzoek een bestaand punt tegenspreekt of achterhaalt, wordt dat punt bijgewerkt of doorgestreept, met vermelding waarom.

## Weekonderhoud (Growth Radar, elke zondag)

**27 sep 2026:** 20 open punten (backlog, `dubbel` niet meegeteld) — meer dan de 15 uit de vuistregel. Geen enkel P1-punt staat al drie weken zonder beweging (oudste dateert van 15 sep, 12 dagen). Kandidaten om samen te voegen of te schrappen, ter beoordeling:
- **Punt 1** (gratis-verzendingsdrempel) **+ punt 12** (prijs per paar): beide wijzigen dezelfde sectie (`snippets/product-information-content.liquid`, direct bij de pack-selector) en raken dezelfde beslissing (prijsweergave 1-/3-/5-pack). Kandidaat om als één implementatiepunt te draaien.
- **Punt 8** (Perplexity, wacht op VS-verzendbeslissing) **+ punt 13** (TikTok Shop, expliciet "of gecombineerd met punt 9") **+ punt 9** (creators, wacht op punt 13) **+ punt 10** (CAPI, wacht op budgetbeslissing): vier los genoteerde P2/P3-punten die allemaal op dezelfde soort besluit wachten (kanaal- of budgetkeuze). Kandidaat om te bundelen tot één `Besluit:`-punt voor Lars, met de vier uitwerkingen als sub-stappen zodra de keuze valt.
Niet zelf samengevoegd — dat wijzigt koppen en dus actie-id's; ter beoordeling aan Lars via het dashboard.

**Toegang:** De `ArtifactData`-database van het dashboard (collecties `status/checks/aantekeningen/beheer/nieuwe_acties/opdrachten/kansen`) is deze run niet leesbaar voor deze cloudsessie ("shared with you from another organization" — geen db-toegang voor uitgenodigde editors). Stap B (dashboard → vault) kon dus niet draaien; build en publish zijn wel gedaan vanuit de bestaande vaultstand.

**4 okt 2026:** 25 open punten (backlog, `dubbel` niet meegeteld — die 8 id's horen bij onderzoeksnotities, niet bij de backlog) — nog steeds boven de 15 uit de vuistregel. Geen P1-punt staat al drie weken zonder beweging: oudst zijn `/collections/all` zonder meta description en punt 2 (reviewapp), beide sinds 15 sep — 19 dagen, nog geen 21. Dezelfde twee samenvoegkandidaten uit de vorige weekcheck (27 sep) staan nog open, want nog niet samengevoegd:
- **Punt 1** (gratis-verzendingsdrempel) **+ punt 12** (prijs per paar): nog steeds dezelfde sectie en beslissing.
- **Punt 8 + 13 + 9 + 10**: nog steeds vier losse P2/P3-punten die op dezelfde kanaal-/budgetkeuze wachten.
Toegang tot de dashboard-database werkte deze run wel (alle 7 collecties leeg, dus niets te importeren uit stap B).

**11 okt 2026:** 27 open punten (backlog, `dubbel` niet meegeteld) — nog steeds boven de 15 uit de vuistregel. Twee P1-punten stonden al 26 dagen zonder beweging (sinds 15 sep, dus over de drieweken-grens): `/collections/all` zonder meta description is daarom verlaagd naar P2 (geen blokkade, gewoon geen prioriteit gebleken — zie het punt onder P2). Punt 2 (reviewapp koppelen) staat nog op P1 maar is nu expliciet als blokkade gemarkeerd: wacht op een menselijke keuze, niet op Claude-werk. Dezelfde twee samenvoegkandidaten uit de vorige weekchecks (27 sep, 4 okt) staan nog open, want nog niet samengevoegd:
- **Punt 1** (gratis-verzendingsdrempel) **+ punt 12** (prijs per paar): nog steeds dezelfde sectie en beslissing.
- **Punt 8 + 13 + 9 + 10**: nog steeds vier losse P2/P3-punten die op dezelfde kanaal-/budgetkeuze wachten.
Toegang tot de dashboard-database werkte deze run (alle 7 collecties leeg, dus niets te importeren uit stap B).

**18 okt 2026:** 27 open punten (backlog, `dubbel` niet meegeteld) — nog steeds boven de 15 uit de vuistregel, maar niet meer gestegen sinds 11 okt. Geen P1-punt staat al drie weken zonder beweging: alle vijf P1-punten (de twee regressiepunten, punt 1, punt 2, punt 4) zijn na 24 september bijgewerkt, de meeste nog op 12 of 14 oktober. Dezelfde twee samenvoegkandidaten uit de vorige weekchecks (27 sep, 4 okt, 11 okt) staan nog open, want nog niet samengevoegd:
- **Punt 1** (gratis-verzendingsdrempel) **+ punt 12** (prijs per paar): nog steeds dezelfde sectie en beslissing.
- **Punt 8 + 13 + 9 + 10**: nog steeds vier losse P2/P3-punten die op dezelfde kanaal-/budgetkeuze wachten.
Toegang tot de dashboard-database werkte deze run (alle 7 collecties leeg, dus niets te importeren uit stap B).

**25 okt 2026:** 29 open punten (backlog, `dubbel` niet meegeteld —3 dubbel) — nog steeds boven de 15 uit de vuistregel, iets gestegen sinds 18 okt (twee nieuwe regressiepunten, rugby-H1 en terugbetalingsbeleid-titel, zijn erbij gekomen op 19 okt). Geen P1-punt staat al drie weken zonder beweging: de drie regressiepunten en punt 4 zijn alle op 19 oktober bijgewerkt (6 dagen), punt 1 op 12 oktober (13 dagen). Punt 2 (reviewapp) staat sinds 11 oktober al expliciet als blokkade gemarkeerd (wacht op een menselijke keuze) — geen nieuwe actie nodig. Dezelfde twee samenvoegkandidaten uit de vorige weekchecks (27 sep t/m 18 okt) staan nog open, want nog niet samengevoegd:
- **Punt 1** (gratis-verzendingsdrempel) **+ punt 12** (prijs per paar): nog steeds dezelfde sectie en beslissing.
- **Punt 8 + 13 + 9 + 10**: nog steeds vier losse P2/P3-punten die op dezelfde kanaal-/budgetkeuze wachten.
Niet zelf samengevoegd — ter beoordeling Lars via het dashboard.
Toegang tot de dashboard-database werkte deze run (alle 7 collecties leeg, dus niets te importeren uit stap B).

**1 nov 2026:** 29 open punten (backlog, `dubbel` niet meegeteld — 2 dubbel) — nog steeds boven de 15 uit de vuistregel, gelijk aan 25 okt. Geen P1-punt staat al drie weken zonder beweging: de drie regressiepunten en punt 4 zijn alle op 19 oktober bijgewerkt (13 dagen), punt 1 op 12 oktober (20 dagen, nog net onder de grens) en punt 10 op 30 oktober (2 dagen). Punt 2 (reviewapp) staat sinds 11 oktober al expliciet als blokkade gemarkeerd (wacht op een menselijke keuze) — geen nieuwe actie nodig. Dezelfde twee samenvoegkandidaten uit de vorige weekchecks (27 sep t/m 25 okt) staan nog open, want nog niet samengevoegd:
- **Punt 1** (gratis-verzendingsdrempel) **+ punt 12** (prijs per paar): nog steeds dezelfde sectie en beslissing.
- **Punt 8 + 13 + 9 + 10**: let op, dit is intussen deels achterhaald — punt 10 (CAPI) is op 26 oktober opgewaardeerd naar P1 en actief in uitvoering na het eigen advertentiebudget-besluit van Team HÏ Grip; punt 8 en 13 wachten nog op een andere, niet-genomen beslissing (VS-verzending resp. TikTok Shop NL). Kandidaat om punt 10 uit deze bundel te halen en apart te laten lopen; punt 8+13+9 blijven wel bij elkaar horen.
Niet zelf samengevoegd — ter beoordeling Lars via het dashboard.
Toegang tot de dashboard-database werkte deze run (alle 7 collecties leeg, dus niets te importeren uit stap B).

**8 nov 2026:** 30 open punten (backlog, momenteel geen dubbel) — nog steeds boven de 15 uit de vuistregel, hoger dan de 29 van 1 nov door vijf nieuwe regressie-/merchant-/Shopify-punten begin november, deels tegengegaan door punt 26 (deze week door de actiecontrole bevestigd, wordt vandaag naar `AFGEROND.md` verplaatst). Geen P1-punt staat al drie weken zonder beweging: de meest gedateerde van de vijf P1-punten (de drie regressiepunten) staan op 19 oktober (20 dagen, nog net onder de grens); punt 2 (reviewapp) staat al sinds 11 oktober expliciet als blokkade gemarkeerd (wacht op een menselijke keuze); punt 10 (CAPI) staat op 30 oktober (9 dagen). De eerste samenvoegkandidaat uit alle vorige weekchecks (27 sep t/m 1 nov) is **vervallen**: punt 1 (gratis-verzendingsdrempel) is inmiddels afgerond en staat in `AFGEROND.md`, dus punt 12 (prijs per paar) staat vanaf nu op zichzelf. De tweede kandidaat blijft, verder genuanceerd op 1 nov:
- **Punt 8 + 13 + 9**: drie losse P2/P3-punten die nog op dezelfde kanaal-/budgetkeuze wachten (VS-verzending resp. TikTok Shop NL), ongewijzigd. Punt 10 (CAPI) blijft terecht los: al op P1 en actief in uitvoering.
Niet zelf samengevoegd — ter beoordeling Lars via het dashboard.
Toegang tot de dashboard-database werkte deze run (alle 7 collecties leeg, dus niets te importeren uit stap B).

**22 nov 2026:** 35 open punten (backlog, geen dubbel) — nog steeds boven de 15 uit de vuistregel, hoger dan de 30 van 8 nov door vijf nieuwe regressie-/search-console-punten sinds dan. Vijf P1-punten stonden al drie weken of langer zonder beweging: de drie regressiepunten (terugbetalingsbeleid-titel, verzend/retour/beleidspagina's, SEO-schema-thema) stonden alle sinds 19 oktober (34 dagen) en zijn verlaagd naar P2 — geen van de drie is geblokkeerd, het is werk dat gewoon nog niet is opgepakt. Punt 10 (CAPI) stond sinds 30 oktober (23 dagen) en is **niet** verlaagd: de advertentiecampagne is al gestart, dus het blijft P1, maar is nu expliciet als blokkade gemarkeerd (mensenwerk in Meta Events Manager). Punt 2 (reviewapp) staat al sinds 11 oktober als blokkade gemarkeerd — ongewijzigd. De samenvoegkandidaat uit alle vorige weekchecks (27 sep t/m 8 nov) staat nog open:
- **Punt 8 + 13 + 9**: drie losse P2/P3-punten die nog op dezelfde kanaal-/budgetkeuze wachten (VS-verzending resp. TikTok Shop NL), ongewijzigd.
Niet zelf samengevoegd — ter beoordeling Lars via het dashboard.
Toegang tot de dashboard-database werkte deze run (alle 7 collecties leeg, dus niets te importeren uit stap B).

**29 nov 2026:** 35 open punten (backlog, geen dubbel) — ongewijzigd t.o.v. 22 nov, nog steeds boven de 15 uit de vuistregel. Geen P1-punt staat al drie weken zonder beweging: de twee recentste P1-punten (negatieve voorraad, collectiebeschrijving `/collections/gripsokken`) zijn op 23 november bevestigd (6 dagen); punt 10 (CAPI) en punt 2 (reviewapp) staan al als blokkade gemarkeerd (resp. sinds 22 okt en 11 okt) — geen nieuwe actie nodig. De samenvoegkandidaat uit alle vorige weekchecks (27 sep t/m 22 nov) staat nog open:
- **Punt 8 + 13 + 9**: drie losse P2/P3-punten die nog op dezelfde kanaal-/budgetkeuze wachten (VS-verzending resp. TikTok Shop NL), ongewijzigd.
Niet zelf samengevoegd — ter beoordeling Lars via het dashboard.
Toegang tot de dashboard-database werkte deze run (alle 7 collecties leeg, dus niets te importeren uit stap B).
