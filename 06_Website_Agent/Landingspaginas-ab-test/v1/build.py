#!/usr/bin/env python3
"""Bouwt de 3 A/B-previews (A merkgevoel, B puur product, C hybride) uit gedeelde blokken.
Het koopblok (galerij, naam, kleur, bundel, maat, knop, zekerheden, betaalicoontjes, mini-FAQ) is voor alle drie byte-identiek:
dat bewaakt dit script met een hash. Draai: python build.py (in deze map). Alleen lokaal, geen Shopify."""
import hashlib, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
V = '1'

STAR = '<svg viewBox="0 0 12 12"><path d="M6 .8l1.5 3.4 3.7.3-2.8 2.4.9 3.6L6 8.6 2.7 10.5l.9-3.6L.8 4.5l3.7-.3z"/></svg>'
STARS = '<span class="stars" role="img" aria-label="4,6 van 5 sterren">' + '<i>' + STAR + '</i>' * 4 + '<i class="half">' + STAR + '</i></span>'
RATE = STARS + '<span><b>4,6</b> op Trustpilot · 21 reviews</span><span>3500+ sporters</span>'
CHECK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
CROSS = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>'
BAG = '<svg viewBox="0 0 24 24"><path d="M5 8h14l-1 12H6L5 8z"/><path d="M9 8V6.5a3 3 0 016 0V8"/></svg>'
X = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>'
TRUCK = '<svg viewBox="0 0 24 24"><path d="M2 6h12v10H2zM14 9h4l4 4v3h-8z"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/></svg>'
BACK = '<svg viewBox="0 0 24 24"><path d="M9 14L4 9l5-5"/><path d="M4 9h11a5 5 0 010 10h-3"/></svg>'
BOX = '<svg viewBox="0 0 24 24"><path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/></svg>'
TICK = '<svg viewBox="0 0 16 16"><path d="M3 8.5l3.2 3L13 4.5"/></svg>'


def head(title):
    return f'''<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,300;1,900&display=swap">
<link rel="stylesheet" href="lp.css">
</head>
<body>
'''


def header(over=False):
    cls = 'hd hd--over' if over else 'hd'
    return f'''<header class="{cls}"><img src="assets/logo-wit.png" alt="HÏ Grip" width="104" height="26"><button class="hd__cart" type="button" data-open-cart aria-label="Winkelmand openen">{BAG}<span class="hd__n" hidden>0</span></button></header>'''


BAR = '<div class="bar">Gratis verzending vanaf €35 · 30 dagen retour</div>\n'


def sizes_html():
    return ''.join(
        f'<label><input type="radio" name="size" value="{s}"><span class="sz">{s}</span></label>'
        for s in ['35–38', '39–42', '43–47'])


def bundle_html():
    def card(n, title, price, was, save, per, badge, ship_ok, checked):
        return f'''<div class="bo">{f'<span class="bo__b">{badge}</span>' if badge else ''}<input type="radio" name="pack" id="p{n}" value="{n}"{' checked' if checked else ''}><label class="bo__c" for="p{n}"><img class="bo__img" data-n="{n}" src="assets/t-{'sok' if n == 1 else 'pack' + str(n)}-wit.webp" alt="" width="56" height="56"><span class="bo__t"><b>{title}</b>{f'<span class="bo__s">{save}</span>' if save else ''}</span><span class="bo__p"><b>{price}</b>{f'<s>{was}</s>' if was else ''}</span><span class="bo__m"><span>{(TICK + 'Gratis verzending') if ship_ok else '+ €4,50 verzending'}</span><span>{per}</span></span></label></div>'''
    return ('<div class="bundle" role="radiogroup" aria-label="Aantal paar">'
            + card(1, '1 paar', '€17,95', '', '', '', '', False, False)
            + card(3, '3-pack', '€44,95', '€53,85', '€9,- korting', '€14,98 per paar', 'Meest gekozen', True, True)
            + card(5, '5-pack', '€69,95', '€89,75', '€20,- korting', '€13,99 per paar', 'Meest voordelig', True, False)
            + '</div>')


