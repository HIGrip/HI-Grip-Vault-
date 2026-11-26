# Besteloverzicht = Shopify-klantmelding Draft order invoice (Instellingen > Meldingen > Klantmeldingen > Factuur conceptorder [CHECK NL-naam]).
# Variabelen: Draft order properties + Line item properties, https://help.shopify.com/en/manual/fulfillment/setup/notifications/email-variables
# Bouwen + testen: py -3.12 fase2a_run.py besteloverzicht
import basis as b
import fase2a_extra as x

NAAM = "besteloverzicht"
REDEN = "Je ontvangt deze e-mail omdat HÏ Grip een bestelling voor je heeft samengesteld."
PRELUDE = ("{%- comment -%} HÏ Grip besteloverzicht (conceptorder), gebouwd met emails/_build + fase2a_extra.py. Feiten: 00_Brand_Core/Feiten & Actuele Staat.md. "
           "[CHECK] De Shopify-standaard toont ook een persoonlijk bericht (custom_message); die variabele staat niet in de documentatie en is daarom weggelaten. {%- endcomment -%}\n"
           + x.REGELS_PRELUDE + x.CONCEPT_EXTRA
           + "{%- assign heeft_reservering = false -%}{%- if reserve_inventory_until -%}{%- assign heeft_reservering = true -%}{%- endif -%}\n"
           # datum alleen berekenen als er een reservering is (fase 2a-toets: gedeelde render.py kent geen nil | date)
           + "{%- if heeft_reservering -%}" + x.datum_nl("reserve_inventory_until", "reserveerdatum") + "{%- endif -%}\n")

CTA_LABEL = "Reken je bestelling af"
RESERVERING = "{% if heeft_reservering %}We houden deze artikelen voor je vast tot {{ reserveerdatum }}.{% endif %}"


def _artikelen(pad_boven="28px", thumb=64):
    return b.kaart('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td>' + b.label("Artikelen") + '</td>'
                   '<td align="right">' + b.label("Prijs", "right") + '</td></tr></table>' + x.spacer()
                   + x.regels(korting="applied", thumb=thumb) + x.totalen_concept(), pad_boven=pad_boven)


def versie_a():
    """A, veilig: volgorde van de Shopify-standaard (kop, knop, artikelen, totalen) in de stijl van de referentie."""
    rijen = [
        b.logo_rij(),
        b.kop("Je besteloverzicht",
              intro_html=b.voornaam_aanhef(na=", we hebben bestelling {{ name }} voor je samengesteld. ", zonder="We hebben bestelling {{ name }} voor je samengesteld. ")
              + "Klopt alles? Dan reken je hem hieronder af.",
              meta_html="Bestelling {{ name }}"),
        b.cta_rij("{{ invoice_url }}", CTA_LABEL, breedte=270),
        _artikelen(pad_boven="8px"),
        "{%- if heeft_reservering -%}" + b.tekst_rij(RESERVERING, pad="20px 40px 0", grootte=14, align="center") + "{%- endif -%}",
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Je besteloverzicht {{ name }} van HÏ Grip",
                preheader="Bestelling {{ name }}, totaal {{ total_price | money }}. Klopt alles? Dan reken je direct af.",
                titel="Besteloverzicht {{ name }} | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: moeite wegnemen. De klant ziet dat alles al gedaan is en alleen afrekenen overblijft."""
    tijd = b.tijdlijn([
        (True, "Samengesteld door HÏ Grip", "Artikelen, maten en prijzen zijn ingevuld."),
        (False, "Jij rekent af", "Klik op de knop en betaal in de beveiligde checkout van Shopify."),
        (False, "{% if requires_shipping %}Wij versturen{% else %}Klaar{% endif %}",
         "{% if requires_shipping %}Binnen 1 werkdag verzonden.{% else %}Je krijgt direct een bevestiging.{% endif %}"),
    ])
    rijen = [
        b.logo_rij(),
        b.kop("Alleen nog afrekenen",
              intro_html=b.voornaam_aanhef(na=", bestelling {{ name }} is helemaal ingevuld. ", zonder="Bestelling {{ name }} is helemaal ingevuld. ")
              + "Jij hoeft alleen nog te betalen.",
              meta_html="Besteloverzicht {{ name }}"),
        b.kaart(tijd, pad_boven="32px", binnen="8px 28px"),
        b.cta_rij("{{ invoice_url }}", CTA_LABEL, breedte=270, pad="28px 40px 8px"),
        "{%- if heeft_reservering -%}" + b.tekst_rij(RESERVERING, pad="12px 40px 0", grootte=14, align="center") + "{%- endif -%}",
        _artikelen(),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Alleen nog afrekenen: bestelling {{ name }}",
                preheader="Artikelen en prijzen zijn ingevuld. Jij klikt op afrekenen, wij versturen.",
                titel="Bestelling {{ name }}: alleen nog afrekenen | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: factuur-eerst. Links uitgelijnd, het te betalen bedrag is de kop, knop direct eronder, producten groot daarna."""
    bedrag = ('<tr><td class="px" style="padding:44px 40px 0;">'
              '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';">' + b.voornaam_aanhef(na=", dit is je besteloverzicht.", zonder="Dit is je besteloverzicht.") + '</div>'
              '<div style="padding-top:18px;">' + b.label("Te betalen") + '</div>'
              '<div class="h1xl keep-white" style="font-size:56px;line-height:60px;font-weight:800;color:' + b.WHITE + ';padding-top:4px;white-space:nowrap;">'
              '{{ nu_betalen | money }}<span class="keep-volt" style="color:' + b.VOLT + ';">.</span></div>'
              '<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';padding-top:8px;">'
              '{{ item_count }} {% if item_count == 1 %}artikel{% else %}artikelen{% endif %}'
              '{% if nu_betalen < total_price %} &middot; aanbetaling, totaal {{ total_price | money }}{% endif %}'
              '{% if heeft_reservering %} &middot; vastgehouden tot {{ reserveerdatum }}{% endif %}</div></td></tr>')
    producten = ('<tr><td class="px" style="padding:36px 40px 0;">' + b.label("Wat erin zit") + x.spacer()
                 + x.regels(korting="applied", thumb=88) + x.totalen_concept() + '</td></tr>')
    adres = ('{%- if requires_shipping and shipping_address.address1 != blank -%}<tr><td class="px" style="padding:20px 40px 0;">'
             + b.twee_kolommen([(b.info_blok("Bezorgadres", b.ADRES), b.info_blok("Verzending", "Binnen 1 werkdag verzonden"))]) + '</td></tr>{%- endif -%}')
    rijen = [
        b.topbalk("Besteloverzicht {{ name }}"),
        bedrag,
        b.cta_rij("{{ invoice_url }}", CTA_LABEL, breedte=270, pad="28px 40px 0", align="left"),
        producten,
        adres,
        x.vragen(pad="28px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Besteloverzicht {{ name }}: {{ total_price | money }}",
                preheader="{{ item_count }} {% if item_count == 1 %}artikel{% else %}artikelen{% endif %} voor je samengesteld. Klopt alles? Dan reken je af.",
                titel="Besteloverzicht {{ name }} | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
