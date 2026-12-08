---
titel: Thumbnail HÏ LIGHTS OF THE WEEK 30 NOV - 6 DEC
status: prompt klaar, beeld nog te maken in GPT-6 Astra
datum: 2026-12-08
---

# Thumbnail HÏ LIGHTS 30 NOV - 6 DEC (via GPT-6 Astra)

Kant-en-klare opdracht voor GPT-6 Astra (ChatGPT). Upload de vier beelden uit `referenties/` in deze volgorde en plak daarna de prompt.

## Referenties

| # | Bestand | Rol |
|---|---|---|
| 1 | `1-basisfoto-proost.jpg` | Basisfoto, uit de edit (0:08): twee teamleden proosten op kantoor, vrijdagavond, warme grade |
| 2 | `2-basisfoto-alternatief.jpg` | Reserve (2:21), zelfde plek, allebei lachend. Alleen gebruiken als 1 niet werkt |
| 3 | `3-stijl-hilights-12.jpg` | Stijlreferentie, nieuwste thumbnail: opbouw, tekst achter het hoofd |
| 4 | `4-stijl-hilights-08-neongeel.jpg` | Stijlreferentie voor het neon-gele accent met glow |

**Accentkleur: neon geel `#CCFF00`.** Dezelfde kleur als de ondertitels in deze aflevering, en de hoofdaccent uit de beeldstijlanalyse. Rood (12) en oranje (10, 11) zijn de vorige afleveringen geweest.

## Prompt (plakken in GPT-6 Astra)

```
Use image 1 as the photo. Use images 3 and 4 ONLY as style references for the text overlay: copy their layout and typography exactly, do not copy their photos or people. Image 2 is not needed unless I ask.

Create a vertical 9:16 thumbnail, 1080x1920, for the weekly vlog series "HÏ LIGHTS OF THE WEEK".

PHOTO
Image 1 is a wide 3:2 frame: two young men in an office on a Friday evening, warm lamp light, raising a drink toward the camera. Extend it to 9:16 by continuing the same room above (ceiling, hanging plant, wall lamps, the TV) and below (their upper bodies, sweaters, a desk edge). Keep both faces, expressions, hair, clothing and the warm colour grade exactly as in image 1. Do not beautify, restyle or replace the faces. No new people. No readable text on the TV screen.

TEXT OVERLAY (match images 3 and 4)
1. Top centre, small: "HÏ LIGHTS OF THE WEEK" in white bold sans-serif caps (Poppins SemiBold look).
2. At roughly 25 to 32 percent from the top: the title "HÏ LIGHTS" huge, white, Poppins Black Italic, spanning almost the full width, with a soft neon yellow (#CCFF00) outer glow. The I in HÏ carries a two-dot umlaut: Ï. Never a plain I, never a dotted i.
3. Centred just above the title: three chevrons ">>>" made of a halftone dot pattern in #CCFF00, fading from solid to dots.
4. Directly under the title, on one line: "OF THE" in white bold italic caps on the left, "WEEK" in #CCFF00 bold italic caps on the right, same size, aligned to the title's left and right edges.
5. The head of the man on the right may overlap the bottom of "OF THE WEEK", so the text sits behind him (depth effect as in image 3). The title "HÏ LIGHTS" itself must stay fully readable.
6. Bottom 35 percent of the image: a halftone dot pattern in #CCFF00 laid over the photo, dots biggest at the bottom edge and fading out upward, as in image 3 (there it is red; here neon yellow).

RULES
- Only the text listed above. No logo, no sticker, no emoji, no extra words, no border.
- Poppins look only: no Impact, no condensed font, no serif.
- Text must be sharp and spelled exactly: HÏ LIGHTS / OF THE / WEEK / HÏ LIGHTS OF THE WEEK.
```

## Controle voor je hem gebruikt

- [ ] Ï met trema in beide regels (de meest gemaakte fout van beeldmodellen)
- [ ] Gezichten herkenbaar en onveranderd ten opzichte van de basisfoto
- [ ] Accent alleen `#CCFF00`, geen tweede accentkleur
- [ ] Titel valt binnen de veilige zone: niets belangrijks in de bovenste en onderste 250 px (Reels-UI)
- [ ] Geen tekst of logo op het tv-scherm

Fout in de tekst? Vraag Astra: *"Keep the image exactly the same, only fix the text: it must read HÏ LIGHTS with an umlaut on the I."*

Klaar? Bewaar het resultaat als `07_Design_Agent/Inspiratie/Fotos/HIGRIP-eigen-thumbnail-hilights-13.jpg` (volgende nummer in de reeks).

> Map: [[07 Design Agent — Index]]
