# Maakt de drie sociale footericonen (Simple Icons CC0-paden, monochroom wit) als set.
# Uitvoer: PNG transparant + JPG op #0A0A0A, 80x80. Gelijke optische hoogte, gecentreerd op bounding box.
import re, sys, io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

SI = Path(sys.argv[1]); OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
N = 80; S = 8; R = 1920
HOOGTE = 72   # van 80 px

def pad(n):
    return re.search(r' d="([^"]+)"', (SI / (n + ".svg")).read_text(encoding="utf-8")).group(1)

with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": R, "height": R})
    for n in ["instagram", "tiktok", "facebook"]:
        pg.set_content('<html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" '
                       f'width="{R}" height="{R}" viewBox="0 0 24 24"><path fill="#fff" d="{pad(n)}"/></svg></body></html>')
        big = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA")
        big = big.crop(big.getchannel("A").getbbox())
        k = HOOGTE * S / big.height          # gelijke hoogte (TikTok is smaller, zoals in de referentie)
        big = big.resize((round(big.width * k), round(big.height * k)), Image.LANCZOS)
        cv = Image.new("RGBA", (N * S, N * S), (0, 0, 0, 0))
        cv.alpha_composite(big, ((N * S - big.width) // 2, (N * S - big.height) // 2))
        im = cv.resize((N, N), Image.LANCZOS)
        im.save(OUT / f"higrip-mail-icoon-{n}.png", optimize=True)
        bg = Image.new("RGBA", (N, N), (10, 10, 10, 255)); bg.alpha_composite(im)
        bg.convert("RGB").save(OUT / f"higrip-mail-icoon-{n}.jpg", quality=95, subsampling=0, optimize=True)
        bb = im.getchannel("A").point(lambda v: 255 if v > 100 else 0).getbbox()
        print(n, "bbox", bb, "w", bb[2] - bb[0], "h", bb[3] - bb[1])
    br.close()
