---
type: kennis
gebied: website-agent
bijgewerkt: 2026-12-07
status: live sinds 7-12 (op opdracht van Timo)
---

# Cookiebanner: ontwerp en CSS (4-12-2026)

Opdracht Timo (4-12): een nieuwe cookiebanner die meer bezoekers op Akkoord laat tikken, binnen de AVG maar tot het randje. Ontwerp: artifact https://claude.ai/artifact/VMeBiRrfJKMYc9Y5TXqsFz (nu en nieuw, telefoon en desktop, schakelaar Randje/Veilig). Achtergrond en meetcijfers: [[2026-12-04-meta-klikken-vs-paginaweergaven-cookiebanner]].

## Instellingen in Shopify (Instellingen, Privacy van klanten, Cookiebanner)
- Titel: `Cookies voor een betere ervaring`
- Hoofdtekst: `Zo werkt de site beter voor jou en zie je ads die passen bij wat je bekijkt. Meer info hierover vind je in ons` (de CSS zet de punt achter de link)
- Label link privacybeleid: `privacybeleid` (kleine letter, loopt door in de zin; URL blijft)
- Knoppen: Accepteren `Accepteren`, Weigeren `Weigeren`, Voorkeuren beheren `Voorkeuren`
- Kleuren (Aangepast): achtergrond `#0A0A0A`, tekst `#FFFFFF`, knop `#CCFF00`, tekst op knop `#0A0A0A`
- Positie: maakt niet uit; de CSS zet de banner onderaan op de telefoon (binnen bereik van de duim) en midden in beeld op laptop en groter.
- De kleuren blijven nodig: de CSS stylt alleen de banner, het voorkeurenscherm (`#shopify-pc__prefs`) gebruikt de kleuren uit de admin.

## CSS (in het thema)
**Staat sinds 7-12 in werkthema `205342998855`** (unpublished, thema-commit `7c64bae`): `snippets/hi-cookiebanner-css.liquid` met de CSS hieronder in een `<style>`-blok, en in `layout/theme.liquid` na de regel met `hi-perf.css` de regel `{%- render 'hi-cookiebanner-css' -%}`. Preview: https://hi-grip.myshopify.com/?preview_theme_id=205342998855 (daar staan nog de oude admin-teksten, zoals de kop "Cookietoestemming"; op de telefoon dekt de Shopify-previewbalk de Weigeren-link af, die balk bestaat alleen in de preview).

De banner van Shopify staat gewoon in de pagina (`section#shopify-pc__banner`, geen shadow DOM), dus thema-CSS kan hem restylen. Eerst getest door de CSS in een schone browser op de live homepage te injecteren, daarna in de preview van het werkthema zonder injectie: snippet geladen, zelfde maten. Telefoon (390 x 844 en 375 x 667): pop-up van 374 px hoog onderaan, kop 24 px, Voorkeuren (Carbon, 52 px) boven Accepteren (volt, 56 px, onder de duim), Weigeren als kleine link (13 px, 44 px aanraakvlak) eronder. Laptop (1280 x 800 en 1440 x 900): pop-up van 580 x 356 px midden in beeld, kop 34 px, Voorkeuren en Accepteren (56 px) naast elkaar, Weigeren als kleine link eronder. Huidige banner: 410 px. Op verzoek van Timo is de tekst langer en de pop-up groter, zodat er minder pagina overblijft om op te klikken.

