---
type: koppeling
bijgewerkt: 2026-12-08
status: toegevoegd op de Mac van Timo (08-12-2026), wacht op login; nog geen proef gedaan
---

# Ads Koppeling — Meta klaarzetten (officiële Ads MCP)

Waarvoor: de Ads Agent zet campagnes, advertentiesets en advertenties klaar in status **uit**, wijzigt en verwijdert ze. Aanzetten doet altijd een mens. De regels staan in [[Agents Ads Agent]] (besluit Timo 08-12-2026). Lezen blijft daarnaast via [[Ads Koppeling — Meta alleen-lezen]].

## Waarom Meta's eigen koppeling en geen eigen programma
Meta heeft een eigen koppeling voor AI-assistenten (Ads MCP-server). In Business-instellingen staan per advertentieaccount zeven schakelaars, en Meta zelf weigert wat daar geblokkeerd is, wat de agent ook probeert. Dat is sterker dan een slot in eigen code. Bronnen (geen documentatie van Meta zelf, 08-12-2026): precisian.io, mintec.co, ferrerponseti.com, adsuploader.com.

## Schakelaars (Business-instellingen > Integraties > Ads MCP-server > HÏ Grip ADS)
| Schakelaar | Stand |
|---|---|
| Campagnes, advertentiesets en advertenties maken | Toegestaan |
| Targeting en creative wijzigen | Toegestaan |
| Budget wijzigen of instellen | Toegestaan, geblokkeerd boven €50 |
| Status wijzigen (aan en uit) | **Geblokkeerd** |

Ingesteld door Timo op 08-12-2026, nog niet met een screenshot bevestigd. Het uitgavenplafond staat niet tussen de schakelaars.

## Installatie per computer (iedereen zelf)
1. In een terminal: `claude mcp add --scope user --transport http meta-ads-officieel https://mcp.facebook.com/ads`
2. In Claude Code: `/mcp`, kies `meta-ads-officieel` en log in met je eigen Meta-account. Geef alleen toegang tot het account HÏ Grip ADS.
3. Herstart Claude Code. Controle: `claude mcp list` toont `meta-ads-officieel` als Connected.

Het adres komt uit meerdere gidsen die het eens zijn, niet uit de documentatie van Meta zelf. Werkt het niet, kijk dan in Meta's hulpcentrum onder "Ads MCP".

## Werkwijze
- **Beelden:** alleen uit de Drive-map `Content - HÏ Grip /Ads/Klaar voor Meta/2 Goedgekeurd`. Na het klaarzetten gaat een kopie naar `3 Klaargezet in Meta (uit)`. De statusmappen staan beschreven in LEESMIJ.txt in die map.
- **Klaarzetten:** de agent toont vooraf wat hij aanmaakt, zet alles in status uit, en meldt het met een link. Een mens controleert in Ads Manager en zet zelf aan.
- **Wijzigen aan iets dat live staat:** alleen na overleg met en akkoord van Timo.
- **Log:** elke schrijfactie komt in de bijbehorende notitie in `02_Dashboard/Ads/`, met wat er is gemaakt of gewijzigd en het ID.

> Map: [[09 Ads Agent — Index]]

## Geleerd bij de eerste klaarzetting (10-12-2026)
- **Beelden uploaden.** De uploadfunctie (`ads_create_upload_url`) is nog niet vrijgegeven voor HÏ Grip ADS. Werkende route: tijdelijk in Shopify Files zetten, via `ads_creative_upload_media` de link van het origineel (`originalSource`, PNG) aan Meta geven, daarna uit Shopify verwijderen. Niet de gewone Shopify-CDN-link: die maakt er JPEG van.
- **4:5 voor de feed en 9:16 voor stories en reels.** Niet via een los ontwerp (`ads_create_creative` met placement_customizations) dat aan de ad gekoppeld wordt: in een concept verdwijnen de beelden en toont Meta het sitelogo. Wel: de ad bijwerken met een eigen ontwerp in de ad zelf (`asset_feed_spec` met labels en `asset_customization_rules`).
- **Controleren.** Na elke beeldwijziging het voorbeeld van Meta nakijken. Instagram- en story-voorbeelden laden het beeld pas in de browser; die controleert een mens.
- **Interesses.** De koppeling kan geen interesses opzoeken; die voegt een mens toe in Ads Manager. Nooit nummers gokken.
- **Werkhouding.** Eerst alle routes binnen de koppeling proberen voordat werk naar een mens gaat (Timo, 10-12-2026).
- **Interesses opzoeken (10-12-2026, akkoord Timo).** De leeskoppeling (`meta_ads_readonly_mcp.py`, versie 1.2.0) heeft een nieuwe tool, `meta_interest_search`: zoeken op naam, met als resultaat naam, nummer, pad en doelgroepgrootte. Alleen GET, 60/60 tests geslaagd. Daarna vul je de nummers in via de officiële koppeling. Let op: Meta kan interesses samenvoegen (bv. KNVB, 10-12) en meldt dat in `active_errors`.