def buy_block():
    pay = ''.join(f'<img src="assets/pay/{f}.svg" alt="{a}" width="38" height="24">' for f, a in [
        ('klarna', 'Klarna'), ('paypal', 'PayPal'), ('apple_pay', 'Apple Pay'), ('google_pay', 'Google Pay'),
        ('bancontact', 'Bancontact'), ('visa', 'Visa'), ('master', 'Mastercard'), ('maestro', 'Maestro')])
    return f'''<section class="buy" id="koop" aria-label="Koopblok">
<div class="buy__g">
<div class="gal"><div class="gal__t" id="galT" tabindex="0" aria-label="Productfoto's"></div><div class="gal__d" id="galD" aria-hidden="true"></div><div class="gal__th" id="galTh"></div></div>
<form class="panel" id="buy" novalidate>
<div class="panel__h"><h2 class="name">Performance Gripsokken 2.0</h2><div class="rate">{RATE}</div><p class="lead">Siliconen gripzones houden je voet vast in je schoen.</p></div>
<fieldset style="border:0;padding:0;margin:0;min-width:0"><legend class="lbl" style="padding:0;width:100%">Kleur <span id="colName">Wit</span></legend><div class="sw"><label><input type="radio" name="color" value="wit" checked><img src="assets/t-sok-wit.webp" alt="Wit" width="56" height="56"></label><label><input type="radio" name="color" value="zwart"><img src="assets/t-sok-zwart.webp" alt="Zwart" width="56" height="56"></label></div></fieldset>
{bundle_html()}
<fieldset style="border:0;padding:0;margin:0;min-width:0"><legend class="lbl" style="padding:0;width:100%">Maat <em>kies je maat</em></legend><div class="sizes">{sizes_html()}</div></fieldset>
<button class="btn" type="submit" id="mainBtn" data-main data-cta>In winkelmand · <span data-price>€44,95</span></button>
<ul class="as"><li>{BOX}<span><b>Gratis verzending</b>vanaf €35</span></li><li>{BACK}<span><b>30 dagen</b>retour</span></li><li>{TRUCK}<span><b>1 werkdag</b>verzonden</span></li></ul>
<div class="pay" aria-label="Betaalmethodes">{pay}</div>
<div class="mq"><details><summary>Welke maat kies ik?</summary><p>Kies de maat waar je schoenmaat in valt: 35–38, 39–42 of 43–47.</p></details><details><summary>Wat als hij niet past?</summary><p>Je hebt 30 dagen om je bestelling te retourneren.</p></details><details><summary>Wanneer wordt hij verstuurd?</summary><p>We versturen je bestelling binnen 1 werkdag.</p></details></div>
</form>
</div>
</section>'''


REVIEWS = [
    ('De sokken doen echt wat er beloofd word, je merkt echt verschil in vergelijking met andere sokken, de grip maakt het verschil. Kwaliteit ook super na diverse keren wassen.', 'Adri N.', '31 aug 2025'),
    ('Het zijn goede sokken met een tof design en de website werkt handig. Ik heb meteen 3 paar gekocht voor kerstcadeaus. Iedereen blij.', 'Rox', '18 dec 2025'),
    ('Sokken zitten uitstekend en sterke stof met goede grip. Ook voor wandelen fijne sokken. Snelle levering.', 'Dick', '12 jun 2025'),
    ('De sokken zitten echt super lekker! Heb absoluut geen spijt van de aankoop.', 'Lydia', '13 jan 2026'),
    ('Gripsokken zitten lekker en grip werkt top! Team heeft passie voor hun onderneming.', 'Priscilla V.', '8 mei 2025'),
    ('Wat een top service! Snel geleverd en goede kwaliteit!', 'Sharon B.', '4 sep 2025'),
]


def reviews():
    cards = ''.join(f'<figure class="rv__c">{STARS}<q>{q}</q><figcaption><b>{n}</b> · {d} · Trustpilot</figcaption></figure>' for q, n, d in REVIEWS)
    return f'''<section class="sec sand" id="reviews" aria-label="Reviews"><div class="wrap">
<div class="rv__top"><span class="rv__sc">4,6</span><div class="rate">{STARS}<span>21 reviews op Trustpilot</span></div></div>
<h2 class="hl h2 sec__h">3500+ sporters<br>gingen je voor.</h2>
<div class="rv__r">{cards}</div>
</div></section>'''


def features():
    items = [
        ('d-wit-grip.jpg', 'Gripzones onder de witte HÏ Grip-sok', 'Siliconen gripzones', 'Op de drukpunten van je voet. Je voet blijft staan in je schoen.'),
        ('d-wit-rib.jpg', 'Geribde schacht van de witte HÏ Grip-sok', 'Compressie 15–20 mmHg', 'Ondersteunt de doorbloeding tijdens inspanning.'),
        ('d-wit-mesh.jpg', 'Ademend mesh-vlak op de wreef van de witte sok', 'Coolmax 30%', 'Voert vocht direct af van de huid.'),
        ('d-wit-hiel.jpg', 'Hiel en voet van de witte sok, naadloos gebreid', 'Naadloos', 'Rondom gebreid zonder stiksels.'),
    ]
    f = ''.join(f'<figure><img src="assets/{i}" alt="{a}" loading="lazy" width="600" height="600"><b>{t}</b><span>{s}</span></figure>' for i, a, t, s in items)
    return f'''<section class="sec" aria-label="Wat je krijgt"><div class="wrap"><h2 class="hl h2 sec__h">Wat je krijgt</h2><div class="ft">{f}</div></div></section>'''


