# Extra componenten voor fase 2a (order en betaling): besteloverzicht, betaling-vereist, betaling-mislukt,
# verlaten-checkout, bestelling-geannuleerd, terugbetaling. Bouwt alleen OP basis.py (wijzigt hem niet):
# alle kleuren, knoppen, kaarten en de footer komen uit basis.py. Variabelen: bron V en L uit ../INVENTARIS.md.
import basis as b

# ---------- Liquid-prelude ----------
VOORNAAM = "{%- assign voornaam = shipping_address.first_name | default: billing_address.first_name | default: customer.first_name | default: '' | strip -%}\n"


def datum_nl(bron, doel):
    """Nederlandse datum van Liquid-variabele `bron` in variabele `doel` (zelfde aanpak als basis.DATUM_NL)."""
    return (b.DATUM_NL.replace("BRON", bron).replace("besteldatum", doel).replace("m_idx", doel + "_m"))


# Conceptorder (Draft order invoice) en verlaten checkout: line_items in plaats van subtotal_line_items, shipping_price (V).
REGELS_PRELUDE = (VOORNAAM
                  + "{%- assign regels_totaal = 0 -%}{%- for line in line_items -%}{%- assign regels_totaal = regels_totaal | plus: line.final_line_price -%}{%- endfor -%}\n"
                  "{%- assign orderkorting = regels_totaal | minus: subtotal_price -%}\n"
                  "{%- assign verzendbedrag = shipping_price | default: 0 -%}\n")

# Terugbetalingen op de order (transaction kind refund + status success, bron L).
TERUG_PRELUDE = ("{%- assign terug = 0 -%}{%- assign terug_via = '' -%}{%- for t in transactions -%}"
                 "{%- if t.kind == 'refund' and t.status == 'success' -%}{%- assign terug = terug | plus: t.amount -%}"
                 "{%- assign terug_via = t.gateway_display_name | default: '' -%}{%- endif -%}{%- endfor -%}\n")

# Mislukte betaling (transaction status failure of error, bron L).
MISLUKT_PRELUDE = ("{%- assign mislukt_via = '' -%}{%- for t in transactions -%}"
                   "{%- if t.status == 'failure' or t.status == 'error' -%}{%- assign mislukt_via = t.gateway_display_name | default: '' -%}{%- endif -%}{%- endfor -%}\n")


# ---------- productregels ----------
def regels(lus="{%- for line in line_items -%}", aantal="{{ line.quantity }}", thumb=64, toon_prijs=True, korting="geen", sluit="{%- endfor -%}"):
    """Productregels op basis van basis.orderregels(): andere lus (line_items, refund_line_items), ander aantal,
    korting per regel uit discount_allocations (order), applied_discounts (conceptorder) of geen."""
    h = b.orderregels(thumb=thumb, toon_prijs=toon_prijs)
    oud_lus = "{%- for line in subtotal_line_items -%}"
    oud_aantal = "Aantal {{ line.quantity }}"
    start = h.index("{%- for a in line.discount_allocations -%}")
    eind = h.index("{%- endfor -%}", start) + len("{%- endfor -%}")
    oud_korting = h[start:eind]
    assert oud_lus in h and oud_aantal in h
    if korting == "geen":
        nieuw_korting = ""
    elif korting == "applied":  # Line item properties: line.applied_discounts (POS and draft orders only), bron V
        nieuw_korting = ("{%- for a in line.applied_discounts -%}<br><span class=\"keep-volt\" style=\"color:" + b.VOLT + ";\">"
                         "{{ a.title }} (&minus;{{ a.amount | money }})</span>{%- endfor -%}")
    else:
        nieuw_korting = oud_korting
    h = h.replace(oud_korting, nieuw_korting).replace(oud_aantal, "Aantal " + aantal).replace(oud_lus, lus)
    if sluit != "{%- endfor -%}":
        # laatste endfor (die van de regel-lus) vervangen
        i = h.rindex("{%- endfor -%}")
        h = h[:i] + sluit + h[i + len("{%- endfor -%}"):]
    return h


# ---------- totalen ----------
def _regel(links, rechts, sterk=False):
    return b._totaalregel(links, rechts, sterk)


def _tussen():
    return ('<tr><td colspan="2" style="height:6px;font-size:0;line-height:0;border-bottom:1px solid ' + b.LINE + ';">&nbsp;</td></tr>'
            '<tr><td colspan="2" style="height:6px;font-size:0;line-height:0;">&nbsp;</td></tr>')


def _open():
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid ' + b.LINE + ';margin-top:4px;">'
            '<tr><td colspan="2" style="height:10px;font-size:0;line-height:0;">&nbsp;</td></tr>')


