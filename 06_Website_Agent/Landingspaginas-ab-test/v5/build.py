#!/usr/bin/env python3
"""Bouwt de 3 A/B-previews v5 in compacte productpagina-volgorde (galerij, naam, koopblok, uitklappers,
uitleg-beeld, gedragen door sporters, vertrouwensstrook, service). Lokaal, niets in Shopify.
Test-as, alleen dit verschilt:
  A: galerij begint met sfeerbeeld (Oranje-team), merkzin als subtitel, sporters direct onder het koopblok + 2 regels merkverhaal
  B: galerij begint met productfoto, subtitel = wat het is, Kenmerken-uitklapper open
  C: galerij product, dan Oranje-teamfoto, subtitel product + een merkregel
Het koopformulier (kleur, bundel, maat, knop, levertijd, betaaliconen) is voor alle drie byte-identiek (hash).
Draai: python build.py (in deze map)."""
import hashlib, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
V = '5'

# Trustpilot: EEN variabele. Feiten r.103: 4,6 (21 reviews op 5-11). Live toonde 30-11: 4,5 · 14 = open besluit Lars.
TP_SCORE = 4.6
TP_COUNT = 21
SPORTERS = '3500+'
TP_TXT = f'{TP_SCORE:.1f}'.replace('.', ',')

STAR = '<svg viewBox="0 0 12 12"><path d="M6 .8l1.5 3.4 3.7.3-2.8 2.4.9 3.6L6 8.6 2.7 10.5l.9-3.6L.8 4.5l3.7-.3z"/></svg>'


def stars(score=TP_SCORE):
    full = int(score)
    part = round((score - full) * 100)
    cells = ('<i>' + STAR + '</i>') * full
    if part:
        cells += f'<i class="half" style="--f:{part}%">' + STAR + '</i>'
    return f'<span class="stars" role="img" aria-label="{TP_TXT} van 5 sterren">' + cells + '</span>'


STARS = stars()
BAG = '<svg viewBox="0 0 24 24"><path d="M5 8h14l-1 12H6L5 8z"/><path d="M9 8V6.5a3 3 0 016 0V8"/></svg>'
X = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>'
TRUCK = '<svg viewBox="0 0 24 24"><path d="M2 6h12v10H2zM14 9h4l4 4v3h-8z"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/></svg>'
BACK = '<svg viewBox="0 0 24 24"><path d="M9 14L4 9l5-5"/><path d="M4 9h11a5 5 0 010 10h-3"/></svg>'
BOX = '<svg viewBox="0 0 24 24"><path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/></svg>'
TEAM = '<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6M15 14.3c3 0 6 1.7 6 5.7"/></svg>'
TICK = '<svg viewBox="0 0 16 16"><path d="M3 8.5l3.2 3L13 4.5"/></svg>'

FONT = 'https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,500;0,600;0,700;0,800;1,300;1,900&display=swap'


def head(title, preload, v):
    return f'''<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{preload}<link rel="stylesheet" href="{FONT}">
<link rel="stylesheet" href="lp.css">
</head>
<body data-v="{v}">
'''


BAR = '<div class="bar">Gratis verzending vanaf €35 · 30 dagen retour</div>\n'
HEADER = f'<header class="hd"><img src="assets/logo-wit.png" alt="HÏ Grip" width="104" height="26"><button class="hd__cart" type="button" data-open-cart aria-label="Winkelmand openen">{BAG}<span class="hd__n" hidden>0</span></button></header>'


