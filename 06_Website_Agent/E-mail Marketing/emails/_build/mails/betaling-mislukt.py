# Betaling mislukt = Shopify-klantmelding Payment error [CHECK naam en of hij voor gewone orders verstuurd wordt, bv. bij uitgestelde
# betaalmethodes zoals Klarna of bankoverschrijving]. Variabelen: Order properties (V) + transactions met status failure/error (L).
# Kernboodschap volgens INVENTARIS: er is niets afgeschreven, en zo probeer je het opnieuw.
import basis as b
import fase2a_extra as x

NAAM = "betaling-mislukt"
REDEN = "Je ontvangt deze e-mail omdat de betaling van je bestelling bij HÏ Grip niet is gelukt."
PRELUDE = ("{%- comment -%} HÏ Grip betaling mislukt, gebouwd met emails/_build + fase2a_extra.py. Geen promo. "
           "[CHECK] 'Er is niets afgeschreven' geldt voor een mislukte transactie; laat Team HÏ Grip bevestigen dat dit geldt voor alle betaalmethodes in de checkout (staan niet in Feiten). {%- endcomment -%}\n"
           + b.ORDER_PRELUDE + x.MISLUKT_PRELUDE)

CTA_LABEL = "Probeer opnieuw te betalen"
NIETS = "Er is niets van je rekening afgeschreven."
VIA = "{% if mislukt_via != '' %} via {{ mislukt_via }}{% endif %}"
OORZAKEN = ["Je hebt de betaling afgebroken of het scherm van je bank gesloten.",
            "De betaling duurde te lang en is verlopen.",
            "Je bank of betaalaanbieder heeft de betaling niet goedgekeurd."]


def _artikelen(pad_boven="28px"):
    return b.kaart(b.label("Je bestelling") + x.spacer() + b.orderregels(thumb=56) + b.totalen(), pad_boven=pad_boven)


def versie_a():
    """A, veilig: wat er gebeurde, geruststelling, knop, de bestelling."""
    rijen = [
        b.logo_rij(),
        b.kop("Je betaling is niet gelukt",
              intro_html=b.voornaam_aanhef(na=", de betaling" + VIA + " voor bestelling {{ name }} is niet gelukt. ", zonder="De betaling" + VIA + " voor bestelling {{ name }} is niet gelukt. ")
              + NIETS,
              meta_html="Bestelling {{ name }}"),
        b.cta_rij("{{ order_status_url }}", CTA_LABEL, breedte=290),
        _artikelen(pad_boven="8px"),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Betaling niet gelukt voor bestelling {{ name }}",
                preheader="Er is niets afgeschreven. Probeer het opnieuw, ook met een andere betaalmethode.",
                titel="Betaling niet gelukt {{ name }} | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: schuld wegnemen en angst wegnemen (eerst geruststellen, dan normaliseren, dan één actie)."""
    rijen = [
        b.logo_rij(),
        b.kop("Geen zorgen, er is niets afgeschreven",
              intro_html=b.voornaam_aanhef(na=", de betaling" + VIA + " voor bestelling {{ name }} is niet doorgekomen. Dat is zo opgelost.",
                                           zonder="De betaling" + VIA + " voor bestelling {{ name }} is niet doorgekomen. Dat is zo opgelost."),
              meta_html="Bestelling {{ name }}", grootte=36),
        b.kaart(b.label("Wat er meestal speelt") + x.spacer(4) + x.punten(OORZAKEN), pad_boven="30px", binnen="22px 28px 12px"),
        b.cta_rij("{{ order_status_url }}", CTA_LABEL, breedte=290, pad="28px 40px 8px"),
        b.tekst_rij("Lukt het weer niet? Kies dan een andere betaalmethode, of mail ons.", pad="12px 40px 0", grootte=14, align="center"),
        _artikelen(),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Geen zorgen: er is niets afgeschreven ({{ name }})",
                preheader="Je betaling kwam niet door. Opnieuw proberen kan ook met een andere betaalmethode.",
                titel="Betaling niet doorgekomen {{ name }} | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: status-eerst. Een onderbroken statusbalk laat zien waar het stokt; het witte ticket met de knop lost het op."""
    balk = b.statusbalk(["Besteld", "Betaald", "Verzonden"], gedaan=1, huidig=1)
    inhoud = (x.ticket_label("Bestelling {{ name }}")
              + '<div style="font-size:30px;line-height:34px;font-weight:800;color:' + b.INK + ';padding-top:8px;">Betaling niet gelukt</div>'
              + '<div style="font-size:15px;line-height:23px;color:#3A3B3F;padding-top:10px;">' + NIETS + ' Te betalen: <strong>{{ total_price | money }}</strong>.</div>'
              + '<div style="padding-top:22px;">' + b.cta("{{ order_status_url }}", CTA_LABEL, breedte=280, variant="zwart") + '</div>')
    rijen = [
        b.topbalk("Bestelling {{ name }}"),
        b.kop("Hier stokt het", intro_html=b.voornaam_aanhef(na=", je bestelling staat op ons lijstje. Alleen de betaling" + VIA + " kwam niet door.",
                                                             zonder="Je bestelling staat op ons lijstje. Alleen de betaling" + VIA + " kwam niet door."),
              align="left", pad="40px 40px 0"),
        balk,
        x.ticket(inhoud),
        b.tekst_rij("Lukt het weer niet? Kies een andere betaalmethode of mail ons.", pad="18px 40px 0", grootte=14),
        _artikelen(),
        x.vragen(align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Bestelling {{ name }}: de betaling kwam niet door",
                preheader="Er is niets afgeschreven. Met één knop probeer je het opnieuw.",
                titel="Betaling niet gelukt {{ name }} | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
