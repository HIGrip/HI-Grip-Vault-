# V4 afhaalklaar (26-11-2026, fase 2b). Teksten = FINAL-v3 (V2 + footer V3 + onderwerp Lars). Bouw = mal orderbevestiging.
# Variabelen uit de prelude van FINAL-v3: voornaam, locatie (= shipping_method.title), name, subtotal_line_items, order_status_url.
# [CHECK] afhaalpunt, openingstijden en bewaartermijn staan niet in Feiten; de mail verwijst naar de bestelpagina (zoals V3).
# USP-strip zonder verzending/gratis (verzending speelt hier niet, V2-keuze; testdata NOOIT bevat 'verzonden', '€', 'gratis').
import importlib

import basis_v4 as v4
import verzending_v2 as vz

V1 = importlib.import_module("afhaalklaar")
MAIL = "afhaalklaar"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel_auto("Klaar om af te halen")
    g.intro_auto("Je bestelling ligt voor je klaar. Je kunt hem ophalen bij het afhaalpunt.")
    g.status(["Bevestigd", "Klaar", "Opgehaald"], gedaan=2, huidig=2, naam="status")
    g.zet_tekst("status", "Bevestigd en klaar om af te halen. Nog te doen: opgehaald.")
    g.knop("Bekijk afhaaldetails", naam="knop")
    g.blok(None, V1.DETAILS, "details")
    g.notitie_auto("Lukt ophalen niet of heb je een vraag? Mail ons op info@higrip.nl met je bestelnummer, dan helpen we je verder.")


def rijen():
    bon = ('<div style="padding-top:16px;">' + v4.v2.label("Laat dit zien bij het afhaalpunt") + '</div>'
           '<div class="keep-white" style="font-size:34px;line-height:40px;font-weight:800;color:#FFFFFF;letter-spacing:1px;padding-top:6px;">{{ name }}</div>')
    gegevens = (v4.aanhef("je bestelling ligt klaar.", "Je bestelling ligt klaar.")
                + bon + vz.ruimte(16, lijn=True)
                + vz.twee(vz.info("Afhaalpunt", V1.LOCATIE), vz.info("Neem mee", "Bestelnummer {{ name }}"))
                + "{%- comment -%} [CHECK] openingstijden, bewaartermijn en of een ID nodig is staan niet in Feiten {%- endcomment -%}"
                + v4.artikelen("line in subtotal_line_items", "line", "line.quantity", kop="Klaar voor je", thumb=48))
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v4.status(E("status")),
        v4.knop(v4.img(E("knop"), "{{ order_status_url }}")),
        v4.kaart(gegevens),
        v4.blok(E("details"), pad="28px 48px 0"),
        v4.notitie(E("notitie")),
        v4.usp_strip(["status", "retour", "vragen"]),
        v4.footer(),
    ]
