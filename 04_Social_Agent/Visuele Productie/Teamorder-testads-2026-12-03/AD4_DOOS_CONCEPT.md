# Ad 4 · De doos is binnen (vervangt de drukke versie van Ad 1) · status: concept-PNG klaar (3-12-2026)

Aanleiding (Lars, 3-12-2026): het kleedkamerbord (Ad 1) is te druk: bord met regels, prijsblok, kop en subregel strijden om aandacht. Nieuwe uitwerking op basis van dezelfde ruimte (`bron/ad1_ai_v5.png`): iemand komt de kleedkamer binnen met een doos nieuwe gripsokken.

## Het idee in één zin
Het moment dat de teamorder binnenkomt: de regelaar stapt de kleedkamer in met een open doos, het hele team draait zich om.

## Psychologie (waarom dit werkt)
| Principe | Hoe het in beeld zit |
|---|---|
| Eén focuspunt (Bouwboek D2) | De open doos in het tegenlicht van de deuropening is het enige heldere punt. Alles ander is donker en ondersteunend. |
| Blikrichting als pijl | Alle teamgenoten kijken naar de doos. Het oog van de kijker volgt hun blik (sociale aandacht), dus je komt binnen 1 seconde bij het product uit. |
| Mimetische begeerte + sociale bewijskracht | Het team wíl wat er in de doos zit. Je ziet het verlangen van de groep, niet een claim. |
| Eenheid (Cialdini 7) | Een doos voor iedereen = hetzelfde team, dezelfde sokken. Dit is de kern van de teamorder. |
| Anticipatie (dopamine) | Een nieuwe-spullen-moment: het "unboxing"-gevoel net vóór je ze aantrekt. |
| Native, geen advertentie (Bouwboek wet 3) | Iedere sporter kent het moment dat de nieuwe tenues of spullen binnenkomen. Herkenning in 3 seconden. |
| Regelaar als held | Past bij de route via de regelaar (niet het clubbestuur): hij is degene die het voor het team regelt. Wie kijkt, ziet zichzelf in die rol. |
| Merk in de pointe (Bouwboek §5) | Het HÏ Grip-beeldmerk staat op de doos, precies waar de blik eindigt. |

Weggehaald t.o.v. Ad 1: het whiteboard, de drie regels, het prijsblok met doorgestreepte prijs en de rode stiftcirkels. De prijs komt alleen nog in de onderregel.

## Compositie (4:5, 1080×1350)
- Zelfde ruimte als `ad1_ai_v5.png`: donkere kleedkamer, groot wit HÏ Grip-beeldmerk op de muur (mag zachter, staat niet in de weg), bankjes links en rechts.
- Deuropening rechts van het midden, warm licht uit de gang (tegenlicht): de binnenkomer is een silhouet met licht op de doos.
- Binnenkomer: teamgenoot in zwarte trainingskleding, lachend, houdt een open zwarte doos met beide handen voor zich. In de doos: opgerolde paren effen witte en zwarte gripsokken, goed zichtbaar. Klein wit HÏ Grip-beeldmerk op de zijkant van de doos.
- Teamgenoten op de banken draaien hoofd en bovenlijf naar de deur; één staat al half op. Voorgrond links: twee spelers onscherp van achteren, kijkend naar de deur (diepte + blikrichting).
- Onderste 25% donkere vloer, rustig, voor de tekst.
- Sokken effen, zonder logo op de sok (besluit Lars bij Ad 1).

## Tekst (maximaal twee regels, Poppins, wit, onderin)
- Kop (800): **Ze zijn binnen.**
- Regel (500): Bestel als team, vanaf €13,95 per paar.
- Geen knop in beeld (native format, Bouwboek D7). Meta zet zijn eigen knop eronder.
- Prijs: 2.0 vanaf 5 paar €13,95, uit [[Feiten & Actuele Staat]] (Teamorder, live gezien 3-12-2026). Vóór livegang opnieuw checken.

Alternatieve kop om te testen: **De teamorder is binnen.** (duidelijker, minder emotie).

