# Teamorder testads (3-12-2026)

Doel: met klikken testen of er vraag is naar bestellen als team. Landing: `/pages/teamorder?ad=NN`. Ad 1 toont de teamprijs (besluit Lars 3-12-2026, live staffel); feiten uit [[Feiten & Actuele Staat]] (sectie Teamorder).

## Ad 1 · Teambord (F2 Kleedkamerbord) · status: klaar
- Basis: AI-bewerking door Lars in ChatGPT, nieuwe standaard (`bron/ad1_ai_v5.png`): zwarte ruimte, HÏ Grip-beeldmerk op de muur, leeg whiteboard, iedereen in effen zwarte of witte gripsokken (logo op de sok bewust weggelaten, besluit Lars) en verschillende echte schoenen. Uitsnede vanaf y 280 zodat voeten en sokken in beeld zijn. Herkomst van de originele foto nog bevestigen.
- Bord (HTML-overlay, Poppins, multiply op het bordlicht): TEAMREGELS · 2e seizoenshelft · 1. Op tijd · 2. Geef alles · 3. Iedereen dezelfde gripsokken. (rode stift) · "Van HÏ Grip." met streep, precies vanaf de punt van de stift van de trainer.
- Prijsblok op het bord onder een stiftlijn: Los €17,95 (rood doorgestreept) · Als team vanaf €13,95 per paar (rode stiftcirkel) · Hoe meer paar, hoe goedkoper. Prijzen live gecontroleerd 3-12-2026; vóór livegang opnieuw checken.
- Onderin, twee regels: Bestel als team. / 3500+ sporters gingen je voor.
- PNG: `png/teamorder_ad1_bord_4x5.png`

## Ad 2 · Brief aan de aanvoerder (F3 Founderbrief) · status: klaar
- Foto: RC Eemland IMG_2244 (eigen shoot, kleedkamer, witte 2.0 en kicksen).
- Tekst: zie `html/ad2_brief.html`.
- PNG: `png/teamorder_ad2_brief_4x5.png`

## Ad 4 · De doos is binnen (rustige opvolger van Ad 1) · status: concept
- Idee, psychologie en prompt: `AD4_DOOS_CONCEPT.md`.
- Tekst: Ze zijn binnen. / Bestel als team, vanaf €13,95 per paar.
- PNG v1 (te AI): `png/teamorder_ad4_doos_4x5.png`. PNG v2 (nog te nep): `png/teamorder_ad4_doos_v2_4x5.png`, PNG v3 (handen, geen gezichten): `png/teamorder_ad4_doos_v3_4x5.png`. Regel: HÏ Grip voor het hele team, vanaf €13,95 per paar.

## Ad 5 · Bord met sokken (F2 opnieuw, rustig) · status: concept
- Aanleiding: Ad 4 v1 tot v3 te nep; Lars wil terug naar het kleedkamerbord, maar in één oogopslag duidelijk en scrollstoppend.
- Beeld: AI (Canva generate-image), echt gebruikt whiteboard op witte tegels, één paar witte gripsokken met de grip naar voren aan een magneet, stiften op de rand. Geen mensen (gezichten maakten het nep) → `bron/ad5_bord_basis_v1.png`.
- Psychologie: het echte paar sokken op het bord is het onverwachte object (scrollstop) en laat in één blik zien wat het is; de rode pijl koppelt de regel aan het product; de omcirkelde prijs zegt hoe. Sociale norm en eenheid zitten in de kop.
- Bordtekst (Poppins als stift, multiply): Iedereen dezelfde gripsokken. (zwart) · rode pijl naar de sokken · Als team bij HÏ Grip · vanaf €13,95 per paar (bedrag rood omcirkeld). Geen tekst onder het bord.
- v2 (feedback Lars: sokken klopten niet, iets uitzoomen): opnieuw gegenereerd met de echte productfoto `bron/ref_sok_wit.png` als referentie (geribbeld, beeldmerk, zwarte driehoekgrip) en meer tegelwand en bank rond het bord → `bron/ad5_bord_basis_v2.png`. Strepen van een ander merk op de jas aan de kapstok weggeretoucheerd → `bron/ad5_bord_basis_v2_retouche.png`.
- v3 (feedback Lars: sokken nog niet echt): AI-sokken weggehaald en het bord ter plekke opgevuld (`bron/ad5_bord_leeg.png`); daarop twee keer de echte productfoto `bron/ref_sok_wit.png` geplaatst, licht gedraaid, met magneet en slagschaduw → `bron/ad5_bord_basis_v3_echtesok.png`.
- Let op: de productfoto is een staande studio-opname, dus de sokken hangen niet echt (geen zwaartekracht in de stof). Voor de realistische versie: echte sokken aan een bord fotograferen.
- PNG: `png/teamorder_ad5_bord_4x5.png` (bron `html/ad5_bord.html`).

## Ad 6 · Trainer tekent het aanbod (F2, getekend) · status: concept
- Beeld: foto van Lars (`bron/ad6_bord_trainer_basis.png`): trainer met stift bij een leeg bord, spelers in het zwart kijken toe, HÏ Grip-beeldmerk op de muur.
- Bord, alles in stiftstijl (Poppins met stiftruis via SVG-filter, multiply op het bord): Bestel nu als team. (zwart, rode stiftstreep eronder) · stifttekening van de witte 2.0, overgetrokken van de productfoto (`bron/ad6_ref_sok_wit_productfoto.png`) met ribbels, HÏ, beide logo's en de gripdriehoekjes · vanaf €13,95 per paar (bedrag rood omcirkeld). Prijs = staffel 5+ (feitenbestand, live 3-12-2026).
- Bouw: `html/ad6/sok_svg.py` (tekening, `controle.html` legt hem over de foto) → `html/ad6/build.py` → `python html/render.py ad6_bord`.
- PNG: `png/teamorder_ad6_bord_4x5.png`.

## Ad 6 · Bestel voor je team (echte shootfoto) · status: concept
- Foto: eigen shoot, avondtraining op kunstgras, twee spelers in witte HÏ Grip-sokken (aangeleverd door Lars 3-12-2026) → `bron/ad6_foto_training_nacht.jpg`. Uitsnede ingezoomd op benen en sokken, hoofden buiten beeld.
- Psychologie: twee spelers, dezelfde sokken (sociale norm, eenheid); echte foto (Bouwboek wet 2, D1); één idee, de tekst zegt alleen hoe.
- Tekst bovenin (onderin komt de Meta-balk met "Nu kopen", besluit Lars 3-12-2026): Gripsokken voor je team. / Vanaf 5 paar, €13,95 per paar. Altijd gratis verzonden. (feiten Teamorder, live 30-11 en 3-12-2026; vóór livegang opnieuw checken)
- Let op: Robey-, Nike- en Derbystar-logo's zichtbaar; toestemming van de spelers voor betaald gebruik nog bevestigen.
- Opmaak: tekst groter en gecentreerd, wit beeldmerk klein midden boven (Lars 3-12-2026).
- PNG 4:5: `png/teamorder_ad6_team_4x5.png` (bron `html/ad6_team.html`). PNG 9:16: `png/teamorder_ad6_team_9x16.png` (bron `html/ad6_team_9x16.html`; logo en tekst onder de bovenste 250px, onderste 700px leeg voor de Meta-interface).

> Map: [[04 Social Agent — Index]]
