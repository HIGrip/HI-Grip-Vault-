---
type: overzicht
gebied: agent-infrastructuur
bijgewerkt: 2026-12-01
---

# Mailregels info@higrip.nl

Gmail-filters labelen nieuwe mail meteen en halen mail met **Direct weg** meteen uit de inbox. Een script ruimt elke 10 minuten als vangnet mail op die **Na lezen weg** heeft en al gelezen is. Mail met een ster, 🔴 Actie vereist of 🟡 Wachten op antwoord gaat nooit automatisch uit de inbox.

Iets aanpassen: vraag het Claude, of draai `/mailcheck` voor verbetervoorstellen. Bron: `regels.json` in deze map. Dit overzicht maakt `bouw.py`; niet met de hand bewerken.

Versie 33 regels · 6f4ac23. Live te zien in de Google Sheet *HÏ Mailregels* (info@): tab Filters, en op Overzicht moet Versie regels hetzelfde zijn.

| Inbox | Betekenis |
|---|---|
| Blijft | blijft in de inbox |
| Direct weg | meteen uit de inbox (filter) |
| Na lezen weg | uit de inbox zodra hij gelezen is (vangnet, binnen 10 min) |
| Na 1 dag weg | na 1 dag uit de inbox (vangnet) |
| Na 7 dagen weg | na 7 dagen uit de inbox (vangnet) |

## 02 B2C/Klantenservice & retouren

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| Shopify-klantbericht | mailer@shopify.com | klantbericht | Blijft |  |

## 02 B2C/Marketplace-bestellingen

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| bol: nieuwe bestelling | automail@bol.com |  | Blijft |  |
| bol: partnermeldingen | noreplypartner@bol.com |  | Direct weg |  |
| bol: zakelijk | verkoper.bol.com |  | Blijft | Tarieven en voorwaarden |

## 02 B2C/Webshop-bestellingen

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| Bevestigingen Team HÏ Grip |  | is bevestigd bij Team HÏ Grip | Direct weg |  |
| Nieuwe webshopbestelling | store@t.shopifyemail.com, info@higrip.nl | geplaatst | Blijft | Shopify stuurt sinds eind november vanaf info@ |
| Shopify-bestelmeldingen | store@t.shopifyemail.com | niet: geplaatst, is je code | Direct weg | Kopie van de klantmail: bevestigd, onderweg, geannuleerd |
| Shopify-weekoverzicht | mailer@shopify.com | bestellingen deze week | Direct weg |  |

## 04 Logistiek

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| MyParcel-mededelingen | noreply@myparcel.email |  | Blijft |  |

## 04 Logistiek/Leveringen in

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| DHL contact | @dhl.com |  | Blijft | Alle mensen bij DHL: zeevracht, importdesk, offertes, ook hun antwoorden |
| DHL eCommerce | noreply@dhlecommerce.nl |  | Na lezen weg | Bezorgmeldingen met tijdvak, zodat iemand thuis is |

## 04 Logistiek/Verzendingen uit

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| Track-en-trace MyParcel | no-reply@myparcel.nl, info@myparcel.nl |  | Direct weg |  |
| Track-en-trace PostNL | edm.postnl.nl |  | Direct weg |  |

## 05 Marketing

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| Meta-advertentiemeldingen | noreply@business-updates.facebook.com, advertise-noreply@support.facebook.com | niet: ontvangstbewijs | Direct weg |  |

## 05 Marketing/Content & social

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| TikTok post-meldingen | notification@service.tiktok.com |  | Direct weg |  |

## 05 Marketing/Nieuwsbrief

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| Eigen nieuwsbrief | info@mail.higrip.nl |  | Direct weg |  |

## 06 Financiën/Bank & lening

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| Qeld | qeld.nl |  | Blijft | VISA-kaart, facturen en declaraties |

## 06 Financiën/Facturen in

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| Bonnetjes | facturen@myparcel.nl, billing@shopify.com, invoice@stripe.com, no-reply@coolblue.nl |  | Direct weg |  |
| Facturen leveranciers | deliver.moneybird.com, administratie@skillsource.nl |  | Blijft |  |
| Meta-ontvangstbewijs | noreply@business-updates.facebook.com | ontvangstbewijs | Direct weg |  |
| Strato-facturen | strato.com, strato.nl, strato.de | factuur | Blijft |  |

## 07 Organisatie/HBO

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| Hogeschool Rotterdam | @hr.nl |  | Blijft |  |

## 07 Organisatie/Tools & accounts

| Regel | Van | Onderwerp | Inbox | Notitie |
|---|---|---|---|---|
| Inlogcodes en beveiliging | noreply@tm.openai.com, noreply@github.com, noreply@notify.cloudflare.com, noreply@account.tiktok.com, no-reply@shop.tiktok.com, notifications@vercel.com, security@facebookmail.com |  | Na lezen weg | Blijft staan tot je hem geopend hebt |
| OpenAI-promo | noreply@email.openai.com |  | Direct weg |  |
| Search Console: mijlpalen | sc-noreply@google.com | Goed bezig, zoekprestaties | Direct weg |  |
| Search Console: problemen | sc-noreply@google.com | niet: Goed bezig, zoekprestaties | Blijft | Indexering en gestructureerde gegevens |
| Shopify-inlogcode | store@t.shopifyemail.com | is je code | Na lezen weg | Code voor het klantaccount op higrip.nl |
| Shopify-inlogsessie | mailer@shopify.com | inlogsessie | Na lezen weg |  |
| Shopify-systeemmeldingen | mailer@shopify.com | niet: klantbericht, bestellingen deze week, inlogsessie | Direct weg |  |
| Strato domein en hosting | strato.com, strato.nl, strato.de | niet: factuur | Blijft |  |
| Supabase | supabase.com |  | Blijft |  |
| Systeemmeldingen | workspace-noreply@google.com, google-workspace-alerts-noreply@google.com, register@account.tiktok.com, team@chatcut.io |  | Direct weg |  |
| TikTok Shop sellersupport | sellersupport@shop.tiktok.com |  | Blijft | EPR en overtredingen |

> Map: [[01 Agent Infrastructuur — Index]]
