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
