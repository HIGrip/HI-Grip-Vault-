/* HÏ Grip ad-landingspagina A/B-test v4: gedrag (preview). Gesimuleerde winkelmand, geen Shopify. */
(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var eur=function(n){return '€'+n.toFixed(2).replace('.',',')};
/* prijzen en voordeel: 00_Brand_Core/Feiten & Actuele Staat.md (packs 2.0, gratis verzending vanaf €35, €4,50 verzending) */
var P={1:{l:'1-pack',pairs:1,price:17.95},3:{l:'3-pack',pairs:3,price:44.95,was:53.85,save:'€9,- korting'},5:{l:'5-pack',pairs:5,price:69.95,was:89.75,save:'€20,- korting'}};
var FREE=35,SHIP=4.5;

/* galerij: per variant een eigen volgorde, alleen dit verschilt tussen A, B en C.
   [bestand, alt, natuurlijke breedte, cover?, credit?]. pack/back/det bestaan per kleur. */
var V=document.body.dataset.v||'b';
var IM={
 team:['oranje-team.webp','Rugbyspelers van Oranje in oranje shirts op het veld',1600,1,'Teamfoto: Rugby-Shots'],
 trap:['v-trap.webp','Voetballer in witte HÏ Grip-sokken raakt de bal op kunstgras',1000,1],
 zool:['vb-zool-bal.webp','Voetballer laat de gripzones onder zijn witte sok zien, voet op de bal',1000,1],
 trapz:['g-trap-zwart.webp','Zwarte HÏ Grip-sokken in voetbalschoenen tijdens een trap',900,1],
 packwit:['pack3-wit.webp','3-pack witte Performance Gripsokken 2.0',900],
 backwit:['p-wit-achter.webp','Witte HÏ Grip-sok met gripzones onder de voet',1000],
 detwit:['d-wit-grip.webp','Detail van het grippatroon onder de witte sok',815],
 packzwart:['pack3-zwart.webp','3-pack zwarte Performance Gripsokken 2.0',900],
 backzwart:['p-zwart-achter.webp','Zwarte HÏ Grip-sok met gripzones onder de voet',1000],
 detzwart:['d-zwart-grip.webp','Detail van het grippatroon onder de zwarte sok',815]
};
var ORD={
 a:{wit:['team','pack','trap','back','det','zool'],zwart:['team','pack','trapz','back','det']},
 b:{wit:['pack','trap','back','det','zool'],zwart:['pack','trapz','back','det']},
 c:{wit:['pack','team','back','trap','det','zool'],zwart:['pack','team','back','trapz','det']}
};
function gl(color){return ORD[V][color].map(function(k){return IM[k]||IM[k+color]})}

var S={pack:3,color:'wit',size:'',cart:[]};
var CN={wit:'Wit',zwart:'Zwart'};
var open=null,lastFocus=null;

/* ---------- galerij ---------- */
var track=$('#galT'),dots=$('#galD'),thumbs=$('#galTh');
function buildGal(){
  var L=gl(S.color);
  track.innerHTML=L.map(function(g,i){return '<figure class="gal__s'+(g[3]?' cover':'')+'"><img src="assets/'+g[0]+'" alt="'+g[1]+'" decoding="async" '+(i===0?'fetchpriority="high"':'loading="lazy"')+' width="1000" height="800" style="--nw:'+g[2]+'">'+(g[4]?'<figcaption>'+g[4]+'</figcaption>':'')+'</figure>'}).join('');
  dots.innerHTML=L.map(function(g,i){return '<i'+(i===0?' class="on"':'')+'></i>'}).join('');
  thumbs.innerHTML=L.map(function(g,i){return '<button type="button" data-i="'+i+'" aria-label="Foto '+(i+1)+'"'+(i===0?' class="on"':'')+'><img src="assets/'+g[0]+'" alt="" loading="lazy" width="120" height="120"></button>'}).join('');
  track.scrollLeft=0;
}
function slideW(){var s=track.querySelector('.gal__s');if(!s)return 1;var gap=parseFloat(getComputedStyle(track).columnGap)||0;return s.offsetWidth+gap}
function galIdx(){return Math.round(track.scrollLeft/slideW())}
track.addEventListener('scroll',function(){var i=galIdx();$$('i',dots).forEach(function(d,j){d.classList.toggle('on',i===j)});$$('button',thumbs).forEach(function(d,j){d.classList.toggle('on',i===j)})},{passive:true});
thumbs.addEventListener('click',function(e){var b=e.target.closest('button');if(b)track.scrollTo({left:b.dataset.i*slideW(),behavior:'smooth'})});

/* ---------- koopblok ---------- */
var form=$('#buy');
function sync(){
  var p=P[S.pack],ship=p.price>=FREE?'Gratis verzonden':'+ €4,50 verzending';
  $$('[data-sum-t]').forEach(function(n){n.textContent=p.l+' · '+eur(p.price)});
  $$('[data-sum-s]').forEach(function(n){n.textContent=ship+(S.size?' · maat '+S.size:'')});
  $$('[data-price]').forEach(function(n){n.textContent=eur(p.price)});
  $$('.bo__img').forEach(function(n){n.src='assets/t-'+(n.dataset.n==='1'?'sok':'pack'+n.dataset.n)+'-'+S.color+'.webp'});
  $('#colName').textContent=CN[S.color];
}
form.addEventListener('change',function(e){
  var n=e.target.name;
  if(n==='pack')S.pack=+e.target.value;
  if(n==='color'){S.color=e.target.value;buildGal()}
  if(n==='size'){S.size=e.target.value;form.classList.remove('err')}
  sync();
});
form.addEventListener('submit',function(e){e.preventDefault();add()});

/* ---------- toevoegen ---------- */
function add(btn){
  if(!S.size){
    form.classList.add('err');
    openSheet();return;
  }
  var key=S.pack+'|'+S.color+'|'+S.size,l=S.cart.filter(function(x){return x.k===key})[0];
  if(l)l.q++;else S.cart.push({k:key,pack:S.pack,color:S.color,size:S.size,q:1});
  renderCart();
  $$('[data-cta]').forEach(function(b){b.classList.add('ok');b.dataset.t=b.innerHTML;b.innerHTML='<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Toegevoegd'});
  setTimeout(function(){$$('[data-cta]').forEach(function(b){b.classList.remove('ok');if(b.dataset.t)b.innerHTML=b.dataset.t});openDrawer()},520);
}
$$('[data-cta]').forEach(function(b){b.addEventListener('click',function(e){if(b.type==='submit')return;e.preventDefault();add(b)})});

/* ---------- lades ---------- */
var ov=$('#ov'),sheet=$('#sheet'),drw=$('#drw');
function show(el){lastFocus=document.activeElement;open=el;ov.classList.add('on');el.classList.add('on');el.setAttribute('aria-hidden','false');document.body.classList.add('lock');var f=el.querySelector('button');if(f)setTimeout(function(){f.focus({preventScroll:true})},60);updSticky()}
function hide(){if(!open)return;open.classList.remove('on');open.setAttribute('aria-hidden','true');ov.classList.remove('on');document.body.classList.remove('lock');open=null;if(lastFocus&&lastFocus.focus)lastFocus.focus({preventScroll:true});updSticky()}
function openSheet(){show(sheet)}
function openDrawer(){if(open)hide();show(drw)}
ov.addEventListener('click',hide);
$$('[data-close]').forEach(function(b){b.addEventListener('click',hide)});
$$('[data-open-cart]').forEach(function(b){b.addEventListener('click',openDrawer)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')hide()});
$('#sheetS').addEventListener('click',function(e){
  var b=e.target.closest('button');if(!b)return;
  S.size=b.dataset.s;var r=$('input[name=size][value="'+S.size+'"]');if(r)r.checked=true;form.classList.remove('err');sync();
  open.classList.remove('on');open=null;ov.classList.remove('on');document.body.classList.remove('lock');sheet.setAttribute('aria-hidden','true');
  add();
});

/* ---------- winkelmand ---------- */
function total(){return S.cart.reduce(function(a,l){return a+P[l.pack].price*l.q},0)}
function renderCart(){
  var n=S.cart.reduce(function(a,l){return a+l.q},0),badge=$$('.hd__n');
  badge.forEach(function(b){b.textContent=n;b.hidden=!n;b.classList.remove('pop');void b.offsetWidth;if(n)b.classList.add('pop')});
  $('#drwN').textContent=n?'('+n+')':'';
  var body=$('#drwB'),foot=$('#drwF');
  if(!n){body.innerHTML='<p class="empty">Je winkelmand is leeg.</p>';foot.hidden=true;return}
  foot.hidden=false;
  var sub=total(),ship=sub>=FREE?0:SHIP,left=Math.max(0,FREE-sub),pct=Math.min(100,sub/FREE*100);
  var fs='<div class="fs"><p>'+(left>0?'Nog <b>'+eur(left)+'</b> tot gratis verzending':'<b>Je krijgt gratis verzending</b>')+'</p><div class="fs__t"><i style="width:'+pct+'%"></i></div>'+(left>0?'<button type="button" id="upsell">Maak er een 3-pack van · '+eur(P[3].price)+'</button>':'')+'</div>';
  var lines=S.cart.map(function(l,i){var p=P[l.pack];
    return '<div class="ln"><img src="assets/t-'+(l.pack===1?'sok':'pack'+l.pack)+'-'+l.color+'.webp" alt=""><div><b>Performance Gripsokken 2.0</b><small>'+p.l+' · '+CN[l.color]+' · maat '+l.size+'</small>'+(p.save?'<small>'+p.save+'</small>':'')+'</div><div class="ln__p"><b>'+eur(p.price*l.q)+'</b>'+(p.was?'<br><s>'+eur(p.was*l.q)+'</s>':'')+'</div><div class="ln__a"><div class="qty"><button type="button" data-q="-1" data-i="'+i+'" aria-label="Minder">\u2212</button><span>'+l.q+'</span><button type="button" data-q="1" data-i="'+i+'" aria-label="Meer">+</button></div><button type="button" class="ln__r" data-r="'+i+'">Verwijder</button></div></div>'}).join('');
  body.innerHTML=fs+lines;
  $('#tSub').textContent=eur(sub);$('#tShip').textContent=ship?eur(ship):'Gratis';$('#tTot').textContent=eur(sub+ship);
}
$('#drwB').addEventListener('click',function(e){
  var b=e.target.closest('button');if(!b)return;
  if(b.id==='upsell'){var l=S.cart[0];var k='3|'+l.color+'|'+l.size,ex=S.cart.filter(function(x){return x.k===k})[0];if(ex&&ex!==l){ex.q+=l.q;S.cart.splice(0,1)}else{l.pack=3;l.k=k}}
  if(b.dataset.q){var x=S.cart[+b.dataset.i];x.q+=+b.dataset.q;if(x.q<1)S.cart.splice(+b.dataset.i,1)}
  if(b.dataset.r)S.cart.splice(+b.dataset.r,1);
  renderCart();
});

/* ---------- vaste knop (zelfde regels als v3) ----------
   - nooit zichtbaar zolang enig deel van #koop in beeld is (IntersectionObserver plus rect-check)
   - nooit zichtbaar zolang de hoofdknop in beeld is
   - pas zichtbaar nadat de hoofdknop boven uit beeld is gescrold; verdwijnt direct (geen slide-out) */
var stk=$('#stk'),pend=false,koopEl=$('#koop'),koopIO=false;
if('IntersectionObserver' in window){new IntersectionObserver(function(es){koopIO=es[es.length-1].isIntersecting;updSticky()},{threshold:0}).observe(koopEl)}
function stickyShould(){
  if(open)return false;
  var h=window.innerHeight,k=koopEl.getBoundingClientRect();
  if(koopIO||(k.bottom>0&&k.top<h))return false;
  var mains=$$('[data-main]');
  for(var i=0;i<mains.length;i++){var r=mains[i].getBoundingClientRect();if(r.bottom>0&&r.top<h)return false}
  return $('#mainBtn').getBoundingClientRect().bottom<=0;
}
function updSticky(){pend=false;var on=stickyShould();stk.classList.toggle('on',on);stk.setAttribute('aria-hidden',on?'false':'true');$('button',stk).tabIndex=on?0:-1}
function qUpd(){if(!pend){pend=true;requestAnimationFrame(updSticky)}}
window.addEventListener('scroll',qUpd,{passive:true});window.addEventListener('resize',qUpd);
/* de sterrenregel opent de reviews-uitklapper */
$$('a[href="#reviews"]').forEach(function(a){a.addEventListener('click',function(e){var d=$('#reviews');if(d){e.preventDefault();d.open=true;d.scrollIntoView({behavior:'smooth',block:'start'})}})});
/* levertijd bij de knop (zoals v1.8): vandaag besteld gaat uiterlijk de eerstvolgende werkdag de deur uit (vr: maandag, za: dinsdag, zo: dinsdag). Feiten: binnen 1 werkdag verzonden */
(function(){var dn=['zondag','maandag','dinsdag','woensdag','donderdag','vrijdag','zaterdag'],d=new Date(),wd=d.getDay(),add=wd===5?3:wd===6?3:wd===0?2:1,n=new Date(d);n.setDate(d.getDate()+add);
  var s=$('#shipLine');if(s)s.innerHTML='Bestel je nu, dan gaat je pakket <b>uiterlijk '+dn[n.getDay()]+'</b> de deur uit en heb je ze snel in huis'})();
buildGal();sync();renderCart();updSticky();
})();
