# Teamlink-meting (GA4-pixel)

Hoe vaak de teamlink op `/pages/teamorder` wordt gemaakt en gedeeld. De teamorderpagina stuurt Shopify-klantevents; de aangepaste pixel hieronder stuurt ze door naar GA4 (property `476032345`, meet-ID `G-MP0982HHKM`). Zonder die pixel komen de events niet in GA4: de Google-app van Shopify stuurt alleen standaardevents.

## Events

| Event | Wanneer | Parameters |
|---|---|---|
| `teamlink_gemaakt` | Teamlink aangemaakt | `club`, `team` |
| `teamlink_whatsapp` | WhatsApp geopend om de link te delen | `bron` = `maak_deellink` (knop Maak deellink, opent WhatsApp direct) of `whatsapp_knop` (knop WhatsApp onder de link), `team` |
| `teamlink_gekopieerd` | Link gekopieerd of via het deelmenu van de telefoon gedeeld | `bron` = `kopieer` of `delen`, `team` |
| `teamorder_club` | Afrekenen via "Ik kies voor iedereen" met club ingevuld | `club`, `team` |

Bron in code: `assets/to-teamorder.js` (functie `track`) in het thema; werkkopie `C:\Users\lars\teamlink-werkthema`.

**Status:** pixel live en verbonden sinds 4-12-2026; `teamlink_gemaakt` en `teamlink_whatsapp` bevestigd in GA4 Realtime. Telt alleen bezoekers die cookies accepteren. GA4-dimensies `club`, `team` en `bron` (bereik gebeurtenis) aangemaakt op 4-12-2026; data per club vanaf die datum.

## Pixel installeren (eenmalig, door een mens)

Shopify-admin → Instellingen → Klantevents → Aangepaste pixel toevoegen → naam `Teamlink-meting` → machtiging: Analyse → code hieronder plakken → Opslaan → Verbinden.

```js
const GA_ID = 'G-MP0982HHKM';
const s = document.createElement('script');
s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
s.async = true;
document.head.appendChild(s);
window.dataLayer = window.dataLayer || [];
function gtag() { dataLayer.push(arguments); }
gtag('js', new Date());

// Koppel aan dezelfde bezoeker en sessie als de rest van de site (Google-app),
// zodat GA4 de events aan de bron en campagne van de sessie hangt (bv. een advertentie).
let klaar = null;
function koppel(event) {
  if (klaar) return klaar;
  klaar = Promise.all([browser.cookie.get('_ga'), browser.cookie.get('_ga_MP0982HHKM')])
    .catch(function () { return ['', '']; })
    .then(function (c) {
      const ga = String(c[0] || '').split('.');
      const ses = String(c[1] || '').match(/^GS1\.\d\.(\d+)/) || String(c[1] || '').match(/^GS2\.\d\.s(\d+)/);
      const cfg = { send_page_view: false, client_storage: 'none',
        client_id: ga.length >= 4 ? ga.slice(-2).join('.') : event.clientId };
      if (ses) cfg.session_id = ses[1];
      gtag('config', GA_ID, cfg);
    });
  return klaar;
}

function stuur(event) {
  koppel(event).then(function () {
    const doc = (event.context && event.context.document) || {};
    gtag('event', event.name, Object.assign({
      page_location: doc.location ? doc.location.href : undefined,
      page_referrer: doc.referrer || undefined,
      page_title: doc.title || undefined
    }, event.customData));
  });
}

analytics.subscribe('teamlink_gemaakt', stuur);
analytics.subscribe('teamlink_whatsapp', stuur);
analytics.subscribe('teamlink_gekopieerd', stuur);
analytics.subscribe('teamorder_club', stuur);
```

Schrijf elke `analytics.subscribe` uit met de eventnaam als vaste tekst. Shopify herkent een abonnement alleen zo; met een lus geeft de editor de melding "De pixel volgt geen klantgedrag".

## Waarom een eigen pixel nodig is

- De Google-app en het Meta-kanaal van Shopify draaien in een afgeschermde omgeving. Ze zien geen knoppen op de pagina en sturen alleen de standaardevents van Shopify (paginaweergave, product bekeken, winkelwagen, checkout, aankoop).
- De automatische klikmeting van GA4 werkt daardoor niet. Knoppen als Maak deellink, Kopieer en Delen zijn bovendien geen gewone links.
- `add_to_cart` / `AddToCart` komt wel standaard binnen, maar zegt niet of het een teamorder is. Bij de teamlink rekent vaak een ander dagen later af, dus de deelklik is de meting die bij de advertentie hoort.
- Een `fbq`-aanroep in het thema doet op live niets (`window.fbq` bestaat daar niet). Events naar Meta kunnen alleen via een aangepaste pixel in Klantevents.