def bundle_html():
    def card(n, title, price, was, save, per, badge, ship_ok, checked):
        return f'''<div class="bo">{f'<span class="bo__b">{badge}</span>' if badge else ''}<input type="radio" name="pack" id="p{n}" value="{n}"{' checked' if checked else ''}><label class="bo__c" for="p{n}"><img class="bo__img" data-n="{n}" src="assets/t-{'sok' if n == 1 else 'pack' + str(n)}-wit.webp" alt="" width="40" height="40"><span class="bo__t"><b>{title}</b>{f'<span class="bo__s">{save}</span>' if save else ''}</span><span class="bo__p"><b>{price}</b>{f'<s>{was}</s>' if was else ''}</span><span class="bo__m"><span>{(TICK + 'Gratis verzending') if ship_ok else '+ €4,50 verzending'}</span><span>{per}</span></span></label></div>'''
    return ('<div class="bundle" role="radiogroup" aria-label="Aantal paar">'
            + card(1, '1 paar', '€17,95', '', '', '', '', False, False)
            + card(3, '3-pack', '€44,95', '€53,85', '€9,- korting', '€14,98 per paar', 'Meest gekozen', True, True)
            + card(5, '5-pack', '€69,95', '€89,75', '€20,- korting', '€13,99 per paar', '', True, False)
            + '</div>')


def form_html():
    """Koopformulier: kleur, bundel, maat, knop, levertijd, betaaliconen. Byte-identiek in A, B en C."""
    pay = ''.join(f'<img src="assets/pay/{f}.svg" alt="{a}" width="38" height="24" loading="lazy">' for f, a in [
        ('klarna', 'Klarna'), ('paypal', 'PayPal'), ('apple_pay', 'Apple Pay'), ('google_pay', 'Google Pay'),
        ('bancontact', 'Bancontact'), ('visa', 'Visa'), ('master', 'Mastercard'), ('maestro', 'Maestro')])
    sizes = ''.join(f'<label><input type="radio" name="size" value="{s}"><span class="sz">{s}</span></label>' for s in ['35–38', '39–42', '43–47'])
    return f'''<form id="buy" novalidate>
<div class="clr"><span class="lbl">Kleur <b id="colName">Wit</b></span><div class="sw"><label><input type="radio" name="color" value="wit" checked><img src="assets/t-sok-wit.webp" alt="Wit" width="40" height="40"></label><label><input type="radio" name="color" value="zwart"><img src="assets/t-sok-zwart.webp" alt="Zwart" width="40" height="40"></label></div></div>
{bundle_html()}
<div class="szr" role="radiogroup" aria-label="Maat"><span class="lbl">Maat</span><div class="sizes">{sizes}</div></div>
<button class="btn" type="submit" id="mainBtn" data-main data-cta>In winkelmand · <span data-price>€44,95</span></button>
<p class="ship" id="shipLine">Binnen 1 werkdag verzonden</p>
<div class="pay" aria-label="Betaalmethodes">{pay}</div>
</form>'''


DESC = 'Siliconen gripzones houden je voet vast in je schoen, met compressie en ademend Coolmax.'
SUBS = {
    'a': 'Ga door waar anderen stoppen.',
    'b': 'Gripsokken voor voetbal, rugby en padel.',
    'c': 'Gripsokken voor voetbal, rugby en padel. Gedragen door spelers van Oranje.',
}
RATE = f'<a href="#reviews" class="rate">{STARS}<span><b>{TP_TXT}</b> · {TP_COUNT} reviews op Trustpilot</span></a>'
QUOTE = '<p class="rq"><q>De sokken zitten echt super lekker!</q> <span>Lydia, Trustpilot</span></p>'


def buy_block(v):
    return f'''<section class="buy" id="koop" aria-label="Product en koopblok">
<div class="buy__g">
<div class="gal"><div class="gal__t" id="galT" tabindex="0" aria-label="Productfoto's en sfeerbeelden"></div><div class="gal__d" id="galD" aria-hidden="true"></div><p class="gal__c" id="galC"></p><div class="gal__th" id="galTh"></div></div>
<div class="panel">
<div class="ph"><h1 class="name">Performance Gripsokken 2.0</h1><p class="sub" data-sub>{SUBS[v]}</p>{RATE}{QUOTE}<p class="desc">{DESC}</p></div>
{form_html()}
</div>
</div>
</section>'''


