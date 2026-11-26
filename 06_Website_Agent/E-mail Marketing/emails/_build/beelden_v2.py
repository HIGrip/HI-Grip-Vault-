# Tekstbeelden en foto's voor de V2-klantmails, in de stijl van orderbevestiging/_build/beelden_d.py:
# Poppins, alles op 2x, achtergrond #0A0A0A, dezelfde maten (titel 520 breed ExtraBold 40, intro 335 Regular 15,
# statusbalk 335x60, knop 280x52 SemiBold 15, notitie 335 breed, USP 110x84, footerlink hoogte 20, voet 335 Regular 11).
# Gebruik:  py -3.12 beelden_v2.py <mailnaam>
#   draait BEELDEN(g) uit mails/v2_<mailnaam>.py, schrijft ../<mailnaam>/assets/higrip-<mailnaam>-<onderdeel>.jpg
#   en ../<mailnaam>/assets/_teksten.json (tekst in beeld per bestand; check.py vergelijkt de alt daarmee).
# Een regel die niet past, stopt het script (geen afgesneden tekst). Originele foto's worden nooit gewijzigd.
import importlib
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
sys.path.insert(0, str(HIER / "mails"))
import basis_v2 as v2  # noqa: E402

F = HIER.parents[3] / "04_Social_Agent/Visuele Productie/Meta-batch-2026-11/fonts"
MEDIA = Path(r"C:/Users/lars/HiGripMedia/Content - HÏ Grip")
X = 2
BG, WHITE, VOLT, GREY, LINE, RING = (10, 10, 10), (255, 255, 255), (204, 255, 0), (144, 145, 148), (44, 44, 46), (85, 86, 90)


def font(w, size):
    return ImageFont.truetype(str(F / f"Poppins-{w}.ttf"), size * X)


def tw(d, t, f):
    b = d.textbbox((0, 0), t, font=f)
    return b[2] - b[0]


