# Retour aangevraagd (Shopify > Instellingen > Meldingen > Klantmeldingen > Retouren > Retourverzoek ontvangen /
# "Return request received"; trigger: klant vraagt via zijn account een retour aan, self-serve returns).
# Bouwen: py -3.12 bouw.py retour-aangevraagd
import basis as b
import retour_extra as rx

NAAM = "retour-aangevraagd"
REDEN = "Je ontvangt deze e-mail omdat je een retour aanvroeg voor een bestelling op higrip.nl."
PRELUDE = ('{%- comment -%} HÏ Grip retour aangevraagd, gebouwd met emails/_build. Feiten: 00_Brand_Core/Feiten & Actuele Staat.md. '
           'Variabelen en bronnen: zie rapport.md. '
           '[CHECK] Termijn waarbinnen HÏ Grip een aanvraag beoordeelt staat niet in Feiten: daarom geen termijn in de tekst. '
           '[CHECK] order.name en customer.first_name bevestigen in de editor (Preview). {%- endcomment -%}\n'
           + rx.VOORNAAM_RETOUR
           + '{%- assign aanvraagdatum = \'\' -%}{%- if return.requested_at -%}' + rx.datum_nl("return.requested_at", "aanvraagdatum") + '{%- endif -%}\n')

# Toegestane Shopify-namen (prefix) voor retour_extra.py test; EIGEN = eigen assign-/lusvariabelen.
TOEGESTAAN = {"return.line_items", "return.requested_at", "order.name", "order.order_status_url", "customer.first_name"}
EIGEN = {"voornaam", "aanvraagdatum", "maanden_aanvraagdatum", "m_idx_aanvraagdatum", "line_item", "stapnr"}

CTA_URL = "{{ order.order_status_url }}"
META = 'Bestelling {{ order.name }}{% if aanvraagdatum != \'\' %} &middot; aangevraagd op {{ aanvraagdatum }}{% endif %}'
NIETS_DOEN = "Je hoeft nu niets te doen. Pak nog niets in en stuur nog niets op: in onze volgende mail staat hoe je je retour verstuurt."


def _artikelen(titel="Je retourneert", thumb=64, pad_boven="28px"):
    return b.kaart(b.label(titel) + '<div style="height:10px;line-height:10px;font-size:0;">&nbsp;</div>' + rx.retourregels(thumb=thumb), pad_boven=pad_boven)


def versie_a():
    """A, veilig: volgorde van de Shopify-standaard (kop, uitleg, knop, artikelen) in de stijl van de referentie."""
    rijen = [
        b.logo_rij(),
        b.kop("Aanvraag ontvangen", intro_html=b.voornaam_aanhef(na=", we hebben je retouraanvraag ontvangen. ", zonder="We hebben je retouraanvraag ontvangen. ")
              + "We bekijken hem en je hoort van ons zodra hij is beoordeeld.", meta_html=META),
        b.tekst_rij(NIETS_DOEN, pad="20px 48px 0", grootte=14, align="center"),
        b.cta_rij(CTA_URL, "Bekijk je bestelling", breedte=250),
        _artikelen(pad_boven="0"),
        rx.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Retouraanvraag {{ order.name }} ontvangen",
                preheader="We bekijken je aanvraag. Je hoort van ons zodra hij is beoordeeld.",
                titel="Retouraanvraag {{ order.name }} ontvangen | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: geruststelling door een zichtbaar proces. De klant ziet waar hij staat en dat hij nu niets hoeft te doen."""
    tijd = b.tijdlijn([
        (True, "Aanvraag ontvangen", "{% if aanvraagdatum != '' %}{{ aanvraagdatum }}, {% endif %}bestelling {{ order.name }}"),
        (False, "Wij bekijken je aanvraag", "Je krijgt een mail zodra hij is beoordeeld."),
        (False, "Jij stuurt je pakket op", "In die mail staat precies hoe. Tot dan hoef je niets te doen."),
    ])
    rijen = [
        b.logo_rij(),
        b.kop("Retour aangevraagd", intro_html=b.voornaam_aanhef(na=", je aanvraag is binnen. ", zonder="Je aanvraag is binnen. ") + "Je hoeft nu niets te doen.",
              meta_html="Bestelling {{ order.name }}"),
        b.statusbalk(["Aangevraagd", "Beoordeling", "Opsturen"], gedaan=1, huidig=1),
        b.kaart(b.label("Wat er nu gebeurt") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + tijd, pad_boven="32px"),
        _artikelen(),
        b.cta_rij(CTA_URL, "Bekijk je bestelling", breedte=250, pad="32px 40px 8px"),
        rx.vragen(pad="20px 40px 0"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Je retouraanvraag is binnen",
                preheader="Je hoeft nu niets te doen. Je krijgt een mail zodra we hem hebben beoordeeld.",
                titel="Retouraanvraag {{ order.name }}: dit gebeurt er nu | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: links uitgelijnd, de boodschap 'niets doen' is de kop; twee kolommen wij/jij; artikelen groot; knop onderaan."""
    wij_jij = ('<tr><td class="px" style="padding:28px 40px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
               'style="border-top:1px solid ' + b.LINE + ';border-bottom:1px solid ' + b.LINE + ';"><tr>'
               '<td width="50%" valign="top" style="width:50%;padding:18px 12px 18px 0;">' + b.label("Wij") +
               '<div class="keep-white" style="font-size:15px;line-height:23px;color:' + b.WHITE + ';padding-top:6px;">Bekijken je aanvraag en mailen je zodra hij is beoordeeld.</div></td>'
               '<td width="50%" valign="top" style="width:50%;padding:18px 0 18px 12px;border-left:1px solid ' + b.LINE + ';">' + b.label("Jij") +
               '<div class="keep-white" style="font-size:15px;line-height:23px;color:' + b.WHITE + ';padding-top:6px;">Wacht op die mail. Nog niets inpakken of opsturen.</div></td>'
               '</tr></table></td></tr>')
    producten = ('<tr><td class="px" style="padding:28px 40px 0;">' + b.label("Je retourneert") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>'
                 + rx.retourregels(thumb=88) + '</td></tr>')
    rijen = [
        b.topbalk("Retour {{ order.name }}"),
        b.kop("Even niets doen", intro_html=b.voornaam_aanhef(na=", je retouraanvraag is binnen. ", zonder="Je retouraanvraag is binnen. ")
              + "We bekijken hem eerst.", meta_html=META, align="left", pad="44px 40px 0", klasse="h1xl", grootte=48),
        wij_jij,
        producten,
        b.cta_rij(CTA_URL, "Bekijk je bestelling", breedte=250, pad="32px 40px 8px", align="left"),
        rx.vragen(pad="20px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="{{ order.name }}: retour aangevraagd",
                preheader="Even niets doen. We bekijken je aanvraag en mailen je daarna wat je moet doen.",
                titel="Retour {{ order.name }} | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
