# Onderweg (Shopify > Meldingen > Verzendupdate: Wordt vandaag bezorgd / Out for delivery). Niet voor lokale levering (Shopify-doc).
# Doel: klant weet dat het pakket vandaag komt. Bouwen: py -3.12 bouw.py onderweg
import basis as b
import verzending_extra as x

NAAM = "onderweg"
REDEN = "Je ontvangt deze e-mail omdat de vervoerder meldt dat bestelling {{ name }} vandaag wordt bezorgd."
# Geen verwachte bezorgdatum: fulfillment.estimated_delivery_at vult Shopify alleen bij carrier-calculated rates
# (o.a. USPS/UPS/FedEx), niet voor NL-vervoerders. De vervoerder meldt 'vandaag', dus de mail zegt 'vandaag'.
PRELUDE = ('{%- comment -%} HÏ Grip onderweg, gebouwd met emails/_build. {%- endcomment -%}\n' + x.LEVER_PRELUDE + x.TRACK_PRELUDE)
TOEGESTAAN = {"name", "order_status_url", "fulfillment", "item_count", "shipping_address", "billing_address", "customer", "delivery_agreements"}

DAG = "vandaag"
_ZIN = "{% if trk_bedrijf != '' %}{{ trk_bedrijf }}{% else %}De vervoerder{% endif %} brengt JE pakket " + DAG + ". "
_ZIN_K = "{% if trk_bedrijf != '' %}{{ trk_bedrijf }}{% else %}de vervoerder{% endif %} brengt je pakket " + DAG + ". "
INTRO = (x.aanhef(_ZIN_K, _ZIN.replace("JE", "je"))
         + '{% if heeft_tracking %}De actuele stand zie je bij de vervoerder.{% else %}De actuele stand zie je op je bestelpagina.{% endif %}')


def _thuis(align="left", pad="24px 40px 0"):
    """Wat de klant kan doen, zonder beloftes over het beleid van de vervoerder (staat niet in de vault)."""
    return b.tekst_rij('Niet thuis? Bij de vervoerder zie je {% if heeft_tracking %}via de knop {% endif %}welke opties je hebt, zoals bezorgen bij de buren of een afhaalpunt.',
                       pad=pad, grootte=14, align=align)


def versie_a():
    """A, veilig: statusbalk met 'Vandaag' als huidige stap, knop, trackinggegevens en inhoud."""
    return dict(onderwerp="Bestelling {{ name }} komt vandaag",
                preheader="{% if trk_bedrijf != '' %}{{ trk_bedrijf }}{% else %}De vervoerder{% endif %} is onderweg naar je. Volg je pakket met één tik.",
                titel="Bestelling {{ name }} komt vandaag | HÏ Grip",
                rijen=[b.logo_rij(), b.kop("Vandaag bij je", intro_html=INTRO, meta_html="Bestelling {{ name }}"),
                       b.statusbalk(["Verzonden", "Vandaag", "Bezorgd"], gedaan=1, huidig=2),
                       x.deel_melding(pad="22px 40px 0"),
                       b.cta_rij("{{ cta_url }}", x.CTA_LABEL, breedte=250, pad="30px 40px 8px"),
                       b.kaart(b.label("Track &amp; trace") + '<div style="height:8px;line-height:8px;font-size:0;">&nbsp;</div>' + x.tracking_regels()
                               + '<div style="height:18px;line-height:18px;font-size:0;">&nbsp;</div>' + b.label("In dit pakket") + x.regels(), pad_boven="28px"),
                       _thuis(align="center"), x.vragen(pad="20px 40px 0"), b.footer(REDEN)])


def versie_b():
    """B, psychologisch: anticipatie. Eén groot 'vandaag' en een concrete actie (zorg dat iemand opendoet / kies een optie),
    zodat de klant het pakket niet misloopt. Eerste gebruik als vooruitblik op het moment van uitpakken."""
    dag_blok = b.kaart('<div style="text-align:center;">' + b.label("Verwachte bezorging", align="center")
                       + '<div class="keep-white" style="font-size:34px;line-height:40px;font-weight:800;color:' + b.WHITE + ';text-transform:uppercase;padding-top:8px;">'
                       + 'Vandaag</div>'
                       + '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';padding-top:6px;">{% if trk_bedrijf != \'\' %}{{ trk_bedrijf }}{% else %}Vervoerder{% endif %} &middot; bestelling {{ name }}</div></div>',
                       pad_boven="28px")
    return dict(onderwerp="Vandaag binnen: je gripsokken",
                preheader="Je pakket is vandaag onderweg naar je deur. Zo mis je het niet.",
                titel="Vandaag binnen | HÏ Grip",
                rijen=[b.logo_rij(), b.kop("Vandaag binnen", intro_html=INTRO), dag_blok, x.deel_melding(pad="18px 40px 0"),
                       b.cta_rij("{{ cta_url }}", x.CTA_LABEL, breedte=250, pad="28px 40px 8px"),
                       _thuis(align="center", pad="16px 40px 0"),
                       b.kaart(b.label("In dit pakket") + x.regels(thumb=48), pad_boven="26px"),
                       x.vragen(), b.footer(REDEN)])


def versie_c():
    """C, gedurfd: kop is alleen 'Vandaag.' op 56 px, links uitgelijnd, knop meteen eronder, rest als korte lijst."""
    lijst = ('<tr><td class="px" style="padding:30px 40px 0;">' + b.label("Track &amp; trace") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>'
             + x.tracking_regels() + '<div style="height:22px;line-height:22px;font-size:0;">&nbsp;</div>' + b.label("In dit pakket") + x.regels(thumb=72) + '</td></tr>')
    return dict(onderwerp="Vandaag: bestelling {{ name }}",
                preheader="{% if trk_bedrijf != '' %}{{ trk_bedrijf }}{% else %}De vervoerder{% endif %} brengt je pakket vandaag.",
                titel="Vandaag: bestelling {{ name }} | HÏ Grip",
                rijen=[b.topbalk("Vandaag &middot; {{ name }}"),
                       b.kop("Vandaag", intro_html=INTRO, align="left", pad="44px 40px 0", klasse="h1xl", grootte=56),
                       b.cta_rij("{{ cta_url }}", x.CTA_LABEL, breedte=250, pad="28px 40px 0", align="left"),
                       x.deel_melding(pad="22px 40px 0", align="left"), _thuis(pad="18px 40px 0"), lijst,
                       x.vragen(pad="22px 40px 0", align="left"), b.footer(REDEN)])


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
