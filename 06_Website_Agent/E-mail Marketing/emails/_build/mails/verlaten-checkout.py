# Verlaten checkout = Shopify-klantmelding Abandoned checkout (Instellingen > Meldingen > Verlaten checkout [CHECK NL-naam]),
# of dezelfde mail in SendWILL als Team HÏ Grip hem daar laat lopen ([CHECK], zie rapport.md: nooit beide tegelijk aan).
# Regels: subtotal_line_items, zoals de huidige Shopify-templates voor verlaten checkout (bron: help.shopify.com,
# "Bundles grouped view email notification template updates": zoek de regel-lus op subtotal_line_items). Correctie ronde 1 na toets.md.
# Variabelen verder: subtotal_price, total_price, shipping_price, line item properties (V).
# [CHECK] De link terug naar de checkout heet in de Shopify-standaard {{ url }}. Bevestigen in de editor.
# [CHECK] Afmeldlink: hg_afmeld_url is een PLACEHOLDER, geen bevestigde SendWILL-merge-tag.
# Grens (kaart): verliesaversie mag, maar GEEN verzonnen schaarste, korting, deadline of voorraadclaim.
import basis as b
import fase2a_extra as x

NAAM = "verlaten-checkout"
REDEN = "Je ontvangt deze e-mail omdat je bij HÏ Grip een bestelling bent begonnen maar nog niet hebt afgerekend."
FOOTER_LINKS = [("Verzending", b.VERZENDBELEID), ("Retourneren", b.RETOURBELEID), ("Afmelden", "{{ afmeld_url }}")]
REGELS = "{%- for line in subtotal_line_items -%}"

PRELUDE = ("{%- comment -%} HÏ Grip verlaten checkout, gebouwd met emails/_build + fase2a_extra.py. Geen korting, geen schaarste, geen deadline. "
           "Feiten: gratis verzending vanaf €35 (alle landen), binnen 1 werkdag verzonden, 30 dagen retour (Feiten, Verzending en retour). "
           "[CHECK] Afmeldlink: vervang hg_afmeld_url door de echte SendWILL-afmeldvariabele. Blijft de mail een Shopify-melding, "
           "bevestig dan in de editor of unsubscribe_url bestaat en zet die hier. Nooit een eigen URL invullen. {%- endcomment -%}\n"
           + x.REGELS_PRELUDE.replace("{%- for line in line_items -%}", REGELS)
           + "{%- assign tot_gratis = 3500 | minus: subtotal_price -%}\n"
           "{%- assign heeft_maat = false -%}" + REGELS
           + "{%- unless line.variant.title == blank or line.variant.title == 'Default Title' -%}{%- assign heeft_maat = true -%}{%- endunless -%}{%- endfor -%}\n"
           "{%- assign afmeld_url = hg_afmeld_url -%}\n")
assert REGELS in PRELUDE and "in line_items" not in PRELUDE

CTA_LABEL = "Ga verder met afrekenen"
USPS = [("Gratis", "verzending vanaf €35", b.VERZENDBELEID), ("1 werkdag", "verzonden", b.VERZENDBELEID), ("30 dagen", "retour", b.RETOURBELEID)]
DREMPEL = ("{% if tot_gratis > 0 %}Nog {{ tot_gratis | money }} tot gratis verzending.{% else %}Je bestelling wordt gratis verzonden.{% endif %}")


def _mandje(pad_boven="28px", thumb=64, lus=REGELS, titel="In je mandje"):
    return b.kaart(b.label(titel) + x.spacer() + x.regels(lus=lus, korting="allocations", thumb=thumb) + x.totalen_checkout(), pad_boven=pad_boven)


def versie_a():
    """A, veilig: korte herinnering, het mandje, één knop, de vaste USP's uit Feiten."""
    rijen = [
        b.logo_rij(),
        b.kop("Je mandje wacht nog op je",
              intro_html=b.voornaam_aanhef(na=", je was bijna klaar met je bestelling. ", zonder="Je was bijna klaar met je bestelling. ")
              + "Met de knop ga je verder waar je gebleven was.",
              ),
        _mandje(),
        b.cta_rij("{{ url }}", CTA_LABEL, breedte=280, pad="30px 40px 0"),
        b.usp_strip(USPS, pad_boven="32px"),
        x.vragen(),
        b.footer(REDEN, links=FOOTER_LINKS),
    ]
    return dict(onderwerp="Je mandje bij HÏ Grip wacht nog op je",
                preheader="Je was bijna klaar. Ga verder waar je gebleven was.",
                titel="Je mandje | HÏ Grip", rijen=rijen)


