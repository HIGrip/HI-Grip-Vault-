# Maakt src/glyphs.js: Poppins-letters als kleine bitmaps (16 grijstinten), zodat de Worker zonder canvas of lettertype
# tekst kan tekenen. Alleen nodig als je de stijl (grootte, gewicht, schaal) wilt veranderen; glyphs.js staat er al.
# Lettertype: Poppins (SIL Open Font License 1.1), uit fontsource-poppins-5.1.0.tgz in HiGripMedia
# (Content - HÏ Grip/Designen/EDITMATERIAAL (pics&vids)/BRANDVIDS HUISSTIJL/BRANDVIDS (1SEC SHOTS)/higrip-video/fonts/).
# Gebruik: py -3.12 tools/maak_glyphs.py <map met poppins-latin-*-normal.woff>
import base64
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SCHAAL = 2  # beeld op 2x (scherp op telefoons), getoond op 520 px breed
# stijl: (gewicht, grootte in px op 1x)
STIJLEN = {
    "kop": (600, 19),     # "Je code is nog geldig tot ..." (op 390 px schaalt het beeld naar ~342 px: ~12,5 px)
    "cijfer": (800, 50),  # de getallen in de vakken (Volt)
    "label": (600, 13),   # DAGEN UREN MIN SEC
    "groot": (700, 26),   # "Deze code is verlopen"
    "sub": (500, 13),     # regel onder "verlopen"
}
TEKENS = "".join(chr(c) for c in range(32, 127)) + "ëéïÏ"


def main(fontmap):
    uit = {"schaal": SCHAAL, "stijlen": {}}
    for naam, (gewicht, grootte) in STIJLEN.items():
        font = ImageFont.truetype(str(Path(fontmap) / f"poppins-latin-{gewicht}-normal.woff"), grootte * SCHAAL)
        asc, desc = font.getmetrics()
        tekens = {}
        for t in {"cijfer": "0123456789", "label": " ABCDEFGHIJKLMNOPQRSTUVWXYZ"}.get(naam, TEKENS):
            adv = font.getlength(t)
            box = font.getbbox(t, anchor="ls")  # links, baseline
            box = [int(v) for v in box]
            w, h = max(0, box[2] - box[0]), max(0, box[3] - box[1])
            data = b""
            if w and h:
                im = Image.new("L", (w, h), 0)
                ImageDraw.Draw(im).text((-box[0], -box[1]), t, font=font, fill=255, anchor="ls")
                px = [round(v / 17) for v in im.tobytes()]  # 0..15
                if len(px) % 2:
                    px.append(0)
                data = bytes((px[i] << 4) | px[i + 1] for i in range(0, len(px), 2))
            tekens[t] = [round(adv, 2), box[0], box[1], w, h, base64.b64encode(data).decode()]
        uit["stijlen"][naam] = {"asc": asc, "desc": desc, "tekens": tekens}
    doel = Path(__file__).resolve().parent.parent / "src" / "glyphs.js"
    doel.parent.mkdir(exist_ok=True)
    doel.write_text("// Gegenereerd door tools/maak_glyphs.py (Poppins, SIL Open Font License 1.1). Niet met de hand wijzigen.\n"
                    "// Per teken: [voortgang, x-offset, y-offset t.o.v. baseline, breedte, hoogte, 4-bit alfa (base64)]\n"
                    "export const GLYPHS = " + json.dumps(uit, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print("geschreven:", doel, doel.stat().st_size, "bytes")


if __name__ == "__main__":
    main(sys.argv[1])
