---
type: kennis
gebied: website-agent
bijgewerkt: 2026-12-04
status: preview, niet live
---

# Teamorder-kit en meet-events (4-12-2026)

Kaart t_2505673d. Werkthema `206109671751` "Teamorder weergave 04-12-2026" (rol unpublished, gezien met `shopify theme list` op 4-12). Live (`205814956359`) niet aangeraakt. Bestanden in dit thema: `sections/to-04b-kit.liquid`, `assets/to-kit.js`, `assets/to-kit.css`, `assets/to-teamorder.js` (alleen `toTrack`, de event-aanroep in `render` en `track` die doorverwijst), `templates/page.teamorder.json` (sectie `kit` na `samensteller`).

## Kit
- Kopieerknop met het groepsapp-bericht uit het campagneplan (tekst aanpasbaar in de editor), met of zonder link. De link is de teamlink als die al gemaakt is, anders de pagina met `#samenstellen`.
- Poll-tekst: vraag plus opties (35-38, 39-42, 43-47, Ik doe niet mee), één knop kopieert alles, één regel per optie.
- Rekenhulp: sok (2.0 of 1.0) en aantal paar. Staffel en prijzen komen uit de samensteller (`data-to-cfg`), dus geen tweede bron en een prijswijziging loopt vanzelf mee. Gecontroleerd tegen Feiten: 2.0 bij 15+ = €12,95, bij 5+ €13,95, 50+ €11,95; 1.0 bij 15+ €9,95.
- Maten komen uit de varianten: 2.0 35-38, 39-42, 43-47; 1.0 34-39, 40-46.

## Events (alleen browserkant)
| Event (klantevent) | Meta custom event | Wanneer |
|---|---|---|
| `teamlink_gemaakt` | `TeamlinkGemaakt` | Bezoeker maakt een teamlink (bestond al voor GA4, nu ook Meta-naam en `event_id`) |
| `stel_samen_gebruikt` | `StelSamenGebruikt` | Eerste paar dat een bezoeker in Stel samen zet (eenmaal per paginabezoek) |
| `winkelwagen_5plus_paar` | `Winkelwagen5PlusPaar` | Bezoeker komt in de winkelwagen op 5 paar of meer (eenmaal per paginabezoek) |

Alleen na een klik of tik van de bezoeker, nooit bij laden of verversen van een teamlink. Elk event heeft `event_id`, `paar`, `trap`, `modus` (zelf of teamlink), `waarde` en `valuta`. Weg per event: `Shopify.analytics.publish` (klantevent, voor de aangepaste pixel), `dataLayer` en, alleen als `window.fbq` bestaat, `fbq('trackCustom', naam, data, {eventID})`.

## Waarom `fbq` in de storefront niet bestaat
Live staat Meta pixel `3125677007638719` via het Shopify-kanaal (`facebookCapiEnabled` staat aan). Die pixel draait in de sandbox van Shopify; `window.fbq` bestaat op de pagina niet. Een `fbq`-aanroep in het thema doet daarom op live niets. De werkende route is de aangepaste pixel in Shopify Admin (Instellingen > Klantevents), waar `fbq` wel kan draaien.

## Conversions API: alleen in kaart
Wat nodig is, door wie, en wat ik niet gedaan heb.
1. Het Meta-kanaal stuurt standaardevents (PageView, ViewContent, AddToCart, InitiateCheckout, Purchase) al server-side. Custom events gaan niet automatisch mee.
2. Eigen events server-side vraagt een eindpunt dat naar `graph.facebook.com/<pixel>/events` stuurt met een Meta-toegangstoken, dezelfde `event_name` en `event_id` als in de browser (zo ontdubbelt Meta) en gehashte e-mail of `fbp`/`fbc` indien beschikbaar.
3. Keuzes: (a) Shopify Admin aangepaste pixel plus Stape, GTM-server of vergelijkbaar (kost een tool of app: besluit Lars en Timo, ik installeer niets); (b) een eigen kleine functie (bijvoorbeeld Cloudflare Worker) die de aangepaste pixel aanroept; (c) alleen browserkant en in Meta Events Manager de custom conversions op de standaardevents laten rusten. Voor de klik-vraagtest in december is (c) of browserkant via de aangepaste pixel voldoende.
4. Wie: Timo of Lars maakt het toegangstoken aan in Meta Events Manager (ik zie en gebruik geen tokens). Website Agent levert de aangepaste pixel-code en de payload; testen kan met Test Events in Events Manager.

## Aangepaste pixel (concept, niet geplaatst; vervangen 11-12-2026)
> Vervangen door de werkende versie in [[Teamlink-meting (GA4-pixel)]], sectie Meta-pixel. Dit concept gebruikt een lus (weigert Shopify) en mist de deelklikken.

Plaats in Admin > Instellingen > Klantevents, naast de bestaande pixel 'Teamlink-meting'. Volgt dezelfde pixel-ID. Een mens plakt dit en test in Events Manager > Test Events.

```js
// Concept: Meta custom events voor teamorder. Eenmalig fbq-basiscode van Meta voor pixel 3125677007638719 hoort erboven.
const MAP = { teamlink_gemaakt: 'TeamlinkGemaakt', stel_samen_gebruikt: 'StelSamenGebruikt', winkelwagen_5plus_paar: 'Winkelwagen5PlusPaar' };
Object.keys(MAP).forEach(function (ev) {
  analytics.subscribe(ev, function (e) {
    var d = e.customData || {};
    fbq('trackCustom', MAP[ev], { paar: d.paar, trap: d.trap, modus: d.modus, value: d.waarde, currency: d.valuta }, { eventID: d.event_id });
  });
});
```

## Niet gedaan of niet gecontroleerd
- Geen Meta Pixel Helper (Chrome-extensie, geen toegang); getest met een `fbq`-stub, `dataLayer`-hook en `Shopify.analytics.publish`-hook in de echte preview.
- Of de aangepaste pixel de events echt in Meta ziet, is niet getest (hij staat niet geplaatst).
- Gmail, Outlook en WhatsApp-weergave van de tekst niet getest; echte klembordtest alleen met een gestubde `clipboard.writeText`.
- Checkout, prijzen en kortingscodes niet aangeraakt. Twee lege testwinkelwagens (teamlink 'Test FC meting') zijn via de Storefront API gemaakt; geen order.

> Map: [[06 Website Agent — Index]]