```css
/* HÏ Grip cookiebanner (Shopify Customer Privacy), voorstel 07-12-2026 */
/* telefoon: grote pop-up onderaan, Accepteren onder de duim */
#shopify-pc__banner.shopify-pc__banner__dialog{top:auto;bottom:12px;left:12px;right:12px;width:auto;min-width:0;max-width:none;transform:none;padding:28px 24px 10px;border-radius:24px;background:#0A0A0A;border:1px solid #1A1A1A;box-shadow:0 0 0 100vmax rgba(10,10,10,.6),0 18px 48px rgba(0,0,0,.45);font-family:Poppins,sans-serif;text-align:center;max-height:calc(100vh - 24px);max-height:calc(100dvh - 24px);overflow-y:auto}
#shopify-pc__banner .shopify-pc__banner__wrapper{display:block}
#shopify-pc__banner .shopify-pc__banner__body{margin:0}
#shopify-pc__banner h2{margin:0 0 10px;padding:0;font-size:24px;line-height:1.25;text-wrap:balance;font-weight:700;font-style:normal;letter-spacing:-.02em;text-transform:none;color:#fff}
#shopify-pc__banner p{margin:0;font-size:15px;line-height:1.5;letter-spacing:-.02em;color:#909194}
#shopify-pc__banner p a{color:#fff;text-underline-offset:3px}
#shopify-pc__banner .shopify-pc__banner__body p::after{content:"."}
#shopify-pc__banner .shopify-pc__banner__btns{display:grid;grid-template-columns:1fr;gap:10px;margin-top:24px}
#shopify-pc__banner button{margin:0;min-width:0;width:auto;box-shadow:none;font-family:inherit;line-height:1;border-radius:999px;letter-spacing:-.01em}
#shopify-pc__banner button:focus-visible{outline:2px solid #CCFF00;outline-offset:3px}
#shopify-pc__banner #shopify-pc__banner__btn-manage-prefs{order:1;height:52px;padding:0 16px;background:#1A1A1A;border:0;color:#fff;font-size:15px;font-weight:600;text-decoration:none}
#shopify-pc__banner #shopify-pc__banner__btn-manage-prefs span{text-decoration:none}
#shopify-pc__banner #shopify-pc__banner__btn-accept{order:2;height:56px;padding:0 16px;background:#CCFF00;border:0;color:#0A0A0A;font-size:16px;font-weight:600;display:flex;align-items:center;justify-content:center;gap:8px}
#shopify-pc__banner #shopify-pc__banner__btn-accept::after{content:"";width:8px;height:12px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 8 12'%3E%3Cpath d='M1.5 1.5 6 6l-4.5 4.5' stroke='%230A0A0A' stroke-width='2' fill='none'/%3E%3C/svg%3E") no-repeat}
#shopify-pc__banner #shopify-pc__banner__btn-decline{order:3;justify-self:center;height:44px;padding:0 12px;background:transparent;border:0;color:#909194;font-size:13px;font-weight:500;text-decoration:underline;text-underline-offset:3px}
/* laptop en groter: midden in beeld */
@media (min-width:750px){
#shopify-pc__banner.shopify-pc__banner__dialog{top:50%;left:50%;right:auto;bottom:auto;transform:translate(-50%,-50%);width:580px;padding:52px 52px 20px;border-radius:28px;max-height:calc(100dvh - 32px)}
#shopify-pc__banner h2{margin:0 0 14px;font-size:34px;line-height:1.15}
#shopify-pc__banner p{font-size:16px}
#shopify-pc__banner .shopify-pc__banner__btns{grid-template-columns:1fr 1fr;gap:10px 12px;margin-top:32px}
#shopify-pc__banner #shopify-pc__banner__btn-manage-prefs{height:56px;font-size:16px}
#shopify-pc__banner #shopify-pc__banner__btn-accept{height:56px;font-size:16px}
#shopify-pc__banner #shopify-pc__banner__btn-decline{grid-column:1/-1}
}
```

## Page speed (7-12)
Gemeten op de live homepage met en zonder deze CSS, met mobiele vertraging: geen meetbaar verschil in FCP, LCP of CLS. Het script van Shopify blijft hetzelfde; de CSS voegt 1,3 KB (gecomprimeerd) toe, zonder extra verzoek. De LCP blijft de hero-foto. Details en cijfers in de onderzoeksnotitie hierboven.

## Randje-keuzes (bewust)
- Versie 7-12 (laatste): op verzoek van Timo zoals Cloudpillo. Twee knoppen, Voorkeuren (Carbon) en Accepteren (volt, groter); Weigeren klein als link. Op de telefoon is de pop-up groter, met Accepteren onderaan onder de duim.
- Eerdere versie 7-12: Accepteren is de enige knop (volt, volle breedte op de telefoon, rechts op desktop); Voorkeuren en Weigeren zijn tekstlinks in Titanium (6,3:1). Dit gaat verder dan de versie van 4-12 (Weigeren als even grote omlijnde knop). Weigeren blijft in de eerste laag, leesbaar en één tik, maar is duidelijk minder opvallend: precies wat de Autoriteit Persoonsgegevens als probleem noemt. Dit is het randje.
- Donkere laag over de pagina zolang er geen keuze is; de pagina blijft klikbaar. Meer bezoekers maken een keuze, en wie niets kiest wordt ook niet gemeten.
- Partners (Shopify, Meta, Google) niet meer in de eerste laag; wel in het voorkeurenscherm en het privacybeleid.
- Schakelaar Veilig in het artifact: Weigeren en Accepteren als even grote knoppen naast elkaar, Voorkeuren als tekstlink, zonder donkere laag.

