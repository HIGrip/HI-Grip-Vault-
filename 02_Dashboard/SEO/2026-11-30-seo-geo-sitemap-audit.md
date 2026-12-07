---
id: 2026-11-30-seo-geo-sitemap-audit
titel: "SEO-, GEO- en sitemapaudit higrip.nl + voorbereiding higripsportswear.com"
kerntitel: "Techniek staat, maar AI-zichtbaarheid, mobiele snelheid en .com-talen lopen achter"
datum: 2026-11-30
bron: los
routine: ""
categorie: SEO
status: bekeken
prioriteit: P3
samenvatting: "De technische basis van higrip.nl is sterk (alle 83 sitemap-URL's geven 200, robots.txt en structured data in orde), maar HÏ Grip komt niet voor in AI-antwoorden op 'beste gripsokken', de mobiele laadtijd is 4-6 s en het .com-domein heeft nog geen Duitse of Franse versie. Acht fixes staan klaar in testthema 205822394695 (niet live)."
gerelateerd: [2026-11-16-seo-plan-nummer-1-gripsokken, 2026-11-30-regressiecheck, 2026-11-30-growth-radar-seo-technisch, 2026-11-30-seo-url-wissel-1-0-naar-2-0, 2026-12-07-bing-webmaster-meting]
vervangt: []
bronbestand: "https://claude.ai/artifact/SiG8TCDqWuJuarSKZmUn2V"
deadline: ""
---
# SEO-, GEO- en sitemapaudit higrip.nl + voorbereiding higripsportswear.com

> Map: [[Waar staat wat]]

## In het kort

Volledige audit op verzoek van Timo: alle sitemap-URL's van www.higrip.nl en www.higripsportswear.com gecrawld, structured data gecontroleerd, PageSpeed gemeten, Search Console (28 dagen) gelezen en AI-zichtbaarheid getest. Visueel rapport voor het team: https://claude.ai/artifact/SiG8TCDqWuJuarSKZmUn2V. Fixes die in code kunnen staan klaar in het nieuwe, ongepubliceerde testthema **"SEO-audit fixes 30-11-2026" (`205822394695`)**, lokale kopie met git in `<gebruikersmap>\Werk\theme-seo-audit`. Live is niets gewijzigd.

## Kerncijfers

- **83/83** · sitemap-URL's met status 200 en eigen canonical
- **0,449** · CLS homepage mobiel (grens 0,1) · door de Black Friday-hero
- **6,4 s** · LCP productpagina 2.0 mobiel (grens 2,5 s)
- **0,32%** · CTR op "gripsokken" bij 3.413 vertoningen, positie 6,5

## Acties

> Besluit Lars 7-12-2026: nu nog geen prioriteit, in de toekomst wel belangrijk (o.a. voor higripsportswear.com). Alle open acties op P3.

- [ ] P3 · Besluit: testthema `205822394695` (SEO-audit fixes 30-11-2026) beoordelen en de gewijzigde bestanden live overnemen (let op: `templates/index.json` niet kopiëren maar de alt-tekst van de teamorder-foto in de editor van live zetten, anders gaan live aanpassingen aan de homepage verloren); het lost de open backlogpunten over `/blogs/intern`, lege meta descriptions en het dubbele productschema op de 2.0-pagina's op
- [x] P1 · Na het einde van Black Friday de homepage-H1 terugzetten naar een zoekwoordkop ("Performance gripsokken voor voetbal, tennis, padel en rugby"); actiekoppen voortaan als H2
- [ ] P3 · Productfoto's van de 2.0-productpagina uit de thema-assets naar Shopify Bestanden zetten en laden met image_url en srcset (PageSpeed: 429 KB besparing, LCP 6,4 s)
- [ ] P3 · Actie-hero's een vaste minimale hoogte geven zodat de homepage niet verspringt (CLS 0,449 door `.pdh__copy`)
- [ ] P3 · Engelse vertaling invullen voor `/en/blogs/hi-grip/welke-maat-gripsokken`, `/en/blogs/hi-grip/waarom-glijdt-je-voet-in-je-schoen` en `/en/pages/early-access-bedankt` (nu Nederlandse titel)
- [ ] P3 · Besluit: welke talen krijgt higripsportswear.com vóór de overstap (voorstel: Engels compleet, dan Duits en Frans); nu staat hreflang `nl-DE`, `nl-FR` enz. op Nederlandse tekst
- [x] P2 · Polen en Roemenië gelijktrekken: wel in de .com-markt, niet in de verzendlanden van 6 november
- [ ] P3 · Voorstel voor opname in vergelijkingslijsten "beste gripsokken" (debeterewereld.nl e.d.) laten schrijven door de Partnership Agent; versturen doet een mens
- [ ] P3 · Korte feitelijke merkpagina maken die AI-assistenten kunnen citeren (wie, product, maten, prijzen, bron 95% meer grip); `/llms.txt` is nu alleen Shopify's winkelagent-tekst

