# Footer V3 voor ALLE HÏ Grip-klantmails (feedback Lars 25-11-2026, _BRIEFING-V3.md).
# Referentie: ../_referentie/footer-lars-2026-11-25.png (352x131, zwart, alles wit en gecentreerd):
#   1. iconen Instagram, TikTok, Facebook (wit)
#   2. Contact | info@higrip.nl
#   3. IJsseldijk Noord 48 Ouderkerk aan den IJssel 2935 BH  NL   (adres opgegeven door Lars, 25-11-2026)
#   4. Wil je deze e-mails niet langer ontvangen? Afmelden   (Afmelden onderstreept)
#   5. © 2026 HÏ Grip   (Ï in Volt)
# Maten: de referentie is een verkleinde schermafbeelding (tekst ~8,7 px). Alles is met dezelfde factor 1,38
# opgeschaald naar 12 px tekst (kleinste leesbare maat in de familie): regelafstand 21 -> 29 px, iconen 10 -> 14 px,
# iconafstand 25,5 -> 35 px hart op hart, icoon tot tekst 13 -> 18 px. Geen scheidingslijn, geen logo, geen reden-regel:
# die staan niet in de referentie.
# Tekst is live tekst (zoals de referentie, en dynamisch genoeg voor de afmeldlink); de iconen zijn PNG met
# transparantie, zodat ze op de effen basis (A) en op de achtergrondafbeelding (V2) gelijk staan.
# Iconen maken: py -3.12 footer_v3.py   (schrijft footer_v3_assets/higrip-footer-*.png)
# Gebruik in een mail: footer_v3.footer_v3()  (bouw_final.py vervangt er elke oude footer mee).
import sys
from pathlib import Path

import basis as b

HIER = Path(__file__).resolve().parent
ASSETS = HIER / "footer_v3_assets"   # bronbestanden; een mens uploadt ze naar Shopify Files (zelfde CDN-map als de rest)
FONTS = HIER.parents[3] / "04_Social_Agent/Visuele Productie/Meta-batch-2026-11/fonts"   # zelfde Poppins als beelden_v2.py

# Lars 25-11-2026; dubbele spatie voor NL zoals de referentie. Postcode en land breken nooit los af (smalle schermen < 390 px).
ADRES = 'IJsseldijk Noord 48 Ouderkerk aan den IJssel <span style="white-space:nowrap;">2935&nbsp;BH&nbsp; NL</span>'
JAAR_LIQUID = '{{ "now" | date: "%Y" }}'   # geeft 2026 in 2026; gaat niet verouderen
TIKTOK = None     # [CHECK: URL] staat niet in de vault. Niet gokken.
FACEBOOK = None   # [CHECK: URL] staat niet in de vault. Niet gokken.
ICOON = 14        # weergavegrootte in px; bestand is 4x (56 px) voor scherpe retina
ICONEN = [("instagram", "Instagram", b.IG), ("tiktok", "TikTok", TIKTOK), ("facebook", "Facebook", FACEBOOK)]

TEKST = "font-size:12px;line-height:29px;color:#FFFFFF;font-family:" + b.FONT + ";"
LINK = "color:#FFFFFF;text-decoration:none;"


def icoon_url(naam):
    return b.CDN + "higrip-footer-" + naam + ".png"


def _icoon(naam, alt, href):
    img = ('<img src="' + icoon_url(naam) + '" width="' + str(ICOON) + '" height="' + str(ICOON) + '" alt="' + alt + '" '
           'style="display:block;width:' + str(ICOON) + 'px;height:' + str(ICOON) + 'px;border:0;">')
    if href:
        return '<a href="' + href + '" style="text-decoration:none;">' + img + '</a>'
    return '{%- comment -%} [CHECK: URL ' + alt + '] staat niet in de vault; link toevoegen zodra bekend. {%- endcomment -%}' + img


