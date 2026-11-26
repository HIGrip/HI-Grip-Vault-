# Extra V2-onderdelen voor de groep retour + cadeaubon (fase 2c V2, 25-11-2026). basis_v2.py en beelden_v2.py blijven
# ongewijzigd (andere kaarten werken parallel); alles hier gebruikt hun constanten, zodat de mails familie blijven van
# orderbevestiging/optie-d-statusbalk.html.
#  - Live tekst: regels_lijst() (artikelen van een retour of terugbetaling in de stijl van regels_v2), info_rijen(),
#    groot_bedrag(), code_vak().
#  - Beelden (via de Generator van beelden_v2.py, dus met manifestregel): stappen() en melding().
import basis_v2 as v2
from beelden_v2 import BG, GREY, LINE, VOLT, WHITE, X, font, tw

MUTED = v2.MUTED


# ---------- live tekst ----------
def regels_lijst(lus, titel, variant, aantal, img, kop="Artikelen", thumb=72, eind="{%- endfor -%}"):
    """Artikelen zoals regels_v2 (foto 72/56 px, titel wit, maat en aantal grijs), maar zonder prijs: in een retour of
    terugbetaling gaat het om wat terugkomt, niet om de prijs. Werkt zonder foto en zonder maat (Default Title)."""
    w = str(thumb)
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
            '<tr><td style="padding-bottom:12px;">' + v2.label(kop) + '</td></tr>'
            + lus +
            '<tr><td valign="middle" style="padding:16px 0;border-top:1px solid ' + v2.LINE + ';">'
            '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            '{% if ' + img + ' %}<td valign="middle" width="' + w + '" style="width:' + w + 'px;padding-right:16px;"><img class="thumb" src="{{ ' + img + ' | img_url: \'160x160\' }}" width="' + w + '" height="' + w + '" '
            'alt="{{ ' + titel + ' | escape }}" style="display:block;width:' + w + 'px;height:' + w + 'px;border-radius:12px;border:0;object-fit:cover;"></td>{% endif %}'
            '<td valign="middle"><div class="keep-white" style="font-size:15px;line-height:22px;font-weight:600;color:#FFFFFF;">{{ ' + titel + ' }}</div>'
            '<div style="font-size:13px;line-height:20px;color:' + MUTED + ';">'
            '{%- unless ' + variant + ' == blank or ' + variant + ' == \'Default Title\' -%}Maat {{ ' + variant + ' }} &middot; {% endunless -%}Aantal {{ ' + aantal + ' }}</div></td>'
            '</tr></table></td></tr>'
            + eind + '</table>')


def info_rijen(rijen):
    """Gegevens als twee kolommen: label grijs links, waarde wit rechts. rijen: lijst (label, waarde, open_tag, sluit_tag)."""
    uit = ""
    for i, r in enumerate(rijen):
        k, v = r[0], r[1]
        open_, sluit = (r[2], r[3]) if len(r) == 4 else ("", "")
        uit += (open_ + '<tr><td style="padding:10px 12px 10px 0;border-top:1px solid ' + v2.LINE + ';font-size:14px;line-height:22px;color:' + MUTED + ';">' + k + '</td>'
                '<td align="right" class="keep-white" style="padding:10px 0;border-top:1px solid ' + v2.LINE + ';font-size:14px;line-height:22px;font-weight:600;color:#FFFFFF;">' + v + '</td></tr>' + sluit)
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + uit + '</table>'


def groot_bedrag(bedrag, onder="", grootte=44):
    return ('<div class="keep-white" style="font-size:' + str(grootte) + 'px;line-height:' + str(grootte + 6) + 'px;font-weight:800;color:#FFFFFF;text-align:center;white-space:nowrap;">'
            + bedrag + '</div>' + ('<div style="font-size:14px;line-height:22px;color:' + MUTED + ';text-align:center;padding-top:4px;">' + onder + '</div>' if onder else ''))


def code_vak(code="{{ gift_card.code }}"):
    """Cadeauboncode groot in een gestippeld vak (wit en grijs, geen Volt), breekt op mobiel."""
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#0A0A0A" style="background-color:#0A0A0A;border:2px dashed #55565A;border-radius:14px;border-collapse:separate;">'
            '<tr><td align="center" style="padding:18px 12px;">' + v2.label("Je code", "center") +
            '<div class="code keep-white" style="padding-top:8px;font-size:22px;line-height:30px;font-weight:700;letter-spacing:.06em;color:#FFFFFF;word-break:break-all;">' + code + '</div></td></tr></table>')


