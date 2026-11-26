# Extra tekstbeelden en blokken voor de V2-mails van de groep account en contact (fase 2d, 25-11-2026):
# account-bevestigd, accountuitnodiging, wachtwoord-resetten, contactformulier-bevestiging.
# beelden_v2.py en basis_v2.py zijn NIET gewijzigd; dit bestand bouwt erop voort met dezelfde Generator
# (zelfde fonts, 2x, achtergrond #0A0A0A, manifest _teksten.json), zodat check.py de alt ook hier controleert.
#
# Beelden:  kicker(), getal(), schemarij(), kader(), klein()
# HTML:     aanhef_rij(), fallback_v2(), footer_strak(), statisch()
import re

import basis_v2 as v2
from beelden_v2 import BG, GREY, LINE, VOLT, WHITE, X, font, tw

RING = (85, 86, 90)


# ---------- beelden (g = beelden_v2.Generator) ----------
def _spatie_tekst(d, xy, t, f, kleur, spatie):
    """Tekst met letterafstand (PIL kent geen letter-spacing). Geeft de eindpositie terug."""
    x, y = xy
    for ch in t:
        d.text((x, y), ch, font=f, fill=kleur)
        x += tw(d, ch, f) + spatie
    return x


def _spatie_breedte(d, t, f, spatie):
    return sum(tw(d, ch, f) + spatie for ch in t) - spatie


def kicker(g, tekst, naam="kicker", w=335):
    """'/// JE STAAT IN DE SELECTIE': schuine Volt-strepen (Design Elementen: raster-strepen, max. een per uiting)
    en een grijze regel in hoofdletters met letterafstand, gecentreerd."""
    im, d = g._canvas(w, 24)
    fs, ft = font("BlackItalic", 14), font("SemiBold", 12)
    sp = int(1.6 * X)
    t = tekst.upper()
    breed = tw(d, "///", fs) + 10 * X + _spatie_breedte(d, t, ft, sp)
    if breed > w * X:
        raise SystemExit(f"FOUT {g.mail}/{naam}: kicker te breed ({breed // X}px, max {w})")
    x = (w * X - breed) // 2
    d.text((x, 1 * X), "///", font=fs, fill=VOLT)
    _spatie_tekst(d, (x + tw(d, "///", fs) + 10 * X, 3 * X), t, ft, GREY, sp)
    return g._save(im, naam, "/// " + tekst)


