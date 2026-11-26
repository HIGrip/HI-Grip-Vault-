# Tekstbeelden V4 (26-11-2026). Bouwt voort op beelden_v2.Generator (zelfde Poppins, 2x, #0A0A0A, zelfde maten als de mal)
# en voegt toe: automatisch afbreken (titel, intro, blok), een uitlegblok met kop en tekstlink, footerregels V3 en het
# AANVULLEN van een bestaand manifest (V2-beelden en hun regels blijven staan; alleen *-v4-* en higrip-mail-* worden geschreven).
# Per mail:   py -3.12 bouw_v4.py <mail>   (roept BEELDEN(g) uit mails/v4_<mail>.py aan)
# Gedeeld:    py -3.12 gedeeld_v4.py       (schrijft ../_gedeeld/assets/higrip-mail-*.jpg, één keer voor alle mails)
import json

from PIL import Image, ImageDraw

import beelden_v2 as bv2
from beelden_v2 import BG, GREY, VOLT, WHITE, X, font, tw


class Generator4(bv2.Generator):
    def __init__(self, mail, out=None, prefix=None):
        self.mail = mail
        self.prefix = prefix or ("higrip-" + mail + "-v4-")
        self.out = out or (bv2.v2.OUTPUT / mail / "assets")
        self.out.mkdir(parents=True, exist_ok=True)
        self.manifest = {}

    def _save(self, im, naam, tekst, soort="tekst", bron=None):
        bestand = self.prefix + naam + ".jpg"
        im.save(self.out / bestand, quality=92 if soort == "tekst" else 86, subsampling=0 if soort == "tekst" else 2, optimize=True)
        w, h = im.size[0] // X, im.size[1] // X
        self.manifest[bestand] = {"soort": soort, "tekst": tekst, "w": w, "h": h, **({"bron": bron} if bron else {})}
        print(f"   {bestand}  {w}x{h}  {(self.out / bestand).stat().st_size // 1024} KB  {tekst[:70]}")
        return bestand, w, h

    def bewaar_manifest(self):
        """Vult het bestaande manifest aan. Een bestaand niet-V4-bestand wordt nooit overschreven."""
        p = self.out / "_teksten.json"
        oud = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
        for k in self.manifest:
            assert k.startswith(self.prefix), f"{k}: hoort niet bij {self.prefix}"
        oud.update(self.manifest)
        p.write_text(json.dumps(oud, ensure_ascii=False, indent=1), encoding="utf-8")
        print("   manifest aangevuld", p, f"({len(self.manifest)} V4-regels)")

    # -- hulp --
    @staticmethod
    def breek(t, f, w):
        d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
        regels, nu = [], ""
        for woord in t.split():
            proef = (nu + " " + woord).strip()
            if tw(d, proef, f) <= w * X:
                nu = proef
            else:
                regels.append(nu)
                nu = woord
        regels.append(nu)
        return regels

    def zet_tekst(self, naam, tekst):
        """Alt/manifesttekst zoals de mal (zinsvorm), bv. statusbalk 'Bevestigd. Daarna: verzonden, bezorgd.'"""
        self.manifest[self.prefix + naam + ".jpg"]["tekst"] = tekst

    # -- onderdelen --
    def titel_auto(self, tekst, accent=".", naam="titel"):
        """Hoofdletters, 1 of 2 regels (zoals de mal: 520x96 bij 2 regels). Alt in zinsvorm, zoals de mal."""
        f = font("ExtraBold", 40)
        regels = self.breek(tekst.upper() + accent, f, 520)
        regels[-1] = regels[-1][: -len(accent)] if accent else regels[-1]
        r = self.titel(regels, accent=accent, naam=naam)
        self.zet_tekst(naam, tekst + accent)
        return r

    def intro_auto(self, tekst, naam="intro"):
        return self.intro(self.breek(tekst, font("Regular", 15), 335), naam=naam)

    def blok(self, kop, tekst, naam, link=None, w=335):
        """Uitlegblok, links uitgelijnd: kop wit SemiBold 15, tekst grijs Regular 15, optioneel een slotlink wit onderstreept."""
        fk, f = font("SemiBold", 15), font("Regular", 15)
        regels = self.breek(tekst, f, w) if tekst else []
        h = (24 if kop else 0) + 24 * len(regels) + (28 if link else 0) + 4
        im, d = self._canvas(w, h)
        y = 0
        if kop:
            self._past(d, kop, fk, w, naam)
            d.text((0, y), kop, font=fk, fill=WHITE); y += 24 * X
        for t in regels:
            d.text((0, y), t, font=f, fill=GREY); y += 24 * X
        if link:
            y += 4 * X
            self._past(d, link, fk, w, naam)
            d.text((0, y), link, font=fk, fill=WHITE)
            d.line([(0, y + 21 * X), (tw(d, link, fk), y + 21 * X)], fill=WHITE, width=X)
        return self._save(im, naam, " ".join(([kop] if kop else []) + regels + ([link] if link else [])))

    def notitie_auto(self, tekst, naam="notitie"):
        return self.notitie(self.breek(tekst, font("Regular", 15), 335), naam=naam)

    def footerregel(self, tekst, naam, onderstreep=None, volt=None, w=335, h=29):
        """Eén footerregel V3: wit, 12 px, gecentreerd, regelafstand 29 px. onderstreep = woord dat onderstreept wordt,
        volt = teken dat in Volt staat (Ï in HÏ Grip)."""
        im, d = self._canvas(w, h)
        f = font("Regular", 12)
        self._past(d, tekst, f, w, naam)
        x0 = (w * X - tw(d, tekst, f)) // 2
        y = (h * X - int(12 * X * 1.5)) // 2
        if volt and volt in tekst:
            a, bb = tekst.split(volt, 1)
            d.text((x0, y), a, font=f, fill=WHITE)
            x = x0 + tw(d, a, f)
            d.text((x, y), volt, font=f, fill=VOLT)
            d.text((x + tw(d, volt, f), y), bb, font=f, fill=WHITE)
        else:
            d.text((x0, y), tekst, font=f, fill=WHITE)
        if onderstreep and onderstreep in tekst:
            a = tekst.rsplit(onderstreep, 1)[0]
            x = x0 + tw(d, a, f)
            d.line([(x, y + 17 * X), (x + tw(d, onderstreep, f), y + 17 * X)], fill=WHITE, width=X)
        return self._save(im, naam, tekst)
