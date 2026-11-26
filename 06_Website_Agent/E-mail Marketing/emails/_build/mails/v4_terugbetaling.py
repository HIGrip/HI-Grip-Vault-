# V4 terugbetaling (26-11-2026). Teksten = FINAL-v3 (basis A + onderwerp Lars). Bouw = mal orderbevestiging. GEEN promo.
# Variabelen uit de prelude van FINAL-v3: voornaam, terug, terug_via, volledig. Geen termijn (staat niet in Feiten).
import basis_v4 as v4

MAIL = "terugbetaling"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731
VIA = "{% if terug_via != '' %}{{ terug_via }}{% else %}je betaalmethode{% endif %}"
VIA_KORT = "{% if terug_via != '' %}{{ terug_via }}{% else %}Je betaalmethode{% endif %}"


def BEELDEN(g):
    g.titel_auto("Terugbetaling verwerkt")
    g.intro_auto("Hoe snel het op je rekening staat, hangt af van je bank.")
    g.status(["Gestart", "Verwerkt", "Op je rekening"], gedaan=2, naam="status")
    g.zet_tekst("status", "Gestart en verwerkt. Daarna: op je rekening.")
    g.notitie_auto("Klopt het bedrag niet of heb je een vraag? Mail naar info@higrip.nl met je bestelnummer, of antwoord op deze mail.")


def rijen():
    gegevens = (v4.aanhef("we hebben {{ terug | money }} teruggestort via " + VIA + ".",
                          "We hebben {{ terug | money }} teruggestort via " + VIA + ".", sub="Bestelling {{ name }}")
                + v4.info_tabel([v4.info("Teruggestort", "<strong style=\"font-weight:700;\">{{ terug | money }}</strong>"),
                                 v4.info("Via", VIA_KORT),
                                 v4.info("Bestelling", "{{ name }}{% unless volledig %} (deels){% endunless %}")])
                + "{% if refund_line_items.size > 0 %}"
                + v4.artikelen("r in refund_line_items", "r.line_item", "r.quantity", kop="Waarvoor je geld terugkrijgt", groepen=False)
                + "{% endif %}")
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v4.status(E("status")),
        v4.knop(v4.img(v4.orderbev("knop-bestelling"), "{{ order_status_url }}")),
        v4.kaart(gegevens),
        v4.notitie(E("notitie")),
        v4.usp_strip(["status", "retour", "vragen"]),
        v4.footer(),
    ]
