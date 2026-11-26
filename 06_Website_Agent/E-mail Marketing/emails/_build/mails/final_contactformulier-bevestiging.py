# FINAL contactformulier-bevestiging, V3 26-11-2026 (_BRIEFING-V3.md, "nieuw"). Familie V2 (optie D).
# Lars: "We hebben je bericht ontvangen." Daarna een kort overzicht van het bericht en "We komen zo snel mogelijk bij je terug."
# Geen retourinfo, geen stappenplan, verder niets. Altijd je, nooit u.
# GEEN standaard Shopify-mail; het verzendsysteem is onbekend [CHECK]. Het overzicht vraagt wel variabelen. Daarom staan er drie
# PLACEHOLDERS in (zoals hg_afmeld_url in verlaten-checkout): hg_naam, hg_email, hg_bericht. Wie de mail aansluit, vervangt ze door de
# variabelen van het systeem dat de mail verstuurt. Leeg = de regel valt weg; alles leeg = het overzicht valt weg.
# Bouwen: py -3.12 bouw_final_nieuw.py contactformulier-bevestiging
import account_v2_extra as ax
import basis_v2 as v2
import footer_v3
from beelden_v2 import WHITE

NAAM = "contactformulier-bevestiging"
PRELUDE = ("{%- comment -%} HÏ Grip contactformulier-bevestiging (FINAL V3), gebouwd met emails/_build/bouw_final_nieuw.py. "
           "[CHECK: verzendsysteem] Geen standaard Shopify-melding: kies eerst het systeem (bv. Shopify Forms, een helpdesk of een autoreply). "
           "[CHECK: variabelen] hg_naam, hg_email en hg_bericht zijn placeholders; vervang ze door de gedocumenteerde variabelen van dat systeem. "
           "Kan het systeem geen Liquid, dan vervalt het overzicht. Reactietermijn staat niet in Feiten en wordt niet genoemd. {%- endcomment -%}\n"
           "{%- assign c_naam = hg_naam | default: '' | strip -%}{%- assign c_email = hg_email | default: '' | strip -%}"
           "{%- assign c_bericht = hg_bericht | default: '' | strip -%}\n")

# ---------- tekst in beeld ----------
TITEL = (["WE HEBBEN JE", "BERICHT ONTVANGEN"], ".")
TERUG = ["We komen zo snel mogelijk bij je terug."]


def BEELDEN(g):
    g.titel(*TITEL, naam="final-titel")
    ax.klein(g, TERUG, "final-terug", size=16, kleur=WHITE)


def _rij(k, v):
    return ('<tr><td valign="top" style="padding:12px 16px 0 0;font-size:13px;line-height:20px;color:' + v2.MUTED + ';white-space:nowrap;width:70px;" width="70">' + k + '</td>'
            '<td valign="top" class="keep-white" style="padding:12px 0 0;font-size:14px;line-height:22px;color:#FFFFFF;word-break:break-word;">' + v + '</td></tr>')


def versie_final():
    e = lambda n: v2.eigen(NAAM, n)
    m = lambda n: v2.maat(NAAM, n)
    overzicht = (v2.label("Je bericht")
                 + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
                 + "{% if c_naam != '' %}" + _rij("Naam", "{{ c_naam | escape }}") + "{% endif %}"
                 + "{% if c_email != '' %}" + _rij("E-mail", "{{ c_email | escape }}") + "{% endif %}"
                 + "{% if c_bericht != '' %}" + _rij("Bericht", "{{ c_bericht | escape | truncate: 400 | newline_to_br }}") + "{% endif %}"
                 + '</table>')
    rijen = [
        v2.logo_v2(),
        v2.rij(v2.beeld(e("final-titel"), 520, m("final-titel")[1], "We hebben je bericht ontvangen."), pad="40px 40px 32px"),
        "{% if c_naam != '' or c_email != '' or c_bericht != '' %}" + v2.paneel(overzicht, binnen="22px 28px 26px") + "{% endif %}",
        v2.rij(v2.beeld(e("final-terug"), 335, m("final-terug")[1], " ".join(TERUG)), pad="32px 40px 0"),
        footer_v3.footer_v3(),
    ]
    return dict(familie="V2", onderwerp="We hebben je bericht ontvangen",
                preheader="We komen zo snel mogelijk bij je terug.",
                titel="Bericht ontvangen | HÏ Grip", rijen=rijen)
