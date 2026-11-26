# V4 verzendupdate (26-11-2026). Teksten = FINAL-v3 (basis A + onderwerp Lars). Bouw = mal orderbevestiging.
# Variabelen uit de prelude van FINAL-v3: voornaam, trk_bedrijf, trk_nummer, trk_aantal, heeft_tracking, cta_url.
import basis_v4 as v4

MAIL = "verzendupdate"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel_auto("Nieuwe trackingcode")
    g.intro_auto("Het is hetzelfde pakket, er komt niets extra. Volg het vanaf nu met de gegevens hieronder.", naam="intro-tracking")
    g.intro_auto("Het is hetzelfde pakket, er komt niets extra. Op je bestelpagina zie je de actuele stand.", naam="intro")
    g.status(["Bevestigd", "Verzonden", "Bezorgd"], gedaan=2, naam="status")
    g.zet_tekst("status", "Bevestigd en verzonden. Daarna: bezorgd.")


def rijen():
    intro = "{%- if heeft_tracking -%}" + v4.img(E("intro-tracking")) + "{%- else -%}" + v4.img(E("intro")) + "{%- endif -%}"
    knop = ("{%- if heeft_tracking -%}" + v4.img(v4.gedeeld("knop-volg-pakket"), "{{ cta_url }}")
            + "{%- else -%}" + v4.img(v4.orderbev("knop-bestelling"), "{{ cta_url }}") + "{%- endif -%}")
    nummers = ("{%- for nr in fulfillment.tracking_numbers -%}{%- assign turl = fulfillment.tracking_urls[forloop.index0] | default: '' -%}"
               "<div class=\"keep-white\" style=\"font-size:15px;line-height:24px;font-weight:600;color:#FFFFFF;\">"
               "{%- if turl != '' -%}<a href=\"{{ turl }}\" class=\"keep-white\" style=\"color:#FFFFFF;text-decoration:underline;\">{{ nr }}</a>{%- else -%}{{ nr }}{%- endif -%}</div>"
               "{%- endfor -%}")
    track = ('<div style="padding-top:18px;">' + v4.v2.label("Nieuwe trackinggegevens") + '</div>'
             "{%- if trk_nummer != '' -%}"
             '<div style="padding-top:8px;font-size:13px;line-height:20px;color:' + v4.MUTED + ';">'
             "{% if trk_bedrijf != '' %}{{ trk_bedrijf }}{% else %}Vervoerder{% endif %}{% if trk_aantal > 1 %} &middot; {{ trk_aantal }} pakketten{% endif %}</div>"
             + nummers +
             "{%- else -%}"
             '<div class="keep-white" style="padding-top:8px;font-size:14px;line-height:22px;color:#FFFFFF;">Er is nog geen trackingnummer. Komt er een bij, dan mailen we je die.</div>'
             "{%- endif -%}")
    gegevens = (v4.aanhef("je trackinggegevens zijn bijgewerkt.", "Je trackinggegevens zijn bijgewerkt.", sub="Bestelling {{ name }}")
                + track
                + v4.artikelen("fl in fulfillment.fulfillment_line_items", "fl.line_item", "fl.quantity"))
    return [
        v4.logo(),
        v4.kop(E("titel"), intro),
        v4.status(E("status")),
        v4.knop(knop),
        v4.kaart(gegevens),
        v4.notitie(v4.gedeeld("notitie-vragen")),
        v4.usp_strip(["verzending", "retour", "vragen"]),
        v4.footer(),
    ]