## Meta-pixel (teamorder-acties naar Meta)

Doel: Meta ziet welke profielen op de teamorderpagina iets doen. Zo kun je per ad de acties zien en doelgroepen maken, en later optimaliseren op de actie. Een tweede aangepaste pixel naast `Teamlink-meting`, voor dezelfde Meta-pixel `3125677007638719` als het Meta-kanaal.

Status 11-12-2026: **geplaatst en verbonden** in Shopify Klantevents als `Teamorder-acties Meta` (pixel-ID Shopify 374833479), toestemming: alleen Marketing, verkoop van gegevens: standaard. Getest op live: de pixel laadt op /pages/teamorder zonder consolefouten en een test-teamlink (club "TEST pixel", team "TEST", 11-12) is gemaakt. Dat Meta de events ontvangt, is nog niet bevestigd: de pixel draait in een afgeschermd frame waarvan het netwerkverkeer niet zichtbaar is. Controle: Events Manager > Overzicht, zoek `TeamlinkGemaakt` en `TeamorderActie`. **Ontvangst bevestigd 11-12-2026** (via `meta-ads-officieel`): `TeamorderActie` 2×, `TeamlinkGemaakt` 1×, `TeamlinkGedeeld` 1×. Meta registreert ze op de URL `https://www.higrip.nl/` (niet /pages/teamorder), dus filter in Meta altijd op de eventnaam. Vervangt het concept in [[2026-12-04 Teamorder-kit en meet-events]] (dat gebruikte een lus en die weigert Shopify; deelklikken ontbraken).

| Klantevent (live) | Meta custom event | Extra |
|---|---|---|
| `teamlink_gemaakt` | `TeamlinkGemaakt` | |
| `teamlink_whatsapp` | `TeamlinkGedeeld` | `kanaal` = whatsapp, `bron` |
| `teamlink_gekopieerd` | `TeamlinkGedeeld` | `kanaal` = kopieer_of_delen, `bron` |
| `teamorder_club` | `TeamorderAfrekenen` | |
| `stel_samen_gebruikt`, `winkelwagen_5plus_paar` | `StelSamenGebruikt`, `Winkelwagen5PlusPaar` | nog niet live (werkthema teamorder-kit); gaan vanzelf mee |

Elke actie stuurt ook `TeamorderActie` (met `actie`). Dat is het verzamel-event om op te leren: Meta wil ±50 conversies per week per advertentieset, en één event voor alle acties haalt dat eerder dan elk event apart. Maak deellink stuurt `TeamlinkGemaakt` én `TeamlinkGedeeld`, dus die klik telt 2× in `TeamorderActie`.

`club` en `team` gaan bewust niet naar Meta: het is vrije tekst die een naam kan bevatten. In GA4 staan ze wel.

### Plaatsen (eenmalig, door een mens)

Shopify-admin → Instellingen → Klantevents → Aangepaste pixel toevoegen → naam `Teamorder-acties Meta` → machtiging: **Marketing** → code hieronder plakken → Opslaan → Verbinden.

```js
// Teamorder-acties naar Meta-pixel 3125677007638719.
// Geen PageView: die stuurt het Meta-kanaal van Shopify al.
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('set', 'autoConfig', false, '3125677007638719'); // geen automatische knop-events van Meta
fbq('init', '3125677007638719');

function naarMeta(naam, event, extra) {
  const d = event.customData || {};
  const data = Object.assign({ bron: d.bron, modus: d.modus, paar: d.paar }, extra || {});
  if (d.waarde != null) { data.value = d.waarde; data.currency = d.valuta || 'EUR'; }
  fbq('trackCustom', naam, data, { eventID: event.id + '-' + naam });
  fbq('trackCustom', 'TeamorderActie', Object.assign({ actie: naam }, data), { eventID: event.id + '-actie' });
}

analytics.subscribe('teamlink_gemaakt', function (e) { naarMeta('TeamlinkGemaakt', e); });
analytics.subscribe('teamlink_whatsapp', function (e) { naarMeta('TeamlinkGedeeld', e, { kanaal: 'whatsapp' }); });
analytics.subscribe('teamlink_gekopieerd', function (e) { naarMeta('TeamlinkGedeeld', e, { kanaal: 'kopieer_of_delen' }); });
analytics.subscribe('teamorder_club', function (e) { naarMeta('TeamorderAfrekenen', e); });
// Nog niet live (werkthema teamorder-kit); gaan vanzelf mee zodra dat thema live staat.
analytics.subscribe('stel_samen_gebruikt', function (e) { naarMeta('StelSamenGebruikt', e); });
analytics.subscribe('winkelwagen_5plus_paar', function (e) { naarMeta('Winkelwagen5PlusPaar', e); });
```

