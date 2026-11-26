# Betaling vereist = Shopify-klantmelding Payment reminder (betaaltermijnen; Instellingen > Meldingen > Betalingsherinnering [CHECK NL-naam]).
# Variabelen: Order properties + Payment schedule properties (V). [CHECK] of payment_schedule in deze melding direct beschikbaar is
# zoals de documentatie hem noemt; de Shopify-standaard bevestigen in de editor vóór plakken.
import basis as b
import fase2a_extra as x

NAAM = "betaling-vereist"
REDEN = "Je ontvangt deze e-mail omdat er voor je bestelling bij HÏ Grip nog een betaling openstaat."
PRELUDE = ("{%- comment -%} HÏ Grip betaling vereist, gebouwd met emails/_build + fase2a_extra.py. Geen promo: dit is een servicemail. {%- endcomment -%}\n"
           + b.ORDER_PRELUDE + x.datum_nl("payment_schedule.due_at", "vervaldatum")
           # te laat = vervaldatum ligt voor nu (vergelijking in seconden; payment_schedule.overdue? kan hetzelfde, maar de '?' is in de editor niet getest)
           + "{%- assign nu_s = 'now' | date: '%s' | plus: 0 -%}{%- assign verval_s = payment_schedule.due_at | date: '%s' | plus: 0 -%}\n"
           + "{%- assign te_laat = false -%}{%- if verval_s < nu_s -%}{%- assign te_laat = true -%}{%- endif -%}\n")

CTA_LABEL = "Betaal je bestelling"
STATUS = ("{% if te_laat %}De betaaltermijn is op {{ vervaldatum }} verlopen.{% else %}Graag betalen vóór {{ vervaldatum }}.{% endif %}")


def _bedrag(align="left", pad="28px 40px 0"):
    return x.groot_bedrag("Openstaand bedrag", "{{ payment_schedule.amount_due | money }}",
                          sub_html="Bestelling {{ name }} &middot; " + STATUS, align=align, pad=pad)


def _artikelen(pad_boven="28px"):
    return b.kaart(b.label("Je bestelling") + x.spacer() + b.orderregels(thumb=56) + b.totalen(), pad_boven=pad_boven)


def versie_a():
    """A, veilig: wat staat open, wanneer, één knop, daarna de bestelling."""
    rijen = [
        b.logo_rij(),
        b.kop("Er staat nog een betaling open",
              intro_html=b.voornaam_aanhef(na=", voor bestelling {{ name }} hebben we nog geen betaling ontvangen. ", zonder="Voor bestelling {{ name }} hebben we nog geen betaling ontvangen. ")
              + "Met de knop hieronder betaal je in een paar stappen.",
              meta_html="Bestelling {{ name }}"),
        _bedrag(),
        b.cta_rij("{{ order_status_url }}", CTA_LABEL, breedte=260, pad="30px 40px 8px"),
        b.tekst_rij("Al betaald? Dan kruisen onze berichten elkaar en hoef je niets te doen.", pad="12px 40px 0", grootte=14, align="center"),
        _artikelen(),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Betaling open voor bestelling {{ name }}",
                preheader="Openstaand: {{ payment_schedule.amount_due | money }}. {% if te_laat %}De termijn is verlopen.{% else %}Betalen kan tot {{ vervaldatum }}.{% endif %}",
                titel="Betaling open voor {{ name }} | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: duidelijkheid en deadline zonder dreiging (implementatie-intentie: wat, wanneer, hoe). Vriendelijk, niet streng."""
    stappen = x.punten(["<strong class=\"keep-white\" style=\"color:" + b.WHITE + ";\">Wat:</strong> {{ payment_schedule.amount_due | money }} voor bestelling {{ name }}",
                        "<strong class=\"keep-white\" style=\"color:" + b.WHITE + ";\">Wanneer:</strong> {% if te_laat %}de termijn is op {{ vervaldatum }} verlopen, dus zo snel als het je lukt{% else %}vóór {{ vervaldatum }}{% endif %}",
                        "<strong class=\"keep-white\" style=\"color:" + b.WHITE + ";\">Hoe:</strong> via de knop hieronder, in de beveiligde omgeving van Shopify"])
    rijen = [
        b.logo_rij(),
        b.kop("{% if te_laat %}Even een herinnering{% else %}Betaal vóór {{ vervaldatum }}{% endif %}",
              intro_html=b.voornaam_aanhef(na=", ", zonder="") + "{% if te_laat %}de betaling voor bestelling {{ name }} is nog niet binnen. Zo regel je het in een minuut.{% else %}zo rond je de betaling voor bestelling {{ name }} af.{% endif %}",
              meta_html="Bestelling {{ name }}"),
        b.kaart(stappen, pad_boven="30px", binnen="10px 28px"),
        b.cta_rij("{{ order_status_url }}", CTA_LABEL, breedte=260, pad="28px 40px 8px"),
        b.tekst_rij("Al betaald? Dan hoef je niets te doen.", pad="12px 40px 0", grootte=14, align="center"),
        _artikelen(),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Zo betaal je bestelling {{ name }}",  # onderwerpveld kent de assigns uit de body niet
                preheader="{{ payment_schedule.amount_due | money }} openstaand. Wat, wanneer en hoe, in drie regels.",
                titel="Betaling bestelling {{ name }} | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: het witte ticket. Eén lichtvlak met bedrag, datum en zwarte knop; de rest blijft donker en rustig."""
    inhoud = (x.ticket_label("Openstaand &middot; bestelling {{ name }}")
              + '<div style="font-size:52px;line-height:56px;font-weight:800;color:' + b.INK + ';padding-top:8px;white-space:nowrap;" class="h1xl">{{ payment_schedule.amount_due | money }}</div>'
              + '<div style="font-size:15px;line-height:22px;color:#3A3B3F;padding-top:10px;">' + STATUS + '</div>'
              + '<div style="padding-top:22px;">' + b.cta("{{ order_status_url }}", CTA_LABEL, breedte=240, variant="zwart") + '</div>')
    rijen = [
        b.topbalk("Bestelling {{ name }}"),
        b.kop("Nog één ding", intro_html=b.voornaam_aanhef(na=", je bestelling is bijna rond. Alleen de betaling ontbreekt nog.", zonder="Je bestelling is bijna rond. Alleen de betaling ontbreekt nog."),
              align="left", pad="40px 40px 0"),
        x.ticket(inhoud),
        b.tekst_rij("Al betaald? Dan hoef je niets te doen.", pad="18px 40px 0", grootte=14),
        _artikelen(pad_boven="28px"),
        x.vragen(align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Nog één ding voor bestelling {{ name }}",
                preheader="Alleen de betaling ontbreekt nog: {{ payment_schedule.amount_due | money }}.",
                titel="Betaling bestelling {{ name }} | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