REVIEWS = [
    ('Gripsokken zitten lekker en grip werkt top! Team heeft passie voor hun onderneming.', 'Priscilla V.', '8 mei 2025'),
    ('De sokken zitten echt super lekker! Heb absoluut geen spijt van de aankoop.', 'Lydia', '13 jan 2026'),
    ('Wat een top service! Snel geleverd en goede kwaliteit!', 'Sharon B.', '4 sep 2025'),
    ('De sokken doen echt wat er beloofd word, je merkt echt verschil in vergelijking met andere sokken, de grip maakt het verschil. Kwaliteit ook super na diverse keren wassen.', 'Adri N.', '31 aug 2025'),
]
CLUBS = 'Gedragen bij onder meer <b>V.V. Lyra</b>, <b>V.V. Spirit</b>, <b>SVS</b> en <b>Concordia</b>, en te koop bij <b>Sport 2000</b>.'


def accordion(open_first):
    o = ' open' if open_first else ''
    rev = ''.join(f'<figure><q>{q}</q><figcaption><b>{n}</b> · {d} · Trustpilot</figcaption></figure>' for q, n, d in REVIEWS)
    items = [
        ('Kenmerken en voordelen', o, '''<ul>
<li><b>Siliconen gripzones</b> op de drukpunten van je voet: je voet blijft staan in je schoen.</li>
<li><b>Compressie 15–20 mmHg</b>: steviger om je kuit.</li>
<li><b>Coolmax 30%</b>: voert vocht af van je huid.</li>
<li>Voor sporten waarin je voet in je schoen moet blijven staan, zoals voetbal, rugby en padel.</li>
<li>Twee kleuren, wit en zwart, in de maten 35–38, 39–42 en 43–47.</li>
</ul>'''),
        ('Materiaal', '', '<p>30% Coolmax · 28% katoen · 25% polyester · 14% nylon · 3% spandex.</p>'),
        ('Maat en pasvorm', '', '<p>Kies de maat waar je schoenmaat in valt: 35–38, 39–42 of 43–47. Past hij niet? Je hebt 30 dagen om je bestelling te retourneren.</p>'),
        ('Verzending en retourneren', '', '<ul><li>Gratis verzending vanaf €35, dus het 3-pack en 5-pack altijd. Daaronder €4,50 binnen Nederland (buiten Nederland €5,00).</li><li>Binnen 1 werkdag verzonden.</li><li>30 dagen retour.</li><li>Betalen met Klarna, PayPal, Apple Pay, Google Pay, Bancontact, Visa, Mastercard of Maestro.</li></ul>'),
        (f'Reviews ({TP_COUNT})', '', f'<div class="rv__top"><span class="rv__sc">{TP_TXT}</span>{STARS}<span>{TP_COUNT} reviews op Trustpilot</span></div><div class="rv">{rev}</div><p>{CLUBS}</p>'),
    ]
    out = ''
    for t, op, body in items:
        idattr = ' id="reviews"' if t.startswith('Reviews') else ''
        out += f'<details{idattr}{op}><summary>{t}</summary><div class="acc__b">{body}</div></details>'
    return f'<section class="sec" aria-label="Productdetails"><div class="wrap"><div class="acc">{out}</div></div></section>'


def science():
    """Het ene uitleg-beeld. Kop niet-vergelijkend: Feiten onderbouwt 95% niet voor de HÏ Grip-sok zelf. Cijfers alleen met de verplichte formulering en bron."""
    return '''<section class="sec dk" aria-label="Onderzoek"><div class="wrap sc">
<div><h2 class="hl h2">Grip is meetbaar.</h2><p class="lead">Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17. Dat is 95% meer grip.</p></div>
<div class="sc__bars" role="img" aria-label="Wrijvingscoëfficiënt: gewone sok 0,60, gripsok 1,17">
<div class="sc__b"><span>Gewone sok</span><i style="--w:51%"></i><b>0,60</b></div>
<div class="sc__b hi"><span>Gripsok</span><i style="--w:100%"></i><b>1,17</b></div>
<p class="sc__src">Onderzoek naar gripsokken in het algemeen, geen test van de HÏ Grip-sok zelf. Bron: Apps et al. 2022, Journal of Sports Sciences.</p></div>
</div></section>'''