## Kansen

- [K] De 1.0-productpagina staat op pagina 1 voor "gripsokken" maar trekt 0,32% klikken; een sterkere titel kan het organische verkeer meer dan verdubbelen · impact: hoog · bewijs: 2026-11-30-seo-geo-sitemap-audit, 2026-11-16-seo-plan-nummer-1-gripsokken · stap: het bestaande P1-besluit over de nieuwe titel in het SEO-plan nemen

## Bevindingen

### Techniek en sitemaps: in orde, met vier pagina's die er niet in horen
`sitemap.xml` verwijst naar 11 deelsitemaps (NL en `/en/`), samen 82 pagina's plus `/agents.md`. Alle 83 geven 200 en een canonical naar zichzelf. http → https en higrip.nl → www geven 301; een onbekende URL geeft 404. robots.txt is Shopify-standaard en blokkeert geen AI-crawlers. In de sitemap staan wel: blog INTERN, `/pages/early-access-bedankt`, en `/pages/gripsokken-2-0` en `-2-1` (kopieën van de 2.0-productpagina, titels "Gripsokken 2.0-" en "Gripsokken 2.0."). Daarnaast doen `/pages/collection` en `/collections/gripsokken` hetzelfde.

### Structured data: sterk
Organization (KvK, btw, sameAs), WebSite met SearchAction, BreadcrumbList, ProductGroup met gtin, sku, maat, kleur, MerchantReturnPolicy en OfferShippingDetails, FAQPage en BlogPosting. Gebreken (alle opgelost in het testthema): verzend- en retourschema alleen voor NL terwijl er naar 9 landen verzonden wordt; productomschrijving zonder spaties tussen alinea's ("€35.Blijf"); op de 2.0-landingspagina's een tweede ProductGroup via `structured_data` met relatieve URL's; schema-URL's via `shop.url` in plaats van het bezochte domein.

### Op de pagina
14 pagina's zonder eigen meta description (7 NL + 7 EN). Titels in twee volgordes ("HÏ Grip | X" en "X | HÏ Grip"), veel te kort; titels met een harde enter erin. `/pages/retail` en `/pages/pilates` zonder H1 (op 30-11 door Timo offline gehaald: die pagina's hoorden niet online; beide geven nu 404 en staan niet meer in de sitemap). De homepage-H1 is tijdens Black Friday "Wij verdubbelen jouw order." Alt-teksten: de lege alts zijn grotendeels terecht decoratief; 4 foto's in de teamorder-sectie op de homepage missen een omschrijving.

### Snelheid (PageSpeed, mobiel, 30-11 12:05)
Homepage: prestaties 65, LCP 4,4 s, CLS 0,449 (0,445 van `.pdh__copy`, de Black Friday-hero), 1,2 s renderblokkering. Productpagina 2.0 zwart: prestaties 70, LCP 6,4 s, CLS 0, afbeeldingen 429 KB te zwaar. Google heeft nog geen velddata (CrUX): te weinig bezoekers.