def totalen_concept():
    """Conceptorder: subtotaal, korting, verzending (shipping_price), btw apart als de prijzen excl. btw zijn (B2B),
    totaal, en 'Nu te betalen' als amount_due_now lager is dan het totaal (aanbetaling)."""
    return (_open()
            + _regel("Subtotaal", "{{ regels_totaal | money }}")
            + "{% if orderkorting > 0 %}" + _regel("Korting", "&minus;{{ orderkorting | money }}") + "{% endif %}"
            + "{% if requires_shipping %}" + _regel("Verzending", "{% if verzendbedrag <= 0 %}Gratis{% else %}{{ verzendbedrag | money }}{% endif %}") + "{% endif %}"
            + "{% if btw_los > 0 %}" + _regel("Btw", "{{ btw_los | money }}") + "{% endif %}"
            + _tussen()
            + _regel("Totaal", "{{ total_price | money }}", sterk=True)
            + "{% if btw_los <= 0 and tax_price > 0 %}<tr><td colspan=\"2\" align=\"right\" style=\"font-size:12px;line-height:18px;color:" + b.MUTED + ";\">incl. {{ tax_price | money }} btw</td></tr>{% endif %}"
            + "{% if nu_betalen < total_price %}" + _regel("Nu te betalen", "{{ nu_betalen | money }}", sterk=True) + "{% endif %}"
            + "</table>")


CONCEPT_EXTRA = ("{%- assign btw_los = total_price | minus: subtotal_price | minus: verzendbedrag -%}\n"
                 "{%- assign nu_betalen = amount_due_now | default: total_price -%}\n")


def totalen_checkout():
    """Verlaten checkout: verzending is vaak nog niet gekozen (shipping_price 0). Dan NIET 'Gratis' zeggen,
    behalve als het subtotaal boven de drempel van €35 ligt (Feiten, Verzending en retour)."""
    return (_open()
            + _regel("Subtotaal", "{{ regels_totaal | money }}")
            + "{% if orderkorting > 0 %}" + _regel("Korting", "&minus;{{ orderkorting | money }}") + "{% endif %}"
            + _regel("Verzending", "{% if verzendbedrag > 0 %}{{ verzendbedrag | money }}{% elsif subtotal_price >= 3500 %}Gratis{% else %}Kies je in de checkout{% endif %}")
            + _tussen()
            + _regel("Totaal", "{{ total_price | money }}", sterk=True)
            + "</table>")


# ---------- vaste blokken ----------
def vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Vragen? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE) + '. Je kunt ook gewoon op deze mail antwoorden.',
                       pad=pad, grootte=14, align=align)


def niets_doen(tekst="Je hoeft niets te doen.", pad="28px 40px 0", align="center"):
    """Duidelijk signaal dat er geen actie nodig is (dronken-oma-test punt 2, mails zonder knop)."""
    return ('<tr><td class="px" align="' + align + '" style="padding:' + pad + ';text-align:' + align + ';">'
            '<span class="keep-white" style="font-size:16px;line-height:24px;font-weight:600;color:' + b.WHITE + ';">' + tekst + '</span></td></tr>')


def groot_bedrag(label_tekst, bedrag_liquid, sub_html="", align="left", pad="28px 40px 0"):
    """Label met groot bedrag (zoals het totaalblok van orderbevestiging C)."""
    return ('<tr><td class="px" style="padding:' + pad + ';"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            'style="border-top:1px solid ' + b.LINE + ';border-bottom:1px solid ' + b.LINE + ';"><tr>'
            '<td valign="middle" style="padding:18px 0;">' + b.label(label_tekst) + ('<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';padding-top:2px;">' + sub_html + '</div>' if sub_html else '') + '</td>'
            '<td valign="middle" align="right" class="keep-white" style="padding:18px 0;font-size:34px;line-height:38px;font-weight:800;color:' + b.WHITE + ';white-space:nowrap;">' + bedrag_liquid + '</td>'
            '</tr></table></td></tr>')


def ticket(inhoud, pad_boven="28px"):
    """Eén wit lichtvlak op zwart (skill higrip-email-design-build: het witte ticket). Tekst erin is INK, knop variant zwart."""
    return ('<tr><td class="px" style="padding:' + pad_boven + ' 24px 0;">'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + b.WHITE + '" style="background-color:' + b.WHITE + ';border-radius:18px;border-collapse:separate;">'
            '<tr><td class="px" style="padding:28px 28px 30px;color:' + b.INK + ';">' + inhoud + '</td></tr></table></td></tr>')


def ticket_label(t):
    return ('<div style="font-size:11px;line-height:16px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#55565A;">' + t + '</div>')


def punten(items):
    """Korte opsomming in een kaart zonder emoji of pijlen: kleine Volt-streep als markering."""
    rijen = ""
    for i, t in enumerate(items):
        rand = "" if i == 0 else "border-top:1px solid " + b.LINE + ";"
        rijen += ('<tr><td valign="top" width="18" style="width:18px;padding:12px 0;' + rand + '">'
                  '<div style="width:8px;height:8px;border-radius:4px;background-color:' + b.VOLT + ';font-size:0;line-height:0;margin-top:8px;">&nbsp;</div></td>'
                  '<td valign="top" style="padding:12px 0;font-size:15px;line-height:24px;color:' + b.SOFT + ';' + rand + '">' + t + '</td></tr>')
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + rijen + '</table>'


def spacer(h=10):
    return '<div style="height:' + str(h) + 'px;line-height:' + str(h) + 'px;font-size:0;">&nbsp;</div>'
