"""Bouwt html/ad6_bord.html: trainer bij het bord, stifttekst + stifttekening van de sok. Daarna: python render.py ad6_bord"""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
sok = (HERE / 'sok.svgfrag').read_text(encoding='utf-8')
S = 0.54           # schaal sok (800-ruimte -> canvas)
SX, SY = 278, 386  # plek op het bord
html = f'''<!DOCTYPE html>
<html lang="nl"><head><meta charset="utf-8">
<style>
@font-face {{ font-family: Poppins; font-weight: 700; src: url(../../Meta-batch-2026-11/fonts/Poppins-Bold.ttf); }}
@font-face {{ font-family: Poppins; font-weight: 800; src: url(../../Meta-batch-2026-11/fonts/Poppins-ExtraBold.ttf); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1350px; overflow: hidden; background: #111; }}
.foto {{ position: absolute; inset: 0; background: url(../bron/ad6_bord_trainer_basis.png) 0 0 / 1080px 1350px no-repeat; }}
svg.bord {{ position: absolute; left: 0; top: 0; mix-blend-mode: multiply; }}
.zwart {{ fill: #1d1d22; }} .rood {{ fill: #c8102e; }}
.hoofd {{ stroke: #1d1d22; stroke-width: 9; }} .fijn {{ stroke: #1d1d22; stroke-width: 6; }} .vul path {{ fill: #1d1d22; stroke: #1d1d22; stroke-width: 2.6; }}
</style></head><body>
<div class="foto"></div>
<svg class="bord" width="1080" height="1350" viewBox="0 0 1080 1350">
  <defs>
    <filter id="stift" x="-5%" y="-5%" width="110%" height="110%">
      <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="r"/>
      <feDisplacementMap in="SourceGraphic" in2="r" scale="3.2" xChannelSelector="R" yChannelSelector="G" result="d"/>
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="3" result="k"/>
      <feColorMatrix in="k" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -0.55 1.22" result="korrel"/>
      <feComposite in="d" in2="korrel" operator="in"/>
    </filter>
  </defs>
  <g filter="url(#stift)" opacity=".92">
    <g transform="rotate(-2.5 230 230)" font-family="Poppins" font-weight="800" letter-spacing="-2.5">
      <text class="zwart" x="232" y="282" font-size="80">Bestel nu</text>
      <text class="zwart" x="232" y="372" font-size="80">als team.</text>
    </g>
    <path d="M236 396 C 330 388, 470 380, 586 366" fill="none" stroke="#c8102e" stroke-width="7" stroke-linecap="round"/>
    <g transform="translate({SX} {SY}) scale({S})">{sok}</g>
    <g transform="rotate(-2 220 880)" font-family="Poppins">
      <text class="zwart" x="190" y="884" font-size="38" font-weight="700">vanaf</text>
      <text class="rood" x="338" y="898" font-size="76" font-weight="800" letter-spacing="-3">€13,95</text>
      <text class="zwart" x="372" y="950" font-size="36" font-weight="700">per paar</text>
      <path d="M452 818 C 530 816, 600 840, 594 878 C 588 918, 500 926, 414 920 C 340 914, 314 890, 324 860 C 336 826, 402 812, 482 814" fill="none" stroke="#c8102e" stroke-width="6" stroke-linecap="round"/>
    </g>
  </g>
</svg>
</body></html>'''
(HERE.parent / 'ad6_bord.html').write_text(html, encoding='utf-8')
print('ad6_bord.html')
