import subprocess,os
CH=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
if not os.path.exists(CH): CH=os.path.expandvars(r'%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe')
BASE='''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:P;src:url(src/Poppins-BlackItalic.ttf);font-weight:900;font-style:italic}
@font-face{font-family:PM;src:url(src/Poppins-Medium.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%dpx;height:%dpx;overflow:hidden;background:#0A0A0A;position:relative;color:#fff;font-family:PM}
.big{font-family:P;font-weight:900;font-style:italic;line-height:.82;letter-spacing:-.02em;text-transform:uppercase}
.mic{font-size:20px;letter-spacing:.14em;text-transform:uppercase}
.abs{position:absolute}.v{color:#CCFF00}
.logo{position:absolute;width:150px}
.cta{position:absolute;border:2px solid #fff;border-radius:99px;padding:16px 30px;font-size:22px;letter-spacing:.06em;font-family:PM;background:#fff;color:#0A0A0A}
.cta:after{content:"";display:inline-block;width:10px;height:10px;border-right:3px solid #0A0A0A;border-top:3px solid #0A0A0A;transform:rotate(45deg);margin-left:12px;margin-bottom:2px}
</style></head><body>%s</body></html>'''
P={}
P['01_grip_4x5']=(1080,1350,'''
<img class="abs" src="src/p1.jpg" style="inset:0">
<div class="abs" style="inset:0;background:radial-gradient(ellipse at 55% 45%,transparent 45%,rgba(0,0,0,.6))"></div>
<div class="abs big" style="left:-30px;bottom:150px;font-size:400px;text-shadow:0 20px 60px rgba(0,0,0,.5)">GRIP</div>
<div class="abs" style="left:610px;top:470px;width:16px;height:16px;border-radius:50%;background:#CCFF00;box-shadow:0 0 0 10px rgba(204,255,0,.25)"></div>
<div class="abs mic" style="left:640px;top:466px">ALLES BEWEEGT. JE VOET NIET.</div>
<div class="abs mic" style="left:50px;bottom:70px;color:#bbb">PERFORMANCE GRIP SOCKS 2.0</div>
<img class="logo" src="src/wordmark-wit.png" style="left:50px;top:50px">''')
P['02_gadoor_tennis_4x5']=(1080,1350,'''
<img class="abs" src="src/p2.jpg" style="inset:0">
<div class="abs" style="inset:0;background:linear-gradient(#0A0A0Acc,transparent 35%)"></div>
<div class="abs" style="left:0;right:0;bottom:-40px;height:620px;perspective:700px">
 <div class="big" style="transform:rotateX(58deg);transform-origin:bottom;text-align:center;font-size:330px;color:rgba(255,255,255,.88);mix-blend-mode:overlay">GA<br>DOOR</div></div>
<div class="abs big" style="left:50px;top:150px;font-size:96px">WAAR<br>ANDEREN<br><span style="color:#FF6A00">STOPPEN.</span></div>
<div class="abs mic" style="right:50px;top:60px;color:#ddd">TENNIS · ZWART 2.0</div>
<img class="logo" src="src/wordmark-wit.png" style="left:50px;top:50px">''')
P['03_hud_voetbal_4x5']=(1080,1350,'''
<img class="abs" src="src/p3.jpg" style="left:0;top:0">
<div class="abs" style="left:0;top:0;width:1080px;height:900px;background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:54px 54px"></div>
<div class="abs" style="left:470px;top:300px;width:150px;height:260px;border:3px solid #CCFF00"></div>
<div class="abs mic v" style="left:470px;top:262px;font-size:17px">[ GRIP ] LOCKED</div>
<div class="abs" style="left:620px;top:430px;width:180px;height:2px;background:#CCFF00"></div>
<div class="abs mic" style="left:810px;top:415px;font-size:17px">μ 0,60 → 1,17</div>
<div class="abs big" style="left:40px;top:830px;font-size:210px">+95%</div>
<div class="abs big" style="left:44px;top:1010px;font-size:74px">MEER GRIP.</div>
<div class="abs" style="left:44px;top:1110px;width:760px;font-size:17px;line-height:1.45;color:#909194">Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17 — 95% meer grip (Apps et al. 2022)</div>
<div class="cta" style="right:44px;bottom:50px">SHOP NU</div>
<img class="logo" src="src/wordmark-wit.png" style="left:44px;bottom:60px">''')
P['04_tunnel_rugby_9x16']=(1080,1920,'''
<img class="abs" src="src/p4.jpg" style="inset:0">
<div class="abs big" style="left:30px;top:250px;font-size:236px;white-space:nowrap;color:#0A0A0A;-webkit-text-stroke:3px #fff;opacity:.9">GA DOOR</div>
<div class="abs big" style="left:40px;bottom:420px;font-size:120px">WAAR<br>ANDEREN<br>STOPPEN<span style="color:#E10600">.</span></div>
<div class="abs mic" style="left:44px;bottom:330px;color:#bbb">RUGBY · PERFORMANCE GRIP SOCKS</div>
<img class="logo" src="src/wordmark-wit.png" style="left:44px;top:220px;width:170px;top:150px">''')
P['05_x2_ad_4x5']=(1080,1350,'''
<img class="abs" src="src/p5.jpg" style="inset:0">
<div class="abs" style="inset:0;background:linear-gradient(rgba(10,10,10,.3) 50%,#0A0A0A 92%)"></div>
<div class="abs big v" style="right:-40px;top:330px;font-size:620px;text-transform:none">x2</div>
<div class="abs big" style="left:50px;top:150px;font-size:110px">VERDUBBEL<br>JE ORDER.</div>
<div class="abs" style="left:50px;bottom:150px;font-size:30px;line-height:1.35">3-pack <b>€44,95</b> = 6 paar.<br><span style="color:#909194;font-size:22px">Hetzelfde aantal gratis erbij · 1+1 · 3+3 · 5+5</span></div>
<div class="cta" style="right:50px;bottom:60px">CLAIM JE x2</div>
<img class="logo" src="src/wordmark-wit.png" style="left:50px;top:50px">''')
for k,(w,h,body) in P.items():
    f=f'{k}.html'; open(f,'w',encoding='utf-8').write(BASE%(w,h,body))
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--window-size={w},{h}',f'--screenshot=C:/tmp/hg/out/{k}.png','file:///C:/tmp/hg/'+f],capture_output=True)
from PIL import Image
ims=[Image.open(f'out/{k}.png') for k in P]
sh=Image.new('RGB',(sum(int(i.width*960/i.height) for i in ims)+40*len(ims),960),'#222');x=0
for i in ims: t=i.resize((int(i.width*960/i.height),960));sh.paste(t,(x,0));x+=t.width+40
sh.save('out/_overzicht.jpg',quality=88)