def versie_b():
    """B, psychologisch: verliesaversie zonder druk (bezitseffect). Wat je mist is het eigen, al gekozen mandje
    en de feitelijke drempel voor gratis verzending. Geen schaarste of deadline. Kop, intro en retourzin volgen of er een maat is gekozen."""
    kop = "{% if heeft_maat %}Jouw maat is al gekozen{% else %}Je keuze is al gemaakt{% endif %}"
    wat = "{% if heeft_maat %}je gripsokken al uitgezocht{% else %}je bestelling al samengesteld{% endif %}"
    wat_hoofd = "{% if heeft_maat %}Je gripsokken had je al uitgezocht{% else %}Je bestelling had je al samengesteld{% endif %}"
    rijen = [
        b.logo_rij(),
        b.kop(kop,
              intro_html=b.voornaam_aanhef(na=", je had " + wat + ". ", zonder=wat_hoofd + ". ")
              + "Alles ligt nog in je mandje: rond af en wij versturen binnen 1 werkdag.",
              ),
        _mandje(),
        b.tekst_rij('<span class="keep-white" style="color:' + b.WHITE + ';font-weight:600;">' + DREMPEL + '</span>', pad="18px 40px 0", grootte=14, align="center"),
        b.cta_rij("{{ url }}", CTA_LABEL, breedte=280, pad="24px 40px 0"),
        b.tekst_rij("{% if heeft_maat %}Twijfel je over de maat?{% else %}Toch niet wat je zocht?{% endif %} Je hebt 30 dagen om te retourneren.",
                    pad="18px 40px 0", grootte=14, align="center"),
        x.vragen(),
        b.footer(REDEN, links=FOOTER_LINKS),
    ]
    return dict(onderwerp="Je hoeft niets opnieuw te kiezen",
                preheader="Alles ligt nog in je mandje. Rond af en wij versturen binnen 1 werkdag.",
                titel="Jouw mandje | HÏ Grip", rijen=rijen)


def versie_c():
    """C, gedurfd: product-eerst. Groot eerste product als held met regelprijs, links uitgelijnd, korte zin, knop; daarna de rest van het mandje."""
    prijs = ('{% if held.original_line_price > held.final_line_price %}<span style="text-decoration:line-through;">{{ held.original_line_price | money }}</span> {% endif %}'
             '<span class="keep-white" style="color:' + b.WHITE + ';font-weight:700;">{{ held.final_line_price | money }}</span>')
    held = ('{%- assign held = subtotal_line_items.first -%}<tr><td class="px" style="padding:36px 40px 0;">'
            '{% if held.image %}<img src="{{ held.image | img_url: \'800x800\' }}" width="520" alt="{{ held.product.title | default: held.title | escape }}" '
            'style="display:block;width:100%;max-width:520px;height:auto;border-radius:18px;border:0;background-color:' + b.LINE + ';">{% endif %}'
            '<div class="keep-white" style="font-size:20px;line-height:28px;font-weight:700;color:' + b.WHITE + ';padding-top:18px;">{{ held.product.title | default: held.title }}</div>'
            '<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';">'
            '{%- unless held.variant.title == blank or held.variant.title == \'Default Title\' -%}Maat {{ held.variant.title }} &middot; {% endunless -%}'
            'Aantal {{ held.quantity }} &middot; ' + prijs + '</div>'
            '{% if subtotal_line_items.size > 1 %}<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';">En nog {{ subtotal_line_items.size | minus: 1 }} '
            '{% if subtotal_line_items.size == 2 %}artikel{% else %}artikelen{% endif %} in je mandje.</div>{% endif %}'
            '</td></tr>')
    rijen = [
        b.topbalk("Je mandje"),
        b.kop("Nog niet afgerekend", intro_html=b.voornaam_aanhef(na=", deze lag nog in je mandje.", zonder="Deze lag nog in je mandje."), align="left", pad="40px 40px 0"),
        held,
        b.cta_rij("{{ url }}", CTA_LABEL, breedte=280, pad="24px 40px 0", align="left"),
        _mandje(pad_boven="32px", thumb=56, lus="{%- for line in subtotal_line_items offset: 1 -%}",
                titel="{% if subtotal_line_items.size > 1 %}Ook in je mandje{% else %}Overzicht{% endif %}"),
        b.tekst_rij(DREMPEL + " Binnen 1 werkdag verzonden, 30 dagen retour.", pad="20px 40px 0", grootte=14),
        x.vragen(align="left"),
        b.footer(REDEN, links=FOOTER_LINKS),
    ]
    return dict(onderwerp="Nog niet afgerekend: je mandje bij HÏ Grip",
                preheader="{{ subtotal_line_items.first.product.title | default: subtotal_line_items.first.title }} lag nog in je mandje.",
                titel="Je mandje | HÏ Grip", rijen=rijen)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}
