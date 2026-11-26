# V4 retour-ontvangen (26-11-2026). Teksten = FINAL-v3 (basis C, bovenste balk zoals A/B + onderwerp Lars). Bouw = mal
# orderbevestiging (gecentreerd; de topbalk en de linkse kop van C vervallen, de inhoud blijft). Geen termijn, geen omruilen.
# Variabelen uit de prelude van FINAL-v3: voornaam, bestelling (= order.name).
import basis_v4 as v4

MAIL = "retour-ontvangen"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel_auto("Retour binnen")
    g.intro_auto("Na de controle betalen we terug. Daarover krijg je een aparte mail.")
    g.status(["Opgestuurd", "Ontvangen", "Terugbetaald"], gedaan=2, naam="status")
    g.zet_tekst("status", "Opgestuurd en ontvangen. Daarna: terugbetaald.")
    g.notitie_auto("Vragen over je retour? Mail naar info@higrip.nl of antwoord op deze mail.")


def rijen():
    regels = ('<div style="padding-top:18px;">' + v4.v2.label("Ontvangstbewijs") + '</div>'
              '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;">'
              "{%- for line_item in return.line_items -%}<tr>"
              '<td style="padding:12px 0;border-top:1px solid ' + v4.LINE + ';"><div class="keep-white" style="font-size:15px;line-height:22px;font-weight:600;color:#FFFFFF;">'
              "{{ line_item.title_without_variant | default: line_item.title }}"
              "{%- unless line_item.variant.title == blank or line_item.variant.title == 'Default Title' -%}"
              '<span style="font-weight:400;color:' + v4.MUTED + ';">, maat {{ line_item.variant.title }}</span>{%- endunless -%}</div></td>'
              '<td align="right" valign="top" class="keep-white" style="padding:12px 0 12px 12px;border-top:1px solid ' + v4.LINE + ';font-size:15px;line-height:22px;font-weight:600;color:#FFFFFF;white-space:nowrap;">{{ line_item.quantity }}x</td>'
              "</tr>{%- endfor -%}</table>")
    gegevens = (v4.aanhef("dit hebben we van je ontvangen.", "Dit hebben we van je ontvangen.", sub="Bestelling {{ bestelling }}")
                + v4.info_tabel([v4.info("Status", "Ontvangen, wordt gecontroleerd")])
                + regels)
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v4.status(E("status")),
        v4.knop(v4.img(v4.orderbev("knop-bestelling"), "{{ order.order_status_url }}")),
        v4.kaart(gegevens),
        v4.notitie(E("notitie")),
        v4.usp_strip(["status", "retour", "vragen"], status_url="{{ order.order_status_url }}"),
        v4.footer(),
    ]
