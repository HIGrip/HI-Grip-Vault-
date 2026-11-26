# Account bevestigd (Shopify > Instellingen > Meldingen > Klantmeldingen > Customer account welcome).
# Bouwen: py -3.12 bouw.py account-bevestigd
import basis as b
import account_extra as x

NAAM = "account-bevestigd"
REDEN = "Je ontvangt deze e-mail omdat je een account hebt geactiveerd op higrip.nl."
ACCOUNT = "{{ shop.url }}/account"
SHOP = "{{ shop.url }}"
PRELUDE = ('{%- comment -%} HÏ Grip account bevestigd, gebouwd met emails/_build. Variabelen: customer.first_name, shop.url. '
           '[CHECK] /account is het standaardpad van Shopify; higrip.nl/account stuurt op 24-11-2026 door naar de nieuwe klantaccounts. '
           'Of Shopify deze welkomstmail bij nieuwe klantaccounts verstuurt is niet bevestigd. {%- endcomment -%}\n'
           + x.PRELUDE_KLANT)

USP = [("1 werkdag", "verzonden", b.VERZENDBELEID), ("30 dagen", "retour", b.RETOURBELEID), ("&euro;35", "gratis verzending vanaf", b.VERZENDBELEID)]


def versie_a():
    """A, veilig: Shopify-standaard (welkom, knop) in de stijl van de referentie, plus de vaste beloftes uit Feiten."""
    rijen = [
        b.logo_rij(),
        b.kop("Welkom bij HÏ Grip",
              intro_html=b.voornaam_aanhef(na=", je account is actief. ", zonder="Je account is actief. ") + "Je bestellingen en adressen staan vanaf nu op één plek.",
              meta_html="Account actief"),
        b.cta_rij(ACCOUNT, "Naar je account", breedte=230),
        b.usp_strip(USP, pad_boven="4px"),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Welkom bij HÏ Grip, je account is actief",
                preheader="Je bestellingen en adressen staan vanaf nu op één plek.",
                titel="Welkom bij HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: bezitseffect. Laat zien wat er al voor je klaarstaat, zodat het account meteen van jou voelt."""
    tijd = b.tijdlijn([
        (True, "Je bestellingen", "Volg ze en bekijk ze later terug."),
        (True, "Je adressen", "Bewaard, zodat je ze niet opnieuw zoekt."),
        (True, "Je eigen login", "Inloggen met je e-mailadres en wachtwoord."),
    ])
    rijen = [
        b.logo_rij(),
        b.kop("Je account is actief",
              intro_html=b.voornaam_aanhef(na=", welkom. ", zonder="Welkom. ") + "Dit staat nu voor je klaar.",
              meta_html="Account HÏ Grip"),
        b.kaart(b.label("Van jou") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + tijd, pad_boven="32px"),
        b.cta_rij(ACCOUNT, "Naar je account", breedte=230),
        b.tekst_rij("Binnen 1 werkdag verzonden en 30 dagen om te retourneren. " + b.tekstlink(b.VERZENDBELEID, "Verzending") + " &middot; "
                    + b.tekstlink(b.RETOURBELEID, "Retourneren"), pad="0 40px 0", grootte=14, align="center"),
        x.vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Je account is actief. Dit staat klaar",
                preheader="Je bestellingen, je adressen en je eigen login. Alles op één plek.",
                titel="Je account is actief | HÏ Grip", rijen=rijen)


def versie_c():
    """C v2, gedurfd en sportief: teamgevoel en beweging. Links uitgelijnd, schuine volt-strepen als enig rasterelement (Design Elementen:
    max. een per uiting), grote 3500+ als teamfoto-in-cijfers, drie rijen als wedstrijdschema, een knop. Beeldslot: zie [CHECK] in de HTML."""
    strepen = ('<span class="keep-volt" style="color:' + b.VOLT + ';font-weight:800;font-style:italic;letter-spacing:.04em;">///</span>')
    kicker = ('<tr><td class="px" style="padding:44px 40px 0;font-size:13px;line-height:20px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:' + b.MUTED + ';">'
              + strepen + '&nbsp;&nbsp;Je staat in de selectie</td></tr>')
    kop = b.kop("Welkom in het team",
                intro_html=b.voornaam_aanhef(na=", je account op higrip.nl is actief. ", zonder="Je account op higrip.nl is actief. ") + "Wij leggen de basis, jij presteert.",
                align="left", pad="10px 40px 0", klasse="h1xl", grootte=48)
    beeld = ('<!-- [CHECK: beeld nodig] Teambeeld tussen kop en 3500+: een groep sporters samen in beweging (voetbal, rugby, tennis/padel), in actie, '
             'kleur, volle breedte 600 px, ronde randen, zonder halo, HÏ Grip-sokken zichtbaar. Alleen een echt bestaande foto uit HiGripMedia, '
             'eerst uploaden naar Shopify > Content > Bestanden. Tot die tijd draagt de mail zonder beeld. -->')
    team = ('<tr><td class="px" style="padding:36px 40px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '<td valign="bottom" class="keep-volt" style="font-size:72px;line-height:68px;font-weight:800;font-style:italic;color:' + b.VOLT + ';white-space:nowrap;">3500+</td>'
            '</tr><tr><td class="keep-white" style="padding-top:10px;font-size:20px;line-height:28px;font-weight:700;color:' + b.WHITE + ';">sporters gingen je voor.'
            '<br><span style="font-weight:400;color:' + b.MUTED + ';font-size:16px;">Nu speel jij mee.</span></td></tr></table></td></tr>')

    def rij(groot, titel, tekst, href=None, laatste=False):
        rand = '' if laatste else 'border-bottom:1px solid ' + b.LINE + ';'
        t = (b.tekstlink(href, tekst) if href else tekst)
        return ('<tr><td width="96" valign="middle" class="keep-volt" style="width:96px;padding:18px 0;' + rand + 'font-size:40px;line-height:42px;font-weight:800;font-style:italic;color:' + b.VOLT + ';white-space:nowrap;">' + groot + '</td>'
                '<td valign="middle" style="padding:18px 0 18px 12px;' + rand + 'font-size:14px;line-height:21px;color:' + b.MUTED + ';">'
                '<span class="keep-white" style="font-size:16px;font-weight:700;color:' + b.WHITE + ';">' + titel + '</span><br>' + t + '</td></tr>')

    schema = ('<tr><td class="px" style="padding:32px 40px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
              'style="border-top:1px solid ' + b.LINE + ';">'
              + rij("1", "Snelle aftrap", "Binnen 1 werkdag verzonden.", b.VERZENDBELEID)
              + rij("30", "Wisselen mag", "30 dagen om te retourneren.", b.RETOURBELEID)
              + rij("&euro;35", "Gratis verzending", "Vanaf een bestelling van &euro;35.", b.VERZENDBELEID, laatste=True)
              + '</table></td></tr>')
    rijen = [
        b.topbalk("Account actief"),
        kicker,
        kop,
        beeld,
        team,
        schema,
        b.cta_rij(SHOP, "Naar de shop", breedte=210, pad="36px 40px 8px", align="left"),
        b.tekst_rij("Je bestellingen en adressen vind je altijd onder Account op higrip.nl.", pad="16px 40px 0", grootte=14),
        x.vragen(pad="12px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="Welkom in het team. Tijd om te spelen",
                preheader="Je account op higrip.nl is actief. Nu speel jij mee met 3500+ sporters.",
                titel="Welkom in het team | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
