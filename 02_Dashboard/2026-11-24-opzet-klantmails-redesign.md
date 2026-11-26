---
id: 2026-11-24-opzet-klantmails-redesign
titel: "Opzet: alle automatische klantmails herontwerpen (A/B/C + dronken-oma-test)"
kerntitel: "21 klantmails in drie versies, getoetst, als bestanden klaar voor een mens"
datum: 2026-11-24
bron: los
routine: ""
categorie: CRO
status: in-uitvoering
prioriteit: P2
samenvatting: "Website Agent (op Opus, akkoord Lars 24-11-2026) bouwt per automatische klantmail drie versies in de stijl van de verbeterde orderbevestiging en toetst ze met de dronken-oma-test. Niets gaat in Shopify of Sendcloud; Denzel laat daarna onafhankelijke QA draaien."
gerelateerd: []
vervangt: []
bronbestand: ""
deadline: ""
---

# Opzet: automatische klantmails herontwerpen

> Map: [[Waar staat wat]]

## Wat is af
Map `06_Website_Agent/E-mail Marketing/emails/` met `INVENTARIS.md`, `OVERZICHT.md` (top 5 [CHECK] bovenaan) en per mail een submap met `A.html`, `B.html`, `C.html` en `rapport.md` (trigger, doel, scoretabel 8 x A/B/C per ronde, aanbeveling, [CHECK]-punten). Elke HTML is plakbaar in Shopify-meldingen of Sendcloud, maar niets is ergens opgeslagen of verstuurd. Lars hoeft alleen nog te kiezen en de [CHECK]-punten in te vullen.

**Buiten scope (Lars, 24-11-2026):** early access, Performance Days en alle mails die onder campagne/mailing vallen. Alleen automatische klantmails.

**Testregel en meldregel (Lars, 24-11-2026):** Denzel voert zelf de tests uit (check.py, render 390 px en desktop, links/CTA, variabelen, dark-mode, dronken-oma-test) en meldt pas aan Lars als hij vindt dat alles echt af is. Geen tussenmeldingen per fase; wel direct melden bij een blokkade of besluit voor Lars.

## Succescriteria
1. Inventaris dekt minimaal de 21 genoemde mails, met alleen gedocumenteerde variabelen (twijfel = [CHECK]).
2. Elke mail: drie echt verschillende versies (A veilig, B één benoemd principe, C andere structuur), onderwerp max 50 en preheader max 90 tekens.
3. Familie van de referentie: #0A0A0A, kaarten #1A1A1A, volt #CCFF00 alleen als accent, Poppins/Arial, witte pill-CTA met chevron + VML, dark-mode-klassen, footer. De `bgcolor= + VOLT + r`-fout uit de referentie zit nergens in.
4. Geen feit buiten `00_Brand_Core/Feiten & Actuele Staat.md`; geen promo in annulering, terugbetaling of wachtwoordmail.
5. Dronken-oma-test per versie gescoord, max 3 rondes, eindscore per versie in OVERZICHT.md.
6. Onafhankelijke QA (Denzel, read-only) heeft een steekproef met renders op 390 px en desktop getoetst.

## Fasen
| Fase | Maker | Resultaat | Stop als |
|---|---|---|---|
| 1 | Website (Opus) | INVENTARIS.md, gedeelde bouwbasis `_build/`, mail orderbevestiging compleet | feitenbestand/referentie onvindbaar, of loop vangt de VOLT-fout niet |
| 2a-d | Website (Opus), 4 kaarten | overige 20 mails in vier groepen | variabele niet gedocumenteerd: [CHECK], niet gokken |
| 3 | Website (Opus) | OVERZICHT.md | |
| 4 | Denzel + QA (read-only delegate) | verdict GOED/CORRIGEER, max 2 rondes | |

## Aannames (Denzel)
- [OUTPUT_MAP] = `06_Website_Agent/E-mail Marketing/emails/`; [REFERENTIE_HTML] = `06_Website_Agent/E-mail Marketing/orderbevestiging/optie-d-statusbalk.html` (bevat de genoemde voortgangsbalkfout, regel 62).
- Logo & Kleurenpalet en Design Elementen staan in `07_Design_Agent/`, niet in Brand Core.
- Of HÏ Grip Sendcloud gebruikt staat niet in de vault: [CHECK].

## Voortgang
| Fase | Status | Bewijs |
|---|---|---|
| 1 | gestart 24-11-2026 | kaart, zie Werk & Kwaliteit Overzicht |
