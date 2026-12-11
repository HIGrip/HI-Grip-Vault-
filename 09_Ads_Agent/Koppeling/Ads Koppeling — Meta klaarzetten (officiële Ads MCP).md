---
type: koppeling
bijgewerkt: 2026-12-11
status: in gebruik sinds 10-12-2026 (eerste klaarzetting teamorder-vraagtest); schakelaar 'status wijzigen' geblokkeerd en door de agent bevestigd
---

# Ads Koppeling — Meta klaarzetten (officiële Ads MCP)

Waarvoor: de Ads Agent zet campagnes, advertentiesets en advertenties klaar als **concept**, en wijzigt of verwijdert ze. Publiceren en aanzetten doet altijd een mens. De regels staan in [[Agents Ads Agent]] (besluit Timo 08-12-2026, kopje Klaarzetten). Lezen en interesses opzoeken gaan via [[Ads Koppeling — Meta alleen-lezen]].

## Twee koppelingen, elk een eigen taak
| Koppeling | Naam in Claude Code | Kan | Kan niet |
|---|---|---|---|
| Eigen leeskoppeling | `meta-ads` | Cijfers, instellingen, wijzigingsgeschiedenis en interesses opzoeken (`meta_interest_search`) | Iets maken of wijzigen |
| Meta's eigen koppeling | `meta-ads-officieel` | Concepten maken, wijzigen en verwijderen, beelden laden, voorbeelden tonen | Status wijzigen (geblokkeerd door Timo), interesses opzoeken, publiceren |

## Schakelaars (Business-instellingen > Integraties > Ads MCP-server > HÏ Grip ADS)
| Schakelaar | Stand |
|---|---|
| Campagnes, advertentiesets en advertenties maken | Toegestaan |
| Targeting en creative wijzigen | Toegestaan |
| Budget wijzigen of instellen | Toegestaan, geblokkeerd boven €50 |
| Status wijzigen (aan en uit) | **Geblokkeerd**: op 10-12-2026 bevestigd, Meta weigerde een statuswijziging met GUARDRAIL_BLOCKED |

Ingesteld door Timo op 08-12-2026. Het uitgavenplafond staat niet tussen de schakelaars. Gevolg van de blokkade: een concept heeft de schakelaars op aan, en de agent kan ze niet op uit zetten. Een concept gaat pas live als een mens op Publiceren klikt.

## Installatie per computer (iedereen zelf)
1. Terminal: `claude mcp add --scope user --transport http meta-ads-officieel https://mcp.facebook.com/ads`
2. Sluit Claude Code af (`/exit`) en start opnieuw; een koppeling die tijdens een sessie is toegevoegd, verschijnt pas na een herstart.
3. In Claude Code: `/mcp`, kies `meta-ads-officieel` en log in met je eigen Meta-account. Geef alleen toegang tot het account HÏ Grip ADS.
4. Controle: `claude mcp list` toont `meta-ads-officieel` als Connected.

Bewust op gebruikersniveau en niet in de vault (`.mcp.json`): zo krijgen geplande cloudroutines geen schrijftoegang tot het advertentieaccount. De leeskoppeling `meta-ads` installeer je met [[Ads Koppeling — Installatie (Hermes en Claude Code)]].

## Werkwijze
1. **Voorstel in de chat**, volledig: doelstelling, kooptype, budget (per set of campagne), looptijd, doelgroep en interesses, plaatsingen, biedstrategie, en per ad beeld, tekst, kop, knop en link. Pas na akkoord klaarzetten.
2. **Beelden** alleen uit de Drive-map `Content - HÏ Grip /Ads/Klaar voor Meta/2 Goedgekeurd` (statusmappen: LEESMIJ.txt in die map).
3. **Klaarzetten** als concept. Na elke stap teruglezen met `ads_get_ad_entities` en `object_state=draft`; `active_errors` moet leeg zijn.
4. **Iets wat live staat wijzigen** alleen na overleg met en akkoord van Timo.
5. **Publiceren** doet Timo in Ads Manager.
6. **Log:** elke schrijfactie met ID's in de bijbehorende notitie in `02_Dashboard/Ads/`.

## Wat werkt en wat niet (geleerd op 10-12-2026)
- **Eerst alle routes binnen de koppelingen proberen** voordat werk naar een mens gaat (Timo). Nooit nummers of instellingen gokken.
- **Beelden uploaden.** `ads_create_upload_url` is nog niet vrijgegeven voor HÏ Grip ADS. Werkende route: tijdelijk in Shopify Files (`stagedUploadsCreate`, upload, `fileCreate`), dan `ads_creative_upload_media` met de link van het origineel (`originalSource`, PNG), daarna `fileDelete` in Shopify. Niet de gewone Shopify-CDN-link: die maakt er JPEG van.
- **4:5 voor de feed en 9:16 voor stories en reels.** Niet via `ads_create_creative` met placement_customizations en dat ontwerp aan de ad koppelen: in een concept verdwijnen de beelden en toont Meta het sitelogo. Wel: `ads_update_entity` op de ad met een ontwerp in de ad zelf, met `object_story_spec` (pagina en Instagram-account) en `asset_feed_spec` met labels per beeld, `optimization_type: PLACEMENT` en `asset_customization_rules` (stories en reels naar 9:16, feed naar 4:5).
- **Teksten wijzigen:** het hele ontwerp opnieuw meesturen; een wijziging vervangt het complete ontwerp.
- **Interesses:** opzoeken met `meta_interest_search` in de leeskoppeling, daarna de nummers in de targeting zetten. Interesses in één groep tellen op: één interesse is genoeg om de ad te zien. Meta voegt soms interesses samen (KNVB, Nike Mercurial Vapor en Minivoetbal op 10-12-2026) en meldt dat in `active_errors`; dan weglaten of het voorgestelde alternatief kiezen.
- **Advantage+ doelgroep uit** kan alleen met een reden; bij een harde leeftijdsgrens kies je `ADVERTISER_REQUESTED_OFF`.
- **Controleren:** `ads_get_ad_preview` toont per plaatsing een voorbeeld. In het Facebook-feedvoorbeeld staat het beeldnummer in de pagina; Instagram- en story-voorbeelden laden het beeld pas in een browser met Meta-login. Dat laatste controleert een mens.
- **Voorbeeldlinks** uit `preview_url` bevatten `&amp;`; zet die om naar `&`, anders geeft de link "not found".

> Map: [[09 Ads Agent — Index]]