# ---------- beelden (met manifestregel, zodat check.py de alt kan vergelijken) ----------
def stappen(g, items, naam="stappen", w=335):
    """Genummerde stappen als beeld: Volt-cijfer (accent, geen vlak), titel wit SemiBold 15, uitleg grijs Regular 13,
    lijn tussen de stappen. items: lijst (titel, [uitlegregels]). Tekst in manifest: '1 titel uitleg 2 ...'."""
    fn, ft, fu = font("ExtraBold", 20), font("SemiBold", 15), font("Regular", 13)
    hoogtes = [14 + 24 + 20 * len(u) + 14 for _, u in items]
    im, d = g._canvas(w, sum(hoogtes))
    y, tekst = 0, []
    for i, ((titel, uitleg), h) in enumerate(zip(items, hoogtes), 1):
        if i > 1:
            d.line([(0, y * X), (w * X, y * X)], fill=LINE, width=X)
        g._past(d, titel, ft, w - 40, naam)
        d.text((0, (y + 12) * X), str(i), font=fn, fill=VOLT)
        d.text((40 * X, (y + 14) * X), titel, font=ft, fill=WHITE)
        for j, u in enumerate(uitleg):
            g._past(d, u, fu, w - 40, naam)
            d.text((40 * X, (y + 14 + 26 + 20 * j) * X), u, font=fu, fill=GREY)
        tekst.append(str(i) + " " + titel + " " + " ".join(uitleg))
        y += h
    return g._save(im, naam, " ".join(tekst))


def melding(g, kop, regels, naam="melding", w=335):
    """Kernboodschap als beeld: kop wit SemiBold 17 met Volt-punt, daaronder grijze regels Regular 14, gecentreerd."""
    fk, fr = font("SemiBold", 17), font("Regular", 14)
    im, d = g._canvas(w, 28 + 22 * len(regels) + 4)
    g._past(d, kop + ".", fk, w, naam)
    x = (w * X - tw(d, kop + ".", fk)) // 2
    d.text((x, 0), kop, font=fk, fill=WHITE)
    d.text((x + tw(d, kop, fk), 0), ".", font=fk, fill=VOLT)
    for i, t in enumerate(regels):
        g._past(d, t, fr, w, naam)
        d.text(((w * X - tw(d, t, fr)) // 2, (30 + 22 * i) * X), t, font=fr, fill=GREY)
    return g._save(im, naam, kop + ". " + " ".join(regels))


def alt(regels):
    return " ".join(regels)


# ---------- vaste blokken per mail (maten altijd uit het manifest) ----------
USP_STATUS = ("Status", "Mijn bestelling")   # eigen USP-vak per mail: higrip-<mail>-usp-status.jpg


def eigen_beeld(mail, naam, alt_tekst, href=None, pad="0 40px", extra=""):
    w, h = v2.maat(mail, naam)
    return v2.rij(v2.beeld(v2.eigen(mail, naam), w, h, alt_tekst, href, extra=extra), pad)


def service_strip(mail, status_url, pad="32px 24px 0"):
    """USP-strip voor service-mails (geen verkoop): 30 dagen retour (Feiten), status van de bestelling, vragen."""
    return v2.usp_strip_v2([(v2.gedeeld("usp-retour"), "30 dagen retour", v2.RETOURBELEID),
                            (v2.eigen(mail, "usp-status"), " ".join(USP_STATUS), status_url),
                            (v2.gedeeld("usp-vragen"), "Vragen? info@higrip.nl", "mailto:" + v2.CONTACT)], pad=pad)


def footer_service(mail, voet_regels, status_url=None):
    """Footer: Verzending, Retourneren en (als er een bestelling is) Mijn bestelling; daaronder de vaste contactrij en de voet."""
    boven = [v2.LINK_VERZENDING, v2.LINK_RETOUR] + ([(v2.gedeeld("link-bestelling"), 86, "Mijn bestelling", status_url)] if status_url else [])
    voet_alt = "Ga door waar anderen stoppen. " + alt(voet_regels) + " © HÏ Grip"
    return v2.footer_v2(boven, v2.eigen(mail, "voet"), v2.maat(mail, "voet")[1], voet_alt)
