---
type: overzicht
datum: 2026-11-24
eigenaar: Website Agent
status: concept, niets opgeslagen, geactiveerd of verstuurd in Shopify, Sendcloud of SendWILL
---

# Overzicht klantmails redesign

Briefing: [[_BRIEFING]]. Inventaris: [[INVENTARIS]]. Bron van dit overzicht: de 23 `rapport.md`-bestanden, `verlaten-checkout/toets.md` en de mechanische controle onderaan. Mails zijn niet gewijzigd. Live niet aangeraakt.

## Eerst: wat ontbreekt of openstaat

- **Volledig.** Alle 23 mappen hebben `A.html`, `B.html`, `C.html`, `rapport.md` en `screenshots/` (15 tot 30 per mail). Niets ontbreekt.
- **Verlaten-checkout hersteld na CORRIGEER (correctieronde 1, 24-11-2026), wacht op onafhankelijke hertoets.** Alle 7 punten uit `verlaten-checkout/toets.md` verwerkt: Afmelden in de footer van A/B/C (placeholder `hg_afmeld_url`, [CHECK] echte SendWILL-merge-tag of Shopify `unsubscribe_url`), SendWILL en dubbele verzending in het rapport, `subtotal_line_items`, ronde 3, B-kop zonder maat, prijs bij de held in C, CHECK 3 geschrapt. bouw/check, render, `test_links_darkmode.py` en `check.py`: 0 fouten.
- **check.py.** `py -3.12 _build/check.py */A.html */B.html */C.html` (24-11-2026): 69 bestanden, 0 FOUT, 0 LET OP, exitcode 0.

## De drie belangrijkste mails (Lars)

| Mail | A | B | C | Aanbeveling | Stand |
|---|---|---|---|---|---|
| [verlaten-checkout](verlaten-checkout/rapport.md) | 38 | 39 | 37 | B | hersteld na CORRIGEER, hertoets open; kanaal en afmeld-merge-tag onbevestigd |
| [nieuwsbrief-bedankt](nieuwsbrief-bedankt/rapport.md) | 37 | 37 | 37 | B (gelijke score; commitment) | klaar; systeem en merge-tags onbevestigd |
| [kortingscode-verloopt](kortingscode-verloopt/rapport.md) | 37 | 38 | 36 | B (één klik via `/discount/CODE`) | klaar; systeem, moment en merge-tags onbevestigd |

Alle drie lopen vermoedelijk via SendWILL. Bevestig dat, en zet bij overname de Shopify-melding Abandoned checkout uit, anders krijgt de klant twee herinneringen (besluit Team HÏ Grip).

## De 5 belangrijkste [CHECK]-punten voor een mens

1. **Verlaten-checkout: transactioneel of SendWILL?** Telt hij als transactionele Shopify-melding of als commerciële SendWILL-mail (dan is een afmeldlink verplicht en moet de Shopify-melding uit)? Zelfde vraag voor systeem en merge-tags van nieuwsbrief-bedankt en kortingscode-verloopt, plus AVG: dubbele opt-in en herinnering zonder marketingtoestemming.
2. **Sendcloud ja of nee, en welk systeem verstuurt?** Sendcloud-gebruik onbekend (verzendbevestiging, onderweg, bezorgd, bezorging-mislukt, retourlabel, retour-ontvangen). Geen Shopify-standaardmelding voor bezorging-mislukt, retour-ontvangen en contactformulier-bevestiging. Vervoerder moet out-for-delivery en delivered aan Shopify doorgeven, anders gaan onderweg en bezorgd nooit uit. Shopify-retourlabels werken alleen in VS/Canada.
3. **Klantaccountvariant.** higrip.nl/account stuurt door naar de nieuwe klantaccounts; dan verstuurt Shopify accountuitnodiging en wachtwoord-resetten niet, en account-bevestigd is onzeker.
4. **Bestaat het aanbod, en welke termijnen gelden?** Afhalen (afhaalklaar), cadeaubonnen (cadeaubon), betaaltermijnen (betaling-vereist), conceptorders (besteloverzicht), kortingscode bij aanmelding (nieuwsbrief-bedankt). Niet in Feiten: termijn terugbetaling op rekening (bestelling-geannuleerd, terugbetaling, retour-ontvangen), beoordeling retour, reactietermijn contactformulier, retourkosten en labelgeldigheid.
5. **Logo, contact en variabelen.** Logo op de Shopify-CDN geeft 404 (alle 23 mails): bestand uit `orderbevestiging/assets/` uploaden en de URL in `_build/basis.py` (`LOGO`) zetten. `info@higrip.nl` en Instagram staan niet in Feiten. In de Shopify-editor bevestigen: `{{ url }}`, `payment_schedule`/`payment_terms`, `custom_message`, `transactions` bij deelrefund, `cancel_reason`/`financial_status`, `return.requested_at`, `carrier_name`, `tracking_number`.