# Atleten uit v1.8 (goedgekeurd). Alleen "Oranje", geen teamnaam (Feiten r.105).
TILES = [
    ('oranje-team-a.webp', 'Rugbyspelers van Oranje in oranje shirts op het veld', 'Oranje', '', 800, 1000),
    ('atleet-1.webp', 'Portret van rugbyspeler Vikas Meijer in een oranje shirt', 'Vikas Meijer', 'Flyhalf · Oranje', 560, 700),
    ('atleet-2.webp', 'Portret van rugbyspeler Mike Hansen in een oranje shirt', 'Mike Hansen', 'Voorwaarts · Oranje', 480, 600),
    ('sp-voetbal2.webp', 'Voetballer in een explosieve beweging op het veld', 'Voetbal', '', 900, 1125),
    ('sp-hardlopen.webp', 'Hardloper in zwart shirt, korte broek en witte sokken tijdens een training', 'Hardlopen', '', 1200, 800),
    ('sp-voetbal.webp', 'Voetballer in zwart shirt en witte sokken rent over het veld', 'Voetbal', '', 900, 1125),
]


def sporters(story=False):
    t = ''.join(f'<figure class="as__t"><img src="assets/{i}" alt="{a}" loading="lazy" decoding="async" width="{w}" height="{h}"><figcaption><b>{n}</b>{f"<span>{c}</span>" if c else ""}</figcaption></figure>' for i, a, n, c, w, h in TILES)
    s = '<p class="story">Drie oprichters die naast hun studie een sportmerk bouwen. Sportswear mag nooit een obstakel zijn.</p>' if story else ''
    return f'<section class="sec sand" aria-label="Gedragen door sporters"><div class="wrap"><h2 class="hl h2 sec__h">Gedragen door sporters</h2><div class="as__r">{t}</div><p class="vo__n" style="font-size:12px;color:var(--soft);margin-top:10px">Teamfoto Oranje: Rugby-Shots. Onze sporters krijgen producten van HÏ Grip.</p>{s}</div></section>'


def trust():
    return f'''<section class="sec" aria-label="Zekerheden"><div class="wrap"><ul class="tr">
<li>{BOX}<span><b>Gratis verzending</b>vanaf €35</span></li>
<li>{BACK}<span><b>30 dagen</b>retour</span></li>
<li>{TRUCK}<span><b>1 werkdag</b>verzonden</span></li>
<li>{TEAM}<span><b>{SPORTERS}</b>sporters</span></li>
</ul>
<p class="svc">Vragen over maat of bestelling? Mail <a href="mailto:info@higrip.nl">info@higrip.nl</a></p></div></section>'''


def footer_and_ui(label):
    pay = ''.join(f'<img src="assets/pay/{f}.svg" alt="{a}" width="38" height="24" loading="lazy">' for f, a in [('klarna', 'Klarna'), ('paypal', 'PayPal'), ('apple_pay', 'Apple Pay'), ('google_pay', 'Google Pay'), ('bancontact', 'Bancontact'), ('visa', 'Visa'), ('master', 'Mastercard'), ('maestro', 'Maestro')])
    return f'''<footer class="ft2"><div class="wrap"><img src="assets/logo-wit.png" alt="HÏ Grip" width="84" height="21"><span>Verzendbeleid</span><span>Retourbeleid</span><span>Contact</span><span>© HÏ Grip · preview {label} v{V}</span></div></footer>

<div class="stk" id="stk" aria-hidden="true"><div class="stk__i"><div class="stk__t"><b data-sum-t>3-pack · €44,95</b><span data-sum-s>Gratis verzonden</span></div><button class="btn btn--lt" type="button" data-cta>In winkelmand</button></div></div>

<div class="ov" id="ov"></div>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-label="Kies je maat" aria-hidden="true"><button class="x" type="button" data-close aria-label="Sluiten">{X}</button><h2>Kies je maat</h2><p>Past hij niet? Je hebt 30 dagen om te retourneren.</p><div class="sheet__s" id="sheetS"><button type="button" data-s="35–38">35–38</button><button type="button" data-s="39–42">39–42</button><button type="button" data-s="43–47">43–47</button></div></div>

<aside class="drw" id="drw" role="dialog" aria-modal="true" aria-label="Winkelmand" aria-hidden="true">
<div class="drw__h"><h2>Winkelmand <span id="drwN"></span></h2><button class="x" type="button" data-close aria-label="Winkelmand sluiten">{X}</button></div>
<div class="drw__b" id="drwB"></div>
<div class="drw__f" id="drwF" hidden><div class="tot"><div><span>Subtotaal</span><span id="tSub"></span></div><div><span>Verzending</span><span id="tShip"></span></div><div class="g"><span>Totaal</span><span id="tTot"></span></div></div><button class="btn" type="button" id="checkout">Afrekenen</button><div class="pay">{pay}</div><small>Binnen 1 werkdag verzonden · 30 dagen retour. Preview: afrekenen is niet actief.</small></div>
</aside>
<script src="lp.js" defer></script>
</body>
</html>
'''


