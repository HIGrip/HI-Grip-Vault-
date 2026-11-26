# V4 bezorgd (26-11-2026). Teksten = FINAL-v3 (basis A + onderwerp Lars). Bouw = mal orderbevestiging (basis_v4.py).
# Variabelen uit de prelude van FINAL-v3: voornaam, trk_bedrijf, heeft_tracking, deelzending (verzending_extra.py).
import basis_v4 as v4

MAIL = "bezorgd"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731


def BEELDEN(g):
    g.titel_auto("Je pakket is bezorgd")
    g.intro_auto("Ik hoop dat je veel plezier hebt van je gripsokken.")
    g.status(["Bevestigd", "Verzonden", "Bezorgd"], gedaan=3, naam="status")
    g.zet_tekst("status", "Bevestigd, verzonden en bezorgd.")
    zoek = "Kijk bij de buren, in je brievenbus of op een veilige plek bij de deur."
    slot = "Is het er echt niet, mail ons dan met je bestelnummer."
    g.blok("Niet gevonden?", zoek + " Bij de vervoerder zie je waar het is afgeleverd. " + slot, "niet-gevonden-tracking")
    g.blok("Niet gevonden?", zoek + " " + slot, "niet-gevonden")
    g.blok("Past de maat niet?", "Je hebt 30 dagen om het terug te sturen.", "retour", link="Zo werkt retourneren")


def rijen():
    gegevens = (v4.aanhef("je pakket is bezorgd{% if trk_bedrijf != '' %} door {{ trk_bedrijf }}{% endif %}.",
                          "Je pakket is bezorgd{% if trk_bedrijf != '' %} door {{ trk_bedrijf }}{% endif %}.",
                          sub="Bestelling {{ name }}")
                + "{%- if deelzending -%}<div class=\"keep-white\" style=\"padding-top:14px;font-size:14px;line-height:22px;color:#FFFFFF;\">"
                  "Deel van je bestelling. In dit pakket {% if fulfillment.item_count == 1 %}zit 1 artikel{% else %}zitten {{ fulfillment.item_count }} artikelen{% endif %} "
                  "van de {{ item_count }}. Voor de rest krijg je een eigen verzendmail.</div>{%- endif -%}"
                + v4.artikelen("fl in fulfillment.fulfillment_line_items", "fl.line_item", "fl.quantity"))
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        v4.status(E("status")),
        v4.knop(v4.img(v4.orderbev("knop-bestelling"), "{{ order_status_url }}")),
        v4.kaart(gegevens),
        v4.blok_keuze("heeft_tracking", E("niet-gevonden-tracking"), E("niet-gevonden"), pad="32px 48px 0"),
        v4.blok(E("retour"), v4.RETOURBELEID),
        v4.notitie(v4.gedeeld("notitie-vragen")),
        v4.usp_strip(["status", "retour", "vragen"]),
        v4.footer(),
    ]
