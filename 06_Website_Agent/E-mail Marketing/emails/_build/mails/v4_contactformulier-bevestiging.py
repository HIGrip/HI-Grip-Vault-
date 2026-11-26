# V4 contactformulier-bevestiging (26-11-2026, fase 2b). Teksten = FINAL-v3 (opbouw Lars: "We hebben je bericht ontvangen.",
# kort overzicht van het bericht, "We komen zo snel mogelijk bij je terug."). Bouw = mal orderbevestiging.
# Volgorde van Lars blijft: titel, overzicht, terugbelofte. Geen knop (er is niets te doen), geen notitie en geen USP-strip
# (niet in de opzet van Lars; testdata NOOIT: retour, stap, bestelnummer). Reactietermijn staat niet in Feiten: niet genoemd.
# [CHECK: verzendsysteem] / [CHECK: variabelen] hg_naam, hg_email, hg_bericht zijn placeholders (prelude FINAL-v3).
import basis_v4 as v4

MAIL = "contactformulier-bevestiging"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel_auto("We hebben je bericht ontvangen")
    g.intro_auto("We komen zo snel mogelijk bij je terug.", naam="terug")


def rijen():
    titel = '<tr><td align="center" class="px" style="padding:40px 48px 0;"><div style="padding-top:12px;">' + v4.img(E("titel")) + '</div></td></tr>'
    overzicht = (v4.v2.label("Je bericht")
                 + v4.info_tabel(["{% if c_naam != '' %}" + v4.info("Naam", "{{ c_naam | escape }}") + "{% endif %}",
                                  "{% if c_email != '' %}" + v4.info("E-mail", "{{ c_email | escape }}") + "{% endif %}",
                                  "{% if c_bericht != '' %}" + v4.info("Bericht", "{{ c_bericht | escape | truncate: 400 | newline_to_br }}") + "{% endif %}"]))
    return [
        v4.logo(),
        titel,
        "{% if c_naam != '' or c_email != '' or c_bericht != '' %}" + v4.kaart(overzicht, pad_boven="30px") + "{% endif %}",
        v4.v2.rij(v4.img(E("terug")), "28px 48px 0"),
        v4.footer(),
    ]