## Per mail

Eindscore = laatste ronde uit het rapport (max 40). Geen enkele versie is na 3 rondes gestopt. Shots = aantal screenshots (390 en 800 px).

| Mail | Trigger | Systeem | Aanbeveling | A | B | C | Shots | Open [CHECK]-punten |
|---|---|---|---|---|---|---|---|---|
| [orderbevestiging](orderbevestiging/rapport.md) | Klant rondt checkout af | Shopify Order confirmation | B | 37 | 38 | 36 | 24 | logo, contact, afhalen/lokaal, titel packkorting, btw incl. |
| [besteloverzicht](besteloverzicht/rapport.md) | Medewerker stuurt conceptorder als factuur | Shopify Draft order invoice | B | 37 | 38 | 37 | 18 | logo, contact, `custom_message`, btw-regel zakelijk, gebruik conceptorders |
| [verzendbevestiging](verzendbevestiging/rapport.md) | Bestelling (deels) gefulfild | Shopify Shipping confirmation (Sendcloud-variant niet gebouwd) | B | 37 | 38 | 36 | 30 | Sendcloud-gebruik, logo, contact |
| [verzendupdate](verzendupdate/rapport.md) | Trackinginfo wijzigt | Shopify Shipping update | B | 35 | 38 | 37 | 30 | logo, contact |
| [onderweg](onderweg/rapport.md) | Vervoerder meldt out for delivery | Shopify Out for delivery | B | 36 | 38 | 37 | 30 | vervoerder-statussen naar Shopify, Sendcloud-gebruik |
| [bezorgd](bezorgd/rapport.md) | Vervoerder meldt bezorgd | Shopify Delivered | B | 36 | 37 | 35 | 30 | vervoerder-statussen naar Shopify |
| [bezorging-mislukt](bezorging-mislukt/rapport.md) | Vervoerder meldt mislukte poging | Geen Shopify-standaard; Sendcloud/app? | B | 37 | 39 | 36 | 18 | verzendsysteem, werkwijze en bewaartermijn vervoerder, Sendcloud-placeholders, logo, contact |
| [afhaalklaar](afhaalklaar/rapport.md) | Order klaar voor afhalen | Shopify Ready for local pickup | B (zodra afhalen bestaat) | 36 | 37 | 36 | 18 | biedt HÏ Grip afhalen aan, adres/tijden/bewaartermijn, afhaaladres-variabele, logo, contact; Feiten blijft 3 na 1 ronde |
| [bestelling-geannuleerd](bestelling-geannuleerd/rapport.md) | Order geannuleerd | Shopify Order canceled | B | 37 | 38 | 35 | 24 | terugbetaaltermijn, tak betaald zonder refund, `cancel_reason`/`financial_status`, logo, contact |
| [terugbetaling](terugbetaling/rapport.md) | Terugbetaling verwerkt | Shopify Order refund | B | 37 | 38 | 36 | 24 | terugbetaaltermijn, `transactions` bij deelrefund, logo, contact |
| [retour-aangevraagd](retour-aangevraagd/rapport.md) | Klant vraagt retour aan | Shopify Return request received | B | 37 | 38 | 35 | 18 | naam melding (self-serve returns aan?), `return.requested_at`, beoordelingstermijn, logo, contact |
| [retourlabel](retourlabel/rapport.md) | Retour goedgekeurd met label | Shopify Return request approved | B | 37 | 38 | 35 | 18 | label alleen VS/CA: wie uploadt, retourkosten en geldigheid, `carrier_name`/`tracking_number`, logo, contact |
| [retour-ontvangen](retour-ontvangen/rapport.md) | Retourpakket binnen | Geen Shopify-standaard; Sendcloud/MyParcel/Flow? | B | 37 | 38 | 35 | 18 | verzendsysteem en variabelen, terugbetaaltermijn, logo, contact |
| [verlaten-checkout](verlaten-checkout/rapport.md) | Klant verlaat checkout met e-mail ingevuld | Shopify Abandoned checkout of SendWILL? | B | 38 | 39 | 37 | 24 | hersteld na CORRIGEER, hertoets open; afmeld-merge-tag (`hg_afmeld_url` placeholder), `{{ url }}` en `subtotal_line_items` in editor, kanaal en dubbele verzending, logo, contact |
| [betaling-vereist](betaling-vereist/rapport.md) | Order met openstaande betaling | Shopify Payment reminder | B | 37 | 38 | 37 | 18 | gebruik betaaltermijnen, `payment_schedule` vs `payment_terms`, betalen via `order_status_url`, logo, contact |
| [betaling-mislukt](betaling-mislukt/rapport.md) | Betaling mislukt | Shopify Payment error | B | 37 | 38 | 37 | 18 | "niets afgeschreven" voor alle betaalmethodes, betalen via `order_status_url`, wanneer verstuurd, logo, contact |
| [cadeaubon](cadeaubon/rapport.md) | Cadeaubon uitgegeven of gekocht | Shopify Gift card created | B (C bij cadeau-gebruik) | 37 | 38 | 37 | 30 | verkoopt HÏ Grip cadeaubonnen, naam checkoutveld, Apple Wallet, ontvanger bij cadeau, logo, contact |
| [accountuitnodiging](accountuitnodiging/rapport.md) | Medewerker nodigt klant uit | Shopify Customer account invite | B | 37 | 38 | 36 | 18 | accountvariant, tekst Decline-knop, logo, contact |
| [account-bevestigd](account-bevestigd/rapport.md) | Klant activeert account | Shopify Customer account welcome | B | 37 | 38 | 34 | 18 | accountvariant, `/account` niet ingelogd bekeken, logo, contact |
| [wachtwoord-resetten](wachtwoord-resetten/rapport.md) | Klant vraagt nieuw wachtwoord | Shopify Customer account password reset | B | 37 | 38 | 37 | 18 | accountvariant, geldigheid resetlink, logo, contact |
| [contactformulier-bevestiging](contactformulier-bevestiging/rapport.md) | Klant verstuurt contactformulier | Geen Shopify-standaard; Flow/Forms/app/autoreply? | B | 37 | 38 | 35 | 15 | verzendsysteem (app vraagt akkoord Lars en Timo), reactietermijn, contact, logo |
| [nieuwsbrief-bedankt](nieuwsbrief-bedankt/rapport.md) | Klant meldt zich aan voor nieuwsbrief | Vermoedelijk SendWILL | B | 37 | 37 | 37 | 24 | code bij aanmelding, systeem en merge-tags, dubbele opt-in, logo, contact |
| [kortingscode-verloopt](kortingscode-verloopt/rapport.md) | Ongebruikte code nadert einddatum | Vermoedelijk SendWILL | B | 37 | 38 | 36 | 24 | systeem, moment en merge-tags, alleen bij ongebruikte geldige code, `/discount/CODE` testen, AVG, logo, contact |

