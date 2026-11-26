# V2 nieuwsbrief bedankt (automatisering na aanmelding; platform [CHECK] vermoedelijk SendWILL), 26-11-2026.
# Familie van orderbevestiging/optie-d-statusbalk.html. Uitgangsversie: B ("Je eerste stap", commitment, aanbevolen in rapport.md).
# Doel: welkom, bevestigen, verwachting zetten (elke drie weken één mail, Feiten "Nieuwsbrief"). Foto mag (briefing V2).
# Beeldtaal uit HiGripMedia/Content - HÏ Grip/Emailmarketing/NEW SUBSCRIBERS #1-4.png (grote welkomstkop, lijst met vinkjes op zwart);
# NIET overgenomen: "10% korting" en de beloftes "exclusive deals / trends / behind the scenes" (staan niet in Feiten).
# Variabelen gelijk aan A/B/C: hg_voornaam, hg_kortingscode, hg_korting_waarde, hg_code_einddatum, hg_afmeld_url (PLACEHOLDERS, [CHECK]).
# Bouwen: py -3.12 beelden_v2.py nieuwsbrief-bedankt && py -3.12 bouw_v2.py nieuwsbrief-bedankt && py -3.12 render_v2.py nieuwsbrief-bedankt
import importlib

import basis_v2 as v2
import v2_extra_fase2a as x

V1 = importlib.import_module("nieuwsbrief-bedankt")
NAAM = "nieuwsbrief-bedankt"
PRELUDE = V1.PRELUDE   # voornaam, kortingscode, korting_waarde, code_einddatum, afmeld_url
SHOP = V1.SHOP
FOTO_BRON = "Productfoto's/PERFORMANCE GRIP SOCKS/IMG_1555.JPG"   # eigen productfoto, gripsokken op zwart, geen persoon
FOTO_ALT = "Een paar witte HÏ Grip-gripsokken met het grippatroon op de zool, in het licht op een zwarte achtergrond"

# ---------- tekst in beeld ----------
TITEL = (["JE EERSTE STAP", "IS GEZET"], ".")
INTRO = ["Elke sporter is ooit begonnen met", "de eerste stap. Die van jou is gezet:", "je bent aangemeld voor onze nieuwsbrief."]
LIJST_LABEL = "Zo gaat het verder"
LIJST = [("Aangemeld", ["Vandaag. Deze mail is je bevestiging."]),
         ("Elke drie weken één mail", ["Met inhoud waar je in je sport", "wat aan hebt."]),
         ("Jij bepaalt", ["Afmelden kan altijd, via de link", "onderaan elke mail."])]
KNOP = "Bekijk de gripsokken"
NOTITIE = ["Fijn dat je erbij bent. Vraag over je maat", "of over je sport? Mail ons op", "info@higrip.nl, dan helpen we je verder."]
USP_SPORTERS = ("3500+", "sporters")
VOET = ["Je ontvangt deze e-mail omdat je je aanmeldde", "voor de nieuwsbrief van HÏ Grip."]


def BEELDEN(g):
    g.foto(FOTO_BRON, "foto", 552, 300, FOTO_ALT, focus=(0.5, 0.5))
    g.titel(*TITEL)
    g.intro(INTRO)
    x.lijst(g, LIJST_LABEL, LIJST)
    g.knop(KNOP)
    g.notitie(NOTITIE)
    g.usp(*USP_SPORTERS, naam="sporters")
    g.link("Shop", "shop")
    g.link("Afmelden", "afmelden")
    g.voet(VOET)


def _alt(r):
    return " ".join(r)


def versie_v2():
    e = lambda n: v2.eigen(NAAM, n)
    welkom = v2.rij(x.tekst("{%- if voornaam != '' -%}Welkom bij HÏ Grip, <strong " + x.WIT + 'font-weight:700;">{{ voornaam }}</strong>.'
                            "{%- else -%}Welkom bij HÏ Grip.{%- endif -%}", kleur="#FFFFFF", grootte=16), pad="22px 40px 0")
    code = ("{%- if kortingscode != '' -%}" + v2.paneel(x.code_paneel("Vul hem in bij het afrekenen."), pad_boven="28px") + "{%- endif -%}")
    rijen = [
        v2.logo_v2(),
        v2.rij(v2.beeld(e("foto"), 552, 300, FOTO_ALT, SHOP, extra="border-radius:18px;"), pad="32px 24px 0"),
        v2.rij('<div>' + v2.beeld(e("titel"), 520, v2.maat(NAAM, "titel")[1], "Je eerste stap is gezet.") + '</div>'
               '<div style="padding-top:14px;">' + v2.beeld(e("intro"), 335, v2.maat(NAAM, "intro")[1], _alt(INTRO)) + '</div>', pad="36px 40px 0"),
        welkom,
        v2.rij(v2.beeld(e("lijst"), 335, v2.maat(NAAM, "lijst")[1], x.lijst_alt(LIJST_LABEL, LIJST)), pad="30px 40px 0"),
        code,
        v2.knop_v2(e("knop"), 280, KNOP, SHOP, pad="32px 40px 0"),
        v2.notitie_v2(e("notitie"), v2.maat(NAAM, "notitie")[1], _alt(NOTITIE) + " Vriendelijke groet, Lars Cretz, co-founder HÏ Grip"),
        v2.usp_strip_v2([(e("usp-sporters"), "3500+ sporters", SHOP),
                         (v2.eigen("verlaten-checkout", "usp-gratis"), "Gratis verzending vanaf €35", v2.VERZENDBELEID),
                         (v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID)], pad="32px 24px 0"),
        v2.footer_v2([(e("link-shop"), v2.maat(NAAM, "link-shop")[0], "Shop", SHOP),
                      (e("link-afmelden"), v2.maat(NAAM, "link-afmelden")[0], "Afmelden", "{{ afmeld_url }}")],
                     e("voet"), v2.maat(NAAM, "voet")[1], "Ga door waar anderen stoppen. " + _alt(VOET) + " © HÏ Grip"),
    ]
    return dict(onderwerp="Je eerste stap is gezet",
                preheader="{% if kortingscode != '' %}Je code {{ kortingscode }} staat in deze mail. {% endif %}Elke drie weken één mail van ons.",
                titel="Je eerste stap is gezet | HÏ Grip", rijen=rijen, extra_css=x.CODE_CSS)
