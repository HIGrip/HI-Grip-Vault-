---
type: koppeling
bijgewerkt: 2026-12-01
status: gebouwd en getest (49 tests geslaagd, nagebootste Meta-server); live `meta_account_info` via Claude Code geeft op 06-11-2026 echte accountdata; overige vijf tools en Hermes live nog niet getest; geen token in de vault
---

# Ads Koppeling — Installatie (Hermes en Claude Code)

Dezelfde alleen-lezen Meta-koppeling draait in Hermes (profiel `ads`) en in Claude Code. Beschrijving, ontwerp en veiligheid: [[Ads Koppeling — Meta alleen-lezen]]. Dit is de installatiegids. In deze notitie staan geen tokens en geen paden van een specifieke computer.

## Bestanden (in de vault)
- `09_Ads_Agent/Koppeling/meta_ads_readonly_mcp.py`: het programma (alleen Python-standaardbibliotheek, alleen HTTP GET naar Meta).
- `09_Ads_Agent/Koppeling/test_meta_ads_readonly_mcp.py`: 60 tests met een nagebootste Meta-server (`python -m unittest test_meta_ads_readonly_mcp` in die map; verwijder daarna `__pycache__` en het logbestand).

## Vaste waarden (gelijk voor iedereen)
- Advertentieaccount: `act_581294088143656` (omgevingsvariabele `META_AD_ACCOUNT_ID`; het voorvoegsel `act_` wordt zo nodig aangevuld). Geen ander account kiesbaar.
- Token: Windows-referentiekluis, doel `HIGRIP_META_ADS_TOKEN`. Nooit in een bestand, `.env`, config of de chat.
- Tools: `meta_account_info`, `meta_campaigns`, `meta_adsets`, `meta_ads`, `meta_insights`, `meta_activities`, `meta_pixels`. Na een update van het programma: Claude Code of Hermes herstarten.

## Token zetten (elke gebruiker zelf, in een eigen terminal)
Een beheerder maakt in Meta Business Settings een token voor de systeemgebruiker met alleen leesrechten (`ads_read`). Daarna, in de eigen terminal van die gebruiker:
`cmdkey /generic:HIGRIP_META_ADS_TOKEN /user:meta /pass:HIER_JE_TOKEN`
Vervang `HIER_JE_TOKEN` door het token, zonder haakjes, spaties of aanhalingstekens. Een Meta-token begint met `EAA`.
Controle zonder de waarde te tonen: `cmdkey /list` en zoek op `HIGRIP_META`. Dit toont alleen dat de regel bestaat, niet of de inhoud klopt. Doe daarom daarna de test met `meta_account_info`.

## macOS (Claude Code; ingesteld en getest 01-12-2026, goedkeuring Lars open)
Het programma leest de Windows-kluis alleen op Windows. Op een Mac staat het token in de sleutelhanger, en een kleine shell-regel geeft het bij elke start door aan het programma via de omgeving van dat ene proces. Het programma zelf is niet aangepast.
1. Token in de sleutelhanger, in een eigen terminal: `security add-generic-password -a meta -s HIGRIP_META_ADS_TOKEN -w` en het token plakken bij de vraag (twee keer; je ziet niets, dat is normaal). Lukt plakken daar niet: Sleutelhangertoegang, Archief, Nieuw wachtwoordonderdeel, naam `HIGRIP_META_ADS_TOKEN`, account `meta`.
2. Registreren (gebruikersscope; in de desktop-app staat `claude` niet altijd in het pad, gebruik dan de meegeleverde versie):
```
claude mcp add --scope user meta-ads -e META_AD_ACCOUNT_ID=act_581294088143656 -e META_MCP_LOG=<logbestand buiten de vault> -- /bin/sh -c 'META_ADS_TOKEN="$(security find-generic-password -s HIGRIP_META_ADS_TOKEN -w 2>/dev/null)" exec /usr/bin/python3 "<vault>/09_Ads_Agent/Koppeling/meta_ads_readonly_mcp.py"'
```
3. Controle zonder de waarde te tonen: `security find-generic-password -s HIGRIP_META_ADS_TOKEN` (zonder `-w`), daarna de test met `meta_account_info`. Werkt met de standaard-Python 3.9 van macOS.

