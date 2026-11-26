# V4 betaling-vereist (Shopify Payment reminder, 26-11-2026). Teksten = FINAL-v3 (basis A). Bouw = mal orderbevestiging.
# Vaste tekst als beeld (titel, intro, status, knop, 'Al betaald?', notitie). Live: aanhef met bestelnummer, openstaand bedrag
# met vervaldatum, artikelen en totalen. Variabelen uit de prelude van FINAL-v3: voornaam, name, vervaldatum, te_laat,
# payment_schedule.amount_due, order_status_url, regels_totaal, orderkorting, codes, verzendbedrag, is_pickup, is_local.
# Eyebrow 'Bestelling {{ name }}' uit V3 vervalt (de mal heeft geen eyebrow); het bestelnummer staat in de kaart.
import basis_v2 as v2
import basis_v4 as v4

MAIL = "betaling-vereist"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel_auto("Er staat nog een betaling open")
    g.intro_auto("Met de knop hieronder betaal je in een paar stappen.")
    g.status(["Besteld", "Betalen", "Verzenden"], 1, 1, naam="status")
    g.zet_tekst("status", "Besteld gedaan. Nu: betalen. Daarna: verzenden.")
    g.knop("Betaal je bestelling", naam="knop")
    g.intro_auto("Al betaald? Dan kruisen onze berichten elkaar en hoef je niets te doen.", naam="al-betaald")
    g.notitie_auto("Vragen? Mail naar info@higrip.nl. Je kunt ook gewoon op deze mail antwoorden.")


def rijen():
    termijn = "{% if te_laat %}De betaaltermijn is op {{ vervaldatum }} verlopen.{% else %}Graag betalen vóór {{ vervaldatum }}.{% endif %}"
    bedrag = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
              '<td valign="middle" style="padding:0 12px 0 0;">' + v2.label("Openstaand bedrag")
              + '<div style="font-size:13px;line-height:20px;color:' + v2.MUTED + ';padding-top:2px;">' + termijn + '</div></td>'
              '<td valign="middle" align="right" class="keep-white" style="font-size:34px;line-height:38px;font-weight:800;color:#FFFFFF;white-space:nowrap;">'
              '{{ payment_schedule.amount_due | money }}</td></tr></table>')
    korting = "Korting{% if codes != '' %} ({{ codes }}){% endif %}"
    verzend_label = "{% if is_pickup %}Afhalen{% elsif is_local %}Lokale levering{% else %}Verzending{% endif %}"
    bestelling = (v4.aanhef("voor bestelling {{ name }} hebben we nog geen betaling ontvangen.",
                            "Voor bestelling {{ name }} hebben we nog geen betaling ontvangen.")
                  + '<div style="height:18px;font-size:0;line-height:0;">&nbsp;</div>'
                  + bedrag
                  + '<div style="height:22px;font-size:0;line-height:0;">&nbsp;</div>'
                  + v2.regels_v2()
                  + v2.totalen_v2([v2.totaalrij("Subtotaal", "{{ regels_totaal | money }}"),
                                   "{% if orderkorting > 0 %}" + v2.totaalrij(korting, "&minus;{{ orderkorting | money }}") + "{% endif %}",
                                   v2.totaalrij(verzend_label, "{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}")],
                                  onder="{% if tax_price > 0 %}incl. {{ tax_price | money }} btw{% endif %}"))
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v4.status(E("status")),
        '<tr><td align="center" style="padding:34px 40px 0;">' + v4.img(E("knop"), "{{ order_status_url }}") + '</td></tr>',
        v2.rij(v4.img(E("al-betaald")), "14px 48px 44px"),
        v4.kaart(bestelling),
        v4.notitie(E("notitie")),
        v4.usp_strip(["verzending", "retour", "vragen"]),
        v4.footer(),
    ]