def getal(g, groot, sterk, zacht, naam="getal", w=335):
    """Groot cursief getal in Volt (zoals 3500+ in versie C) met een witte en een grijze regel eronder, gecentreerd."""
    im, d = g._canvas(w, 150)
    fg, fb, fz = font("BlackItalic", 64), font("Bold", 20), font("Regular", 16)
    for t, f in ((groot, fg), (sterk, fb), (zacht, fz)):
        g._past(d, t, f, w, naam)
    d.text(((w * X - tw(d, groot, fg)) // 2, 0), groot, font=fg, fill=VOLT)
    d.text(((w * X - tw(d, sterk, fb)) // 2, 90 * X), sterk, font=fb, fill=WHITE)
    d.text(((w * X - tw(d, zacht, fz)) // 2, 118 * X), zacht, font=fz, fill=GREY)
    return g._save(im, naam, " ".join((groot, sterk, zacht)))


def schemarij(g, groot, titel, tekst, naam, w=335, lijn_boven=False):
    """Rij uit het 'wedstrijdschema': groot cursief getal in Volt links, witte titel en grijze regel rechts, lijn eronder."""
    H = 76
    im, d = g._canvas(w, H)
    fg, ft, fx = font("BlackItalic", 34), font("Bold", 16), font("Regular", 14)
    kol = 92
    g._past(d, groot, fg, kol - 8, naam)
    g._past(d, titel, ft, w - kol, naam)
    g._past(d, tekst, fx, w - kol, naam)
    d.text((0, 14 * X), groot, font=fg, fill=VOLT)
    d.text((kol * X, 15 * X), titel, font=ft, fill=WHITE)
    d.text((kol * X, 39 * X), tekst, font=fx, fill=GREY)
    if lijn_boven:
        d.line([(0, 0), (w * X, 0)], fill=LINE, width=X)
    d.line([(0, H * X - X), (w * X, H * X - X)], fill=LINE, width=X)
    return g._save(im, naam, " ".join((groot, titel, tekst)))


def kader(g, titel, regels, naam="kader", w=335):
    """Rustig kader (omlijnd, geen vulling, geen Volt-vlak) met een Volt-vinkje, witte titel en grijze regels.
    Voor geruststelling in een zakelijke mail (wachtwoord)."""
    H = 30 + 26 + 22 * len(regels) + 22
    im, d = g._canvas(w, H)
    d.rounded_rectangle((X, X, w * X - X, H * X - X), radius=16 * X, outline=RING, width=X)
    ft, fx = font("SemiBold", 16), font("Regular", 14)
    links = 58
    # vinkje in Volt-ring (zelfde vorm als de statusbalk)
    cx, cy, r = 30 * X, 40 * X, 11 * X
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=VOLT, width=2 * X)
    k = r / 12
    d.line([(cx - 5 * k, cy), (cx - 1.5 * k, cy + 3.5 * k), (cx + 5.5 * k, cy - 4 * k)], fill=VOLT, width=int(2.4 * k), joint="curve")
    g._past(d, titel, ft, w - links - 16, naam)
    d.text((links * X, 26 * X), titel, font=ft, fill=WHITE)
    y = 56
    for t in regels:
        g._past(d, t, fx, w - links - 16, naam)
        d.text((links * X, y * X), t, font=fx, fill=GREY)
        y += 22
    return g._save(im, naam, " ".join([titel] + regels))


def klein(g, regels, naam, w=335, size=12, kleur=GREY):
    """Kleine grijze regel(s), gecentreerd, bv. 'Werkt de knop niet? ...'."""
    lh = size + 8
    im, d = g._canvas(w, lh * len(regels))
    f = font("Regular", size)
    for i, t in enumerate(regels):
        g._past(d, t, f, w, naam)
        d.text(((w * X - tw(d, t, f)) // 2, i * lh * X), t, font=f, fill=kleur)
    return g._save(im, naam, " ".join(regels))


# ---------- HTML ----------
def aanhef_rij(met_naam, zonder_naam, pad="18px 40px 0"):
    """Live aanhef (naam is dynamisch), gecentreerd, wit 16 px. voornaam is altijd een string (PRELUDE_KLANT)."""
    return ('<tr><td align="center" class="px" style="padding:' + pad + ';text-align:center;">'
            '<div class="keep-white" style="font-size:16px;line-height:24px;color:#FFFFFF;text-align:center;">'
            '{% if voornaam != \'\' %}Hoi <strong style="font-weight:700;">{{ voornaam }}</strong>, ' + met_naam
            + '{% else %}' + zonder_naam + '{% endif %}</div></td></tr>')


def fallback_v2(label_src, label_h, label_alt, url_liquid, pad="22px 40px 0"):
    """Label als beeld, de link zelf als live tekst (dynamisch, breekt af op 375 px). Zelfde bestemming als de knop."""
    return ('<tr><td align="center" class="px" style="padding:' + pad + ';text-align:center;">'
            + v2.beeld(label_src, 335, label_h, label_alt)
            + '<div style="padding-top:6px;font-size:12px;line-height:18px;text-align:center;">'
            '<a href="' + url_liquid + '" style="color:' + v2.MUTED + ';text-decoration:underline;word-break:break-all;overflow-wrap:anywhere;">'
            + url_liquid + '</a></div></td></tr>')


def footer_strak(voet_src, voet_h, voet_alt):
    """Footer zonder winkel- of sociallinks (wachtwoord): alleen info@ en higrip.nl, daarna de voet."""
    links = [l for l in v2.LINKS_CONTACT if "instagram" not in l[0]]
    return ('<tr><td class="px" style="padding:40px 24px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid ' + v2.LINE + ';">'
            '<tr><td align="center" style="padding:32px 16px 40px;font-family:' + v2.FONT + ';">'
            + v2._linkrij(links, "0 auto")
            + '<div style="padding-top:20px;">' + v2.beeld(voet_src, 335, voet_h, voet_alt) + '</div>'
            '</td></tr></table></td></tr>')


def statisch(html):
    """Voor een mail zonder bekend verzendsysteem (contactformulier): Liquid-commentaar wordt HTML-commentaar.
    Faalt hard als er daarna nog Liquid in staat."""
    html = re.sub(r"\{%-?\s*comment\s*-?%\}(.*?)\{%-?\s*endcomment\s*-?%\}", lambda m: "<!--" + m.group(1) + "-->", html, flags=re.S)
    if re.search(r"\{\{|\{%", html):
        raise SystemExit("FOUT statische mail bevat nog Liquid")
    return html