Alle 23 rapporten bevelen B aan. Bij nieuwsbrief-bedankt is dat bij een gelijke score (37/37/37).

## Afwijkingen ten opzichte van de briefing

- De kaart noemt 21 mails en 63 HTML-bestanden; INVENTARIS.md telt er 23 (nieuwsbrief-bedankt en kortingscode-verloopt zijn scope-uitbreiding van Lars, 24-11-2026). Gecontroleerd zijn er dus 69.
- Sendcloud-versies: de briefing vraagt een Sendcloud-versie op gedocumenteerde placeholders; verzendbevestiging en onderweg melden dat die niet gebouwd is. Niet zelf bijgebouwd.
- Verzendbevestiging, verzendupdate, onderweg en bezorgd hebben geen eigen sectie "[CHECK]-punten"; hun CHECK-punten staan verspreid in het rapport.
- Een deel van de mails is gebouwd door een dubbele fase 2-kaartenset (bezorging-mislukt, afhaalklaar, bestelling-geannuleerd, terugbetaling, retourlabel, retour-ontvangen, cadeaubon). Dit overzicht volgt het rapport dat nu in de map staat.
- Alleen verlaten-checkout kreeg een onafhankelijke toets. De andere toetsen zijn door hetzelfde profiel gedaan; Website-QA bestaat nog niet.
- Niet getest door wie dan ook: Gmail, Outlook, Apple Mail en render in Shopify of SendWILL zelf.