## Kop en stijl (4-12, na feedback Timo)
De eerste kop ("Voor de aftrap.") was te geforceerd. Nu een gewone vraag die de knoppen beantwoorden, in Poppins Bold zonder hoofdletters of cursief; het label COOKIES en de volt streepjes zijn weg, Zelf kiezen staat rechts naast de kop.

Update 7-12: ook "Mogen we cookies gebruiken?" vond Timo te apart. Eerst de standaardkop `We gebruiken cookies`, daarna (na de referenties hieronder) de definitieve kop `Cookies voor een betere ervaring`: 24 px op de telefoon en 34 px op laptop, gelijk verdeeld over twee regels. Het label is `Voorkeuren` in plaats van Zelf kiezen.

## Referenties (7-12): StockX, Cloudpillo, Hang Eleven
Timo deelde de banners van deze drie webshops (telefoon en laptop). Wat ze gemeen hebben en wat we overnemen:
- **Kop met voordeel voor de bezoeker.** StockX: "Gegevens verbeteren je ervaring". Cloudpillo: de site "is het beste met cookies". Hang Eleven: "to ensure you get the best experience". Overgenomen: `Cookies voor een betere ervaring`.
- **Eén knop die eruit springt.** Accepteren is overal gevuld of de enige echte knop (wit op zwart, oranje, zwart kader); het alternatief is omlijnd, lichtgrijs of alleen tekst. Overgenomen: volt knop; Voorkeuren als donkere knop (zoals Cloudpillo), Weigeren als tekstlink.
- **Geen Weigeren in de eerste laag.** Alle drie tonen alleen Accepteren en een tweede keuze met een positieve naam (Personaliseer je ervaring, Meer informatie, Preferences). Dit is de sterkste hefboom, maar in Nederland niet toegestaan: de AP eist dat weigeren in de eerste laag net zo makkelijk is. Niet overgenomen; Weigeren blijft als tekstlink.
- **Groot doel voor de duim.** Op de telefoon is Accepteren bij Cloudpillo en Hang Eleven een knop over de volle breedte. Overgenomen.
- **Kort.** Hang Eleven gebruikt één zin. Overgenomen: de zin "We plaatsen ze pas als jij akkoord geeft" is eruit, omdat die vooral aan weigeren doet denken. Later op verzoek van Timo een tweede zin erbij ("Meer info hierover vind je in ons privacybeleid"), zodat de pop-up groter wordt en er minder pagina overblijft om op te klikken.
- **Eigen merk.** Elke banner ziet eruit als de winkel zelf (Cloudpillo serif en oranje, Hang Eleven strak zwart-wit, StockX donker). Bij ons: zwart, volt, Poppins.
- **Midden in beeld op laptop.** Cloudpillo toont de banner als pop-up in het midden met een donkere laag erachter, gecentreerde tekst en twee knoppen naast elkaar. Overgenomen op 7-12 op verzoek van Timo; op de telefoon blijft hij onderaan.
- Niet overgenomen: de grap van Cloudpillo ("Koekje erbij?"). Timo vond eerdere speelse koppen te apart.

