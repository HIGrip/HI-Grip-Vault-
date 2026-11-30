---
type: inventaris
datum: 2026-11-24
eigenaar: Website Agent
status: concept, niets opgeslagen of geactiveerd in Shopify of Sendcloud
---

# Inventaris automatische klantmails HÏ Grip

Briefing: [[_BRIEFING]]. Bouwbasis: `_build/README.md`. Per mail komt een map `<mailnaam>/` met `A.html`, `B.html`, `C.html`, `rapport.md`.

## Afbakening (Lars, 24-11-2026)
Alleen automatische transactionele klantmails: één klant, één gebeurtenis, automatisch verstuurd. NIET in scope: early access, Performance Days, nieuwsbrief en alle andere campagne- of mailingmails. Die staan niet in deze inventaris en krijgen geen map.
- [CHECK] `verlaten-checkout`: Shopify verstuurt deze automatisch per klant (klantmelding Abandoned checkout), maar hij heeft een commercieel doel. Staat op de lijst van de kaart en is daarom opgenomen; bevestig of hij als transactioneel telt. Zo niet: fase 2 slaat hem over.
- Twijfelgevallen die bewust NIET zijn opgenomen: Shopify Email-automatiseringen (welkomstserie, winback, productherinneringen), marketing-toestemmingsmail (Customer marketing confirmation). Reden: marketing, geen transactie.

## Bronnen voor variabelen
| Code | Bron |
|---|---|
| V | https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables (Notifications variables reference: Order, Draft order, Line item, Refunds, Fulfillment, Delivery, Discount properties) |
| T | https://help.shopify.com/en/manual/fulfillment/setup/notifications/types (lijst klantmeldingen) |
| C | https://help.shopify.com/en/manual/fulfillment/setup/notifications/customer-notifications (Shipping updated: Out for delivery, Delivered) |
| L | https://shopify.dev/docs/api/liquid/objects (objecten `transaction`, `gift_card`, `customer`) |
| S | https://support.sendcloud.com/hc/en-us/articles/360024841232-Send-branded-Tracking-emails-to-your-customers |

## Algemene [CHECK]-punten
- [CHECK] Of HÏ Grip Sendcloud gebruikt staat niet in de vault. Sendcloud-versies worden gebouwd op gedocumenteerde Sendcloud-placeholders; de Shopify-tegenhanger staat per mail in de tabel.
- [CHECK] Sendcloud-placeholders (`shipment_number`, `carrier`, `tracking_number`, `track_url`, `order_number`, `customer_name`) zijn gelezen uit bron S; exacte schrijfwijze bevestigen in de Sendcloud-editor vóór gebruik.
- [CHECK] Klantaccounts: bij de nieuwe Shopify-klantaccounts (inloggen met code) worden accountuitnodiging en wachtwoord resetten niet verstuurd. Welke accountvariant higrip.nl gebruikt staat niet in de vault.
- [CHECK] Exacte Nederlandse namen in Shopify-admin (Instellingen > Meldingen > Klantmeldingen) zijn niet in de admin gecontroleerd; hieronder staan de Engelse namen uit bron T/C.
- Variabelen in kolom 5 zijn het startpunt voor fase 2. Een variabele die in fase 2 niet in V/L/S terug te vinden is: [CHECK], niet gokken.

