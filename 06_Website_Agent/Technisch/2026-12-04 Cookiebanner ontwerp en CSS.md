---
type: kennis
gebied: website-agent
bijgewerkt: 2026-12-04
status: ontwerpvoorstel, niet live
---

# Cookiebanner: ontwerp en CSS (4-12-2026)

Opdracht Timo (4-12): een nieuwe cookiebanner die meer bezoekers op Akkoord laat tikken, binnen de AVG maar tot het randje. Ontwerp: artifact https://claude.ai/artifact/VMeBiRrfJKMYc9Y5TXqsFz (nu en nieuw, telefoon en desktop, schakelaar Randje/Veilig). Achtergrond en meetcijfers: [[2026-12-04-meta-klikken-vs-paginaweergaven-cookiebanner]].

## Instellingen in Shopify (Instellingen, Privacy van klanten, Cookiebanner)
- Titel: `Voor de aftrap.`
- Hoofdtekst: `Met cookies zie je ads die bij jouw sport passen en maken wij de site beter. Ze gaan pas aan als jij akkoord geeft.`
- Label link privacybeleid: `Privacybeleid` (URL blijft)
- Knoppen: Accepteren `Akkoord`, Weigeren `Weigeren`, Voorkeuren beheren `Zelf kiezen`
- Kleuren (Aangepast): achtergrond `#0A0A0A`, tekst `#FFFFFF`, knop `#CCFF00`, tekst op knop `#0A0A0A`
- Positie: maakt niet uit; de CSS zet de banner onderaan (telefoon) en linksonder (desktop).

## CSS (in het thema, eerst het werkthema)
De banner van Shopify staat gewoon in de pagina (`section#shopify-pc__banner`, geen shadow DOM), dus thema-CSS kan hem restylen. Getest door de CSS in een schone browser op de live homepage te injecteren (niets aangepast op de site): banner 249 px hoog op 390 x 844 en op 375 x 667 (nu 410 px), 257 px op desktop 1280 x 800; Weigeren en Akkoord elk 52 px hoog en even breed; Zelf kiezen 44 px aanraakvlak.

```css
/* HÏ Grip cookiebanner (Shopify Customer Privacy) — voorstel 04-12-2026 */
#shopify-pc__banner.shopify-pc__banner__dialog{top:auto;bottom:12px;left:12px;right:12px;width:auto;min-width:0;max-width:none;transform:none;padding:20px;border-radius:20px;background:#0A0A0A;border:1px solid #1A1A1A;box-shadow:0 0 0 100vmax rgba(10,10,10,.6),0 18px 48px rgba(0,0,0,.45);font-family:Poppins,sans-serif}
@media (min-width:750px){#shopify-pc__banner.shopify-pc__banner__dialog{left:32px;bottom:32px;right:auto;width:420px;padding:24px}}
#shopify-pc__banner .shopify-pc__banner__wrapper{display:block;position:relative}
#shopify-pc__banner .shopify-pc__banner__body{margin:0}
#shopify-pc__banner h2{margin:0 0 8px;padding-top:36px;font-size:30px;line-height:1;font-weight:900;font-style:italic;letter-spacing:-.04em;text-transform:uppercase;color:#fff;position:relative}
#shopify-pc__banner h2::before{content:"COOKIES";position:absolute;top:5px;left:24px;font-size:11px;line-height:14px;font-style:normal;font-weight:600;letter-spacing:.24em;color:#909194}
#shopify-pc__banner h2::after{content:"";position:absolute;top:7px;left:0;width:16px;height:10px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 10'%3E%3Cpath d='M3 10 6 0M8 10 11 0M13 10 16 0' stroke='%23CCFF00' stroke-width='2' fill='none'/%3E%3C/svg%3E") no-repeat}
#shopify-pc__banner p{font-size:14px;line-height:1.5;letter-spacing:-.02em;color:#909194}
#shopify-pc__banner p a{color:#fff;text-underline-offset:3px}
#shopify-pc__banner .shopify-pc__banner__btns{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:18px}
#shopify-pc__banner button{margin:0;height:52px;border-radius:999px;font-size:15px;font-weight:600;letter-spacing:-.01em;line-height:1;padding:0 12px}
#shopify-pc__banner #shopify-pc__banner__btn-decline{order:1;background:transparent;border:1.5px solid #3A3B3E;color:#fff}
#shopify-pc__banner #shopify-pc__banner__btn-accept{order:2;background:#CCFF00;border:0;color:#0A0A0A;display:flex;align-items:center;justify-content:center;gap:8px}
#shopify-pc__banner #shopify-pc__banner__btn-accept::after{content:"";width:8px;height:12px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 8 12'%3E%3Cpath d='M1.5 1.5 6 6l-4.5 4.5' stroke='%230A0A0A' stroke-width='2' fill='none'/%3E%3C/svg%3E") no-repeat}
#shopify-pc__banner #shopify-pc__banner__btn-manage-prefs{position:absolute;top:-10px;right:-8px;height:44px;padding:0 8px;background:transparent;border:0;font-size:13px;font-weight:500;color:#909194;text-underline-offset:3px}
```

## Randje-keuzes (bewust)
- Akkoord gevuld in volt met chevron, Weigeren even groot maar omlijnd. Dit is de grens: de Autoriteit Persoonsgegevens en de Europese toezichthouders noemen een minder opvallende weigerknop als probleem. Weigeren blijft in de eerste laag, even groot, leesbaar en één tik.
- Donkere laag over de pagina zolang er geen keuze is; de pagina blijft klikbaar. Meer bezoekers maken een keuze, en wie niets kiest wordt ook niet gemeten.
- Partners (Shopify, Meta, Google) niet meer in de eerste laag; wel in het voorkeurenscherm en het privacybeleid.
- Schakelaar Veilig in het artifact: beide knoppen volt, zonder donkere laag.

## Live zetten (nog niet gedaan)
1. Akkoord van Team HÏ Grip op het ontwerp.
2. CSS in het werkthema (`shopify theme list`, nooit rol `live`), preview op de `.myshopify.com`-URL controleren.
3. Een mens zet de CSS live en past de teksten en kleuren in Shopify aan (dat laatste is direct live).
4. Meten: 7 dagen voor en na, alleen Nederland: Meta landingspaginaweergaven per linkklik (nu circa 55%) en GA4-aankopen gedeeld door Shopify-orders (nu 57%).

## Gebogen regel
[[Design Elementen]] (CTA nooit gevuld met een accentkleur) is hier niet gevolgd: Timo gaf op 4-12 aan dat limoen knoppen binnen de huisstijl vallen, en het Canva-document noemt de regel niet. Besluit over de regel zelf ligt bij Team HÏ Grip.

> Map: [[06 Website Agent — Index]]
