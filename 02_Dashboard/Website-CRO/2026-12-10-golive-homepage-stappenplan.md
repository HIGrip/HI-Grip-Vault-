---
id: 2026-12-10-golive-homepage-stappenplan
titel: "Stappenplan: nieuwe homepage live (11-12) en daarna de 2.0-wissel"
kerntitel: "Publiceer homepagethema 206120517959, eerst survey-bestanden en SEO-tekst erin"
datum: 2026-12-10
bron: los
routine: ""
categorie: Techniek
status: nieuw
prioriteit: P1
samenvatting: "Morgen gaat het homepagethema 206120517959 live. Het mist 4 bestanden die sinds de kopie op live zijn veranderd (survey) en de SEO-tekstfixes van 10-12 uit werkthema 205342998855. Dat werkthema zelf nooit publiceren: het verschilt op 122 bestanden van live. Daarna volgen stap 1 (2.0 samenvoegen) en stap 2 (URL-wissel)."
gerelateerd: [2026-12-10-seo-check-concept-2-0-vs-1-0, 2026-12-04-homepage-funnel-opzet, 2026-11-30-seo-url-wissel-1-0-naar-2-0, 2026-12-10-check-nieuwe-collectiepagina-gripsokken]
vervangt: []
bronbestand: ""
deadline: "2026-12-11"
---
# Stappenplan: nieuwe homepage live en daarna de 2.0-wissel

> Map: [[Waar staat wat]]

> [!summary] Kern
> Publiceer morgen **206120517959 "Homepage funnel 04-12-2026"**. Publiceer **nooit 205342998855** (het SEO-/2.0-werkthema): dat verschilt op 122 bestanden van live en zou recent werk overschrijven. Vóór het publiceren gaan er twee dingen in het homepagethema: (1) de 4 survey-bestanden die live sinds de kopie zijn veranderd, (2) de SEO-tekstfixes van vandaag. Daarna, los van morgen: stap 1 (2.0 zwart en wit samenvoegen) en stap 2 (URL-wissel).

## Welk thema is wat (theme list 10-12-2026)

| Thema | ID | Wat erin zit | Publiceren? |
|---|---|---|---|
| Live website 9-12-26 | 206420508999 | Wat klanten nu zien | is live |
| Homepage funnel 04-12-2026 | 206120517959 | Nieuwe homepage (Claude Code) + PDP-, snelheids- en over-ons-werk | **Ja, morgen** |
| Bijgewerkte kopie van ... (SEO/2.0) | 205342998855 | 2.0-kleurwissel + SEO-fixes 10-12 | **Nee, nooit**: oud basisthema; alleen bron om over te zetten |

## Meting van Denzel (10-12, alleen gelezen)

Vergeleken met een driewegsvergelijking (homepagethema, live, en "Live Website 1-12-26" 205814956359 als stand van de kopie op 04-12; aanname: dat was live op het moment van kopiëren):
- **39 bestanden** alleen in het homepagethema gewijzigd: dat is het nieuwe werk, gaat mee.
- **4 bestanden** zijn na de kopie op live veranderd en ontbreken in het homepagethema: `assets/hg-survey.css`, `assets/hg-survey.js`, `sections/hg-survey.liquid`, `templates/page.survey.json`. Publiceer je zonder ze, dan valt de survey terug naar de oude versie.
- **0 bestanden** aan beide kanten gewijzigd.
- Niet vergeleken: afbeeldingen/fonts in `assets/`, en content in Shopify Admin (die is themaonafhankelijk).

## Vanavond / morgenochtend: vóór het publiceren

- [ ] P1 · Survey-bestanden van live naar het homepagethema 206120517959 kopiëren (4 bestanden hierboven), daarna `/pages/survey` in de preview testen
- [ ] P1 · SEO-tekstfixes van 10-12 in het homepagethema 206120517959 zetten (zie lijst hieronder), als kleine wijziging per bestand, niet door bestanden uit 205342998855 te kopiëren
- [ ] P1 · Preview homepagethema checken op 390 px en desktop: homepage, 2.0-productpagina, collectie, teamorder, survey, winkelwagen + één add-to-cart
- [ ] P1 · Duplicaat maken van live 206420508999 als terugvaloptie (`shopify theme duplicate`), dan pas publiceren

SEO-tekstfixes uit 205342998855 die over moeten (bron: [[2026-12-10-seo-check-concept-2-0-vs-1-0]], sectie Aantekeningen):
1. `sections/hi-pdp-buy.liquid`: 2 alt-teksten (`rb-zwart-veld`, `d-zwart-mesh`).
2. `templates/product.performance-grip-socks-2.json`: FAQ `vraag_01` aangepast, `vraag_11` en `vraag_12` nieuw; 95%-zin met bron (Apps et al. 2022).
3. `templates/collection.json`: "3500+ sporters gingen je voor".
4. `templates/index.json`: FAQ-alinea zonder x2-actie. Let op: de nieuwe homepage heeft een eigen `index.json`; zet alleen de FAQ-tekst over en controleer of het Early Access-blok in de nieuwe homepage voorkomt.
5. `templates/page.json` (en het tweede template uit [[Retourbeleid gelijktrekken (10-12-2026)]] §4): retourtekst 30 dagen.
6. Knopteksten op de vier sportpagina's.
Niet overzetten: de 2.0-kleurwissel (`hi-pdp-buy` / `hi-pdp.js`). Die hoort bij stap 1 en botst met het PDP-werk in het homepagethema; aparte klus.

## Morgen: publiceren (Lars)

- [ ] P1 · Publiceren 206120517959 in Admin (Webshop, Thema's) of `shopify theme publish --theme 206120517959`
- [ ] P1 · Direct na publiceren: homepage, 2.0-PDP, collectie, survey en één testbestelling tot de checkout nalopen; bij een fout het duplicaat van stap 4 terugzetten
- [ ] P2 · Admin-plaklijst (los van het thema, kan elk moment): retourbeleid ([[Retourbeleid gelijktrekken (10-12-2026)]] §2), collectiebeschrijving Gripsokken "3000+" naar "3500+"

## Daarna (niet morgen)

- [ ] P1 · 2.0-kleurwissel uit 205342998855 overzetten naar het dan live thema (eerst een nieuwe kopie van live), testen met het conceptproduct 11696381329735
- [ ] P1 · Stap 1: 2.0 zwart en wit samenvoegen en publiceren ([[Checklist samenvoegen 2.0 zwart en wit (08-12-2026)]])
- [ ] P1 · Stap 2: URL-wissel met de volgorde uit [[2026-12-10-seo-check-concept-2-0-vs-1-0]], sectie Moment van de wissel, en het pakket [[SEO-pakket concept 2.0 (10-12-2026)]]
- [ ] P3 · Opruimen: 18 thema's, Shopify staat er maximaal 20 toe. Oude werkthema's na de wissel verwijderen (beslissing Lars)

## Wat niet is gecontroleerd

Of de homepage-ontwerpen in 206120517959 helemaal af en goedgekeurd zijn (laatste rij 10-12: knop en social proof gekozen, wacht op Lars). Afbeeldingen en fonts in de assets zijn niet vergeleken. De driewegsvergelijking veronderstelt dat 205814956359 de stand van live op 04-12 is.
