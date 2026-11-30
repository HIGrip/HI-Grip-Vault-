# SEO-voorstel productpagina v2.7 (SEO Agent, 30-11-2026)

Opgeslagen door de Website Agent, omdat de SEO Agent geen schrijftool had. Dit is een samenvatting; het volledige rapport staat in het sessielog. index.html is door de SEO Agent niet bewerkt.

## Zoekwoorddata (Google Suggest, nl/NL, 30-11; geen volumes)
- gripsokken: voetbal, pilates, wit, zwart, voetbal zwart, met tenen (plus merken van derden: niet gebruiken)
- gripsokken voetbal: zwart, kind, wit, maat 45
- gripsokken padel / rugby / tennis: geen uitbreiding (blijven wegens beachhead, volume is een aanname)
- gripsokken maat: 44, 45, 46, 47, 35 38
- gripsokken wassen: "hoe gripsokken wassen", "kan je gripsokken wassen"
- gripsokken werken: "hoe werken gripsokken (voetbal)"

Keyword-map: primair "gripsokken" en "performance gripsokken 2.0"; secundair kleur (zwart/wit), voetbal, padel/tennis/rugby, maat 44–47, compressie; synoniemen "grip sokken" en "antislip" één keer; vragen: wat zijn / hoe werken / wassen / maat.

## Title en meta (in Shopify Admin per kleur, niet in het thema)
| Zwart | Tekst | Tekens |
|---|---|---|
| Title A | Gripsokken zwart voor padel, voetbal en rugby \| HÏ Grip | 55 |
| Title B | Zwarte gripsokken 2.0 met compressie en grip \| HÏ Grip | 54 |
| Desc A | Zwarte gripsokken met siliconen zones onder de voet, 15–20 mmHg compressie en naadloze constructie. Voor padel, tennis, voetbal en rugby, maat 35 tot 47. | 153 |
| Desc B | Zwarte gripsokken voor padel, tennis, voetbal en rugby. Siliconen grip, 15–20 mmHg compressie, 30% Coolmax®. Gratis verzending vanaf €35, 30 dagen retour. | 153 |

Wit: dezelfde teksten met "wit"/"Witte". Aanbeveling: A + A.

## Prioriteiten
**Blokkerend (voor de Shopify-bouw)**
1. FAQ, sportpanelen, reviews, vergelijking en galerij server-side in Liquid renderen (nu JS; voetbal en rugby staan niet in de HTML).
2. `availability` uit `variant.available`, niet hardcoded.
3. Wasadvies: de vault spreekt zichzelf tegen (30–40°C / max 30°C / koud of lauw). [CHECK op het wasetiket]
4. ProductGroup per kleurproduct (live zijn het twee URL's) of één product met kleuroptie: besluit Lars/Timo.
5. Vergelijker: "1,17" onder "HÏ Grip 2.0" mag niet lezen als eigen meting.

**Belangrijk**
6. Title en meta per kleur in Admin.
7. Schema: `url`, `image`, variant-url, `seller`, `itemCondition`; `shippingDetails` voor de 9 landen (€5,00); `merchantReturnLink`.
8. Zichtbare definitiezin bij de H1; DOI-links bij de bronnen.
9. Interne links (geverifieerd live): andere kleur, 1.0, /pages/ontdek-jouw-sport, /pages/verzendbeleid, /pages/retourbeleid, /pages/veelgestelde-vragen. Niet naar de noindex-advertentiepagina's.
10. H2 sporten met tennis; FAQ uitbreiden (wat zijn, hoe werken, maat 44–47, maat 34); lade-koppen geen H2.
11. `material` pas in schema na labelcontrole; `audience` [HÏ GRIP].

**Klein**
12. Alt-teksten (kleurstalen, details, 360, slotpack).
13. `width`/`height` op afbeeldingen; LCP-afbeelding server-side met `fetchpriority`.
14. Horizon `{{ product | structured_data }}` uitzetten zodra de eigen snippet er staat.
15. SEO.md: `sameAs`, `contactPoint` en https zijn live al opgelost.
16. "21 reviews op Trustpilot" (stand 5-11) vóór live opnieuw tellen.

[HÏ GRIP]-vragen (niet beantwoorden tot bevestigd): pilates zonder schoen, kinderen, KNVB-regels, levensduur, verkooppunten, wie retourkosten betaalt, toestemming atleetquotes.