## Prompt (Engels, voor GPT Image 2 / ChatGPT, met `bron/ad1_ai_v5.png` als referentie)
```
Use the reference image as the location: the same dark locker room with the large white mountain-shaped logo on the black wall and benches on both sides. Remove the whiteboard and the coach.

New moment: a teammate walks in through a doorway on the right side of the room, warm light from the hallway behind him (backlit). He is smiling and holds an open matte black box with both hands in front of his chest. The box is full of neatly rolled pairs of plain white and plain black grip socks, clearly visible, no logos on the socks. A small white mountain logo is printed on the side of the box. The light falls on the box so it is the brightest point in the frame.

The players on the benches turn their heads and shoulders towards him, curious and excited; one is half standing up. In the foreground left, two players seen from behind, slightly out of focus, also looking at the box. Everyone wears black training clothes and plain white or black grip socks with real football boots or trainers.

Photorealistic, shot on a 35mm lens, natural skin, real fabric texture, warm tungsten light with deep shadows, documentary sports photography. Portrait 4:5. Keep the bottom quarter of the image as calm dark floor with no objects. No text anywhere in the image.
```

## Resultaat v1 (3-12-2026)
- AI-beeld: Canva generate-image met `bron/ad1_ai_v5.png` als referentie → `bron/ad4_ai_concept_v1.png` (1080×1440, uitsnede onderkant naar 4:5).
- Ad: `html/ad4_doos.html` → `png/teamorder_ad4_doos_4x5.png`.
- Let op voor de realistische versie: het beeldmerk op de muur en op de doos is door de AI vervormd (niet het echte HÏ Grip-merk); de doos is nog vrij klein; voorgrondhoofden links zijn groot.

## Resultaat v2 (3-12-2026): minder AI, echte clubkleedkamer
- Feedback Lars op v1: te veel AI. Inspiratie: echte amateurclub-kleedkamer, van bovenaf (witte tegels, kapstokken, houten bank, tl-licht, trainer bij de tafel, kinderen eromheen).
- Nieuw beeld (Canva generate-image, alleen tekstprompt, geen referentie): trainer opent een zwarte doos met witte en zwarte gripsokken op een tafel, team in effen donkerblauwe shirts zonder logo buigt zich erover → `bron/ad4_ai_concept_v2.png`.
- Ad: `html/ad4_doos_v2.html` → `png/teamorder_ad4_doos_v2_4x5.png`. Zwarte tekst op de lichte vloer. Tekst: Ze zijn binnen. / HÏ Grip voor het hele team, vanaf €13,95 per paar.
- Besluit Lars (3-12-2026): geen HÏ Grip-merk op de doos; het merk staat in de tekstregel. Nog open: tafelpoten lopen door de tekst.
- Les: clubrealisme (plat licht, tegels, gewone gezichten, rommel) leest echter dan het donkere, filmische v1.

## Resultaat v3 (3-12-2026): geen gezichten
- Feedback Lars op v2: nog steeds te nep. Oorzaak: AI-gezichten, nette opstelling en perfect licht.
- v3: van bovenaf alleen handen die tegelijk in de doos grijpen, op een houten bank met modderige schoenen en een bidon. Stijlreferentie: eigen shootfoto `bron/ad2_foto_2244.jpg` (hard flitslicht, beton, hout) → `bron/ad4_ai_concept_v3.png`.
- Ad: `html/ad4_doos_v3.html` → `png/teamorder_ad4_doos_v3_4x5.png`.
- Psychologie blijft: één focuspunt (de doos), iedereen grijpt tegelijk (groepsdrang, eenheid), anticipatie.
- Zwak punt: de sokken lijken meer op bollen dan op opgerolde paren.
- Les: AI wordt echter zonder gezichten, met hard licht en rommel uit een echte eigen foto als stijlreferentie.

## Volgende stap
1. Concept-PNG genereren (Higgsfield GPT Image 2 of ChatGPT) → `bron/ad4_ai_concept.png`.
2. Tekst als HTML-overlay (zoals Ad 1) → `png/teamorder_ad4_doos_4x5.png`.
3. Daarna realistisch maken (echte foto of nieuwe AI-ronde op een echte shootfoto).
4. Toetsen met de beoordelingskaart (Bouwboek §8).

> Map: [[04 Social Agent — Index]]
