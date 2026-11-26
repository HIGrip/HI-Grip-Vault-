# Cadeaubon (Shopify > Instellingen > Meldingen > Klantmeldingen > Gift card created / Cadeaubon aangemaakt).
# Drie versies op de gedeelde basis. Bouwen: py -3.12 bouw.py cadeaubon
# Linktest: py -3.12 test_links_darkmode.py cadeaubon (gedeeld script, leest de hooks uit testdata/cadeaubon.py).
# Extra tekstcontrole + linktest in één: py -3.12 mails/cadeaubon.py --test <mail> (zie linktest(); ook voor de andere 2d-mails).
# Variabelen: https://shopify.dev/docs/api/liquid/objects/gift_card (balance, code, customer, expires_on, message,
# pass_url, recipient, url) en https://shopify.dev/docs/api/liquid/objects/recipient (name, nickname).
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import basis as b  # noqa: E402

NAAM = "cadeaubon"
REDEN = "Je ontvangt deze e-mail omdat er een HÏ Grip-cadeaubon voor je is aangemaakt."
PRELUDE = (
    '{%- comment -%} HÏ Grip cadeaubon, gebouwd met emails/_build. Feiten: 00_Brand_Core/Feiten & Actuele Staat.md. '
    '[CHECK] Of HÏ Grip cadeaubonnen verkoopt staat niet in Feiten (geen cadeaubon zichtbaar op higrip.nl op 24-11-2026); '
    'deze mail gaat ook uit als een bon handmatig in de admin wordt aangemaakt. {%- endcomment -%}\n'
    "{%- assign voornaam = '' -%}{%- assign afzender = '' -%}{%- assign is_cadeau = false -%}\n"
    "{%- if gift_card.recipient -%}{%- assign is_cadeau = true -%}"
    "{%- assign voornaam = gift_card.recipient.nickname | default: gift_card.recipient.name | default: '' | strip -%}"
    "{%- assign afzender = gift_card.customer.first_name | default: gift_card.customer.name | default: '' | strip -%}"
    "{%- else -%}{%- assign voornaam = gift_card.customer.first_name | default: '' | strip -%}{%- endif -%}\n"
    "{%- assign vervaldatum = '' -%}{%- if gift_card.expires_on -%}\n"
    + b.DATUM_NL.replace("BRON", "gift_card.expires_on").replace("besteldatum", "vervaldatum")
    + "{%- endif -%}\n")

CODE_CSS = ".code{font-size:22px!important;letter-spacing:.06em!important;}\n@media only screen and (max-width:620px){.code{font-size:19px!important;}}\n"

def _intro(j):
    return ("{% if is_cadeau %}{% if afzender != '' %}{{ afzender }} geeft je een cadeaubon voor HÏ Grip.{% else %}" + j + "e krijgt een cadeaubon voor HÏ Grip.{% endif %}"
            "{% else %}" + j + "e cadeaubon voor HÏ Grip staat klaar.{% endif %}")


# 'Hoi Sam, je ...' met naam, 'Je ...' zonder naam (nooit 'Hoi ,' en geen hoofdletter na de komma)
INTRO = "{% if voornaam != '' %}Hoi " + b.naam("{{ voornaam }}") + ", " + _intro("j") + "{% else %}" + _intro("J") + "{% endif %}"
GELDIG = "{% if vervaldatum != '' %}Geldig tot {{ vervaldatum }}{% else %}Geen vervaldatum{% endif %}"
GEBRUIK = ("Kies je gripsokken op " + b.tekstlink("{{ shop.url }}", "higrip.nl", b.WHITE)
           + " en vul de code in bij het afrekenen."
           "{%- comment -%} [CHECK] exacte naam van het cadeaubonveld in de Nederlandse checkout niet gecontroleerd. {%- endcomment -%}")
WALLET = ("{% if gift_card.pass_url %}" + b.tekst_rij(b.tekstlink("{{ gift_card.pass_url }}", "Zet hem in Apple Wallet", b.WHITE),
                                                    pad="16px 40px 0", grootte=14, align="center") + "{% endif %}")