def science():
    return f'''<section class="sec dk" aria-label="Onderzoek"><div class="wrap sc">
<div><h2 class="hl h2">95% meer grip</h2><p class="lead" style="margin-top:16px">Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17.</p></div>
<div class="sc__bars" role="img" aria-label="Wrijvingscoëfficiënt: gewone sok 0,60, gripsok 1,17">
<div class="sc__b"><span>Gewone sok</span><i style="--w:51%"></i><b>0,60</b></div>
<div class="sc__b hi"><span>Gripsok</span><i style="--w:100%"></i><b>1,17</b></div>
<p class="sc__src">Onderzoek naar gripsokken in het algemeen, geen test van de HÏ Grip-sok zelf. Bron: Apps et al. 2022, Journal of Sports Sciences.</p></div>
</div></section>'''


def compare():
    rows = ''.join(f'<tr><td>{r}</td><td class="hi y">{CHECK}</td><td class="n">{CROSS}</td></tr>' for r in
                   ['Siliconen gripzones', 'Compressie 15–20 mmHg', 'Coolmax 30%', 'Naadloos'])
    return f'''<section class="sec" aria-label="Vergelijking"><div class="wrap"><h2 class="hl h2 sec__h">HÏ Grip 2.0<em>of een gewone sok</em></h2><table class="vs"><thead><tr><th></th><th class="hi">HÏ Grip 2.0</th><th>Gewone sok</th></tr></thead><tbody>{rows}</tbody></table></div></section>'''


def faq():
    qa = [
        ('Voor welke sporten is het?', 'Voor sporten waarin je voet in je schoen moet blijven staan, zoals voetbal, rugby en padel.'),
        ('Wat kost verzending?', 'Vanaf €35 is verzending gratis, dus het 3-pack en 5-pack altijd. Daaronder kost het binnen Nederland €4,50 (buiten Nederland €5,00).'),
        ('Hoe kan ik betalen?', 'Met Klarna, PayPal, Apple Pay, Google Pay, Bancontact, Visa, Mastercard of Maestro.'),
        ('Wat doen die gripzones precies?', 'Siliconen gripzones op de drukpunten van je voet houden je voet vast in je schoen, bij elke kap, draai en sprint.'),
    ]
    d = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qa)
    return f'''<section class="sec" aria-label="Veelgestelde vragen"><div class="wrap fq"><h2 class="hl h2 sec__h">Vragen</h2><div>{d}</div></div></section>'''


def closing():
    return f'''<section class="sec dk" aria-label="Bestellen"><div class="wrap end">
<div class="end__c"><img data-end-img src="assets/t-pack3-wit.webp" alt="" width="72" height="72"><p data-end-t><b>3 paar €44,95</b></p></div>
<div style="display:grid;gap:10px"><p style="color:rgba(255,255,255,.75);font-size:13px" data-end-s></p><button class="btn btn--lt" type="button" id="endBtn" data-main data-cta>In winkelmand · <span data-price>€44,95</span></button></div>
</div></section>'''


def footer_and_ui(variant_label):
    return f'''<footer class="ft2"><div class="wrap"><img src="assets/logo-wit.png" alt="HÏ Grip" width="84" height="21"><span>Verzendbeleid</span><span>Retourbeleid</span><span>Contact</span><span>© HÏ Grip · preview {variant_label} v{V}</span></div></footer>

<div class="stk" id="stk" aria-hidden="true"><div class="stk__i"><div class="stk__t"><b data-sum-t>3-pack · €44,95</b><span data-sum-s>Gratis verzonden · 30 dagen retour</span></div><button class="btn btn--lt" type="button" data-cta>In winkelmand</button></div></div>

<div class="ov" id="ov"></div>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-label="Kies je maat" aria-hidden="true"><button class="x" type="button" data-close aria-label="Sluiten">{X}</button><h2>Kies je maat</h2><p>Past hij niet? Je hebt 30 dagen om te retourneren.</p><div class="sheet__s" id="sheetS"><button type="button" data-s="35–38">35–38</button><button type="button" data-s="39–42">39–42</button><button type="button" data-s="43–47">43–47</button></div></div>

<aside class="drw" id="drw" role="dialog" aria-modal="true" aria-label="Winkelmand" aria-hidden="true">
<div class="drw__h"><h2>Winkelmand <span id="drwN"></span></h2><button class="x" type="button" data-close aria-label="Winkelmand sluiten">{X}</button></div>
<div class="drw__b" id="drwB"></div>
<div class="drw__f" id="drwF" hidden><div class="tot"><div><span>Subtotaal</span><span id="tSub"></span></div><div><span>Verzending</span><span id="tShip"></span></div><div class="g"><span>Totaal</span><span id="tTot"></span></div></div><button class="btn" type="button" id="checkout">Afrekenen</button><div class="pay">{''.join(f'<img src="assets/pay/{f}.svg" alt="{a}" width="38" height="24">' for f, a in [('klarna', 'Klarna'), ('paypal', 'PayPal'), ('apple_pay', 'Apple Pay'), ('google_pay', 'Google Pay'), ('visa', 'Visa'), ('master', 'Mastercard')])}</div><small>30 dagen retour · binnen 1 werkdag verzonden. Preview: afrekenen is niet actief.</small></div>
</aside>
<script src="lp.js"></script>
</body>
</html>
'''


