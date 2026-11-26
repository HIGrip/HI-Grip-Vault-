# FINAL kortingscode-verloopt (V3, _BRIEFING-V3.md, 26-11-2026): A verder uitgewerkt, met een timer en footer V3.
# Timer (26-11-2026, opdracht Lars "maak een timer via Cloudflare"): een GIF van de eigen Cloudflare Worker in
# ../_timer-worker/ die bij elke opening opnieuw rekent (DAGEN, UREN, MIN, SEC, 60 seconden aftellen). De worker is NIET
# gedeployd: het subdomein is [CHECK: timer-subdomein]. Lars deployt zelf (README.md in _timer-worker).
# Daaronder staat de einddatum als live tekst, zodat de mail klopt als beelden uit staan of de worker niet bereikbaar is.
# Geen nepschaarste: timer en datum staan er alleen als het verzendsysteem de echte einddatum als datum-tijd meegeeft
# (hg_einddatum_iso) en die nog in de toekomst ligt. Tekst, alt en timer komen uit DEZELFDE waarde.
# Wat verder anders is dan A: knop "Shop met je code" (zegt wat er gebeurt: de code gaat mee), uitleg dat de code bij het
# afrekenen al klaarstaat, ticket zonder dubbele datum. Platform SendWILL; hg_-namen zijn placeholders [CHECK].
# Vorige versie met statische timer (dagen en uren als live tekst): ../kortingscode-verloopt/FINAL-v3-statisch.html.
# Bouwen: py -3.12 fase2b_final.py kortingscode-verloopt
import importlib

import basis as b
import footer_v3

V1 = importlib.import_module("kortingscode-verloopt")
nb = importlib.import_module("nieuwsbrief-bedankt")
NAAM = "kortingscode-verloopt"
BASIS = "A"

# Basisadres van de timer-worker. Blijft [CHECK] tot Lars de worker heeft gedeployd en het subdomein heeft gekoppeld.
TIMER_URL = "https://[CHECK: timer-subdomein, bv. timer.higrip.nl]/"

PRELUDE = V1.PRELUDE + r"""{%- comment -%} FINAL V3: timer via de eigen Cloudflare Worker (_timer-worker/, nog niet gedeployd).
[CHECK] hg_einddatum_iso = de ECHTE einddatum van de code als datum-tijd in Europe/Amsterdam (bv. 2026-11-30T23:59 of
2026-11-30T23:59:00+01:00). Vervang door de echte SendWILL-merge-tag (nog niet gedocumenteerd in INVENTARIS.md). Dezelfde
waarde gaat als ?tot= naar de timer. Na deploy: [CHECK: timer-subdomein] in de img-src vervangen. {%- endcomment -%}
{%- assign eind_iso = hg_einddatum_iso | default: '' | strip -%}
{%- assign toon_timer = false -%}
{%- if eind_iso != '' -%}
{%- assign t_eind = eind_iso | date: "%s" | plus: 0 -%}
{%- assign t_nu = "now" | date: "%s" | plus: 0 -%}
{%- assign t_over = t_eind | minus: t_nu -%}
{%- if t_over > 0 -%}
{%- assign toon_timer = true -%}
{%- assign maanden_eind = "januari,februari,maart,april,mei,juni,juli,augustus,september,oktober,november,december" | split: "," -%}
{%- assign m_idx_eind = eind_iso | date: "%-m" | minus: 1 -%}
{%- capture einddatum -%}{{ eind_iso | date: "%-d" }} {{ maanden_eind[m_idx_eind] }} {{ eind_iso | date: "%Y" }}{%- endcapture -%}
{%- assign code_einddatum = einddatum -%}
{%- assign eindtijd = eind_iso | date: "%H:%M" -%}
{%- else -%}{%- comment -%} Einddatum voorbij: geen datum en geen timer (de mail hoort dan niet verstuurd te worden, [CHECK]). {%- endcomment -%}
{%- assign einddatum = '' -%}{%- assign code_einddatum = '' -%}
{%- endif -%}
{%- endif -%}
"""

CSS = V1.CSS


def timer_rij(pad="32px 24px 0"):
    """Timerbeeld van de worker (520x156 getoond, 2x scherp), daaronder de einddatum als live tekst.
    Outlook voor Windows toont alleen het eerste frame; dat klopt op het moment van openen."""
    alt = "Je code is nog geldig tot {{ einddatum }}, {{ eindtijd }}"
    return ('{%- if toon_timer -%}<tr><td class="px" align="center" style="padding:' + pad + ';">'
            '<img class="timer" src="' + TIMER_URL + '?tot={{ eind_iso }}" width="520" height="156" alt="' + alt + '" '
            'style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;border:0;outline:none;text-decoration:none;'
            'background-color:' + b.BG + ';color:' + b.WHITE + ';font-size:16px;line-height:24px;font-weight:600;text-align:center;">'
            '<div class="keep-white" style="font-size:16px;line-height:24px;font-weight:600;color:' + b.WHITE + ';padding-top:16px;">'
            'Geldig tot {{ einddatum }}, {{ eindtijd }}</div>'
            '</td></tr>{%- endif -%}')


def versie_final():
    a = V1.versie_a()
    rijen = [
        b.logo_rij(),
        a["rijen"][1],                                    # kop van A: "Je code is nog geldig", met de einddatum in de intro
        timer_rij(),
        nb.ticket_rij(pad="16px 24px 0", met_datum=False),  # datum staat al bij de timer en in de intro
        b.cta_rij("{{ code_url }}", "Shop met je code", breedte=240, pad="28px 40px 0"),
        b.tekst_rij("Je code staat dan al klaar bij het afrekenen. Werkt dat niet, vul hem dan zelf in.",
                    pad="14px 40px 0", grootte=14, align="center"),
        V1._usp(),
        footer_v3.footer_v3(afmeld_url="{{ afmeld_url }}"),
    ]
    assert a["rijen"][0] == b.logo_rij() and "Je code is nog geldig" in a["rijen"][1], "A-opbouw kortingscode veranderd"
    return dict(familie="A", onderwerp=a["onderwerp"], preheader=a["preheader"], titel=a["titel"], rijen=rijen, css=CSS)


def BEELDEN(g):
    """Geen beelden om te uploaden: de timer komt live van de worker, de rest is live tekst."""