### Stand in Meta (11-12-2026)

| Wat | Status | ID |
|---|---|---|
| Website-doelgroep `Teamorder actie 180d` (event `TeamorderActie`, 180 dagen) | Aangemaakt via de koppeling (akkoord Lars 11-12) | 120247985015120449 |
| Aangepaste conversie `Teamorder actie` | **Nog door een mens te maken** (de koppeling kan het niet) | |
| Aangepaste conversie `Teamlink gedeeld` | **Nog door een mens te maken** | |
| Campagne die optimaliseert op `TeamorderActie` | Niet gemaakt: pas bij ±20 tot 50 acties per week, met akkoord Lars of Timo | |

**Besluit Lars 11-12-2026:** voorlopig alleen verzamelen. Meta ontvangt en bewaart de teamorder-acties en de doelgroep groeit mee, zodat toekomstige ads erop kunnen leren. Geen ad, set of campagne stuurt er nu op en er wordt niets omgezet. Wel blijft staan: de twee aangepaste conversies maken (meten per ad), en optimaliseren pas bij ±20 tot 50 acties per week (besluit Timo).

**Klikstappen aangepaste conversies:** Events Manager → gegevensbron HÏ Grip → Aangepaste conversies → Aangepaste conversie maken. Naam `Teamorder actie`; conversie-event: het aangepaste event `TeamorderActie` uit de lijst; **geen URL-regel** (Meta ziet de URL als de homepage); categorie Lead of Overig → Maken. Herhaal met naam `Teamlink gedeeld` en event `TeamlinkGedeeld`. Ze tellen vanaf het aanmaken, niet met terugwerkende kracht. Controleer daarna met `ads_get_customconversions` en zet de ID's in deze tabel.

### Testen en gebruiken in Meta

1. **Testen:** Meta Events Manager → pixel HÏ Grip → Test Events → open higrip.nl/pages/teamorder, accepteer cookies, maak een teamlink en deel hem. `TeamlinkGemaakt`, `TeamlinkGedeeld` en `TeamorderActie` moeten verschijnen, en er mag geen tweede PageView bij komen.
2. **Conversies maken:** Events Manager → Aangepaste conversies → maak er een op `TeamlinkGedeeld` (de deelklik) en een op `TeamorderActie`.
3. **Zien per ad:** Ads Manager → Kolommen aanpassen → Aangepaste conversies. Werkt vanaf het moment van plaatsen, niet met terugwerkende kracht.
4. **Doelgroepen:** Aangepaste doelgroep → Website → event `TeamorderActie` (180 dagen) voor retargeting. Een lookalike kan vanaf 100 mensen in die doelgroep.
5. **Optimaliseren (Meta laten leren):** campagnedoel Verkoop of Leads met `TeamorderActie` als conversie, pas bij ±20 tot 50 acties per week. Daaronder stuurt Meta op ruis en lukt het vaak niet om het budget uit te geven. Een lopende advertentieset omzetten start de leerfase opnieuw: dat besluit Timo (verantwoordelijk voor de ads).

Beperkingen: alleen browserkant. Shopify draait aangepaste pixels in een frame zonder eigen cookies (`sandbox="allow-scripts allow-forms"`), dus de Meta-cookies `_fbp` en `_fbc` van higrip.nl zijn voor deze pixel niet leesbaar en `fbclid` in de URL komt niet mee. Meta koppelt de events dan op wat het zelf ziet (IP, apparaat, eigen cookie). Controleer in Events Manager de matchkwaliteit van `TeamorderActie`; is die laag, dan is server-side (Conversions API met `_fbp`/`_fbc` via `browser.cookie.get`) de volgende stap. Telt alleen bezoekers die marketing-cookies accepteren. De koppeling aan de advertentie (via de Meta-cookie `_fbc`) moet in de eerste dagen worden gecontroleerd tegen GA4 (UTM `utm_content`). Server-side (Conversions API) voor deze events is niet gebouwd; zie de opties in [[2026-12-04 Teamorder-kit en meet-events]].

## Uitlezen

- GA4 → Rapporten → Betrokkenheid → Gebeurtenissen → `teamlink_whatsapp` (aantal keer gedeeld via WhatsApp).
- Uitsplitsen naar `bron` of `club`: registreer in GA4 (Beheer → Aangepaste definities) de dimensies `bron`, `team` en `club` (bereik: gebeurtenis). Werkt pas vanaf het moment van registreren.
- Eerste data verschijnt in Realtime direct, in de standaardrapporten na 24 tot 48 uur.

> Map: [[06 Website Agent — Index]]