### Search Console (31-10 t/m 27-11)
10.278 vertoningen (+127%), 198 klikken (+14%), gemiddelde positie 7,7. "gripsokken" 3.413 vertoningen, 11 klikken, positie 6,5, via het oude adres `/products/hi-grip-gripsokken-1` dat doorstuurt naar `/products/performance-gripsokken`. "grip socks" 1.174 vertoningen, 1 klik. Merknaam "hi grip" positie 4,0.

### AI-zichtbaarheid (GEO)
Op "beste gripsokken voetbal kopen Nederland" noemt het AI-antwoord Prostec, FitSockr, RØFF, THR en Decathlon, uit debeterewereld.nl en bol.com. Op padel wint Floky. Op de merknaam zelf vindt de zoekmachine HÏ Grip niet. Kanttekening: deze zoekmachine draait vanuit de VS. Lighthouse "agentisch browsen" 2/4 op de homepage, 3/4 op de productpagina.

### higripsportswear.com
Draait als tweede Markets-domein voor AT, BE, CH, DE, FR, GB, IT, LU, PL, PT, RO met alleen `en` en `nl`. Bezoekers uit Nederland krijgen een 302 naar higrip.nl (geo-omleiding van Markets, normaal). De sitemap van .com bevat dezelfde 82 pagina's. Voor de overstap ontbreken talen; stappenplan staat in het rapport.

### Wat in het testthema is aangepast
Ronde 3 (30-11, na overleg met Timo): `alternateName` ["HI Grip", "HiGrip", "HÏ Grip Sportswear", "HÏ Grip Gripsokken"] in beide Organization-schema's; noindex op `/pages/gripsokken-2-0` en `-2-1` (geen ads op die kopieën volgens Timo); alt-tekst voor de hoofdfoto van de teamorder-sectie op de homepage (de drie blokfoto's zijn achtergrond achter tekst en blijven terecht decoratief). Niet gedaan: renderblokkering, want `hp-home.css` wordt al verkleind uitgeleverd (37 KB gzip); winst vraagt het splitsen van de CSS per sectie. Foto's naar Bestanden doet Timo zelf.

`snippets/meta-tags.liquid` (titel zonder enters, fallback-beschrijving, noindex op blog intern en de bedankpagina), `snippets/hi-product-schema.liquid` (verzending per land, retourlanden, spaties), 10 schema-snippets (`shop.url` → `request.origin`), `sections/featured-product*.liquid` en `sections/hg-ab-product.liquid` (productschema alleen nog op productpagina's met eigen template). Gecontroleerd in de preview: titels, beschrijvingen, robots-meta en geldige JSON-LD.

## Wat niet lukte

- PageSpeed-API gaf 429 (anoniem quotum); gemeten via pagespeed.web.dev voor homepage en productpagina, niet voor de collectie en blog.
- GA4-koppeling maakte geen verbinding; organisch verkeer per landingspagina ontbreekt.
- Shopify Theme Check crasht op een bestaand sectiebestand; de wijzigingen zijn daarom in de preview gecontroleerd.
- Hoe Google het .com-domein zonder geo-omleiding ziet, is vanuit Nederland niet te testen; dat kan pas met URL-inspectie in een .com-property in Search Console.
- Dashboard publiceren en `/research-sync` kunnen alleen vanaf info@; deze sessie draait op het persoonlijke account.

## Bronnen

- Eigen crawl van alle sitemap-URL's van www.higrip.nl en www.higripsportswear.com (30-11-2026)
- [PageSpeed Insights homepage](https://pagespeed.web.dev/analysis/https-www-higrip-nl/vvtlwte5tkk701f4oqnxe0?form_factor=mobile)
- [PageSpeed Insights productpagina 2.0](https://pagespeed.web.dev/analysis/https-www-higrip-nl-products-performance-gripsokken-2-0-zwart/3od49rqrhy70t4ofeaur9b?form_factor=mobile)
- Search Console via `google_data.py gsc --dagen 28`
- [debeterewereld.nl — beste gripsokken voetbal](https://www.debeterewereld.nl/sport-kunst-cultuur/gripsokken-voetbal/)
- Rapport: https://claude.ai/artifact/SiG8TCDqWuJuarSKZmUn2V

## Aantekeningen
