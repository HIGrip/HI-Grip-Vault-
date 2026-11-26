# V2 bezorging mislukt, 26-11-2026. Familie van orderbevestiging/optie-d-statusbalk.html.
# Uitgangsversie: B (aanbevolen in rapport.md): geruststelling. Eerst "je pakket wacht op je", dan waar het staat, dan het adres.
# Doel voorop: geruststellend en zakelijk. Geen foto, geen promo, geen USP-strip (die verkoopt hier niets en leidt af).
# Trigger: [CHECK] Shopify heeft hiervoor geen standaardmelding (INVENTARIS #7); zie rapport.md. PRELUDE van V1 hergebruikt.
# Bouwen: py -3.12 beelden_v2.py bezorging-mislukt && py -3.12 bouw_v2.py bezorging-mislukt && py -3.12 render_v2.py bezorging-mislukt
import importlib

import basis as b
import basis_v2 as v2
import verzending_extra as x
import verzending_v2 as vz

V1 = importlib.import_module("bezorging-mislukt")
NAAM = "bezorging-mislukt"
PRELUDE = V1.PRELUDE

TITEL = (["JE PAKKET", "WACHT OP JE"], ".")
INTRO = ["Geen zorgen. De bezorging lukte deze", "keer niet. Hieronder zie je waar je pakket", "staat en hoe je het alsnog krijgt."]
STATUS = (["Verzonden", "Bezorgpoging", "Bij jou"], 1, 1)
STATUS_ALT = "Verzonden. Nu: bezorgpoging, die lukte deze keer niet. Nog te gaan: bij jou."
NOTITIE = ["Klopt je adres niet of kom je er niet uit?", "Mail ons op info@higrip.nl met je", "bestelnummer, dan helpen we je verder."]
VOET = ["Je ontvangt deze e-mail omdat de bezorging van", "je bestelling op higrip.nl niet lukte."]


def BEELDEN(g):
    g.titel(*TITEL)
    g.intro(INTRO)
    g.status(*STATUS)
    g.notitie(NOTITIE)
    g.voet(VOET)


def _stap(titel, tekst, eerste=False):
    """Live stap zonder Volt (paneel = wit en grijs): witte titel, grijze uitleg, lijn erboven behalve bij de eerste."""
    rand = "" if eerste else "border-top:1px solid " + b.LINE + ";"
    return ('<div style="padding:' + ("4px" if eerste else "14px") + ' 0 12px;' + rand + '">'
            '<div class="keep-white" style="font-size:15px;line-height:22px;font-weight:600;color:#FFFFFF;">' + titel + '</div>'
            '<div style="font-size:14px;line-height:22px;color:' + b.MUTED + ';padding-top:2px;">' + tekst + '</div></div>')


def versie_v2():
    stappen = (_stap("Verzonden", "{% if track_nr != '' %}{{ vervoerder_start }}, trackingnummer {{ track_nr }}{% else %}Bestelling {{ name }}{% endif %}", eerste=True)
               + _stap("Bezorgpoging niet gelukt", "{{ vervoerder_start }} kon je pakket deze keer niet afgeven."
                       "{%- comment -%} [CHECK] de reden van de mislukte poging komt niet mee in de variabelen; tekst blijft algemeen {%- endcomment -%}")
               + _stap("Volgende stap", "{% if track_url != '' %}" + V1.WAT_NU + "{% else %}" + V1.WAT_NU_ZONDER_TRACK + "{% endif %}"))
    stand = (v2.aanhef("dit is de stand van je pakket.", "Dit is de stand van je pakket.")
             + vz.ruimte(14) + stappen + vz.ruimte(4, lijn=True)
             + '<div style="padding-top:16px;">' + vz.info("Check even je adres", "{{ shipping_address.name }}<br>" + V1.ADRES_KORT) + '</div>')
    inhoud = vz.inhoud(thumb=48, lus="fl in fulfillment.fulfillment_line_items", item="fl.line_item", aantal="fl.quantity")
    rijen = [
        v2.logo_v2(),
        vz.kop_intro(NAAM, "Je pakket wacht op je.", " ".join(INTRO)),
        vz.status_eigen(NAAM, STATUS_ALT),
        vz.knop_tracking(conditie="track_url != ''"),
        v2.paneel(stand),
        v2.paneel(inhoud, pad_boven="16px"),
        vz.notitie(NAAM, NOTITIE),
        vz.footer(NAAM, VOET),
    ]
    return dict(onderwerp="Je pakket {{ name }} wacht op je",
                preheader=V1.versie_b()["preheader"],
                titel="Je pakket {{ name }} wacht op je | HÏ Grip", rijen=rijen)
