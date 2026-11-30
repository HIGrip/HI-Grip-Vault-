---
type: briefing
datum: 2026-11-25
eigenaar: Denzel naar Website Agent en Design Agent
---

# Briefing klantmails ronde 3 (feedback Lars)

Feedback van Lars op V2, 25-11-2026. Deze briefing geldt naast `_BRIEFING.md` en `_BRIEFING-V2.md`. Harde grenzen gaan voor: niets in Shopify, Sendcloud of SendWILL zetten, niets uploaden en niets versturen.

## Nieuwe footer voor ALLE mails
Referentie: `_referentie/footer-lars-2026-11-25.png`. De footer moet er precies zo uitzien:
- Iconen Instagram, TikTok en Facebook (wit, gecentreerd). Iconen staan in `HiGripMedia/Content - HÏ Grip/Designen/ICON SYSTEM/`.
- `Contact | info@higrip.nl`
- `IJsseldijk Noord 48 Ouderkerk aan den IJssel 2935 BH  NL` (adres opgegeven door Lars op 25-11-2026).
- `Wil je deze e-mails niet langer ontvangen? Afmelden` (onderstreept). Gebruik alleen een gedocumenteerde afmeldvariabele. Heeft het systeem die niet, zoals de meeste Shopify-transactiemails, zet dan [CHECK: afmeldlink].
- `© 2026 HÏ Grip` met de Ï in volt.
- Instagram: https://www.instagram.com/higrip.nl/. De URL's van TikTok en Facebook staan niet in de vault: [CHECK: URL]. Niet gokken.
Bouw de footer één keer als component in `_build/` en gebruik hem overal.

## Afzender en onderwerp: een mail van Lars (aanvulling Lars, 25-11-2026)
Elke mail moet aanvoelen als een persoonlijk bericht van Lars, niet van een merk.
- De afzendernaam is een instelling in Shopify, Sendcloud of SendWILL. Die zet een mens, niet een agent. Voorstel: `Lars van HÏ Grip`. Noteer in rapport.md: [ACTIE LARS: afzendernaam instellen].
- Onderwerp: pakkend en persoonlijk, alsof Lars het zelf typt. Max 50 tekens, je/jij, geen clickbait die niet klopt met de inhoud, en geen promo in zakelijke mails (annulering, terugbetaling, wachtwoord, betaling mislukt). Geef per mail 3 opties en kies er één (die staat als HTML-commentaar bovenin FINAL.html). Zet alle drie in rapport.md.
- Preheader en opening sluiten erop aan. Bij de luchtige mails (verlaten checkout, onderweg, bezorgd, welkom, nieuwsbrief) mag de tekst in de ik-vorm van Lars. Bij de zakelijke mails blijft het kort en duidelijk.
- Laat ook de onderwerpen van de 9 mails uit fase 1 hierop aanpassen.

## Per mail
Lever de eindversie als `FINAL.html` met screenshots `FINAL--*.png`. Laat A, B, C en V2 staan.

| Mail | Basis | Wat Lars wil |
|---|---|---|
| afhaalklaar | V2 | Zo goed als af. Alleen de nieuwe footer. |
| bestelling-geannuleerd | V2 | Nieuwe footer. |
| accountuitnodiging | V2 | Nieuwe footer. Lage prioriteit, wordt bijna nooit verstuurd. |
| account-bevestigd (welkom bij HÏ Grip) | A | Heel simpel houden. Nieuwe footer. |
| bezorgd | A | Nieuwe footer. |
| bezorging-mislukt | A | Nieuwe footer. |
| terugbetaling | A | Nieuwe footer. |
| verzendupdate | A | Nieuwe footer. |
| wachtwoord-resetten | V2 | Nieuwe footer. |
| verlaten-checkout | V2 | Veel beter. Toon: "Hé, je bent iets vergeten. Maar geen zorgen..." Luchtig en persoonlijk. Daarna je winkelwagen en één knop terug. |
| besteloverzicht | orderbevestiging | Bijna hetzelfde als de orderbevestiging (`orderbevestiging/optie-d-statusbalk.html`, staat al live). Alleen aanpassen wat het doel anders maakt. |
| betaling-mislukt | nieuw | Opening: "Oeps, er is iets misgegaan. Je betaling is niet gelukt." GEEN bedrag. Eén knop: bekijk je bestelling en rond hem af nu het nog kan. |
| betaling-vereist | A + V2 | Neem de stappen van V2 over. Layout en tekst voor de rest van A. |
| contactformulier-bevestiging | nieuw | "We hebben je bericht ontvangen." Daarna een kort overzicht van het bericht en "We komen zo snel mogelijk bij je terug." Geen retourinfo en geen stappenplan. Simpel en duidelijk. Altijd je, nooit u. |
| kortingscode-verloopt | A | Verder uitwerken, nog lang niet af. Er moet een timer in. Een live aftelklok vraagt een externe dienst: bouw eerst een statische timer (dagen, uren en de einddatum als blok) en zet [BESLISSING LARS: live countdown-dienst]. |
| nieuwsbrief-bedankt | nieuw (Design Agent) | Helemaal anders. Hier mag het design los: atleten of uitgeknipte sokken in de layout, verweven met tekst. Alleen eigen beelden. |
| onderweg | V2 | Heel erg zoals V2, plus een knop "Bekijk track & trace". Die gaat eerst naar een vragenpagina op higrip.nl ("hoe ben je bij ons gekomen" en dergelijke) en pas daarna naar het track & trace-overzicht. De pagina bestaat nog niet: link naar `https://www.higrip.nl/pages/[CHECK: vragenpagina]` en geef de tracking-URL mee als parameter alleen als dat technisch kan, anders [CHECK]. Bouw de pagina NIET. Beschrijf in rapport.md wat die pagina moet doen. |
| retour-aangevraagd | nieuw | Wordt "We hebben je retouraanvraag ontvangen, hierbij je retourlabel". Andere opbouw: het label of de downloadknop krijgt de hoofdrol. De losse retourlabel-mail vervalt. |
| retour-ontvangen (je retour is binnen) | C | De bovenste balk zoals bij A en B, de rest zoals C. |
| retourlabel | vervalt | Opgaan in retour-aangevraagd. |
| cadeaubon | vervalt | Wordt niet gebruikt. Niet meer aan werken. |
| verzendbevestiging | geen actie | Is al besproken. |
| orderbevestiging | geen actie | Af en live in Shopify. |

## Previews
Draai daarna `python "_build/maak_preview.py"`. Lars kijkt alleen naar `_PREVIEW.html`.

## Geparkeerd (Lars, 25-11-2026)
- nieuwsbrief-bedankt: moet veel beter, maar die is lastiger dan een standaardmail. Komt later, nu niet aan werken.
- onderweg (track & trace via de vragenpagina): Lars stelt dit later zelf in, want het is ingewikkeld. Nu niet aan werken.
- kortingscode-verloopt: de timer komt via een Cloudflare Worker (aparte kaart). Lars deployt zelf.

> Map: [[06 Website Agent — Index]]
