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

## Uitlezen

- GA4 → Rapporten → Betrokkenheid → Gebeurtenissen → `teamlink_whatsapp` (aantal keer gedeeld via WhatsApp).
- Uitsplitsen naar `bron` of `club`: registreer in GA4 (Beheer → Aangepaste definities) de dimensies `bron`, `team` en `club` (bereik: gebeurtenis). Werkt pas vanaf het moment van registreren.
- Eerste data verschijnt in Realtime direct, in de standaardrapporten na 24 tot 48 uur.

> Map: [[06 Website Agent — Index]]
