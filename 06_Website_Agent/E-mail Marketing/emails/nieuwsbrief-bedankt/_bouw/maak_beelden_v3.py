# Beelden voor nieuwsbrief-bedankt FINAL (V3, 26-11-2026). Alleen eigen beelden uit HiGripMedia (originelen blijven onaangeroerd).
# Gebruik: py -3.12 maak_beelden_v3.py   -> schrijft ../assets/higrip-nieuwsbrief-bedankt-final-*.jpg en vult ../assets/_teksten.json aan.
# Alles op 2x (retina), breedte 600 px, achtergrond #0A0A0A. Poppins uit 04_Social_Agent/Visuele Productie/Meta-batch-2026-11/fonts.
# Bestaande beelden (intro, knop, notitie) uit V2 blijven ongewijzigd en worden hergebruikt.
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

HIER = Path(__file__).resolve().parent
ASSETS = HIER.parent / "assets"
FONTS = HIER.parents[4] / "04_Social_Agent/Visuele Productie/Meta-batch-2026-11/fonts"
MEDIA = Path("C:/Users/lars/HiGripMedia/Content - HÏ Grip")
TVB = MEDIA / "Campagnes _ Events/FOTO'S TVB OPEN 2026"
PRODUCT = MEDIA / "Productfoto's/PERFORMANCE GRIP SOCKS 2.0"
X = 2
W = 600
BG, WHITE, VOLT, GREY = (10, 10, 10), (255, 255, 255), (204, 255, 0), (144, 145, 148)
MAN = {}


def font(w, s):
    return ImageFont.truetype(str(FONTS / f"Poppins-{w}.ttf"), int(s * X))


def donker(im, vanaf, tot, a0, a1, kleur=BG):
    """Zwart verloop over de volle breedte tussen y=vanaf en y=tot (px op 2x); alpha 0-255."""
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for y in range(im.size[1]):
        t = min(1, max(0, (y - vanaf) / max(1, tot - vanaf)))
        d.line([(0, y), (im.size[0], y)], fill=int(a0 + (a1 - a0) * t))
    return Image.composite(Image.new("RGB", im.size, kleur), im, m)


def donker_zij(im, tot_x, a0, a1, kleur=BG):
    """Zwart verloop van links (a0) naar x=tot_x (a1)."""
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for x in range(im.size[0]):
        t = min(1, max(0, x / max(1, tot_x)))
        d.line([(x, 0), (x, im.size[1])], fill=int(a0 + (a1 - a0) * t))
    return Image.composite(Image.new("RGB", im.size, kleur), im, m)


def zijrand(im, breed=34):
    """Laat de linker- en rechterrand van de foto 34 px uitlopen in het zwart, zodat er op desktop geen harde rand naast de zwarte achtergrond staat."""
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for i in range(breed * X):
        a = int(255 * (1 - i / (breed * X)) ** 1.6)
        d.line([(i, 0), (i, im.size[1])], fill=a)
        d.line([(im.size[0] - 1 - i, 0), (im.size[0] - 1 - i, im.size[1])], fill=a)
    return Image.composite(Image.new("RGB", im.size, BG), im, m)


def tekst(im, xy, t, f, kleur, blur=16, alpha=140):
    """Tekst met zachte schaduw, zodat hij op het beeld leesbaar blijft."""
    laag = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text(xy, t, font=f, fill=(0, 0, 0, alpha), anchor="la")
    laag = laag.filter(ImageFilter.GaussianBlur(blur))
    im.paste(laag, (0, 0), laag)
    ImageDraw.Draw(im).text(xy, t, font=f, fill=kleur, anchor="la")


def bewaar(im, naam, tekst_alt, soort, bron=None):
    bestand = f"higrip-nieuwsbrief-bedankt-{naam}.jpg"
    im.convert("RGB").save(ASSETS / bestand, quality=88, subsampling=0, optimize=True)
    w, h = im.size[0] // X, im.size[1] // X
    MAN[bestand] = {"soort": soort, "tekst": tekst_alt, "w": w, "h": h, **({"bron": bron} if bron else {})}
    print(f"   {bestand}  {w}x{h}  {(ASSETS / bestand).stat().st_size // 1024} KB")


def product(naam, breed_px):
    """Uitgeknipte productfoto: de alpha komt uit het origineel (PNG), er wordt niets zelf vrijgesteld."""
    p = Image.open(PRODUCT / naam).convert("RGBA")
    p = p.crop(p.getchannel("A").getbbox())
    return p.resize((breed_px, int(p.height * breed_px / p.width)), Image.LANCZOS)


def plak(basis, laag, xy, hoek=0):
    """Plakt een RGBA-laag met zachte slagschaduw; xy = linksboven van de geroteerde laag."""
    if hoek:
        laag = laag.rotate(hoek, resample=Image.BICUBIC, expand=True)
    a = laag.getchannel("A").point(lambda v: int(v * .7))
    s = Image.new("RGBA", laag.size, (0, 0, 0, 0))
    s.putalpha(a)
    s = s.filter(ImageFilter.GaussianBlur(24))
    basis.paste(s, (xy[0] + 8, xy[1] + 30), s)
    basis.paste(laag, xy, laag)


def foto_bewerkt(pad, grijs=False):
    f = Image.open(pad).convert("RGB")
    f = ImageEnhance.Contrast(f).enhance(1.12)
    f = ImageEnhance.Color(f).enhance(0 if grijs else .85)
    return ImageEnhance.Brightness(f).enhance(.9)