def code_vak(align="center"):
    """Code groot in een donker vak binnen een kaart. Eigen component (niet in basis.py)."""
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px;"><tr>'
            '<td align="' + align + '" bgcolor="' + b.BG + '" style="background-color:' + b.BG + ';border-radius:12px;padding:16px 12px;">'
            '<div class="code keep-white" style="font-size:22px;line-height:28px;font-weight:600;letter-spacing:.06em;color:' + b.WHITE + ';">{{ gift_card.code }}</div>'
            '</td></tr></table>')


def bedrag(grootte=44, align="center"):
    return ('<div class="keep-white" style="font-size:' + str(grootte) + 'px;line-height:' + str(grootte + 6) + 'px;font-weight:800;color:' + b.WHITE + ';text-align:' + align + ';">'
            '{{ gift_card.balance | money }}</div>')


def bericht(groot=False):
    """Persoonlijk bericht van de gever (alleen bij een cadeau met bericht)."""
    gr = "22px;line-height:32px" if groot else "16px;line-height:26px"
    return ("{% if is_cadeau and gift_card.message != blank %}"
            + b.kaart(b.label("Bericht{% if afzender != '' %} van {{ afzender }}{% endif %}")
                      + '<div class="keep-white" style="font-size:' + gr + ';font-weight:600;color:' + b.WHITE + ';padding-top:10px;">&ldquo;{{ gift_card.message }}&rdquo;</div>',
                      pad_boven="28px")
            + "{% endif %}")


def _vragen(pad="28px 40px 0", align="center"):
    return b.tekst_rij('Vragen? Mail naar ' + b.tekstlink('mailto:' + b.CONTACT, b.CONTACT, b.WHITE) + '. Je kunt ook gewoon op deze mail antwoorden.',
                       pad=pad, grootte=14, align=align)


def versie_a():
    """A, veilig: volgorde van de Shopify-standaard (kop, bedrag, code, knop naar de bon) in de stijl van de referentie."""
    bon = b.kaart(b.label("Saldo", "center") + '<div style="padding-top:6px;">' + bedrag() + '</div>'
                  + '<div style="padding-top:20px;">' + b.label("Code", "center") + '</div>' + code_vak()
                  + '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';text-align:center;padding-top:12px;">' + GELDIG + '</div>',
                  pad_boven="28px", binnen="28px 24px")
    rijen = [
        b.logo_rij(),
        b.kop("Je cadeaubon", intro_html=INTRO),
        bericht(),
        bon,
        b.tekst_rij(GEBRUIK, pad="20px 40px 0", grootte=14, align="center"),
        b.cta_rij("{{ gift_card.url }}", "Bekijk je cadeaubon", breedte=250, pad="28px 40px 8px"),
        WALLET,
        _vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="{% if is_cadeau %}Een cadeaubon voor jou{% else %}Je HÏ Grip-cadeaubon{% endif %} van {{ gift_card.balance | money }}",
                preheader="Saldo {{ gift_card.balance | money }}. {{ GELDIG }}. Gebruik de code bij het afrekenen.".replace("{{ GELDIG }}", GELDIG),
                titel="Je HÏ Grip-cadeaubon", rijen=rijen, css=CODE_CSS)


