# V2 kortingscode verloopt (automatische herinnering; platform [CHECK] vermoedelijk SendWILL), 26-11-2026.
# Familie van orderbevestiging/optie-d-statusbalk.html. Uitgangsversie: B ("in één klik", aanbevolen in rapport.md).
# Doel: eerlijke herinnering, frictie weg. Geen nepdeadline, geen aftelklok, geen "laatste kans". Eén productfoto bovenaan voor sfeer; de code blijft de held.
# Beeldtaal uit HiGripMedia/Content - HÏ Grip/Emailmarketing/DISCOUNT REMINDER #1.png (korte kop, code groot op zwart); de "10% OFF"
# uit dat voorbeeld is NIET overgenomen: code, waarde en einddatum komen uit het verzendsysteem (hg_-placeholders, [CHECK]).
# Variabelen gelijk aan A/B/C: hg_voornaam, hg_kortingscode, hg_korting_waarde, hg_einddatum, hg_afmeld_url (PLACEHOLDERS).
# Bouwen: py -3.12 beelden_v2.py kortingscode-verloopt && py -3.12 bouw_v2.py kortingscode-verloopt && py -3.12 render_v2.py kortingscode-verloopt
import importlib

import basis_v2 as v2
import v2_extra_fase2a as x

V1 = importlib.import_module("kortingscode-verloopt")
NAAM = "kortingscode-verloopt"
PRELUDE = V1.PRELUDE   # voornaam, kortingscode, korting_waarde, einddatum (= code_einddatum), afmeld_url, code_url
SHOP = V1.SHOP
FOTO_BRON = "Productfoto's/PERFORMANCE GRIP SOCKS/IMG_1551.JPG"   # eigen productfoto, gripsok in het licht op zwart, geen persoon
FOTO_ALT = "Een witte HÏ Grip-gripsok met het grippatroon op de zool, in het licht op een zwarte achtergrond"

# ---------- tekst in beeld ----------
TITEL = (["JE CODE", "WERKT NOG"], ".")
INTRO = ["Eén klik op de knop en je code wordt", "bij het afrekenen automatisch toegepast.", "Overtypen hoeft niet."]
KNOP = "Gebruik je code"
NOTITIE = ["Twijfel je nog over je maat? Mail ons op", "info@higrip.nl, dan helpen we je kiezen."]
VOET = ["Je ontvangt deze e-mail omdat je een kortingscode", "van HÏ Grip hebt en je aangemeld bent voor onze mails."]


def BEELDEN(g):
    g.foto(FOTO_BRON, "foto", 552, 260, FOTO_ALT, focus=(0.5, 0.5))
    g.titel(*TITEL)
    g.intro(INTRO)
    g.knop(KNOP)
    g.notitie(NOTITIE)
    g.link("Shop", "shop")
    g.link("Afmelden", "afmelden")
    g.voet(VOET)


def _alt(r):
    return " ".join(r)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    onder = ('Werkt de knop niet? Vul <strong ' + x.WIT + 'overflow-wrap:anywhere;word-break:break-word;">{{ kortingscode }}</strong> in bij het afrekenen.')
    code = (v2.aanhef("deze code is nog van jou.", "Deze code is nog van jou.")
            + x.ruimte(18)
            + '<div style="border-top:1px solid ' + v2.LINE + ';padding-top:18px;">' + x.code_paneel(onder) + '</div>')
    eerlijk = x.tekst("{% if einddatum != '' %}Gebruik je hem niet, dan vervalt hij na {{ einddatum }}. Meer is er niet."
                      "{% else %}Gebruik je hem niet, dan vervalt hij vanzelf. Meer is er niet.{% endif %}", grootte=14)
    rijen = [
        v2.logo_v2(),
        v2.rij(v2.beeld(e("foto"), 552, 260, FOTO_ALT, "{{ code_url }}", extra="border-radius:18px;"), pad="32px 24px 0"),
        v2.rij('<div>' + v2.beeld(e("titel"), 520, v2.maat(NAAM, "titel")[1], "Je code werkt nog.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), 335, v2.maat(NAAM, "intro")[1], _alt(INTRO)) + '</div>', pad="36px 40px 32px"),
        v2.paneel(code),
        v2.knop_v2(e("knop"), 280, KNOP, "{{ code_url }}", pad="32px 40px 0"),
        v2.rij(eerlijk, pad="16px 40px 0"),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], _alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        v2.usp_strip_v2([(v2.eigen("verlaten-checkout", "usp-gratis"), "Gratis verzending vanaf €35", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-verzending"), "1 werkdag verzonden", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID)], pad="32px 24px 0"),
        v2.footer_v2([(e("link-shop"), v2.maat(NAAM, "link-shop")[0], "Shop", SHOP),
                      v2.LINK_VERZENDING,
                      (e("link-afmelden"), v2.maat(NAAM, "link-afmelden")[0], "Afmelden", "{{ afmeld_url }}")],
                     e("voet"), v2.maat(NAAM, "voet")[1], "Ga door waar anderen stoppen. " + _alt(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="{% if einddatum != '' %}Je code werkt nog tot {{ einddatum }}{% else %}Je code werkt nog{% endif %}",
                preheader="Eén klik: je code wordt bij het afrekenen automatisch toegepast.",
                titel="Je code werkt nog | HÏ Grip", rijen=rijen, extra_css=x.CODE_CSS)
