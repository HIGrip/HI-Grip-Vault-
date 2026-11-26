# Maakt _PREVIEW.html: per mail de 390px-screenshots van A, B, C en V2 naast elkaar.
# Draaien: python maak_preview.py  (vanuit emails/_build)
import os, html, re
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
keuze = {"account-bevestigd":"A","afhaalklaar":"V2","bestelling-geannuleerd":"V2","accountuitnodiging":"V2","bezorgd":"A","bezorging-mislukt":"A","terugbetaling":"A","verzendupdate":"A","wachtwoord-resetten":"V2","retour-ontvangen":"C","kortingscode-verloopt":"A"}
vervallen = {"cadeaubon","retourlabel","orderbevestiging","verzendbevestiging"}
order = ["verlaten-checkout","account-bevestigd","afhaalklaar","bestelling-geannuleerd"]
mails = sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base,d,"screenshots")))
mails = [m for m in mails if m not in vervallen]
mails = [m for m in order if m in mails] + [m for m in mails if m not in order]
parts=[]
# Onder elke mailnaam: afzender (voorstel), onderwerp en preheader zoals ze in FINAL.html staan (opdracht Lars 25-11-2026).
# Liquid blijft zichtbaar maar grijs, zodat Lars ziet waar een variabele of een keuze zit.
AFZENDER="Lars van HÏ Grip"
def _liquid(t):
    t=re.sub(r"\{%-?\s*comment\s*-?%\}.*?\{%-?\s*endcomment\s*-?%\}","",t,flags=re.S)
    t=html.unescape(t)
    stukken=re.split(r"(\{\{.*?\}\}|\{%.*?%\})",t,flags=re.S)
    return "".join(f'<span class="lq">{html.escape(s)}</span>' if s.startswith("{") else html.escape(s) for s in stukken)
def kopregels(m):
    p=os.path.join(base,m,"FINAL.html")
    if not os.path.exists(p): return ""
    bron=open(p,encoding="utf-8").read()
    o=re.search(r"<!--\s*ONDERWERP:\s*(.*?)\s*-->",bron)
    ph=re.search(r'<div class="preheader" style="[^"]*">(.*?)</div>',bron,flags=re.S)
    return ('<dl class="kop">'
            f'<dt>Afzender</dt><dd>{html.escape(AFZENDER)} <span class="lq">(voorstel, instellen door een mens)</span></dd>'
            f'<dt>Onderwerp</dt><dd><b>{_liquid(o.group(1)) if o else "ontbreekt"}</b></dd>'
            f'<dt>Preheader</dt><dd>{_liquid(ph.group(1)) if ph else "ontbreekt"}</dd></dl>')
for m in mails:
    shots=sorted(os.listdir(os.path.join(base,m,"screenshots")))
    cols=""
    for v in ["FINAL","DONKER","V2","A","B","C"]:
        if v=="DONKER":   # V4: gesimuleerde Gmail-donkere modus naast FINAL
            c=[s for s in shots if s.startswith("FINAL--") and s.endswith("--390--gmail-donker.png")]
        else:
            c=[s for s in shots if s.startswith(v+"--") and s.endswith("--390.png")]
        if not c: continue
        src=html.escape(f"{m}/screenshots/{c[0]}")
        cls="v2" if v in ("FINAL","DONKER") else ("sel" if keuze.get(m)==v else "")
        naam="FINAL (nieuw)" if v=="FINAL" else ("FINAL in Gmail-donker (gesimuleerd)" if v=="DONKER" else "Versie "+v+(" (jouw keuze)" if cls=="sel" else ""))
        cols+=f'<figure class="{cls}"><figcaption>{naam}</figcaption><a href="{src}" target="_blank"><img src="{src}" alt="{m} {v}"></a></figure>'
    parts.append(f'<section id="{m}"><h2>{m.replace("-"," ")}</h2>{kopregels(m)}<div class="row">{cols}</div></section>')
nav=" &middot; ".join(f'<a href="#{m}">{m}</a>' for m in mails)
css="body{background:#111;color:#eee;font-family:Arial,sans-serif;margin:24px}nav{font-size:13px;line-height:1.8}nav a{color:#CCFF00}section{margin:40px 0;border-top:1px solid #333;padding-top:16px}h2{text-transform:capitalize;font-size:18px}.row{display:flex;gap:20px;align-items:flex-start;overflow-x:auto}figure{margin:0;flex:0 0 340px}figure img{width:340px;border-radius:12px;border:2px solid #333}figure.sel img{border-color:#888}figure.v2 img{border-color:#CCFF00}figcaption{margin-bottom:6px;font-weight:bold}.kop{display:grid;grid-template-columns:90px 1fr;gap:4px 12px;margin:0 0 16px;font-size:14px;line-height:20px;max-width:760px}.kop dt{color:#888}.kop dd{margin:0}.lq{color:#777;font-family:Consolas,monospace;font-size:12px}"
page=f'<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>HÏ Grip klantmails preview</title><style>{css}</style></head><body><h1>HÏ Grip klantmails: preview (telefoon)</h1><p>Klik op een mail voor groot beeld. Onder elke mailnaam staan de voorgestelde afzender, het onderwerp en de preheader uit FINAL.html (alle opties: ONDERWERPEN.md). Groene rand = FINAL (nieuwste), grijze rand = jouw gekozen basis. Cadeaubon, retourlabel, orderbevestiging en verzendbevestiging staan er niet meer in.</p><nav>{nav}</nav>{"".join(parts)}</body></html>'
open(os.path.join(base,"_PREVIEW.html"),"w",encoding="utf-8").write(page)
print("ok", len(mails))
