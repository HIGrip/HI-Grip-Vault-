# V4 kortingscode-verloopt (SendWILL-flow, 26-11-2026). Teksten = FINAL-v3 (ik-vorm Lars). Bouw = mal orderbevestiging.
# Timer = Cloudflare Worker uit _timer-worker (niet gedeployd): img-src blijft [CHECK: timer-subdomein]; ?tot={{ eind_iso }}.
# Prelude (SendWILL-merge-tags hg_*, eind_iso, toon_timer, einddatum, eindtijd, kortingscode, korting_waarde, code_url) komt
# ongewijzigd uit FINAL-v3.html via bouw_v4.uit_v3(). Eyebrow 'Herinnering' uit V3 vervalt (de mal heeft geen eyebrow).
# Live: aanhef met naam en einddatum, de code, de korting, de geldigheid onder de timer. Vaste tekst als beeld.
import basis_v2 as v2
import basis_v4 as v4

MAIL = "kortingscode-verloopt"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731
TIMER = "https://[CHECK: timer-subdomein, bv. timer.higrip.nl]/?tot={{ eind_iso }}"
CSS = ("@media only screen and (max-width:620px){\n"
       ".codem{font-size:22px!important;line-height:28px!important;letter-spacing:.03em!important;}\n"
       ".tabm{width:56px!important;font-size:24px!important;}\n"
       ".timer{width:100%!important;height:auto!important;}\n}\n")


def BEELDEN(g):
    g.titel_auto("Je code is nog geldig")
    g.intro_auto("Even een seintje van mij: je hebt nog een kortingscode tegoed.")
    g.knop("Shop met je code", naam="knop")
    g.intro_auto("Je code staat dan al klaar bij het afrekenen. Werkt dat niet, vul hem dan zelf in.", naam="klaar")


def rijen():
    datum = "{% if einddatum != '' %}Je kunt hem gebruiken tot {{ einddatum }}.{% else %}Je kunt hem nog gebruiken.{% endif %}"
    aanhef = ('<div class="keep-white" style="font-size:16px;line-height:24px;color:#FFFFFF;">'
              "{% if voornaam != '' %}Hoi <strong style=\"font-weight:700;\">{{ voornaam }}</strong>,<br>{% endif %}" + datum + '</div>')
    timer = ("{%- if toon_timer -%}<tr><td class=\"px\" align=\"center\" style=\"padding:30px 24px 0;\">"
             '<img class="timer" src="' + TIMER + '" width="520" height="156" alt="Je code is nog geldig tot {{ einddatum }}, {{ eindtijd }}" '
             'style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;border:0;outline:none;text-decoration:none;'
             'background-color:#0A0A0A;color:#FFFFFF;font-size:16px;line-height:24px;font-weight:600;text-align:center;">'
             '<div class="keep-white" style="font-size:16px;line-height:24px;font-weight:600;color:#FFFFFF;padding-top:14px;">'
             'Geldig tot {{ einddatum }}, {{ eindtijd }}</div></td></tr>{%- endif -%}')
    code = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            '<td width="72" class="tabm" align="center" valign="middle" bgcolor="#CCFF00" style="width:72px;background-color:#CCFF00;'
            'border-radius:14px;font-size:28px;line-height:32px;font-weight:800;color:#0A0A0A;">'
            "{% if korting_waarde contains '%' %}%{% elsif korting_waarde contains '€' %}€{% else %}HÏ{% endif %}</td>"
            '<td valign="middle" style="padding:6px 0 6px 20px;">' + v2.label("Jouw code")
            + '<div class="codem keep-white" style="font-size:26px;line-height:32px;font-weight:800;letter-spacing:.06em;color:#FFFFFF;'
              'padding-top:6px;overflow-wrap:anywhere;word-break:break-word;">{{ kortingscode }}</div>'
              '<div style="font-size:13px;line-height:20px;color:' + v2.MUTED + ';padding-top:6px;">'
              "{%- if korting_waarde != '' -%}{{ korting_waarde }} korting. {% endif -%}Vul hem in bij het afrekenen.</div></td></tr></table>")
    kaart = (aanhef + "{%- if kortingscode != '' -%}"
             + '<div style="border-top:1px solid ' + v2.LINE + ';margin-top:18px;padding-top:18px;">' + code + '</div>'
             + "{%- endif -%}")
    return [
        v4.logo(),
        v4.kop(E("titel"), v4.img(E("intro"))),
        timer,
        v4.kaart(kaart, pad_boven="24px"),
        '<tr><td align="center" style="padding:34px 40px 0;">' + v4.img(E("knop"), "{{ code_url }}") + '</td></tr>',
        v2.rij(v4.img(E("klaar")), "14px 48px 0"),
        v4.usp_strip(["verzending", "retour"], pad="40px 24px 0"),
        v4.footer(),
    ]