PRE = {
    'a': '<link rel="preload" as="image" href="assets/v-trap.webp" fetchpriority="high">\n',
    'b': '<link rel="preload" as="image" href="assets/p-wit-achter.webp" fetchpriority="high">\n',
    'c': '<link rel="preload" as="image" href="assets/pack3-wit.webp" fetchpriority="high">\n',
}


def page(v):
    tail = science() + sporters(False) + trust()
    if v == 'a':
        # A: Oranje-sporters direct onder het koopblok, met 2 regels merkverhaal; daarna dezelfde uitklappers en rest
        body = buy_block(v) + sporters(True) + accordion(False) + science() + trust()
        title = 'HÏ Grip Performance Gripsokken 2.0 | Ga door waar anderen stoppen'
        label = 'A merkgevoel'
    elif v == 'b':
        body = buy_block(v) + accordion(True) + tail
        title = 'HÏ Grip Performance Gripsokken 2.0 | Siliconen gripzones'
        label = 'B puur product'
    else:
        body = buy_block(v) + accordion(False) + tail
        title = 'HÏ Grip Performance Gripsokken 2.0 | Gedragen door spelers van Oranje'
        label = 'C hybride'
    return head(title, PRE[v], v) + HEADER + body + footer_and_ui(label)


def main():
    names = {'a': 'a-merkgevoel.html', 'b': 'b-puur-product.html', 'c': 'c-hybride.html'}
    hashes, heads = {}, {}
    for v, name in names.items():
        html = page(v)
        (HERE / name).write_text(html, encoding='utf-8')
        a = html.index('<form id="buy"')
        b = html.index('</form>', a) + len('</form>')
        hashes[name] = hashlib.sha256(html[a:b].encode('utf-8')).hexdigest()
        h0 = html.index('<div class="ph">')
        h1 = html.index('</div>', h0)
        ph = re.sub(r'<p class="sub"[^>]*>.*?</p>', '', html[h0:h1])
        heads[name] = hashlib.sha256(ph.encode('utf-8')).hexdigest()
        print(name, len(html.encode('utf-8')), 'bytes, koopformulier', hashes[name][:16], 'kop-zonder-subtitel', heads[name][:16])
        blocks = html.count('class="stars"')
        cells = html.count('<i>') + html.count('<i class="half"')
        print('  .stars blokken:', blocks, '· sterrencellen:', cells, '· per blok:', cells / blocks if blocks else 0)
    ok = len(set(hashes.values())) == 1
    ok2 = len(set(heads.values())) == 1
    print('KOOPFORMULIER IDENTIEK:', ok, '· KOP (zonder subtitel) IDENTIEK:', ok2)
    (HERE / '_koopblok-hash.txt').write_text('\n'.join(f'{h}  {n}' for n, h in hashes.items()) + f'\nidentiek: {ok}\nkop zonder subtitel identiek: {ok2}\n', encoding='utf-8')
    return 0 if ok and ok2 else 1


if __name__ == '__main__':
    sys.exit(main())
