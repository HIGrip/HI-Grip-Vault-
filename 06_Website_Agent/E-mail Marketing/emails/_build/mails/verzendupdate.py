# Verzendupdate (Shopify > Meldingen > Verzendupdate / Shipping update): trackinggegevens van een bestaande zending zijn gewijzigd.
# Doel: nieuwe gegevens doorgeven zonder dat het als nieuwe zending voelt. Bouwen: py -3.12 bouw.py verzendupdate
import basis as b
import verzending_extra as x

NAAM = "verzendupdate"
REDEN = "Je ontvangt deze e-mail omdat de trackinggegevens van bestelling {{ name }} zijn gewijzigd."
PRELUDE = ('{%- comment -%} HÏ Grip verzendupdate, gebouwd met emails/_build. {%- endcomment -%}\n' + x.LEVER_PRELUDE + x.TRACK_PRELUDE)
TOEGESTAAN = {"name", "order_status_url", "fulfillment", "item_count", "shipping_address", "billing_address", "customer", "delivery_agreements"}

_ZIN = "JE trackinggegevens zijn bijgewerkt. Het is hetzelfde pakket, er komt niets extra. "
INTRO = (x.aanhef(_ZIN.replace("JE", "je"), _ZIN.replace("JE", "Je"))
         + '{% if heeft_tracking %}Volg het vanaf nu met de gegevens hieronder.{% else %}Op je bestelpagina zie je de actuele stand.{% endif %}')


def _nieuw_kaart(groot=False, pad_boven="28px"):
    return b.kaart(b.label("Nieuwe trackinggegevens") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + x.tracking_regels(groot=groot), pad_boven=pad_boven)


def _inhoud(thumb=56):
    return b.kaart(b.label("In dit pakket") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + x.regels(thumb=thumb), pad_boven="16px")


def versie_a():
    """A, veilig: Shopify-volgorde, statusbalk blijft op 'Verzonden' zodat duidelijk is dat er niets veranderd is aan de status."""
    return dict(onderwerp="Update voor bestelling {{ name }}",
                preheader="Je trackinggegevens zijn bijgewerkt. Hetzelfde pakket, alleen een nieuwe code.",
                titel="Update bestelling {{ name }} | HÏ Grip",
                rijen=[b.logo_rij(), b.kop("Nieuwe trackingcode", intro_html=INTRO, meta_html="Bestelling {{ name }}"),
                       b.statusbalk(["Bevestigd", "Verzonden", "Bezorgd"], gedaan=2, huidig=2),
                       b.cta_rij("{{ cta_url }}", x.CTA_LABEL, breedte=250, pad="30px 40px 8px"),
                       _nieuw_kaart(), _inhoud(), x.vragen(), b.footer(REDEN)])


def versie_b():
    """B, psychologisch: eerst geruststellen ('niets aan de hand'), pas daarna de nieuwe code groot. Voorkomt de gedachte
    'heb ik twee keer besteld?' of 'is er iets mis?'."""
    gerust = b.tekst_rij('<span class="keep-volt" style="color:' + b.VOLT + ';font-weight:600;">Niets aan de hand.</span> '
                         'Je pakket is gewoon onderweg. Alleen de code waarmee je het volgt is veranderd.', pad="22px 40px 0", grootte=15, align="center")
    return dict(onderwerp="Je pakket heeft een nieuwe trackingcode",
                preheader="Niets aan de hand: hetzelfde pakket, alleen een nieuwe code om het te volgen.",
                titel="Nieuwe trackingcode {{ name }} | HÏ Grip",
                rijen=[b.logo_rij(), b.kop("Zelfde pakket, nieuwe code", intro_html=x.aanhef("hier is je update.", "Hier is je update."), meta_html="Bestelling {{ name }}"),
                       gerust, _nieuw_kaart(groot=True, pad_boven="18px"),
                       b.cta_rij("{{ cta_url }}", x.CTA_LABEL, breedte=250, pad="28px 40px 8px"),
                       _inhoud(thumb=48), x.vragen(), b.footer(REDEN)])


def versie_c():
    """C, gedurfd: alleen het nieuws. Links uitgelijnd, de code zelf is de kop-ondertitel, geen statusbalk, geen inhoudskaart
    (de klant kreeg die al in de verzendbevestiging); inhoud als één regel."""
    kort = b.tekst_rij('{{ fulfillment.item_count }} {% if fulfillment.item_count == 1 %}artikel{% else %}artikelen{% endif %} naar ' + x.ADRES_KORT + '.',
                       pad="18px 40px 0", grootte=13)
    lijst = '<tr><td class="px" style="padding:30px 40px 0;">' + b.label("Nieuwe trackinggegevens") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + x.tracking_regels(groot=True) + '</td></tr>'
    return dict(onderwerp="Nieuwe trackingcode voor {{ name }}",
                preheader="{% if heeft_tracking %}Je volgt je pakket vanaf nu met deze code.{% else %}Je trackinggegevens zijn bijgewerkt.{% endif %}",
                titel="Nieuwe trackingcode {{ name }} | HÏ Grip",
                rijen=[b.topbalk("Update &middot; {{ name }}"),
                       b.kop("Nieuwe code, zelfde pakket", intro_html=INTRO, align="left", pad="44px 40px 0", klasse="h1xl", grootte=44),
                       lijst, b.cta_rij("{{ cta_url }}", x.CTA_LABEL, breedte=250, pad="26px 40px 0", align="left"),
                       kort, x.vragen(pad="20px 40px 0", align="left"), b.footer(REDEN)])


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