def versie_b():
    """B, psychologisch: gebruiksplan (implementatie-intentie). Wie precies weet waar en hoe hij de bon gebruikt, gebruikt hem ook."""
    stappen = b.tijdlijn([
        (True, "Cadeaubon ontvangen", "{{ gift_card.balance | money }} &middot; " + GELDIG),
        (False, "Kies je gripsokken", "Op higrip.nl, in jouw maat."),
        (False, "Vul de code in bij het afrekenen",
         "Het bedrag gaat van je totaal af.{%- comment -%} [CHECK] veldnaam NL-checkout. {%- endcomment -%}"),
    ])
    rijen = [
        b.logo_rij(),
        b.kop("{{ gift_card.balance | money }} tegoed", intro_html=INTRO + " Zo gebruik je hem."),
        bericht(),
        b.kaart(b.label("Jouw code", "center") + code_vak(), pad_boven="28px", binnen="22px 24px 24px"),
        b.kaart(b.label("Zo werkt het") + '<div style="height:6px;line-height:6px;font-size:0;">&nbsp;</div>' + stappen),
        b.cta_rij("{{ gift_card.url }}", "Bekijk je cadeaubon", breedte=250, pad="28px 40px 8px"),
        b.tekst_rij("Klaar om te kiezen? " + b.tekstlink("{{ shop.url }}", "Naar higrip.nl", b.WHITE) + ".", pad="12px 40px 0", grootte=14, align="center"),
        WALLET,
        _vragen(),
        b.footer(REDEN),
    ]
    return dict(onderwerp="{{ gift_card.balance | money }} tegoed bij HÏ Grip: zo werkt het",
                preheader="Kies je gripsokken en vul je code in bij het afrekenen. " + GELDIG + ".",
                titel="Je HÏ Grip-cadeaubon", rijen=rijen, css=CODE_CSS)


def versie_c():
    """C, gedurfd: de bon zelf is de mail. Links uitgelijnd, topbalk, bericht van de gever als kop, één grote bonkaart."""
    bonkaart = b.kaart(
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
        '<td valign="top"><img src="' + b.LOGO + '" width="36" height="33" alt="HÏ Grip" style="display:block;width:36px;height:33px;border:0;"></td>'
        '<td valign="top" align="right">' + b.label("Cadeaubon", "right") + '</td></tr></table>'
        '<div style="padding-top:28px;">' + b.label("Saldo") + '</div>'
        '<div style="padding-top:4px;">' + bedrag(56, "left").replace('class="keep-white"', 'class="keep-white h1xl"') + '</div>'
        '<div style="padding-top:22px;">' + b.label("Code") + '</div>' + code_vak("left")
        + '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';padding-top:12px;">' + GELDIG + '</div>',
        pad_boven="28px", binnen="28px 28px 30px")
    kop_tekst = ("{% if kort_bericht %}&ldquo;{{ gift_card.message }}&rdquo;"
                 "{% elsif is_cadeau %}Een cadeaubon voor jou<span class=\"keep-volt\" style=\"color:" + b.VOLT + ";\">.</span>"
                 "{% else %}Je cadeaubon<span class=\"keep-volt\" style=\"color:" + b.VOLT + ";\">.</span>{% endif %}")
    kop = ("{%- assign kort_bericht = false -%}{%- assign blen = gift_card.message | default: '' | size -%}"
           "{%- if is_cadeau and blen > 0 and blen <= 60 -%}"
           "{%- assign kort_bericht = true -%}{%- endif -%}"
           '<tr><td class="px" style="padding:44px 40px 0;">'
           '<div style="font-size:13px;line-height:20px;color:' + b.MUTED + ';">'
           "{% if is_cadeau %}{% if afzender != '' %}Van {{ afzender }}{% else %}Cadeau{% endif %}{% if voornaam != '' %} voor {{ voornaam }}{% endif %}"
           "{% else %}{% if voornaam != '' %}Voor {{ voornaam }}{% else %}Voor jou{% endif %}{% endif %}</div>"
           '<div class="h1 keep-white" style="font-size:36px;line-height:42px;font-weight:800;color:' + b.WHITE + ';padding-top:10px;">' + kop_tekst
           + '</div></td></tr>')
    # lang bericht (Shopify staat tot 200 tekens toe): normale kop, bericht in een kaart eronder
    lang_bericht = "{% unless kort_bericht %}" + bericht() + "{% endunless %}"
    rijen = [
        b.topbalk("Cadeaubon"),
        kop,
        lang_bericht,
        bonkaart,
        b.tekst_rij(GEBRUIK, pad="22px 40px 0", grootte=14),
        b.cta_rij("{{ gift_card.url }}", "Bekijk je cadeaubon", breedte=250, pad="26px 40px 8px", align="left"),
        WALLET.replace('align="center"', 'align="left"').replace("text-align:center", "text-align:left"),
        _vragen(pad="20px 40px 0", align="left"),
        b.footer(REDEN),
    ]
    return dict(onderwerp="{% if is_cadeau %}{% if afzender != '' %}{{ afzender }} geeft je{% else %}Voor jou:{% endif %}{% else %}Je hebt{% endif %} {{ gift_card.balance | money }} bij HÏ Grip",
                preheader="Je code staat in deze mail. " + GELDIG + ". Gebruik hem op higrip.nl.",
                titel="Je HÏ Grip-cadeaubon", rijen=rijen, css=CODE_CSS)


