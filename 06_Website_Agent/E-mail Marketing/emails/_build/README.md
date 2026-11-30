# Bouwbasis klantmails HÏ Grip

Eén basis voor alle 21 transactionele klantmails, zodat ze familie zijn van de referentie `orderbevestiging/optie-d-statusbalk.html`. Fase 2 gebruikt precies deze bestanden; geen eigen kleuren, knoppen, koppen of footers.

## Bestanden
| Bestand | Wat |
|---|---|
| `basis.py` | Constanten (kleuren, URL's, logo, contact) en componenten. Enige plek voor stijl. |
| `mails/<mailnaam>.py` | Per mail: `PRELUDE`, `versie_a/b/c()` en `VERSIES`. Voorbeeld: `mails/orderbevestiging.py`. |
| `bouw.py` | Schrijft `../<mailnaam>/A.html, B.html, C.html` en draait daarna `check.py`. |
| `check.py` | Mechanische controle per HTML (bron of gerenderd). Exit 1 bij een FOUT. |
| `render.py` | Rendert met python-liquid en verzonnen testdata, controleert rekenregels en maakt screenshots 390 px en 800 px in `../<mailnaam>/screenshots/`. |
| `test_links_darkmode.py` | Verplicht na render: CTA (HTML + VML) wijst naar de juiste variabele, alle links geven 200, gebruikte variabelen tegen een lijst, dark-mode-klassen, screenshots 390 en 1280 px in licht systeemthema. Pas `TOEGESTAAN` per mail aan op de gedocumenteerde variabelen. |
| `testdata/<mailnaam>.py` | `CASES` (verzonnen dummy, nooit echte klanten), optioneel `VERWACHT` (subtotaal, korting, verzending, totaal in centen) en `SCREENSHOTS`. |
| `testdata/check-zelftest.html` | Bewust foute mail; `check.py` moet daar 12 fouten op geven. |
| `render/` | Gerenderde testuitvoer (tussenbestanden, mag weg). |

## Gebruik
```
cd "06_Website_Agent/E-mail Marketing/emails/_build"
py -3.12 bouw.py <mailnaam>          # bouwen + check
py -3.12 render.py <mailnaam>        # renderen + rekenregels + screenshots
py -3.12 check.py <pad.html>         # losse controle, ook op oude mails
```
Daarna de screenshots zelf bekijken (vision), op 390 en 800 px. Een HTML-lezing is geen controle.

## Componenten (basis.py)
- Document: `document(onderwerp, preheader, titel, rijen, prelude)` zet `<!-- ONDERWERP: -->` op regel 2, head met dark-mode-klassen (`keep-white`, `keep-volt`, `[data-ogsc]`), Outlook-font-fallback en `div.preheader`.
- Kop: `logo_rij()`, `topbalk(tekst)`, `kop(titel, intro, meta)` (punt in volt na de titel, zoals de referentie).
- Status: `statusbalk(stappen, gedaan)` horizontaal (opgelost: kleuren in `bgcolor="..."`, geen `bgcolor= + VOLT + r`), `tijdlijn([(klaar, titel, tekst), ...])` verticaal.
- Knop: `cta_rij(href, label)` witte pill met chevron, VML-roundrect voor Outlook. `variant="zwart"` voor zwart-op-wit. Volt-gevuld bestaat niet.
- Inhoud: `kaart()`, `label()`, `tekst_rij()`, `tekstlink()`, `info_blok()`, `twee_kolommen()`, `usp_strip()`, `naam()`.
- Footer: `footer(reden)` met verzend- en retourlink, contact, Instagram, reden van de mail.
- Ordermails: `ORDER_PRELUDE` (besteldatum NL, `is_pickup/is_local/is_shipping`, `voornaam` altijd string, kortingscodes, `regels_totaal`, `orderkorting`, `verzendbedrag`, `betaling`), `voornaam_aanhef()`, `orderregels()`, `totalen()`, `ADRES`, `FACTUURADRES`, `BEZORGING_LABEL/WAARDE`, `BETAALMETHODE`.

## Wat check.py controleert
Tags gesloten (HTMLParser, Liquid eruit), VML- en Liquid-blokken in balans, kapotte attributen (`=` zonder gequote waarde, `+` in tag), geen gedachtestreepjes (U+2014, U+2013) en pijlen (U+2192 e.a.) in zichtbare tekst, geen u/uw, merknaam met trema, onderwerp max 50 en preheader max 90 (langste Liquid-tak, voorbeeldlengte voor variabelen), alt op elke img, geen volt-gevulde link of VML-knop, externe domeinen op een lijst, vulwoorden (LET OP).
Op de referentie geeft hij: `kapot attribuut in <td> (regel 62): ... bgcolor= + VOLT + r`.

## Regels voor fase 2
- Alleen feiten uit `00_Brand_Core/Feiten & Actuele Staat.md`; ontbreekt iets: `[CHECK: ...]` in de mail.
- Alleen variabelen uit de bronnen in `../INVENTARIS.md`; twijfel = [CHECK].
- Per mail minimaal 2 testcases met de relevante takken; `render.py` moet exit 0 geven.
- Niets opslaan, activeren of versturen in Shopify of Sendcloud.

## Bekende [CHECK]
- Logo `higrip-orderbev-logo-wit.png` op de Shopify-CDN gaf 404 op 24-11-2026; de renders gebruiken de lokale kopie uit `orderbevestiging/assets/`. Upload naar Shopify > Content > Bestanden vóór gebruik.
- `info@higrip.nl` en Instagram `higrip.nl` staan niet in het feitenbestand (komen uit de referentie).

## V2 (vanaf 25-11-2026)
Basis voor elke `V2.html` (briefing: `../_BRIEFING-V2.md`). Familie van de definitieve orderbevestiging `06_Website_Agent/E-mail Marketing/orderbevestiging/optie-d-statusbalk.html`. V1 (`basis.py`, `bouw.py`, `render.py`) blijft ongewijzigd voor A/B/C; overschrijf A, B en C nooit. Voorbeeld van een complete V2-mail: `mails/v2_verlaten-checkout.py`.

### Bestanden V2
| Bestand | Wat |
|---|---|
| `basis_v2.py` | Componenten V2. Importeert de kleuren, URL's en `preheader()` uit `basis.py`. |
| `beelden_v2.py` | Maakt de tekstbeelden en foto's als jpg (Poppins uit `04_Social_Agent/Visuele Productie/Meta-batch-2026-11/fonts`, alles op 2x, achtergrond #0A0A0A, maten van `higrip-orderbev-*.jpg`) plus het manifest `../<mail>/assets/_teksten.json` (tekst in beeld, breedte, hoogte, bron). |
| `mails/v2_<mailnaam>.py` | Per mail: `PRELUDE` (mag die van V1 hergebruiken), de teksten als constanten, `BEELDEN(g)` en `versie_v2()`. Tekst staat op één plek: dezelfde constante maakt het beeld en vult de alt. |
| `retour_v2.py` | Extra onderdelen voor retour en cadeaubon (fase 2c): `regels_lijst()` (artikelen zonder prijs), `info_rijen()`, `groot_bedrag()`, `code_vak()`, beelden `stappen()` en `melding()` (met manifestregel), `service_strip()` en `footer_service()`. Testdata van deze mails heeft een V2-blok (`ZICHTBAAR`, `NIET_ZICHTBAAR`, `NIET_IN_BEELD`, `NOOIT`). Let op: `test_links_darkmode.py` (V1) leest ook de `V2--*.html` in `render/<mail>/` en meldt daar FOUT omdat V2 geen VML-knop heeft; de V2-CTA test `render_v2.py` (`CTA_VERWACHT`). |
| `bouw_v2.py` | Schrijft `../<mailnaam>/V2.html` en draait `check.py`. |
| `render_v2.py` | Rendert alle `CASES` uit `testdata/<mailnaam>.py`, zet CDN-beelden om naar de lokale jpg's (nog niet geüpload), controleert bedragen, `ZICHTBAAR`/`NIET_ZICHTBAAR`/`NOOIT`, Liquid-resten, "Hoi ,", de CTA-link (`CTA_VERWACHT`), horizontale scroll en niet-geladen beelden, en maakt `../<mailnaam>/screenshots/V2--<case>--390.png` en `--800.png`. |
| `maak_preview.py` | Werkt `../_PREVIEW.html` bij (de pagina die Lars bekijkt). |

### Volgorde per mail (altijd alle stappen)
```
cd "06_Website_Agent/E-mail Marketing/emails/_build"
py -3.12 beelden_v2.py <mailnaam>    # jpg's + _teksten.json; stopt als een regel niet past
py -3.12 bouw_v2.py <mailnaam>       # V2.html + check.py, exit 0 verplicht
py -3.12 render_v2.py <mailnaam>     # renders, tests, screenshots 390 en 800, exit 0 verplicht
py -3.12 maak_preview.py             # _PREVIEW.html bijwerken (opdracht Denzel 25-11)
```
Daarna de screenshots zelf bekijken (vision) op 390 en 800 px. Twijfelt vision over afsnijding: meet in de browser (`getBoundingClientRect`), vision verkleint het beeld en ziet dan spoken.

### Componenten (basis_v2.py)
- Document: `document_v2(onderwerp, preheader, titel, rijen, prelude, extra_css, versie)`: `color-scheme: light` met vaste donkere basis #0A0A0A, achtergrondafbeelding `higrip-orderbev-achtergrond.jpg` op body en buitenste tabel (ook `background=` voor Outlook), dark-mode-klassen `bg-ink`/`bg-panel`/`keep-white` automatisch via `vergrendel()`. Regel 2 `<!-- ONDERWERP: -->`, regel 3 `<!-- VERSIE: -->`.
- Beelden: `beeld(src, w, h, alt, href)` (vaste breedte, schaalt mee op mobiel). `gedeeld(naam)` = al geüploade `higrip-orderbev-<naam>.jpg`; `eigen(mail, naam)` = nieuwe `higrip-<mail>-<naam>.jpg` (placeholder-URL op dezelfde CDN-map, [CHECK: uploaden naar Shopify Files]). `maat(mail, naam)` leest breedte en hoogte uit het manifest, nooit overtypen.
- Kop: `logo_v2()`, titel en intro als beeld in `rij(...)`, statusbalk als beeld (335x60).
- Knop: `knop_v2(src, 280, alt, href)`: de hoofd-CTA is een beeld van een witte omlijnde pill met chevron. Eén per mail, nooit Volt-gevuld.
- Live tekst (dynamisch: naam, artikelen, bedragen, adressen): `paneel()` (#1A1A1A, radius 18), `label()`, `aanhef(met_naam, zonder_naam, sub)` (vereist `voornaam` als string in de prelude), `regels_v2()` (foto 72/56 px, maat, aantal, doorgestreepte prijs), `totaalrij()`, `totalen_v2()`. Panelen zijn wit en grijs, geen Volt.
- Vaste blokken als beeld: `notitie_v2()` (persoonlijke notitie van Lars Cretz, co-founder, klikbaar naar info@), `usp_strip_v2([3 x (src, alt, href)])` (110x84, Volt in het beeld), `footer_v2(links_boven, voet_src, voet_h, voet_alt)` (eigen linkrij + vaste contactrij info@, Instagram, higrip.nl; voet met "Ga door waar anderen stoppen.", de reden van de mail en "© HÏ Grip"). Commerciële mail: `Afmelden` in de bovenste linkrij.

### Generator (beelden_v2.py)
`titel(regels, accent)` 520 breed, ExtraBold 40, hoofdletters, slotteken in Volt · `intro(regels)` 335 breed, Regular 15, grijs · `status(labels, gedaan, huidig)` 335x60, Volt-vinkjes · `knop(tekst)` 280x52, SemiBold 15 · `notitie(regels)` 335 breed, info@ wit onderstreept, groet + Lars Cretz + Co-founder HÏ Grip · `usp(groot, klein, naam)` 110x84 · `link(tekst, naam)` hoogte 20, Regular 12 · `voet(reden_regels)` 335 breed, Regular 11 · `foto(bron_rel, naam, w, h, alt, focus, donker)` uit `C:\Users\lars\HiGripMedia\Content - HÏ Grip\` (alleen eigen beelden; origineel wordt nooit gewijzigd; herkenbare persoon zonder bekende toestemming = [CHECK: toestemming beeld]). Past een regel niet in de breedte, dan stopt het script: breek de regel anders af, verklein niets.

### Alt-regel (check.py, punt 5)
Elke `<img>` heeft een alt. Voor elk `higrip-*.jpg` zoekt check.py de tekst in beeld op in `basis_v2.GEDEELD` en alle `*/assets/_teksten.json`. Ieder woord uit het beeld moet in de alt staan (kleine letters, leestekens en € tellen niet), anders FOUT. Een beeld zonder manifestregel is FOUT (dus nooit een jpg met de hand maken). Foto's: alt beschrijft het beeld, minimaal 20 tekens. Productfoto's uit Liquid (`img_url`) vallen erbuiten. Getest 25-11: een ingekorte alt op knop en USP geeft 2 FOUT; alle V1-mails A/B/C blijven 0 fouten; zelftest blijft 12.

### Regels V2
- Doel voorop: verleiden mag alleen waar het doel dat vraagt (verlaten winkelwagen, bezorgd, account bevestigd, nieuwsbrief bedankt). Annulering, terugbetaling, wachtwoord, betaling: zakelijk, geen foto, geen promo.
- Dynamische gegevens altijd live tekst; vaste tekst altijd beeld met volledige alt.
- Hergebruik eerst een gedeeld `higrip-orderbev-*.jpg` (staan al in Shopify Bestanden); alleen nieuwe tekst wordt een nieuw beeld.
- Korting of feit niet in `00_Brand_Core/Feiten & Actuele Staat.md`: niet tonen, `[CHECK]` als Liquid-commentaar in de mail en in rapport.md.
- rapport.md per mail: sectie V2 met 2-3 verbeteringen, score, [CHECK]-punten en de uploadlijst (alle `assets/higrip-<mail>-*.jpg`).
- Niets uploaden of opslaan in Shopify of Sendcloud; dat doet een mens.

### Bekend (V2)
- De referentie `orderbevestiging/optie-d-statusbalk.html` geeft in check.py 3 FOUT op regel 119 (`</td></tr></table>` zonder openingstag; de extra sluiting zit na de Instagram-knop, regel 102) en mist de ONDERWERP-regel. V2 neemt die opbouw niet over; melden bij de eigenaar van de orderbevestiging.

## V3 (vanaf 26-11-2026): footer van Lars en FINAL.html
Briefing: `../_BRIEFING-V3.md`. Elke mail krijgt één eindversie `../<mail>/FINAL.html` = de door Lars gekozen basis (A of V2) met de nieuwe footer. A, B, C en V2 blijven staan.

### Footer V3 (`footer_v3.py`)
Referentie: `../_referentie/footer-lars-2026-11-25.png` (352x131, zwart, alles wit en gecentreerd). Precies deze vijf regels, in deze volgorde, en verder niets (geen scheidingslijn, geen logo, geen "Ga door waar anderen stoppen", geen reden-regel, geen Verzending/Retourneren-links):
1. Iconen Instagram, TikTok, Facebook, wit, 14 px, 35 px hart op hart. Instagram linkt naar `https://www.instagram.com/higrip.nl/`. TikTok en Facebook hebben geen link: de URL's staan niet in de vault, `[CHECK: URL TikTok]` en `[CHECK: URL Facebook]` als Liquid-commentaar. Vul `TIKTOK`/`FACEBOOK` in `footer_v3.py` zodra de URL in het feitenbestand staat, dan krijgen ze vanzelf een link.
2. `Contact | info@higrip.nl` (mailto-link, wit, niet onderstreept).
3. `IJsseldijk Noord 48 Ouderkerk aan den IJssel 2935 BH  NL` (adres van Lars, 25-11-2026). "2935 BH NL" breekt nooit los af; onder 375 px valt die groep als geheel naar de volgende regel.
4. `Wil je deze e-mails niet langer ontvangen? Afmelden` met Afmelden onderstreept. Alleen een link als het systeem een gedocumenteerde afmeldvariabele heeft (`footer_v3(afmeld_url=...)`). Shopify-transactiemails hebben die niet: dan is Afmelden tekst zonder link met `[CHECK: afmeldlink]`. Gebruik hier `{% comment %}` zonder streepjes: `{%- comment -%}` slikt de spatie voor Afmelden in ("ontvangen?Afmelden", gevangen door `render_final.py`).
5. `© 2026 HÏ Grip` met de Ï in Volt (`keep-volt`). Jaartal via Liquid `{{ "now" | date: "%Y" }}`.

Maten: de referentie is een verkleinde schermafbeelding (tekst ~8,7 px). Alle maten zijn met factor 1,38 opgeschaald naar 12 px tekst (kleinste maat in de familie): regelafstand 29 px, icoon 14 px, icoon tot tekst 18 px, boven 36 px, onder 40 px. Tekst is live tekst (zoals de referentie); de footer staat tussen `<!-- FOOTER V3 -->` en `<!-- /FOOTER V3 -->`.
Iconen: `footer_v3_assets/higrip-footer-{instagram,tiktok,facebook}.png` (56 px, wit, transparant). Het ICON SYSTEM in de Drive (`Designen/ICON SYSTEM/`) bevat geen sociale iconen; deze zijn getekend door `py -3.12 footer_v3.py` (f in Poppins Bold). [CHECK: Design Agent] vervangen door eigen iconen als die komen. In de HTML staan ze op de bestaande CDN-map; [CHECK: uploaden naar Shopify Files] door een mens.

### Bestanden V3
| Bestand | Wat |
|---|---|
| `footer_v3.py` | `footer_v3(afmeld_url=None)` en het tekenen van de drie iconen. Enige plek voor de footer. |
| `bouw_final.py` | Bouwt `../<mail>/FINAL.html`. Basis per mail in `BASIS` (keuze Lars). Bouwt eerst de basis opnieuw en stopt als die niet byte-gelijk is aan het bestaande `A.html`/`V2.html` (op de VERSIE-regel na); vervangt daarna alleen de footerfuncties (`basis.footer`, `basis_v2.footer_v2`, `verzending_v2.footer`, `account_v2_extra.footer_strak`, `retour_v2.footer_service`, `account_extra.footer_statisch`) door `footer_v3()`, controleert dat de footer precies 1x staat en dat er geen resten van de oude footer zijn, en draait `check.py`. |
| `render_final.py` | Rendert FINAL met alle testcases. Regressietest: dezelfde tests (bedragen, ZICHTBAAR, NIET_ZICHTBAAR, NIET_IN_BEELD, NOOIT, CTA, Liquid-resten, "Hoi ,") op basis en FINAL; alleen een fout die nieuw is in FINAL telt. NOOIT/NIET_ZICHTBAAR kijken naar de inhoud buiten de footer (bv. wachtwoord-resetten verbiedt "instagram" in de inhoud; de footer is op verzoek van Lars in elke mail gelijk). Controleert de vijf footerregels en de Volt-Ï. Screenshots `../<mail>/screenshots/FINAL--<case>--390.png` en `--800.png`, plus `render/<mail>/FINAL--footer--390.png` voor de vergelijking met de referentie. |

### Volgorde
```
cd "06_Website_Agent/E-mail Marketing/emails/_build"
py -3.12 footer_v3.py            # alleen als de iconen veranderen
py -3.12 bouw_final.py [mail]    # FINAL.html + check.py, exit 0 verplicht
py -3.12 render_final.py [mail]  # renders, regressie, screenshots 390 en 800, exit 0 verplicht
py -3.12 maak_preview.py
```

### Bekend (V3)
- A-mails (account-bevestigd, bezorgd, bezorging-mislukt, terugbetaling, verzendupdate) tonen bovenaan `higrip-orderbev-logo-wit.png`. Dat geeft 404 op de Shopify-CDN (gemeten 26-11-2026) en de lokale kopie bestaat niet meer. `render_final.py` gebruikt voor de screenshot het al geüploade `higrip-orderbev-logo.jpg` (zelfde witte logo). In Shopify is het logo kapot tot `logo-wit.png` is geüpload of de kop het jpg-logo krijgt: [BESLISSING LARS]. Niet aangepast in FINAL (scope: alleen de footer).

### Fase 2a (26-11-2026): mails met andere inhoud
Vijf mails zijn niet "basis + footer" maar inhoudelijk anders (`_BRIEFING-V3.md`): verlaten-checkout, besteloverzicht, betaling-mislukt, betaling-vereist, contactformulier-bevestiging. Die bouwt `bouw_final_nieuw.py` (niet `bouw_final.py`).
| Bestand | Wat |
|---|---|
| `mails/final_<mail>.py` | Per mail: `PRELUDE`, `BEELDEN(g)` (nieuwe tekstbeelden, namen `final-*`) en `versie_final()` (familie, onderwerp, preheader, rijen). Laatste rij is altijd `footer_v3()`. |
| `bouw_final_nieuw.py` | Maakt de `final-*`-beelden en VULT `assets/_teksten.json` AAN (stopt als een bestaand V2-beeld zou veranderen), bouwt `FINAL.html`, controleert footer 1x en geen resten van een oude footer, draait `check.py`. Lijst en basis per mail in `NIEUW`. |
| `testdata/<mail>.py`, dict `FINAL` | Testwaarden voor FINAL (ZICHTBAAR, NIET_ZICHTBAAR, NOOIT, VERWACHT, CASES, SCREENSHOTS) die boven de V2/A-waarden gaan. |
`render_final.py` doet voor mails uit `NIEUW` geen regressievergelijking: elke testmelding is een fout. Het kreeg ook de date-filter met `%s` (zoals `fase2a_run.py`), nodig voor de te-laat-tak van betaling-vereist.
```
py -3.12 bouw_final_nieuw.py [mail]   # exit 0 verplicht
py -3.12 render_final.py [mail]       # exit 0 verplicht
py -3.12 maak_preview.py
```
contactformulier-bevestiging gebruikt placeholders `hg_naam`, `hg_email`, `hg_bericht` ([CHECK: verzendsysteem]).

### Fase 2b (26-11-2026): onderweg, retour-aangevraagd, retour-ontvangen, kortingscode-verloopt
Zelfde patroon als fase 2a (`mails/final_<mail>.py`, testdata-dict `FINAL`), maar gedraaid met `fase2b_final.py`. Dat script voegt de vier mails tijdelijk aan `NIEUW` toe en roept `bouw_final_nieuw.bouw` en `render_final.render` aan, zonder die bestanden te wijzigen. Het regelt ook dat `mails/` bij het bouwen en `testdata/` bij het renderen voorgaat (beide mappen hebben modules met dezelfde naam) en breidt de lokale date-filter uit met `%s`, `%H` en `%M` voor de statische timer.
```
py -3.12 fase2b_final.py [mail ...] [--geen-shots]   # bouw + check + render + screenshots, exit 0 verplicht
py -3.12 maak_preview.py
```
- onderweg: V2 + knop "Bekijk track & trace" naar `https://www.higrip.nl/pages/[CHECK: vragenpagina]?tracking={{ trk_url | url_encode }}`. Wat die pagina moet doen: `../onderweg/rapport.md`, sectie V3.
- retour-aangevraagd: nieuwe opbouw met het label als held; draait op de variabelen van Return approved en hergebruikt `testdata/retourlabel.py`. retourlabel vervalt.
- retour-ontvangen: C met `basis.logo_rij()` in plaats van de topbalk.
- kortingscode-verloopt: A + statische timer uit `hg_einddatum_iso` ([CHECK] placeholder). [BESLISSING LARS: live countdown-dienst].

## V4 (vanaf 26-11-2026): elke mail gebouwd zoals de orderbevestiging
Briefing: `../_BRIEFING-V4.md` (gaat voor). Mal: `../../orderbevestiging/optie-d-statusbalk.html`. Reden: in de donkere modus van de Gmail-app worden live kleuren omgedraaid, afbeeldingen niet. Daarom is alle vaste tekst een beeld en is alleen tekst met Liquid live. Teksten, onderwerp, preheader en Liquid-prelude komen ongewijzigd uit de vorige ronde (`FINAL-v3.html`); alleen de bouw verandert.

### Opbouw (gelijk aan de mal)
1. head: `color-scheme: light`, de Gmail-hooks `[data-ogsc]`/`[data-ogsb]` voor `bg-ink`, `bg-panel`, `keep-white`, `keep-volt`, dezelfde media queries (`basis_v2.head_v2`).
2. body en buitentabel: `background=` + `background-image` `higrip-orderbev-achtergrond.jpg`, `bgcolor="#0A0A0A"`, class `bg-ink`.
3. Logo `higrip-orderbev-logo.jpg` (op de CDN; vervangt het kapotte `logo-wit.png` van de A-mails).
4. Titel (beeld, 520 breed, hoofdletters, Volt-punt), intro (beeld, 335), statusbalk (beeld, 335x60; niet bij account-bevestigd), hoofdknop (beeld 280x52 met link, witte pill).
5. Eén `bg-panel`-kaart met alleen de dynamische gegevens als live tekst in wit en grijs (geen Volt): aanhef met naam, bestelnummer, artikelen, adres, trackingnummer, bedrag.
6. Vaste uitleg als beeld (bv. "Niet gevonden?"), notitie van Lars als beeld (link naar info@), USP-strip (3 beelden van 110x84), footer V3 als beelden.
Wisselt een vaste tekst met een Liquid-keuze (wel of geen tracking), dan zijn er twee beelden binnen `{% if %}`.

### Bestanden V4
| Bestand | Wat |
|---|---|
| `basis_v4.py` | Mal-onderdelen: `document_v4`, `logo`, `kop`, `status`, `knop`, `kaart`, `blok`, `blok_keuze`, `notitie`, `usp_strip`, `footer` (V3 als beelden), `artikelen`, `info_tabel`. `img()` neemt breedte, hoogte en alt altijd uit een manifest. |
| `beelden_v4.py` | `Generator4` (op `beelden_v2.Generator`): automatisch afbreken (`titel_auto`, `intro_auto`, `notitie_auto`), `blok` (kop, tekst, slotlink), `footerregel`, `zet_tekst` (alt in zinsvorm zoals de mal). Vult het bestaande manifest aan; V2-beelden blijven staan. |
| `gedeeld_v4.py` | Maakt de gedeelde beelden één keer: `../_gedeeld/assets/higrip-mail-*.jpg` (knop "Volg je pakket", USP Status en Gratis, notitie "Vragen?", footerregels contact, adres, afmelden, copyright, iconen als JPG op #0A0A0A) + `_teksten.json`. |
| `mails/v4_<mail>.py` | Per mail: `BEELDEN(g)` (teksten uit FINAL-v3) en `rijen()`. |
| `bouw_v4.py` | Bewaart de eerste keer `FINAL.html` als `FINAL-v3.html`, maakt de beelden, bouwt `FINAL.html`, draait `check.py`. |
| `render_v4.py` | Rendert de V4-mails met de testdata zonder opnieuw te bouwen (zelfde tests als `render_final.py`), screenshots 390 en 800 px en `--gmail-donker`. |
| `upload_v4.py` | HEAD-check op de CDN per beeld; wat er nog niet staat gaat naar `../_upload/` met `UPLOADLIJST.md`. Uploadt niets. |

`bouw_final.py` en `bouw_final_nieuw.py` (dus ook `fase2b_final.py`) slaan een mail over als `FINAL.html` al V4 is; ze schreven anders de V3-versie terug.

### Wat check.py meet (V4, regel 9)
Bij elke mail: live woorden (zichtbare tekst buiten `{{ }}`/`{% %}`, alle takken samen, zonder preheader en commentaar), aantal vaste beelden, `color-scheme light`, achtergrond op body en buitentabel, `bg-ink`/`#0A0A0A`, width/height op elk beeld en of die gelijk zijn aan het manifest. Bij een V4-bestand (VERSIE-regel met "(V4)") is elke afwijking FOUT; bij de andere mails INFO ("V4-eisen nog niet gehaald"). Grens live woorden: 60 (mal: 40); meer mag alleen met een regel `V4-woorden: <reden>` in `rapport.md`.
Meting mal: 40 live woorden, 21 beelden. De mal zelf geeft 4 oude FOUT-meldingen (geen ONDERWERP-regel, 3x tagstructuur op regel 119); dat is de bestaande controle, niet V4.

### Gesimuleerde Gmail-donkere modus
`render_final.py --gmail-donker` (in `render_v4.py` altijd aan): na het laden wordt van elk element behalve `<img>` de lichtheid van tekst-, achtergrond- en randkleur omgedraaid (tint blijft); afbeeldingen en achtergrondbeelden blijven. Slechtste geval: de `[data-ogsc]`-hooks tellen niet mee. Screenshot `../<mail>/screenshots/FINAL--<case>--<w>--gmail-donker.png`; `maak_preview.py` toont de 390-versie naast FINAL.
Uitkomst 26-11-2026: alle beelden blijven gelijk; de kaart wordt licht met donkere tekst (zoals de mal, README orderbevestiging: "panelen mogen in de Gmail-app wit worden"). Grijze tekst in de lichte kaart heeft minder contrast, maar is leesbaar.

### Volgorde
```
cd "06_Website_Agent/E-mail Marketing/emails/_build"
py -3.12 gedeeld_v4.py           # alleen als een gedeeld beeld verandert
py -3.12 bouw_v4.py [mail ...]   # FINAL.html + check.py, exit 0 verplicht
py -3.12 render_v4.py [mail ...] # tests, screenshots 390/800 + Gmail-donker, exit 0 verplicht
py -3.12 upload_v4.py            # ../_upload/ + UPLOADLIJST.md
py -3.12 maak_preview.py
```

### Fase 1 (26-11-2026)
V4 staat in: bezorgd, bezorging-mislukt, terugbetaling, verzendupdate, retour-ontvangen, account-bevestigd. Overige mails volgen in een volgende fase; check.py toont daar nu al de V4-meting als INFO (hoogst: betaling-vereist 110, bestelling-geannuleerd 101, kortingscode-verloopt 97, onderweg 84, afhaalklaar 62 live woorden).

### Fase 2a (26-11-2026)
V4 staat ook in: verlaten-checkout, besteloverzicht, betaling-mislukt, betaling-vereist, kortingscode-verloopt (`mails/v4_<mail>.py`). Keuzes: verlaten-checkout houdt de V3-volgorde (winkelwagen, dan knop) zonder statusbalk; betaling-mislukt blijft zonder bedrag en zonder USP-strip (Lars); betaling-vereist en kortingscode-verloopt verliezen de V3-eyebrow ('Bestelling …', 'Herinnering'), het bestelnummer staat in de kaart; kortingscode-verloopt heeft 2 USP's zoals V3 (`usp_strip` zet bij 2 de cellen op 50%) en de timer-img blijft `[CHECK: timer-subdomein]` (Worker in `../_timer-worker`, niet gedeployd). `document_v4(extra_css=...)` neemt `CSS` uit een mailmodule mee (codevak en timer op mobiel).

### Fase 2b (26-11-2026)
V4 staat ook in: afhaalklaar, bestelling-geannuleerd, accountuitnodiging, wachtwoord-resetten, contactformulier-bevestiging, retour-aangevraagd (`mails/v4_<mail>.py`). Keuzes: de geld-uitleg van bestelling-geannuleerd is per tak een beeld onder de kaart; 'Werkt de knop niet? Open deze link:' staat live in de kaart naast de link (accountuitnodiging, wachtwoord-resetten); retour-aangevraagd heeft de downloadknop als hoofdknop (zonder label: 'Bekijk je bestelling'); wachtwoord-resetten en contactformulier-bevestiging zonder notitie en USP-strip, zoals V3.

### Bekend (V4)
- `[CHECK: afmeldlink]`: Afmelden is een beeld zonder link (geen afmeldvariabele in Shopify-transactiemails), zoals in V3.
- `[CHECK: URL TikTok/Facebook]`: iconen zonder link, zoals in V3.
- `[CHECK: jaartal]`: het copyright is een beeld met 2026 (in V3 Liquid). In januari een nieuw beeld met `gedeeld_v4.py`.
- De V4-beelden staan nog niet op de CDN: tot ze zijn geüpload (`../_upload/UPLOADLIJST.md`) zijn ze in Shopify kapot. Niet in Shopify zetten vóór de upload.
- Niet getest: echte Gmail (iOS, Android, web), Outlook, Apple Mail, een Shopify-testmelding.

> Map: [[06 Website Agent — Index]]
