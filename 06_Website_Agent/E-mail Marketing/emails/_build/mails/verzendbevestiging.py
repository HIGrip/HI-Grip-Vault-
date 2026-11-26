# Verzendbevestiging (Shopify > Instellingen > Meldingen > Klantmeldingen > Verzendbevestiging / Shipping confirmation).
# Drie versies op de gedeelde basis + verzending_extra. Bouwen: py -3.12 bouw.py verzendbevestiging
import basis as b
import verzending_extra as x

NAAM = "verzendbevestiging"
REDEN = "Je ontvangt deze e-mail omdat (een deel van) je bestelling {{ name }} is verzonden."
PRELUDE = ('{%- comment -%} HÏ Grip verzendbevestiging, gebouwd met emails/_build. Feiten: 00_Brand_Core/Feiten & Actuele Staat.md. {%- endcomment -%}\n'
           + x.LEVER_PRELUDE + x.TRACK_PRELUDE)
TOEGESTAAN = {"name", "order_status_url", "fulfillment", "item_count", "shipping_address", "billing_address", "customer", "delivery_agreements"}

_ZIN = "{% if is_local %}JE bestelling is onderweg naar je.{% else %}JE pakket is de deur uit{% if trk_bedrijf != '' %} met {{ trk_bedrijf }}{% endif %}.{% endif %} "
INTRO = (x.aanhef(_ZIN.replace("JE", "je"), _ZIN.replace("JE", "Je"))
         + '{% if heeft_tracking %}Met de knop volg je hem tot aan je deur.{% else %}Op je bestelpagina zie je de actuele stand.{% endif %}')


def _zending_kaart(pad_boven="28px"):
    return b.kaart(b.label("Track &amp; trace") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + x.tracking_regels()
                   + '<div style="height:18px;line-height:18px;font-size:0;">&nbsp;</div>' + b.label("In dit pakket")
                   + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + x.regels(), pad_boven=pad_boven)


def _adres_kaart():
    return b.kaart(b.twee_kolommen([(b.info_blok("Bezorgadres", b.ADRES), b.info_blok("Bestelling", "{{ name }}"))]), binnen="10px 28px 24px")


def versie_a():
    """A, veilig: volgorde van de Shopify-standaard (kop, knop, artikelen, adres) in de stijl van de referentie."""
    rijen = [
        b.logo_rij(),
        b.kop("Je pakket is onderweg", intro_html=INTRO,
              meta_html="Bestelling {{ name }}"),
        b.statusbalk(["Bevestigd", "Verzonden", "Bezorgd"], gedaan=2, huidig=2),
        x.deel_melding(pad="24px 40px 0"),
        b.cta_rij("{{ cta_url }}", x.CTA_LABEL, breedte=250, pad="30px 40px 8px"),
        _zending_kaart(),
        _adres_kaart(),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Bestelling {{ name }} is onderweg",
                preheader="{% if heeft_tracking %}Volg je pakket{% if trk_bedrijf != '' %} bij {{ trk_bedrijf }}{% endif %} met je trackingnummer.{% else %}Je pakket is de deur uit. Alles staat hieronder.{% endif %}",
                titel="Bestelling {{ name }} is onderweg | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: gevoel van controle. Trackingnummer, vervoerder en adres staan als één 'pakketlabel' bovenaan,
    zodat de klant niets hoeft te zoeken en weet waar hij moet kijken als hij wil weten waar zijn pakket is."""
    label_kaart = b.kaart(
        b.label("Jouw pakket") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + x.tracking_regels(groot=True)
        + '<div style="height:14px;line-height:14px;font-size:0;border-bottom:1px solid ' + b.LINE + ';">&nbsp;</div>'
        + b.twee_kolommen([(b.info_blok("Naar", b.ADRES), b.info_blok("Bestelling", "{{ name }}<br>{{ fulfillment.item_count }} {% if fulfillment.item_count == 1 %}artikel{% else %}artikelen{% endif %}"))]),
        pad_boven="30px")
    rijen = [
        b.logo_rij(),
        b.kop("Verzonden", intro_html=INTRO, meta_html="Bestelling {{ name }}"),
        label_kaart,
        x.deel_melding(pad="18px 40px 0"),
        b.cta_rij("{{ cta_url }}", x.CTA_LABEL, breedte=250, pad="28px 40px 8px"),
        b.kaart(b.label("In dit pakket") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + x.regels(thumb=48), pad_boven="24px"),
        x.vragen(tekst="Klopt het adres niet?"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Verzonden: zo volg je bestelling {{ name }}",
                preheader="{% if heeft_tracking %}Je trackingnummer staat bovenaan. Eén tik en je ziet waar je pakket is.{% else %}Je pakket is de deur uit. Hier staat wat erin zit en waar het heen gaat.{% endif %}",
                titel="Bestelling {{ name }} verzonden | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: links uitgelijnd, bestemming als kop ('Onderweg naar Utrecht'), knop direct onder de kop, geen statusbalk;
    pakketinhoud en trackingnummer als compacte lijst eronder."""
    kop_tekst = "Onderweg{% if shipping_address.city != blank and is_local == false %} naar {{ shipping_address.city }}{% endif %}"
    lijst = ('<tr><td class="px" style="padding:30px 40px 0;">' + b.label("Track &amp; trace") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>'
             + x.tracking_regels() + '<div style="height:22px;line-height:22px;font-size:0;">&nbsp;</div>' + b.label("In dit pakket")
             + '<div style="height:4px;line-height:4px;font-size:0;">&nbsp;</div>' + x.regels(thumb=72) + '</td></tr>')
    rijen = [
        b.topbalk("Verzonden &middot; {{ name }}"),
        b.kop(kop_tekst, intro_html=INTRO, align="left", pad="44px 40px 0", klasse="h1xl", grootte=48),
        b.cta_rij("{{ cta_url }}", x.CTA_LABEL, breedte=250, pad="28px 40px 0", align="left"),
        x.deel_melding(pad="22px 40px 0", align="left"),
        lijst,
        b.tekst_rij('Bezorgadres: ' + x.ADRES_KORT + '.', pad="18px 40px 0", grootte=13),
        x.vragen(pad="20px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Onderweg: bestelling {{ name }}",
                preheader="{% if heeft_tracking %}{{ trk_bedrijf | default: 'De vervoerder' }} heeft je pakket. Volg het met één tik.{% else %}Je pakket is de deur uit. Alles staat hieronder.{% endif %}",
                titel="Onderweg: bestelling {{ name }} | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