## Tabel
| # | Naam (map) | Systeem | Trigger | Doel in één zin | Beschikbare variabelen (bron) |
|---|---|---|---|---|---|
| 1 | Orderbevestiging (`orderbevestiging`) | Shopify-klantmelding: Order confirmation | Klant rondt checkout af | Zekerheid geven dat de bestelling binnen is en wat er nu gebeurt. | `name`, `created_at`, `order_status_url`, `subtotal_line_items` (+ `title`, `variant.title`, `quantity`, `image`, `original_line_price`, `final_line_price`, `groups`, `discount_allocations`), `discount_applications`, `subtotal_price`, `total_price`, `tax_price`, `shipping_method.title`, `shipping_address`, `billing_address`, `delivery_agreements.delivery_method_type`, `item_count`, `transactions` (V, L). Uitgewerkt, zie `orderbevestiging/rapport.md`. |
| 2 | Besteloverzicht / concept-order (`besteloverzicht`) | Shopify-klantmelding: Draft order invoice | Medewerker stuurt een conceptorder als factuur | Klant kan een voor hem klaargezette bestelling in één klik afrekenen. | Draft order properties (V): `invoice_url`, `line_items`, `subtotal_price`, `total_price`, `shipping_price`, `custom_message` [CHECK: `custom_message` niet in V gevonden]. [CHECK] Of "besteloverzicht" deze Draft order invoice bedoelt. |
| 3 | Verzendbevestiging (`verzendbevestiging`) | Shopify: Shipping confirmation. Alternatief Sendcloud tracking-mail [CHECK] | Bestelling (deels) gefulfild | Melden dat het pakket de deur uit is en waar je het volgt. | `fulfillment.tracking_company`, `fulfillment.tracking_numbers`, `fulfillment.tracking_urls`, `fulfillment.fulfillment_line_items`, `fulfillment.item_count`, `order_status_url`, `name` (V). Sendcloud: `tracking_number`, `track_url`, `carrier` (S). |
| 4 | Verzendupdate (`verzendupdate`) | Shopify: Shipping update | Trackinginfo van een gefulfilde order wijzigt | Nieuwe trackinggegevens doorgeven zonder dat het als nieuwe zending voelt. | Zelfde fulfillment-variabelen als 3 (V). |
| 5 | Onderweg (`onderweg`) | Shopify: Out for delivery (C). Sendcloud tracking-status [CHECK] | Vervoerder meldt "out for delivery" | Klant weet dat het pakket vandaag komt. | Fulfillment-variabelen (V), `fulfillment.estimated_delivery_at` (V). Niet voor lokale levering (C). |
| 6 | Bezorgd (`bezorgd`) | Shopify: Delivered (C) | Vervoerder meldt bezorgd | Bevestigen dat het pakket er is; hulp als het er niet is. | Fulfillment-variabelen (V), `order_status_url`. |
| 7 | Bezorging mislukt (`bezorging-mislukt`) | Geen standaard Shopify-mail voor pakketverzending. Dichtstbij: Shopify Local order missed delivery (alleen lokale levering) of Sendcloud tracking-status [CHECK] | Vervoerder meldt mislukte bezorgpoging | Geruststellen en precies zeggen wat de klant nu moet doen. | [CHECK] Sendcloud-statusvariabelen (S); Shopify-order status page kent "Attempted delivery" maar geen klantmail daarvoor. |
| 8 | Afhaalklaar (`afhaalklaar`) | Shopify: Ready for local pickup | Medewerker markeert order klaar voor afhalen | Klant weet waar en wanneer hij kan ophalen. | `name`, `line_items`, `shipping_method.title`, `delivery_agreements` (V). [CHECK] Of HÏ Grip afhalen aanbiedt (staat niet in Feiten). |
| 9 | Bestelling geannuleerd (`bestelling-geannuleerd`) | Shopify: Order canceled | Order geannuleerd | Duidelijk zeggen dat de order vervalt en wat er met het geld gebeurt. Geen promo. | `name`, `cancelled_at`, `cancel_reason`, `line_items`, `total_price`, `refunds` (V). |
| 10 | Terugbetaling (`terugbetaling`) | Shopify: Order refund | Terugbetaling verwerkt | Zeggen welk bedrag terugkomt en wanneer het zichtbaar is. Geen promo. | `refunds`, `refund_line_items` (Refunds properties, V), `transactions` (L). [CHECK] Termijn op rekening staat niet in Feiten. |
| 11 | Retour aangevraagd (`retour-aangevraagd`) | Shopify: Return request confirmation [CHECK naam]. Alternatief Sendcloud retourportaal [CHECK] | Klant vraagt retour aan | Bevestigen dat de aanvraag binnen is en wat de volgende stap is. | Return-variabelen [CHECK]: staan niet in de secties van V; bevestigen in de Shopify-editor. Feit: 30 dagen retour (Feiten, Verzending en retour). |
| 12 | Retourlabel (`retourlabel`) | Shopify: Return label / return created [CHECK naam]. Alternatief Sendcloud retourlabel [CHECK] | Retour goedgekeurd met label | Klant kan het label direct printen of tonen. | [CHECK] label-URL-variabele niet gevonden in V. |
| 13 | Retour ontvangen (`retour-ontvangen`) | Geen standaard Shopify-mail gevonden in T [CHECK]. Dichtstbij: Sendcloud retourstatus [CHECK] of direct de Order refund-mail | Retourpakket binnen | Laten weten dat het pakket er is en wanneer het geld komt. | [CHECK] |
| 14 | Verlaten checkout (`verlaten-checkout`) | Shopify: Abandoned checkout | Klant verlaat checkout met e-mail ingevuld | De klant terughalen naar zijn mandje zonder druk of nepdeadline. | `line_items`, `subtotal_price`, `total_price` (V); [CHECK] checkout-URL-variabele (`url`) bevestigen in de editor. |
| 15 | Betaling vereist (`betaling-vereist`) | Shopify: Payment reminder / Payment due (betaaltermijnen) [CHECK] | Order met openstaande betaling | Klant betaalt alsnog, met één duidelijke knop. | Payment schedule properties, Payment status properties, `payment_terms` (V). [CHECK] Of HÏ Grip betaaltermijnen gebruikt (B2B?). |
| 16 | Betaling mislukt (`betaling-mislukt`) | Shopify: Payment error [CHECK naam] | Betaling van een order mislukt | Uitleggen dat er niets is afgeschreven en hoe het opnieuw kan. | Order properties (V), `transactions.status` (L). [CHECK] |
| 17 | Cadeaubon (`cadeaubon`) | Shopify: Gift card created | Cadeaubon uitgegeven of gekocht | Code en saldo direct bruikbaar maken. | `gift_card.code`, `gift_card.balance`, `gift_card.expires_on`, `gift_card.url` (L, object gift_card) [CHECK: niet in V]. [CHECK] Of HÏ Grip cadeaubonnen verkoopt. |
| 18 | Accountuitnodiging (`accountuitnodiging`) | Shopify: Customer account invite | Medewerker nodigt klant uit | Klant activeert zijn account met één knop. | `customer.first_name`, `customer.account_activation_url` (L) [CHECK: niet in V; alleen klassieke accounts]. |
| 19 | Account bevestigd (`account-bevestigd`) | Shopify: Customer account welcome | Klant activeert account | Welkom heten en laten zien wat het account oplevert. | `customer.first_name`, `shop.url` (L/V). |
| 20 | Wachtwoord resetten (`wachtwoord-resetten`) | Shopify: Customer account password reset | Klant vraagt nieuw wachtwoord | Klant zet in één klik een nieuw wachtwoord; geen promo. | `customer.reset_password_url` (L) [CHECK: niet in V; alleen klassieke accounts]. |
| 21 | Contactformulier-bevestiging (`contactformulier-bevestiging`) | Geen standaardmail: Shopify stuurt het contactformulier alleen naar de winkel. Dichtstbij: Shopify Flow of een app [CHECK; geen app installeren zonder akkoord] | Klant verstuurt contactformulier | Bevestigen dat het bericht binnen is en wanneer er antwoord komt. | [CHECK] Geen Shopify-notificatievariabelen. Reactietermijn staat niet in Feiten. |
| 22 | Nieuwsbrief-bedankt (`nieuwsbrief-bedankt`) | Automatiseringsmail, scope-uitbreiding Lars 24-11-2026. [CHECK] vermoedelijk SendWILL | Klant meldt zich aan voor de nieuwsbrief | Welkom, ritme elke drie weken, code alleen als die bij aanmelding hoort. | Placeholders `hg_voornaam`, `hg_kortingscode`, `hg_korting_waarde`, `hg_code_einddatum`, `hg_afmeld_url` [CHECK: echte merge-tags; bestaat een aanmeldcode]. |
| 23 | Kortingscode verloopt (`kortingscode-verloopt`) | Automatiseringsmail, scope-uitbreiding Lars 24-11-2026. [CHECK] vermoedelijk SendWILL | Ongebruikte kortingscode nadert de echte einddatum | Eerlijke herinnering zonder nepschaarste; één klik past de code toe. | Placeholders `hg_voornaam`, `hg_kortingscode`, `hg_korting_waarde`, `hg_einddatum`, `hg_afmeld_url` [CHECK: echte merge-tags, verzendmoment]. FINAL V3: `hg_einddatum_iso` (einddatum als datum-tijd, Europe/Amsterdam) voedt de tekst én de timer `https://[CHECK: timer-subdomein]/?tot=` uit `_timer-worker/` (26-11-2026, nog niet gedeployd) [CHECK: echte merge-tag]. |

## Feiten die elke mail mag gebruiken
Alleen uit `00_Brand_Core/Feiten & Actuele Staat.md`:
- Verzendkosten €4,50, buiten Nederland €5,00, gratis vanaf €35, binnen 1 werkdag verzonden, 30 dagen retour (sectie "Verzending en retour").
- Domein https://www.higrip.nl (sectie "Webshop").
- Prijzen 2.0: 1-pack €17,95, 3-pack €44,95, 5-pack €69,95 (sectie "Producten en prijzen"); alleen gebruikt in verzonnen testdata.
- [CHECK] Contactadres info@higrip.nl en Instagram `@higrip.nl` staan niet in het feitenbestand; ze komen uit de goedgekeurde referentie-orderbevestiging.

> Map: [[06 Website Agent — Index]]