## Mechanische controle (24-11-2026)

**Mappen.** Alle 23 mails uit INVENTARIS.md hebben een map met `A.html`, `B.html`, `C.html`, `rapport.md` en `screenshots/`. Niets ontbreekt.

**Checkscript.** `py -3.12 _build/check.py */A.html */B.html */C.html` over 69 bronbestanden (met Liquid, niet de renders). Exitcode 0. Per bestand: aantal FOUT (tussen haakjes aantal LET OP).

| Mail | A | B | C |
|---|---|---|---|
| account-bevestigd | 0 (0) | 0 (0) | 0 (0) |
| accountuitnodiging | 0 (0) | 0 (0) | 0 (0) |
| afhaalklaar | 0 (0) | 0 (0) | 0 (0) |
| bestelling-geannuleerd | 0 (0) | 0 (0) | 0 (0) |
| besteloverzicht | 0 (0) | 0 (0) | 0 (0) |
| betaling-mislukt | 0 (0) | 0 (0) | 0 (0) |
| betaling-vereist | 0 (0) | 0 (0) | 0 (0) |
| bezorgd | 0 (0) | 0 (0) | 0 (0) |
| bezorging-mislukt | 0 (0) | 0 (0) | 0 (0) |
| cadeaubon | 0 (0) | 0 (0) | 0 (0) |
| contactformulier-bevestiging | 0 (0) | 0 (0) | 0 (0) |
| kortingscode-verloopt | 0 (0) | 0 (0) | 0 (0) |
| nieuwsbrief-bedankt | 0 (0) | 0 (0) | 0 (0) |
| onderweg | 0 (0) | 0 (0) | 0 (0) |
| orderbevestiging | 0 (0) | 0 (0) | 0 (0) |
| retour-aangevraagd | 0 (0) | 0 (0) | 0 (0) |
| retour-ontvangen | 0 (0) | 0 (0) | 0 (0) |
| retourlabel | 0 (0) | 0 (0) | 0 (0) |
| terugbetaling | 0 (0) | 0 (0) | 0 (0) |
| verlaten-checkout | 0 (0) | 0 (0) | 0 (0) |
| verzendbevestiging | 0 (0) | 0 (0) | 0 (0) |
| verzendupdate | 0 (0) | 0 (0) | 0 (0) |
| wachtwoord-resetten | 0 (0) | 0 (0) | 0 (0) |

Totaal: 69 bestanden, 0 fouten, 0 waarschuwingen. Het script toetst tags, attributen, verboden tekens en woorden, volt-gebruik, onderwerp- en preheaderlengte en externe domeinen. Inhoudelijke fouten zoals de ontbrekende afmeldlink in verlaten-checkout ziet het niet, en het vervangt geen clienttest.

> Map: [[06 Website Agent — Index]]
