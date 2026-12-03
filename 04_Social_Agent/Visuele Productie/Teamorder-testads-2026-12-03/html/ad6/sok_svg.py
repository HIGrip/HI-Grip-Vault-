"""Stifttekening van de witte 2.0-sok, overgetrokken van bron/ad6_ref_sok_wit_productfoto.png (coordinaten 800x800).
Omtrek en lijnen met de hand op de foto gelegd; logo's, HÏ en gripdriehoekjes automatisch uit de donkere pixels."""
import pathlib, cv2, numpy as np
HERE = pathlib.Path(__file__).resolve().parent
im = cv2.imread(str(HERE.parents[1] / 'bron/ad6_ref_sok_wit_productfoto.png'))
g = cv2.cvtColor(cv2.resize(im, (800, 800), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
dark = (g < 95).astype(np.uint8) * 255
cs, _ = cv2.findContours(dark, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
vorm = []
for c in cs:
    a = cv2.contourArea(c); x, y, w, h = cv2.boundingRect(c)
    if a < 12: continue
    if (320 < x < 350 and 675 < y < 700) or (485 < x < 505 and 600 < y < 630): continue  # maatletters R
    p = cv2.approxPolyDP(c, 0.8, True).reshape(-1, 2)
    vorm.append('M' + ' L'.join(f'{px},{py}' for px, py in p) + 'Z')
def lijn(p, q, n=6, a=.12, b=.9):
    out = []
    for i in range(n):
        t = a + (b - a) * i / (n - 1)
        x1, y1 = p[0][0] + (p[1][0] - p[0][0]) * t, p[0][1] + (p[1][1] - p[0][1]) * t
        x2, y2 = q[0][0] + (q[1][0] - q[0][0]) * t, q[0][1] + (q[1][1] - q[0][1]) * t
        out.append(f'<path d="M{x1:.0f},{y1 + 22:.0f} L{x2:.0f},{y2 - 8:.0f}"/>')
    return ''.join(out)
rib = lijn(((268, 146), (436, 86)), ((376, 398), (498, 372)))
svg = f'''<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path class="hoofd" d="M259,136 C285,205 335,290 365,370 C385,425 382,500 358,565 C335,625 290,652 250,672 C222,688 214,725 228,744 C240,756 300,754 360,752 C410,750 440,742 462,712 C490,670 512,632 545,585 C575,545 596,505 592,462 C588,430 568,412 540,396 C518,384 506,360 498,320 C485,250 465,160 440,70"/>
<ellipse class="hoofd" cx="349" cy="101" rx="96" ry="21" transform="rotate(-23 349 101)"/>
<g class="fijn">{rib}
<path d="M378,404 C420,392 468,380 506,372"/>
<path d="M462,396 C485,440 494,500 482,556"/>
<path d="M292,650 C305,690 302,725 292,752"/>
<path d="M392,702 C428,694 456,672 472,640"/>
<path d="M412,664 C440,654 460,632 474,604"/>
</g>
<g class="vul">{''.join(f'<path d="{d}"/>' for d in vorm)}</g>
</g>'''
(HERE / 'sok.svgfrag').write_text(svg, encoding='utf-8')
(HERE / 'controle.html').write_text(f'''<html><body style="margin:0;background:url(../../bron/ad6_ref_sok_wit_productfoto.png) 0 0/800px 800px">
<svg width="800" height="800" viewBox="0 0 800 800" style="position:absolute;left:0;top:0">
<style>.hoofd{{stroke:#e00;stroke-width:5}} .fijn{{stroke:#e00;stroke-width:3}} .vul path{{fill:#e00}}</style>{svg}</svg></body></html>''', encoding='utf-8')
print(len(vorm), 'donkere vormen')