def page_a():
    hero = f'''<section class="hero" aria-label="Introductie">{header(True)}<img class="hero__img" src="assets/HERO_A" alt="Voeten van een voetballer in witte HÏ Grip-sokken op het veld" fetchpriority="low" width="1280" height="915"><div class="wrap hero__t"><h1 class="hl"><em>Alles beweegt.</em>Jouw voet niet.</h1><p>Gemaakt voor sporters die doorgaan waar anderen stoppen.</p><div class="rate">{RATE}</div></div></section>'''
    story = f'''<section class="sec dk" aria-label="Het merk"><div class="wrap story"><div style="display:grid;gap:18px"><h2 class="hl h2">Eén sok waar we<br>alles in stoppen.</h2><p>Drie founders die naast hun studie een sportmerk bouwen. 3500+ sporters gingen je voor, ook spelers van Oranje.</p></div><div class="story__i"><figure><img src="assets/STORY_1" alt="Witte HÏ Grip-sokken op het veld, zool met grippatroon" loading="lazy"><figcaption>Voetbal</figcaption></figure><figure><img src="assets/STORY_2" alt="Zwarte HÏ Grip-sokken in rugbyschoenen op het veld" loading="lazy"><figcaption>Rugby</figcaption></figure></div></div></section>'''
    body = BAR + hero + buy_block() + story + reviews() + features() + science() + faq() + closing()
    return head('HÏ Grip Performance Gripsokken 2.0 | Alles beweegt. Jouw voet niet.') + body + footer_and_ui('A merkgevoel')


def page_b():
    body = BAR + header() + '<h1 class="sr">Performance Gripsokken 2.0 | HÏ Grip</h1>' + buy_block() + features() + compare() + science() + reviews() + faq() + closing()
    return head('HÏ Grip Performance Gripsokken 2.0 | Siliconen gripzones') + body + footer_and_ui('B puur product')


def page_c():
    strip = '<div class="strip"><h1 class="hl"><em>Alles beweegt.</em> Jouw voet niet.</h1></div>'
    band = f'''<section class="band" aria-label="Het merk"><img src="assets/BAND_C" alt="Zwarte HÏ Grip-sokken in rugbyschoenen op het veld" loading="lazy"><div class="wrap band__t"><h2 class="hl h2">Gedragen door<br>spelers van Oranje.</h2><p>3500+ sporters gingen je voor.</p></div></section>'''
    body = BAR + header() + strip + buy_block() + band + features() + reviews() + science() + faq() + closing()
    return head('HÏ Grip Performance Gripsokken 2.0 | Alles beweegt. Jouw voet niet.') + body + footer_and_ui('C hybride')


IMG = {'HERO_A': 'v-grip.jpg', 'STORY_1': 'vb-zool-bal.jpg', 'STORY_2': 'rb-zwart-veld.jpg', 'BAND_C': 'rb-zwart-veld.jpg'}


def sub(html):
    for k, v in IMG.items():
        html = html.replace(k, v)
    return html


def main():
    out = {'a-merkgevoel.html': page_a(), 'b-puur-product.html': page_b(), 'c-hybride.html': page_c()}
    hashes = {}
    for name, html in out.items():
        html = sub(html)
        (HERE / name).write_text(html, encoding='utf-8')
        a = html.index('<section class="buy"')
        b = html.index('</section>', a) + len('</section>')
        hashes[name] = hashlib.sha256(html[a:b].encode('utf-8')).hexdigest()
        print(name, len(html.encode('utf-8')), 'bytes, koopblok', hashes[name][:16])
    ok = len(set(hashes.values())) == 1
    print('KOOPBLOK IDENTIEK:', ok)
    (HERE / '_koopblok-hash.txt').write_text('\n'.join(f'{h}  {n}' for n, h in hashes.items()) + f'\nidentiek: {ok}\n', encoding='utf-8')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