def footer_v3(afmeld_url=None):
    """De footer van Lars (25-11-2026). afmeld_url: alleen een GEDOCUMENTEERDE afmeldvariabele van het verzendsysteem.
    Shopify-transactiemails hebben die niet: dan blijft 'Afmelden' onderstreepte tekst zonder link + [CHECK: afmeldlink]."""
    # 35 px hart op hart: 14 px icoon + 21 px ruimte
    cellen = "".join('<td align="center" valign="middle" style="padding:0 0 0 ' + ("0" if i == 0 else "21px") + ';">' + _icoon(*ic) + '</td>'
                     for i, ic in enumerate(ICONEN))
    if afmeld_url:
        afmelden = '<a href="' + afmeld_url + '" style="color:#FFFFFF;text-decoration:underline;">Afmelden</a>'
    else:
        # Let op: {% comment %} zonder streepje, anders eet Liquid de spatie na 'ontvangen?' op (gevonden in render_final.py).
        afmelden = ('{% comment %} [CHECK: afmeldlink] Shopify-transactiemails hebben geen gedocumenteerde afmeldvariabele. {% endcomment %}'
                    '<span style="color:#FFFFFF;text-decoration:underline;">Afmelden</span>')
    return ('<!-- FOOTER V3 -->\n<tr><td align="center" class="px" style="padding:36px 24px 40px;">'
            '<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr>' + cellen + '</tr></table>'
            '<div class="keep-white" style="padding-top:11px;' + TEKST + '">'
            'Contact | <a href="mailto:' + b.CONTACT + '" class="keep-white" style="' + LINK + '">' + b.CONTACT + '</a><br>'
            + ADRES + '<br>'
            'Wil je deze e-mails niet langer ontvangen? ' + afmelden + '<br>'
            '&copy; ' + JAAR_LIQUID + ' H<span class="keep-volt" style="color:' + b.VOLT + ';">&Iuml;</span> Grip'
            '</div></td></tr>\n<!-- /FOOTER V3 -->')


# ---------- iconen (wit, transparant, 4x) ----------
def maak_iconen():
    from PIL import Image, ImageDraw
    ASSETS.mkdir(exist_ok=True)
    G = 448            # tekenen op 448, verkleinen naar 56 (anti-aliasing)
    U = G / 24         # 24-punts raster
    W = (255, 255, 255, 255)

    def nieuw():
        im = Image.new("RGBA", (G, G), (0, 0, 0, 0))
        return im, ImageDraw.Draw(im)

    def p(*xy):
        return [v * U for v in xy]

    # Instagram: afgeronde rechthoek, cirkel en punt (lijn 2 op 24)
    im, d = nieuw()
    d.rounded_rectangle(p(2, 2, 22, 22), radius=6 * U, outline=W, width=int(2 * U))
    d.ellipse(p(7, 7, 17, 17), outline=W, width=int(2 * U))
    d.ellipse(p(16.4, 4.6, 19.2, 7.4), fill=W)
    yield "instagram", im

    # TikTok: noot met open ronde kop (ring) linksonder, steel als rechterkant van de ring, holle vlag rechtsboven
    im, d = nieuw()
    d.ellipse(p(2.6, 11.4, 13.4, 22.2), fill=W)                    # kop buiten
    d.ellipse(p(5.8, 14.6, 10.2, 19.0), fill=(0, 0, 0, 0))          # kop binnen (ring)
    d.rectangle(p(10.2, 1.6, 13.4, 16.8), fill=W)                  # steel
    vlag = Image.new("L", (G, G), 0)
    vd = ImageDraw.Draw(vlag)
    vd.rectangle(p(13.4, 1.6, 21.4, 9.4), fill=255)
    vd.ellipse(p(14.2, 5.6, 27.0, 18.4), fill=0)                   # holle onderkant van de vlag
    vd.rectangle(p(19.4, 1.6, 21.4, 2.0), fill=0)
    im.paste(W, (0, 0), vlag)
    yield "tiktok", im

    # Facebook: gevulde cirkel met een uitgespaarde f (Poppins Bold, het merkfont), f loopt door tot de onderrand
    from PIL import ImageFont
    im, d = nieuw()
    d.ellipse(p(1, 1, 23, 23), fill=W)
    masker = Image.new("L", (G, G), 0)
    md = ImageDraw.Draw(masker)
    f = ImageFont.truetype(str(FONTS / "Poppins-Bold.ttf"), int(21 * U))
    bb = md.textbbox((0, 0), "f", font=f)
    x = G * 0.56 - (bb[0] + bb[2]) / 2
    y = G * 1.0 - bb[3] + 0.6 * U
    md.text((x, y), "f", font=f, fill=255)
    im.paste((0, 0, 0, 0), (0, 0), masker)
    yield "facebook", im


if __name__ == "__main__":
    from PIL import Image
    for naam, im in maak_iconen():
        uit = ASSETS / ("higrip-footer-" + naam + ".png")
        im.resize((ICOON * 4, ICOON * 4), Image.LANCZOS).save(uit, optimize=True)
        print("   geschreven", uit.name, ICOON * 4, "px")
    sys.exit(0)