class Generator:
    """Eén generator per mail. Elke methode schrijft één jpg en noteert de tekst in het manifest."""

    def __init__(self, mail):
        self.mail = mail
        self.out = v2.OUTPUT / mail / "assets"
        self.out.mkdir(parents=True, exist_ok=True)
        self.manifest = {}

    # -- hulp --
    def _canvas(self, w, h):
        im = Image.new("RGB", (w * X, h * X), BG)
        return im, ImageDraw.Draw(im)

    def _past(self, d, t, f, w, wat):
        if tw(d, t, f) > w * X:
            raise SystemExit(f"FOUT {self.mail}/{wat}: '{t}' is {tw(d, t, f) // X}px breed, max {w}px. Breek de regel anders af.")

    def _save(self, im, naam, tekst, soort="tekst", bron=None):
        bestand = f"higrip-{self.mail}-{naam}.jpg"
        im.save(self.out / bestand, quality=92 if soort == "tekst" else 86, subsampling=0 if soort == "tekst" else 2, optimize=True)
        w, h = im.size[0] // X, im.size[1] // X
        self.manifest[bestand] = {"soort": soort, "tekst": tekst, "w": w, "h": h, **({"bron": bron} if bron else {})}
        print(f"   {bestand}  {w}x{h}  {soort}: {tekst[:70]}")
        return bestand, w, h

    # -- onderdelen --
    def titel(self, regels, accent=".", naam="titel", w=520, size=40, lh=46):
        """Kop in hoofdletters, gecentreerd, wit; het slotteken (accent) in Volt, zoals 'BEVESTIGD.'."""
        im, d = self._canvas(w, lh * len(regels) + (size + 10 - lh if size + 10 > lh else 4))
        f = font("ExtraBold", size)
        for i, regel in enumerate(regels):
            laatste = i == len(regels) - 1
            volledig = regel + (accent if laatste else "")
            self._past(d, volledig, f, w, naam)
            x = (w * X - tw(d, volledig, f)) // 2
            d.text((x, i * lh * X), regel, font=f, fill=WHITE)
            if laatste and accent:
                d.text((x + tw(d, regel, f), i * lh * X), accent, font=f, fill=VOLT)
        return self._save(im, naam, " ".join(regels) + accent)

    def intro(self, regels, naam="intro", w=335):
        im, d = self._canvas(w, 26 * len(regels))
        f = font("Regular", 15)
        for i, t in enumerate(regels):
            self._past(d, t, f, w, naam)
            d.text(((w * X - tw(d, t, f)) // 2, i * 25 * X), t, font=f, fill=GREY)
        return self._save(im, naam, " ".join(regels))

    def status(self, labels, gedaan, huidig=None, naam="status"):
        """Statusbalk 335x60 met drie stappen. gedaan = aantal stappen met Volt-vinkje; huidig = index met Volt-ring en wit label."""
        W, H = 335, 60
        im, d = self._canvas(W, H)
        xs = [52, 167, 283]
        cy, r = 12 * X, 12 * X
        for i, (a, b) in enumerate(zip(xs, xs[1:])):
            kleur = VOLT if i + 1 < gedaan else LINE
            d.line([((a + 12) * X + 6, cy), ((b - 12) * X - 6, cy)], fill=kleur, width=2 * X)
        for i, x in enumerate(xs):
            if i < gedaan:
                d.ellipse((x * X - r, cy - r, x * X + r, cy + r), fill=VOLT)
                k = r / 12
                d.line([(x * X - 5 * k, cy), (x * X - 1.5 * k, cy + 3.5 * k), (x * X + 5.5 * k, cy - 4 * k)], fill=BG, width=int(2.6 * k), joint="curve")
            else:
                d.ellipse((x * X - r, cy - r, x * X + r, cy + r), outline=VOLT if i == huidig else RING, width=2 * X)
        for i, (x, t) in enumerate(zip(xs, labels)):
            sterk = i < gedaan or i == huidig
            f = font("SemiBold" if sterk else "Regular", 13)
            kleur = VOLT if i < gedaan else (WHITE if i == huidig else GREY)
            d.text((x * X - tw(d, t, f) // 2, 34 * X), t, font=f, fill=kleur)
        return self._save(im, naam, " ".join(labels))

    def knop(self, tekst, naam="knop", w=280, h=52, size=15):
        """Witte omlijnde pill met chevron (zoals knop-bestelling). Nooit Volt-gevuld."""
        im, d = self._canvas(w, h)
        d.rounded_rectangle((X, X, w * X - X, h * X - X), radius=h * X // 2, outline=WHITE, width=2 * X)
        f, fc = font("SemiBold", size), font("SemiBold", size + 4)
        tot = tw(d, tekst, f) + 8 * X + tw(d, "›", fc)
        if tot > (w - 40) * X:
            raise SystemExit(f"FOUT {self.mail}/{naam}: knoptekst te lang voor {w}px")
        x = (w * X - tot) // 2
        y = (h * X - size * X * 1.45) // 2
        d.text((x, y), tekst, font=f, fill=WHITE)
        d.text((x + tw(d, tekst, f) + 8 * X, y - 3 * X), "›", font=fc, fill=WHITE)
        return self._save(im, naam, tekst)

    def notitie(self, regels, naam="notitie", groet="Vriendelijke groet,", wie="Lars Cretz", rol="Co-founder HÏ Grip", w=335):
        """Persoonlijke notitie, links uitgelijnd zoals optie D. info@higrip.nl in een regel wordt wit en onderstreept."""
        hoogte = 24 * len(regels) + 18 + 26 + 22 + 40
        im, d = self._canvas(w, hoogte)
        f, fb, fs = font("Regular", 15), font("Bold", 15), font("Regular", 13)
        y = 0
        mail = v2.CONTACT
        for t in regels:
            self._past(d, t, f, w, naam)
            if mail in t:
                a, b = t.split(mail, 1)
                d.text((0, y), a, font=f, fill=GREY); x = tw(d, a, f)
                d.text((x, y), mail, font=f, fill=WHITE)
                d.line([(x, y + 21 * X), (x + tw(d, mail, f), y + 21 * X)], fill=WHITE, width=X)
                d.text((x + tw(d, mail, f), y), b, font=f, fill=GREY)
            else:
                d.text((0, y), t, font=f, fill=GREY)
            y += 24 * X
        y += 18 * X
        d.text((0, y), groet, font=f, fill=GREY); y += 26 * X
        d.text((0, y), wie, font=fb, fill=WHITE); y += 22 * X
        d.text((0, y), rol, font=fs, fill=GREY)
        return self._save(im, naam, " ".join(regels + [groet, wie, rol]))

    def usp(self, groot, klein, naam):
        """USP-vak 110x84: groot in Volt, klein grijs en onderstreept (het vak is een link)."""
        W, H = 110, 84
        im, d = self._canvas(W, H)
        fg, fk = font("ExtraBold", 18), font("Regular", 12)
        self._past(d, groot, fg, W, naam); self._past(d, klein, fk, W, naam)
        d.text(((W * X - tw(d, groot, fg)) // 2, 18 * X), groot, font=fg, fill=VOLT)
        x = (W * X - tw(d, klein, fk)) // 2
        d.text((x, 48 * X), klein, font=fk, fill=GREY)
        d.line([(x, 64 * X), (x + tw(d, klein, fk), 64 * X)], fill=GREY, width=X)
        return self._save(im, "usp-" + naam, groot + " " + klein)

    def link(self, tekst, naam):
        f = font("Regular", 12)
        tmp = ImageDraw.Draw(Image.new("RGB", (1, 1)))
        w = tw(tmp, tekst, f) // X + 2
        im, d = self._canvas(w, 20)
        d.text((0, 1 * X), tekst, font=f, fill=GREY)
        return self._save(im, "link-" + naam, tekst)

    def voet(self, reden_regels, naam="voet", w=335):
        """'Ga door waar anderen stoppen.', de reden van de mail (eigen regels) en '© HÏ Grip', gecentreerd."""
        regels = ["Ga door waar anderen stoppen."] + reden_regels + ["© HÏ Grip"]
        im, d = self._canvas(w, 19 * len(regels))
        f = font("Regular", 11)
        for i, t in enumerate(regels):
            self._past(d, t, f, w, naam)
            d.text(((w * X - tw(d, t, f)) // 2, i * 19 * X), t, font=f, fill=GREY)
        return self._save(im, naam, " ".join(regels))

    def foto(self, bron_rel, naam, w, h, alt, focus=(0.5, 0.5), donker=0.0):
        """Eigen foto uit HiGripMedia/Content - HÏ Grip, bijgesneden tot w x h (op 2x). Alleen eigen beelden, geen stock.
        donker: 0..1, legt een zwarte laag over de foto zodat hij in de donkere mail valt. alt = beschrijving (geen tekst in beeld)."""
        src = ImageOps.exif_transpose(Image.open(MEDIA / bron_rel)).convert("RGB")
        im = ImageOps.fit(src, (w * X, h * X), Image.Resampling.LANCZOS, centering=focus)
        if donker:
            im = Image.blend(im, Image.new("RGB", im.size, BG), donker)
        return self._save(im, naam, alt, soort="foto", bron=bron_rel)

    def bewaar_manifest(self):
        p = self.out / "_teksten.json"
        p.write_text(json.dumps(self.manifest, ensure_ascii=False, indent=1), encoding="utf-8")
        print("   manifest", p)


def maak(mail):
    mod = importlib.import_module("v2_" + mail)
    g = Generator(mail)
    mod.BEELDEN(g)
    g.bewaar_manifest()
    return g


if __name__ == "__main__":
    for m in sys.argv[1:]:
        print("== beelden", m)
        maak(m)