VERSIES = {"A": versie_a, "B": versie_b, "C": versie_c}


# ---------- linktest voor alle mails van fase 2d ----------
def linktest(naam):
    """Tekstcontrole op de renders (VERWACHT_TEKST per case, VERBODEN_TEKST) en daarna _build/test_links_darkmode.py
    zoals hij op schijf staat. Het gedeelde script wordt niet gewijzigd (andere kaarten werken parallel)."""
    import importlib.util
    import re
    script = b.BUILD / "test_links_darkmode.py"
    spec = importlib.util.spec_from_file_location("td_" + naam.replace("-", "_"), b.BUILD / "testdata" / (naam + ".py"))
    td = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(td)
    src = script.read_text(encoding="utf-8")
    # Het gedeelde script leest zelf TOEGESTAAN_EXTRA, EIGEN_EXTRA, CTA_VERWACHT, NIET_OPHALEN en DARK_CASE uit testdata.
    # Alleen een mail zonder knop (GEEN_CTA = True, contactformulier) heeft een kleine aanpassing nodig: dan moet er juist
    # GEEN knop zijn. Die vervangingen worden gecontroleerd; staat de tekst er niet meer, dan stopt de test met een melding.
    vervangingen = [(r"td = __import__\(naam\)", "td = _TD")]
    if getattr(td, "GEEN_CTA", False):
        vervangingen += [
            (r"verwacht = CTA_VERWACHT\.get\(case\) or td\.CASES\[case\]\[\"order_status_url\"\]", "verwacht = None"),
            (re.escape("if not cta or any(c != verwacht for c in cta):"), "if cta:"),
            (re.escape("if not vml or any(v != verwacht for v in vml):"), "if vml:"),
        ]
    for patroon, nieuw in vervangingen:
        src, n = re.subn(patroon, lambda m, nieuw=nieuw: m.expand(nieuw), src, flags=re.S)
        if n == 0:
            raise SystemExit(f"linktest: vervanging niet gevonden in test_links_darkmode.py: {patroon}")
    # eigen tekstcontrole op de gerenderde uitvoer: verwachte tekst per case aanwezig, verboden tekst afwezig
    import html as _html
    tekstfout = []
    renders = sorted((b.BUILD / "render" / naam).glob("*.html"))
    for p in renders:
        case = p.stem.split("--")[1]
        tekst = _html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<head>.*?</head>", "", p.read_text(encoding="utf-8"), flags=re.S)))
        tekst = re.sub(r"\s+", " ", tekst)
        for t in getattr(td, "VERWACHT_TEKST", {}).get(case, []):
            if t not in tekst:
                tekstfout.append(f"{p.name}: verwacht '{t}' niet gevonden")
        for t in getattr(td, "VERBODEN_TEKST", []):
            if t.lower() in tekst.lower():
                tekstfout.append(f"{p.name}: verboden tekst '{t}' gevonden")
    print(f"== tekstcontrole {len(renders)} renders:", "OK" if not tekstfout else f"FOUT ({len(tekstfout)})")
    for f in tekstfout:
        print("   FOUT", f)
    sys.argv = [str(script), naam]
    try:
        exec(compile(src, str(script), "exec"), {"__file__": str(script), "__name__": "__main__", "_TD": td})
        rc = 0
    except SystemExit as e:
        rc = e.code or 0
    sys.exit(1 if (rc or tekstfout) else 0)


if __name__ == "__main__" and "--test" in sys.argv:
    linktest(sys.argv[-1])
