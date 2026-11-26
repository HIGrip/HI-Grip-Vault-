# Extra V2-onderdelen voor fase 2a (besteloverzicht, betaling-vereist, betaling-mislukt, bestelling-geannuleerd,
# kortingscode-verloopt, nieuwsbrief-bedankt), 25-11-2026. Bouwt alleen OP basis_v2.py en beelden_v2.py en wijzigt die niet.
# - lijst(g, ...): tekstbeeld met een label en 2-4 punten, elk met een Volt-vinkje (zelfde vinkje als de statusbalk).
#   Tekst gaat via g._save in het manifest, dus check.py vergelijkt de alt ermee.
# - bedrag_blok(), code_paneel(), regels_v2_korting(): live tekst in panelen (wit en grijs, geen Volt).
import basis_v2 as v2
import beelden_v2 as bv

LINK_BESTELLING = (v2.gedeeld("link-bestelling"), 86, "Mijn bestelling", "{{ order_status_url }}")
KNOP_BESTELLING = v2.gedeeld("knop-bestelling")   # "Bekijk je bestelling", 280x52, al in Shopify Bestanden
WIT = 'class="keep-white" style="color:#FFFFFF;'


# ---------- tekstbeeld: lijst met vinkjes ----------
def lijst(g, label, punten, naam="lijst", w=335):
    """label: kleine grijze hoofdletters (of ''). punten: [(kop, [regels])]; kop wit SemiBold 15, regels grijs Regular 14.
    Elk punt krijgt links een Volt-cirkel met donker vinkje. Past een regel niet: script stopt (beelden_v2-regel)."""
    inspring, lh_kop, lh_r, tussen = 34, 23, 21, 16
    hoogte = (26 if label else 0) + sum(lh_kop + lh_r * len(r) for _, r in punten) + tussen * (len(punten) - 1) + 6
    im, d = g._canvas(w, hoogte)
    X = bv.X
    fl, fk, fr = bv.font("SemiBold", 11), bv.font("SemiBold", 15), bv.font("Regular", 14)
    y = 0
    teksten = []
    if label:
        d.text((0, y), label.upper(), font=fl, fill=bv.GREY)
        teksten.append(label.upper())
        y += 26 * X
    for kop, regels in punten:
        cx, cy, r = 10 * X, y + 11 * X, 9 * X
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bv.VOLT)
        k = r / 12
        d.line([(cx - 5 * k, cy), (cx - 1.5 * k, cy + 3.5 * k), (cx + 5.5 * k, cy - 4 * k)], fill=bv.BG, width=max(2, int(2.6 * k)), joint="curve")
        g._past(d, kop, fk, w - inspring, naam)
        d.text((inspring * X, y), kop, font=fk, fill=bv.WHITE)
        teksten.append(kop)
        y += lh_kop * X
        for t in regels:
            g._past(d, t, fr, w - inspring, naam)
            d.text((inspring * X, y), t, font=fr, fill=bv.GREY)
            teksten.append(t)
            y += lh_r * X
        y += tussen * X
    return g._save(im, naam, " ".join(teksten))


def lijst_alt(label, punten):
    delen = ([label + ":"] if label else []) + [kop + " " + " ".join(r) for kop, r in punten]
    return " ".join(delen)


# ---------- live tekst ----------
def bedrag_blok(label_tekst, bedrag_liquid, sub_html=""):
    """Label + groot bedrag (wit, 34 px) + grijze regel; voor in een paneel. Geen Volt."""
    return (v2.label(label_tekst)
            + '<div class="keep-white" style="font-size:34px;line-height:40px;font-weight:800;color:#FFFFFF;padding-top:6px;white-space:nowrap;">' + bedrag_liquid + '</div>'
            + ('<div style="font-size:14px;line-height:22px;color:' + v2.MUTED + ';padding-top:6px;">' + sub_html + '</div>' if sub_html else ''))


def code_paneel(onder_html):
    """Kortingscode als held in een paneel: label, code groot (breekt af op mobiel), waarde/einddatum en een grijze regel.
    Werkt op de prelude-variabelen kortingscode, korting_waarde, en code_einddatum (allemaal strings)."""
    sub = ("{%- if korting_waarde != '' -%}{{ korting_waarde }} korting{%- endif -%}"
           "{%- if korting_waarde != '' and code_einddatum != '' -%} &middot; {% endif -%}"
           "{%- if code_einddatum != '' -%}geldig tot {{ code_einddatum }}{%- endif -%}")
    return (v2.label("Jouw code", "center")
            + '<div class="keep-white codem" style="font-size:28px;line-height:36px;font-weight:800;letter-spacing:.05em;color:#FFFFFF;text-align:center;'
              'padding:10px 0 0;overflow-wrap:anywhere;word-break:break-word;">{{ kortingscode }}</div>'
            + "{%- if korting_waarde != '' or code_einddatum != '' -%}"
              '<div class="keep-white" style="font-size:15px;line-height:22px;font-weight:600;color:#FFFFFF;text-align:center;padding-top:6px;">' + sub + '</div>'
              "{%- endif -%}"
            + '<div style="border-top:1px solid ' + v2.LINE + ';margin-top:16px;padding-top:14px;font-size:13px;line-height:20px;color:' + v2.MUTED + ';text-align:center;">'
            + onder_html + '</div>')


CODE_CSS = "@media only screen and (max-width:620px){.codem{font-size:24px!important;line-height:30px!important;letter-spacing:.04em!important;}}\n"


def regels_v2_korting(lus="{%- for line in line_items -%}"):
    """regels_v2() met de korting per regel uit line.applied_discounts (conceptorder, bron V) als grijze regel, niet in Volt."""
    h = v2.regels_v2(lus=lus)
    anker = "{%- if line.groups.size > 0 -%}"
    assert anker in h
    return h.replace(anker, "{%- for a in line.applied_discounts -%}<br>{{ a.title }} (−{{ a.amount | money }}){%- endfor -%}" + anker, 1)


def tekst(html, kleur=None, grootte=14, align="center", gewicht=400):
    """Korte live regel (alleen voor dynamische zinnen, bv. met datum of bestelnummer)."""
    k = kleur or v2.MUTED
    return ('<div style="font-size:' + str(grootte) + 'px;line-height:' + str(grootte + 8) + 'px;font-weight:' + str(gewicht) + ';color:' + k + ';text-align:' + align + ';">' + html + '</div>')


def ruimte(h=16):
    return '<div style="height:' + str(h) + 'px;font-size:0;line-height:0;">&nbsp;</div>'