Verschil met Windows: op Windows leest het programma de kluis zelf; op de Mac staat het token zolang de koppeling draait in de omgeving van dat proces. Andere programma's onder dezelfde Mac-gebruiker kunnen het daar in theorie uitlezen, net zoals ze de sleutelhanger met `security` kunnen bevragen. Het token heeft alleen leesrechten. Strenger alternatief (nog niet gebouwd): het programma de sleutelhanger zelf laten lezen, net als de Windows-kluis; dat is een programmawijziging met nieuwe tests en QA.

## Zo verwijzen Hermes en Claude Code naar het programma
Het programma draait rechtstreeks uit de vault (`<vault>/09_Ads_Agent/Koppeling/meta_ads_readonly_mcp.py`, waarbij `<vault>` de plek is waar de vault op die computer staat). Er is dus één bron van waarheid en geen losse kopie. Alleen de eigen configuratie van elke computer (buiten de vault) bevat het volledige pad. Zet altijd `META_MCP_LOG` op een logbestand buiten de vault, anders schrijft het programma het log naast zichzelf in de vault.

Hermes (profiel `ads`), sectie `mcp_servers` in de configuratie van dat profiel:
```
mcp_servers:
  meta-ads:
    command: <python op deze computer>
    args:
      - <vault>/09_Ads_Agent/Koppeling/meta_ads_readonly_mcp.py
    env:
      META_AD_ACCOUNT_ID: '581294088143656'
      META_MCP_LOG: <logbestand buiten de vault>
    enabled: true
```

Claude Code (gebruikersscope):
```
claude mcp add --scope user meta-ads -e META_AD_ACCOUNT_ID=act_581294088143656 -e META_MCP_LOG=<logbestand buiten de vault> -- <python> <vault>/09_Ads_Agent/Koppeling/meta_ads_readonly_mcp.py
```
Controle: `claude mcp list` toont `meta-ads` als Connected. Zet nooit het token in deze configuratie.

## Agent en command in Claude Code
Kant-en-klare bestanden staan in de vault (`09_Ads_Agent/Koppeling/Claude Code/`: agentbestand en commandbestand, als .txt zodat ze niet als vaultnotitie meetellen). Kopieer ze zonder wijziging naar de Claude Code-gebruikersmap (`agents/ads-agent.md` en `commands/ads-agent.md`). Een collega die alles door Claude laat doen gebruikt [[Ads Koppeling — Installatieprompt voor collega]].

- Agent `ads-agent` (bestand `ads-agent.md` in de map `agents` van de Claude Code-gebruikersmap): alleen Read/Grep/Glob, vault lezen en de zeven `meta-ads`-tools. Geen Bash, Write of Edit. Leest bij de start `01_Agent_Infrastructuur/Ads Agent/Agents Ads Agent.md` en `09_Ads_Agent/Profiel/Ads Profiel — SOUL.md`.
- Command `/ads-agent <opdracht>` (bestand `ads-agent.md` in de map `commands`): start de agent als sub-agent met een zelfstandige briefing.

## Bekend
- Rechten die het programma accepteert: `ads_read`, `public_profile`, `read_insights`, plus brede rechten (`ads_management`, `business_management`, `catalog_management`, `pages_manage_ads`, `pages_read_engagement`, `pages_show_list`). Onbekende extra rechten: het programma weigert (fail closed). Het kan hoe dan ook niets wijzigen. Aanbevolen: token met alleen `ads_read`.
- Foutmelding "Invalid OAuth access token - Cannot parse access token (code 190)": de opgeslagen waarde is onleesbaar voor Meta. Op 06-11-2026 was de oorzaak dat de haakjes `<` en `>` uit het oude voorbeeld mee waren opgeslagen. Sla het token opnieuw op volgens "Token zetten"; dit hoeft niet bij Meta opgelost te worden.
- Foutmelding "API access blocked (code 200)": Meta-kant (app niet Live of zonder Marketing API, of token zonder toegang tot dit account). Geen installatiefout.
- Documentatieconflict over de parameters `action_report_time` en `use_unified_attribution_setting`: bewust niet ondersteund, zie [[2026-10-30-ads-agent-onderzoek]].

> Map: [[09 Ads Agent — Index]]
