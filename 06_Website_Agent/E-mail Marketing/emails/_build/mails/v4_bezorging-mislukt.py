# V4 bezorging-mislukt (26-11-2026). Teksten = FINAL-v3 (basis A + onderwerp Lars). Bouw = mal orderbevestiging.
# Variabelen uit de prelude van FINAL-v3: voornaam, track_url, track_nr, vervoerder, vervoerder_start, cta_url.
# Feiten: werkwijze van de vervoerder staat niet in Feiten, daarom geen termijn of tweede poging beloofd ([CHECK] in rapport).
import basis_v4 as v4

MAIL = "bezorging-mislukt"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731
ADRES = ('{{ shipping_address.address1 }}{% if shipping_address.address2 != blank %} {{ shipping_address.address2 }}{% endif %}<br>'
         '{{ shipping_address.zip }} {{ shipping_address.city }}{% if shipping_address.country != "Nederland" and shipping_address.country != "Netherlands" %}<br>{{ shipping_address.country }}{% endif %}')


def BEELDEN(g):
    g.titel_auto("Bezorging niet gelukt")
    g.intro_auto("In de track & trace zie je wat er nu met je pakket gebeurt, bijvoorbeeld een nieuwe poging of een afhaalpunt.", naam="intro-tracking")
    g.intro_auto("Op je bestelpagina zie je de laatste status van je pakket.", naam="intro")
    g.status(["Verzonden", "Bezorgpoging", "Bij jou"], gedaan=1, huidig=1, naam="status")
    g.zet_tekst("status", "Verzonden. Nu: bezorgpoging. Daarna: bij jou.")
    g.notitie_auto("Klopt je adres niet of kom je er niet uit? Mail naar info@higrip.nl met je bestelnummer. Je kunt ook op deze mail antwoorden.")


def rijen():
    intro = ("{%- if track_url != '' -%}" + v4.img(E("intro-tracking")) + "{%- else -%}" + v4.img(E("intro")) + "{%- endif -%}")
    knop = ("{%- if track_url != '' -%}" + v4.img(v4.gedeeld("knop-volg-pakket"), "{{ cta_url }}")
            + "{%- else -%}" + v4.img(v4.orderbev("knop-bestelling"), "{{ cta_url }}") + "{%- endif -%}")
    gegevens = (v4.aanhef("{{ vervoerder }} kon je pakket niet afleveren.", "{{ vervoerder_start }} kon je pakket niet afleveren.",
                          sub="Bestelling {{ name }}")
                + v4.info_tabel([v4.info("Bezorgadres", ADRES),
                                 v4.info("Track &amp; trace", "{% if track_nr != '' %}{{ vervoerder_start }} &middot; {{ track_nr }}{% else %}Nog geen trackingnummer bekend{% endif %}")])
                + v4.artikelen("f in fulfillment.fulfillment_line_items", "f.line_item", "f.quantity", groepen=False))
    return [
        v4.logo(),
        v4.kop(E("titel"), intro),
        v4.status(E("status")),
        v4.knop(knop),
        v4.kaart(gegevens),
        v4.notitie(E("notitie")),
        v4.usp_strip(["status", "retour", "vragen"]),
        v4.footer(),
    ]