## QA-toets (4-12, website-qa-agent)
Uitkomst: escaleren, met twee besluiten voor Team HÏ Grip. Verwerkt in deze versie en in het artifact:
- "ads die bij jouw sport passen" klopte niet aantoonbaar (de pixel weet niet welke sport je doet). Nu: "ads die passen bij wat jij bekijkt".
- De rand van Weigeren (#3A3B3E, 1,8:1) was te zwak voor een knoprand (minimaal 3:1). Nu Titanium #909194 (6,3:1), ook uit het palet.
- "Ze gaan pas aan als jij akkoord geeft" is waar. QA ging uit van de oude stand (11 landen), maar de banner staat sinds 4-12 in 53 Europese landen aan. Gecontroleerd in een schone browser zonder keuze: alleen noodzakelijke cookies (`_shopify_essential`, `_shopify_cmp`, `cart_currency`, `localization`, `_shop_app_essential`), geen Meta-pixel en geen GA4-hit. Wel laadt de popup-app Ecomsend zijn instellingen; of die iets in localStorage zet is niet gecontroleerd.

Besluiten (Timo, 7-12, "Akkoord, ga door" op de versie in het artifact):
1. Volt Accepteren-knop: akkoord (Timo gaf op 4-12 al aan dat limoen knoppen binnen de huisstijl vallen). De regel in [[Design Elementen]] zelf is niet aangepast, zie Gebogen regel.
2. Ongelijk gewicht (Accepteren en Voorkeuren als knop, Weigeren als kleine link) en geen partnernamen in de eerste laag: akkoord, met het juridische risico dat hierboven bij Randje-keuzes staat. Terug naar Veilig kan altijd via de schakelaar in het artifact.

## QA-toets ronde 2 (7-12, website-qa-agent)
Uitkomst: corrigeer (klein). Alles verwerkt in de CSS hierboven:
- `p::after` (de punt achter de link) gold voor elke `p` in de banner; nu alleen voor de hoofdtekst (`.shopify-pc__banner__body p`).
- Op lage schermen kon de pop-up buiten beeld vallen; nu `max-height` met scrollen. Getest op 320 x 568 (396 px hoog) en een liggende telefoon van 844 x 390 (356 px, past).
- Geen zichtbare focus voor toetsenbordgebruikers; nu een volt rand van 2 px bij `:focus-visible`.
- Gecontroleerd en in orde: het voorkeurenscherm is een apart element en verandert niet mee; de tabvolgorde (Voorkeuren, Accepteren, Weigeren) volgt de volgorde op het scherm.

Niet getoetst: schermlezer, andere taalversies, een echte telefoon met de Instagram-browser.

## Live zetten
1. ~~Akkoord op het ontwerp~~: Timo, 7-12.
2. ~~CSS in het werkthema, preview controleren~~: 7-12, zie CSS hierboven.
3. ~~Live zetten~~: 7-12 rond 13:20, op opdracht van Timo in chat ("zet hem maar live"). In live thema `205814956359` (rol MAIN) via de code-editor van de admin: nieuwe `snippets/hi-cookiebanner-css.liquid` (md5 `fe0fe261b97f1ec8f1f5d4e98b4c6a88`, gelijk aan het werkthema) en in `layout/theme.liquid` regel 46 `{%- render 'hi-cookiebanner-css' -%}` direct na `hi-inline-css` (bestand 12.863 naar 12.904 bytes). Daarna in Admin de teksten en kleuren hierboven ingevuld; de URL van het privacybeleid is ongewijzigd. Gecontroleerd in een schone browser: nieuwe teksten en opmaak op telefoon en laptop, Weigeren sluit de banner, Voorkeuren opent het voorkeurenscherm (dat houdt de standaardopmaak van Shopify). De MCP kon niet publiceren: zijn kopie van het live thema loopt 29 bestanden achter (`changed_on_shopify`).
   - Terugdraaien: regel 46 uit `theme.liquid` halen. Oude teksten: titel `Cookietoestemming`, hoofdtekst "Wij en onze partners, waaronder Shopify, gebruiken cookies en andere technologieën om jouw ervaring te personaliseren, advertenties te tonen en analyses uit te voeren. We zullen deze cookies of technologieën pas voor deze doeleinden gebruiken nadat je hiermee hebt ingestemd. Bekijk voor meer informatie ons", label `Privacybeleid`, knop `Voorkeuren beheren`; kleuren `#000000` / `#ffffff` / `#ccff00` / `#000000`.
4. Meten op of na 15-12: 30-11 t/m 6-12 tegen 8-12 t/m 14-12, alleen Nederland: Meta landingspaginaweergaven per linkklik (nu circa 55%) en GA4-aankopen gedeeld door Shopify-orders (nu 57%).

## Gebogen regel
[[Design Elementen]] (CTA nooit gevuld met een accentkleur) is hier niet gevolgd: Timo gaf op 4-12 aan dat limoen knoppen binnen de huisstijl vallen, en het Canva-document noemt de regel niet. Besluit over de regel zelf ligt bij Team HÏ Grip.

> Map: [[06 Website Agent — Index]]
