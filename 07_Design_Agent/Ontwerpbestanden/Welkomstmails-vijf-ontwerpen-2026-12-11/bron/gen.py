ic=open('build/ic.txt').read().strip().split('\n')
soc=''.join(f'<svg viewBox="0 0 24 24" aria-hidden="true"><path {d}/></svg>' for d in ic)
U='https://www.higrip.nl/collections/gripsokken'
CODE='HIGRIP-7Q4M'
def pill(t,c=''): return f'<a class="pill {c}" href="{U}" target="_blank" rel="noopener">{t}</a>'
def img(src,w,h,alt): return f'<img src="img/{src}" width="{w}" height="{h}" alt="{alt}">'
groet='<p class="groet">Heb je ergens vragen over? Stel ze gerust.<br>Timo, HÏ Grip</p>'
foot=f'<div class="voet"><div class="soc">{soc}</div><p>Je krijgt deze mail omdat je je inschreef op higrip.nl.<br>HÏ Grip, IJsseldijk Noord 48, Ouderkerk aan den IJssel<br><u>Uitschrijven</u></p></div>'
M=[]
M.append(dict(id='hi',naam='HÏ',idee='Onze naam is een begroeting. Dus begint de mail gewoon met hoi.',
 ond='HÏ, welkom bij de Performance Academy',pre='Je pas is actief. Je code staat erin.',
 html=img('1.jpg',600,660,'HÏ. Voetballer van achteren in HÏ Grip-shirt, vlak voor de trap.')+f'''<div class="live wit"><p>Welkom bij de Performance Academy. Je pas is actief. Dit is je persoonlijke code voor 15% korting op je hele bestelling:</p><p class="code">{CODE}</p>{pill('Shop met je code')}{groet}{foot}</div>'''))
M.append(dict(id='slag',naam='Sla je slag',idee='De mail speelt door op het gravel, tot en met de uitschrijflink. De witte lijnen van de baan houden je code vast.',
 ond='Sla je slag',pre='15% korting op je hele bestelling, met je eigen code.',
 html=img('2.jpg',600,540,'Sla je slag. Tennisser in de opslag op gravel, met witte HÏ Grip-sokken.')+f'''<div class="gravel"><div class="lijn"><div class="live wit"><p>Welkom bij de Performance Academy. Met deze code krijg je 15% korting op je hele bestelling:</p><p class="code">{CODE}</p>{pill('Sla je slag')}{groet}</div></div><div class="opgravel">{foot}</div></div>'''))
M.append(dict(id='zool',naam='Hier sta je op',idee='Eerst het bewijs, dan pas de korting. Voor wie nog niet weet waarom gripsokken werken.',
 ond='Hier sta je op',pre='Dit zit er onder je voet. En je code voor 15% korting.',
 html=img('3.jpg',600,780,'Hier sta je op. Twee voeten op een blauwe padelbaan, de zool met driehoekige grip in beeld.')+f'''<div class="live wit"><p>Welkom bij de Performance Academy. De driehoekjes onder je voet zijn van siliconen. Ze houden je voet op zijn plek in je schoen, bij elke sprint, draai en stop.</p>
<div class="meet"><div><span>Gewone sok</span><b>0,60</b><i style="width:51.3%"></i></div><div class="z"><span>Gripsok</span><b>1,17</b><i style="width:100%"></i></div></div>
<p class="bron">Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17. Dat is 95% meer grip (Apps et al., 2022).</p>
<p>Voel het zelf. Met jouw code krijg je 15% korting:</p><p class="code">{CODE}</p>{pill('Voel het verschil')}{groet}{foot}</div>'''))
M.append(dict(id='pas',naam='De pas',idee='Ze hebben net hun pas geactiveerd in de popup. Nu zit hij in hun sok.',
 ond='Je pas is actief',pre='15% korting op je hele bestelling. Alleen voor jou.',
 html=img('4.jpg',600,736,'Je pas is actief. De zwarte ledenpas met 15% steekt uit de boord van een witte gripsok.')+f'''<div class="live zwart"><p>Welkom bij de Performance Academy. Op je pas staat 15% korting op je hele bestelling. Alleen voor jou, één keer te gebruiken.</p><div class="veld"><span>Jouw code</span><p class="code">{CODE}</p></div>{pill('Gebruik mijn pas','licht')}
<div class="pak"><a href="{U}" target="_blank" rel="noopener">{img('pack-wit.jpg',300,300,'3-pack witte gripsokken')}<span>2.0 wit, 3 paar</span><b>€38,21</b> <s>€44,95</s></a><a href="{U}" target="_blank" rel="noopener">{img('pack-zwart.jpg',300,300,'3-pack zwarte gripsokken')}<span>2.0 zwart, 3 paar</span><b>€38,21</b> <s>€44,95</s></a></div>{groet}{foot}</div>'''))
M.append(dict(id='door',naam='Ga door',idee='Dezelfde stijl als de Performance Days-mails, met een foto van een echte avondtraining.',
 ond='Training vanavond?',pre='Neem deze mee: 15% korting op je hele bestelling.',
 html=img('5.jpg',600,930,'Ga door waar anderen stoppen. Voetballer op het trainingsveld, in het licht van een lichtmast.')+f'''<div class="live zwart dicht"><p>Welkom bij de Performance Academy. 3500+ sporters gingen je voor. Nu is het jouw beurt, met 15% korting op je hele bestelling:</p><p class="code">{CODE}</p>{pill('Ik ga door','licht')}{groet}{foot}</div>'''))
nav=''.join(f'<a href="#{m["id"]}">{i+1}. {m["naam"]}</a>' for i,m in enumerate(M))
sec=''
for i,m in enumerate(M):
    mail=f'<div class="mail m{i+1}">{m["html"]}</div>'
    sec+=f'''<section id="{m['id']}"><header><h2>{i+1}. {m['naam']}</h2><p>{m['idee']}</p><div class="inbox"><b>HÏ Grip</b><span><strong>{m['ond']}</strong> {m['pre']}</span></div></header>
<div class="rij"><figure class="lap"><div class="doos">{mail}</div></figure><figure class="tel"><div class="doos">{mail}</div></figure></div></section>'''
css=open('page.css').read()
html=f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><title>Vijf welkomstmails</title><meta name="claude:search" content="Five email design options for the HÏ Grip newsletter welcome mail with a personal 15% discount code. Each design is shown at laptop and phone width, with subject line, preview text and a switch that imitates Gmail dark mode."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,400;0,600;0,700;0,900;1,900&display=swap" rel="stylesheet"><style>{css}</style></head><body data-maat="tel">
<div class="top"><h1>Vijf welkomstmails</h1><p>Vijf richtingen voor dezelfde mail: de code na je inschrijving. De code is een voorbeeld.</p></div>
<nav><div class="scroll">{nav}</div><div class="knop"><button type="button" id="maat" aria-pressed="false">Laptop</button><button type="button" id="donker" aria-pressed="false">Gmail donker</button></div></nav>
<main>{sec}</main>
<script>{{
const b=document.body,m=document.getElementById('maat'),d=document.getElementById('donker');
m.onclick=()=>{{const l=b.dataset.maat==='tel';b.dataset.maat=l?'lap':'tel';m.setAttribute('aria-pressed',l)}};
d.onclick=()=>{{const a=b.classList.toggle('dk');d.setAttribute('aria-pressed',a)}};
}}</script></body></html>'''
open('site/index.html','w').write(html)