# ------------------------------------------------------------ hero
def hero():
    """KC8A0104: twee benen met HÏ Grip-sokken, geen gezicht. De titel staat in het zwart boven de sokken en loopt over de bovenbenen."""
    H, FOTO_Y, FOTO_H = 820, 40, 780
    f = foto_bewerkt(TVB / "20260719-KC8A0104.jpg")
    f = f.resize((W * X, int(f.height * W / f.width) * X), Image.LANCZOS).crop((0, 0, W * X, FOTO_H * X))
    im = Image.new("RGB", (W * X, H * X), BG)
    im.paste(f, (0, FOTO_Y * X))
    im = donker(im, 0, 330 * X, 255, 0)
    im = donker(im, int(H * .90 * X), H * X, 0, 255)
    im = zijrand(im)
    d = ImageDraw.Draw(im)
    f1, f2 = font("ExtraBold", 66), font("ExtraBold", 150)
    tekst(im, (36 * X, 34 * X), "JE EERSTE", f1, WHITE)
    tekst(im, (30 * X, 78 * X), "STAP", f2, VOLT)
    tekst(im, (36 * X, 232 * X), "IS GEZET", f1, WHITE)
    bb = d.textbbox((36 * X, 232 * X), "IS GEZET", font=f1, anchor="la")
    d.text((bb[2] + 2 * X, 232 * X), ".", font=f1, fill=VOLT, anchor="la")
    bewaar(im, "final-hero", "Je eerste stap is gezet. Twee sporters met witte HÏ Grip-gripsokken en sportschoenen op een gravelbaan.", "foto",
           "Campagnes _ Events/FOTO'S TVB OPEN 2026/20260719-KC8A0104.jpg")

def wrap(d, t, f, maxbreed):
    regels, cur = [], ""
    for wd in t.split():
        probe = (cur + " " + wd).strip()
        if d.textbbox((0, 0), probe, font=f)[2] > maxbreed * X and cur:
            regels.append(cur); cur = wd
        else:
            cur = probe
    regels.append(cur)
    return regels


def band():
    """Fotoband met 3500+ en de sokken die over de onderrand heen de stappen in komen. Tekst >= 20 px op 600 (13 px op een telefoon van 390)."""
    HB = 330
    stappen = [("01", "Aangemeld", "Vandaag. Deze mail is je bevestiging."),
               ("02", "Elke drie weken één mail", "Met inhoud waar je in je sport wat aan hebt."),
               ("03", "Jij bepaalt", "Afmelden kan altijd, via de link onderaan elke mail.")]
    kopf, bodyf, TX, TMAX = font("SemiBold", 25), font("Regular", 21), 98, 466
    meet = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    y0 = HB + 70
    blokken, y = [], y0 + 52
    for nr, kop, tx in stappen:
        r = wrap(meet, tx, bodyf, TMAX)
        blokken.append((y, nr, kop, r))
        y += 8 + 34 + 30 * len(r) + 34
    H = y + 6
    im = Image.new("RGB", (W * X, H * X), BG)
    f = foto_bewerkt(TVB / "20260719-KC8A0061.jpg", grijs=True)
    f = ImageOps.fit(f, (W * X, HB * X), Image.LANCZOS, centering=(.5, .62))
    f = donker_zij(f, 480 * X, 225, 30)
    f = donker(f, int(HB * .80 * X), HB * X, 0, 255)
    f = zijrand(f)
    im.paste(f, (0, 0))
    tekst(im, (28 * X, 24 * X), "3500+", font("ExtraBold", 128), VOLT, blur=20, alpha=170)
    tekst(im, (36 * X, 184 * X), "sporters gingen je voor.", font("SemiBold", 25), WHITE)
    tekst(im, (36 * X, 224 * X), "Nu is het jouw beurt.", font("SemiBold", 25), WHITE)
    d = ImageDraw.Draw(im)
    d.text((36 * X, y0 * X), "ZO GAAT HET VERDER", font=font("SemiBold", 16), fill=GREY, anchor="la")
    for yy, nr, kop, r in blokken:
        d.text((36 * X, yy * X), nr, font=font("ExtraBold", 44), fill=VOLT, anchor="la")
        d.text((TX * X, (yy + 4) * X), kop, font=kopf, fill=WHITE, anchor="la")
        for i, regel in enumerate(r):
            d.text((TX * X, (yy + 42 + 30 * i) * X), regel, font=bodyf, fill=GREY, anchor="la")
    p = product("Performance Gripsokken 2.0 Wit 5-pack productfoto ZA.png", 224 * X)
    plak(im, p, (int(362 * X), int((HB - 214) * X)), hoek=-9)
    bewaar(im, "final-band",
           "3500+ sporters gingen je voor. Nu is het jouw beurt. Zo gaat het verder: 01 Aangemeld. Vandaag. Deze mail is je bevestiging. "
           "02 Elke drie weken één mail. Met inhoud waar je in je sport wat aan hebt. 03 Jij bepaalt. Afmelden kan altijd, via de link onderaan elke mail. "
           "Vijf witte HÏ Grip-gripsokken in waaiervorm.", "foto",
           "Campagnes _ Events/FOTO'S TVB OPEN 2026/20260719-KC8A0061.jpg + Productfoto's/PERFORMANCE GRIP SOCKS 2.0/Wit 5-pack productfoto ZA.png")


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    hero()
    band()
    out = ASSETS / "_teksten.json"
    cur = json.loads(out.read_text(encoding="utf-8"))
    cur.update(MAN)
    out.write_text(json.dumps(cur, indent=1, ensure_ascii=False), encoding="utf-8")
