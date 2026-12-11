---
type: koppeling
bijgewerkt: 2026-12-11
status: in gebruik; versie 1.2.0 (10-12-2026), 8 tools, 60 tests geslaagd; live getest in Claude Code (Mac); token in de Windows-kluis of de Mac-sleutelhanger; Hermes op de laptop van Lars nog bijwerken naar 1.2.0
---

# Ads Koppeling — Meta alleen-lezen (MCP)

Besluit Lars (03-11-2026): de Ads Agent leest Meta Ads-cijfers en -instellingen zelf via een MCP-koppeling, in plaats van handmatige CSV-exports. Dit is de aparte menselijke vrijgave voor toegang tot Meta-data die [[Agents Ads Agent]] en [[2026-10-30-ads-agent-onderzoek]] vragen. Het blijft adviserend: de koppeling kan niets wijzigen.

## Wat het is
Een klein Python-programma zonder externe afhankelijkheden: `09_Ads_Agent/Koppeling/meta_ads_readonly_mcp.py` (vault-pad, gedeeld met het hele team), met tests in `09_Ads_Agent/Koppeling/test_meta_ads_readonly_mcp.py` (60 geslaagd, nagebootste Meta-server). Het praat MCP over stdin/stdout met Hermes.

## Acht alleen-lees-tools
`meta_account_info` · `meta_campaigns` · `meta_adsets` (met leerfase-status) · `meta_ads` · `meta_insights` (cijfers per niveau, periode, uitsplitsing en attributievenster, filter op campagne, adset of advertentie) · `meta_activities` (wijzigingsgeschiedenis, zonder namen van personen) · `meta_pixels` (kan extra rechten vragen) · `meta_interest_search` (interesses opzoeken op naam: naam, nummer, pad en doelgroepgrootte; versie 1.2.0, akkoord Timo 10-12-2026).

**Uitbreiding 27-11-2026 (besluit Timo: alles behalve visuele inhoud).** Versie 1.1.0. Erbij: unieke en uitgaande klikken, video (ThruPlay, 3s-weergaven, kijkpercentages, gemiddelde kijktijd), kwaliteitsrankings, conversies en kosten per unieke actie, attributie per venster, uitsplitsingen regio, uur en frequentie, wijzigingsgeschiedenis, UTM-opbouw van de advertentie (`url_tags`). Bewust niet: beeld, tekst en link van advertenties; die komen pas als Team HÏ Grip erom vraagt. 60 tests geslaagd; alle zeven tools live getest op 27-11-2026. Live bevinding: Meta geeft `learning_stage_info` voor de huidige adsets niet terug, en de uitsplitsing `frequency_value` gaf een lege lijst.

## Waarom dit veilig is (ontwerp)
- **Programma kan niets wijzigen:** het doet alleen GET-verzoeken. Aanbevolen is een token met alleen `ads_read`; het programma accepteert ook een breder token (besluit Lars 03-11-2026), maar kan er niets mee wijzigen.
- **Alleen HTTP GET** naar graph.facebook.com; geen schrijf-, maak- of verwijdertool; er is geen manier om een vrij pad of URL mee te geven.
- **Vast advertentieaccount** (`META_AD_ACCOUNT_ID` in de configuratie van de koppeling); de agent kan geen ander account kiezen.
- **Token in de Windows-referentiekluis of de Mac-sleutelhanger** (naam `HIGRIP_META_ADS_TOKEN`), niet in een bestand, config, `.env` of omgevingsvariabele. Reden: Hermes geeft omgevingsvariabelen bewust niet door aan MCP-programma's, en een token in `config.yaml` kan de agent zelf lezen (en de agent kan in de vault schrijven). Het token staat in de header, nooit in een URL, log of antwoord.
- **Begrensd:** maximaal 100 rijen, 150 KB per antwoord, geen automatische herhaalpogingen, whitelist voor velden en uitsplitsingen, cursor en id's gecontroleerd.
- **Weigert onbekende rechten (fail closed).** Vóór de eerste aanroep vraagt de koppeling bij Meta welke rechten het token heeft. Zonder `ads_read` weigert hij. Toegestaan zijn `ads_read`, `public_profile`, `read_insights` en de brede rechten `ads_management`, `business_management`, `catalog_management`, `pages_manage_ads`, `pages_read_engagement` en `pages_show_list`. Elk ander recht (bv. `whatsapp_*`, `instagram_*`): de koppeling weigert en haalt niets op.
- **Bewust niet ondersteund:** de parameters `action_report_time` en `use_unified_attribution_setting` (documentatieconflict in Meta, zie [[2026-10-30-ads-agent-onderzoek]] §4).
- Aanroeplog (zonder token) via `META_MCP_LOG`, altijd buiten de vault. Staat het log toch naast het programma, dan houdt `.gitignore` het uit GitHub.

## Zo zet Lars het aan (stappen buiten de agent)
1. Meta Business Settings: beheerder van het advertentieaccount.
2. developers.facebook.com: app van het type Business, product Marketing API toevoegen.
3. Systeemgebruiker met alleen leesrechten op het advertentieaccount; token met alleen `ads_read` genereren.
4. Token opslaan in een eigen terminal (niet in de chat): `cmdkey /generic:HIGRIP_META_ADS_TOKEN /user:meta /pass:HIER_JE_TOKEN`, met het token zonder haakjes, spaties of aanhalingstekens.
5. Advertentieaccount-ID (`act_...`) doorgeven aan Denzel. Dat is geen geheim.

Daarna registreert Denzel de koppeling in het profiel `ads` (`hermes mcp add`), test hij met één dag aan gegevens en toetst de QA het resultaat.

## Klaarzetten
Deze koppeling kan niets maken of wijzigen en blijft alleen-lezen. Klaarzetten loopt via Meta's eigen koppeling: [[Ads Koppeling — Meta klaarzetten (officiële Ads MCP)]]. Regels: [[Agents Ads Agent]], kopje Klaarzetten.

## Bekend
- Meta geeft `learning_stage_info` voor de huidige adsets niet terug, en de uitsplitsing `frequency_value` gaf een lege lijst (27-11-2026).
- Meta voegt soms interesses samen (bv. KNVB, Nike Mercurial Vapor en Minivoetbal op 10-12-2026). De zoekfunctie toont ze nog; de officiële koppeling meldt het dan in `active_errors`.

> Map: [[09 Ads Agent — Index]]
