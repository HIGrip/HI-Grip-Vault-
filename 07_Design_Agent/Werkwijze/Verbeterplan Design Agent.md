---
type: plan
gebied: design-agent
status: in uitvoering (besluiten Lars 30-11-2026)
bijgewerkt: 2026-11-30
---

# Verbeterplan Design Agent (foto en design)

> Doel: Lars hoeft niet meer elke ronde te zeggen dat het "te standaard", "te hard" of "te lelijk" is. De eerste opzet die Lars ziet is al bijna af.

## Diagnose: waarom het nu niet goed genoeg is

1. **Te veel regelbronnen die elkaar tegenspreken.** De meetgestuurde [[WORKFLOW]] (R1 t/m R16, maten voor held, blok, kop) staat nog als geldend, terwijl [[Creatieve loop]], [[Design DNA]] en [[Regelvoorstel Design DNA]] al sinds 20-11 als concept klaarliggen en die maten juist willen schrappen. De agent weet niet welke wint en valt terug op het recept. Gevolg: checklist-design (afkeuring 17-11).
2. **Bronbeeld is de grootste beperking.** Rugby = 1 foto in 4 crops; bronfoto's te klein of wazig; uitknippen gaat mis (Smaakkompas vraag 1 tot 3). Er is geen vaste route om beter beeld te krijgen (eigen shoot, AI-beeld via Higgsfield met echt product als referentie, of Lars vragen).
3. **Referentiemap is leeg.** De herkennings- en variatietest hebben geen contactvel om tegen te toetsen; "zou Lars dit goed vinden" wordt geraden.
4. **QA is geen echte tweede blik.** D1 t/m D13 wordt vaak door hetzelfde profiel gedaan en toetst regels, niet smaak. Een ad kan alles halen en toch lelijk zijn.
5. **Rolgrens vaag.** Content Maker, Video-agent en Design Agent maken allemaal beeld; niet vastgelegd wie covers, carrousels en posts doet.
6. **Leerregels versnipperd.** Ads, e-mail en algemeen hebben elk een eigen lijst; de e-maillessen (Smaakkompas, 20 rondes) worden niet toegepast op ads en social.

## Plan in vier stappen

### Stap 1: Opruimen, één werkwijze (1 sessie)
- Lars kiest: Creatieve loop + Design DNA + Smaakkompas worden **de** werkwijze voor alle kanalen (ads, social, e-mail).
- [[WORKFLOW]] (ads) inkorten tot de harde vangnetregels: echt product, claim klopt, leesbaar op klein scherm, safe zones, HÏ met trema. Stijlmaten naar `_archief`.
- Leerregels samenvoegen tot één lijst `Leerregels Design.md` met per regel kanaal + datum + reden; ads- en e-maillijst verwijzen ernaar.
- Tegenspraken uit Agents Design Agent §6 beslissen (accentvlak e-mail, CTA, iconen).

### Stap 2: Beeldkwaliteit eerst (doorlopend)
- **Foto-index uitbreiden** tot per foto: sport, actie, resolutie, kwaliteit (A/B/C), wat erop staat, rechten. Alleen A-foto's voor ads.
- **Bronpoort vóór ontwerp:** bronfoto op 100% bekijken; onder de lat dan eerst melden en een alternatief voorstellen, niet eromheen ontwerpen.
- **Vaste beeldroute** in drie opties: (a) eigen HiGripMedia-foto, (b) AI-beeld via `/higgsfield-product-photoshoot` met de echte sok als referentie (kost credits, dus eerst akkoord), (c) shotlijst voor een nieuwe shoot. Product moet altijd kloppen (D5).
- **Uitknip-standaard** vastleggen: welke tool, welke instellingen, controle op voeten, sokboord en donker op donker.
- Shotlijst voor de volgende shoot maken op basis van de gaten in de index (meerdere sporten, hele sporter, beide sokken zichtbaar).

### Stap 3: Smaak meetbaar maken met referenties (1 sessie met Lars)
- Lars kiest 8 tot 12 stukken die hij goed vindt (eigen werk + premium sportmerken) en 5 die hij afkeurde, met één zin waarom. Opslaan in `07_Design_Agent/Referenties/` (alleen verwijzing naar Drive, geen kopie van andermans werk).
- Contactvel maken van de laatste 9 eigen stukken voor de variatietest.
- Smaakkompas uitbreiden met de ad- en socialfouten (nu vooral e-mail).

### Stap 4: Betere oplevering en QA (direct toepasbaar)
- **Altijd 3 echt verschillende concepten** als thumbnail eerst; Lars kiest, daarna pas afwerken. Kost Lars 1 minuut, scheelt rondes.
- **Zelfkritiek verplicht in de oplevering:** "wat vind ik zelf nog zwak" vóór Lars het zegt.
- **Onafhankelijke smaak-QA:** een ander profiel legt het stuk naast de referentieset en geeft per stuk "zou in een premium sportfeed passen: ja/nee + waarom". Regel-QA (D1 t/m D13) blijft, maar beslist niet over smaak.
- **Rolgrens vastleggen:** Design ontwerpt alle stilstaand beeld (ads, posts, carrousels, covers, e-mail); Content Maker alleen AI-beeld/video generatie op een Design-brief; Video-agent de edit.

### Vaste eisen en skills (Lars, 30-11-2026)
- **Atleet of sok altijd centraal** en **altijd origineel, kunst die de scroll stopt**: vastgelegd in [[Design DNA]].
- Skills die verplicht in [[Creatieve loop]] stap 3 staan: `design-taste-frontend`, `high-end-visual-design`, `gpt-taste`, `stitch-design-taste`. Sinds 30-11-2026 ook echt geïnstalleerd in het Hermes-profiel `design` (daarvoor alleen in Claude Code). `higgsfield-product-photoshoot` is uit de loop gehaald (besluit Lars 30-11-2026: API en credits).
- **Impeccable** (pbakaus/impeccable, 119k sterren, Apache 2.0) geïnstalleerd 30-11-2026 op akkoord Lars; code gelezen: browserscripts praten alleen met localhost, de engine wordt van GitHub-releases gehaald en tegen een sha256-lijst gecontroleerd. Gebruik: `/impeccable critique` en `bolder` als smaaktoets en om saai werk gedurfder te maken. Overige gevonden anti-slop-skills (1 tot 5 sterren) bewust niet geïnstalleerd.

## Succes meten
- Aantal correctierondes per stuk tot akkoord van Lars (nulmeting: e-mail E5 ruim 20, ads 17-11 afgekeurd). Doel: max 2.
- Aandeel eerste opzetten dat Lars "bijna goed" noemt.
- Sterrenbeoordeling Design na 4 weken.

## Beslissingen voor Lars
1. ~~Werkwijze~~ **Besloten 30-11:** de werkwijze van 20-11 (Creatieve loop, Design DNA, Smaakkompas) wint; WORKFLOW alleen vangnet. Doorgevoerd in de statusregels.
2. Mag AI-beeld (Higgsfield) met echt product als referentie voor ads, en zo ja met welk budget?
3. Wanneer een sessie van 30 minuten om de referentieset te kiezen?
4. **Besloten 30-11:** designpauze van 17-11 is opgeheven (genoteerd in Leerregels per Agent en Agents Design Agent).

## Niet gecontroleerd
- Losse bestanden van Content Maker en Video-agent niet volledig gelezen; rolgrens is een voorstel.
- Geen bestaand beeld opnieuw beoordeeld.

> Map: [[07 Design Agent — Index]]
