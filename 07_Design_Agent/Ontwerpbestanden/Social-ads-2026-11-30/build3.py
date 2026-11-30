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
P['01_tennis_beweegt_4x5']=(1080,1350,"""
<img class="abs" src="src/r1.jpg" style="inset:0">
<div class="abs" style="inset:0;background:radial-gradient(ellipse at 40% 80%,transparent 40%,rgba(0,0,0,.55))"></div>
<div class="abs big" style="left:40px;top:170px;font-size:150px;text-shadow:0 6px 30px rgba(0,0,0,.45)">ALLES<br>BEWEEGT.</div>
<div class="abs big" style="left:40px;top:480px;font-size:150px;text-shadow:0 6px 30px rgba(0,0,0,.45)">JE VOET<br><span style="color:#FF6A00">NIET.</span></div>
<div class="abs mic" style="left:44px;bottom:60px;color:#ccc">TENNIS · PERFORMANCE GRIP SOCKS 2.0</div>
<img class="logo" src="src/wordmark-wit.png" style="left:44px;top:50px">""")
P['02_gadoor_voetbal_4x5']=(1080,1350,"""
<img class="abs" src="src/r2.jpg" style="inset:0">
<div class="abs" style="left:-200px;right:-200px;bottom:40px;height:640px;perspective:600px">
 <div class="big" style="transform:rotateX(62deg);transform-origin:bottom;text-align:center;font-size:200px;line-height:.9;color:#fff;opacity:.92;mix-blend-mode:screen">GA DOOR<br>WAAR ANDEREN<br><span style="color:#CCFF00">STOPPEN.</span></div></div>
<div class="abs mic" style="right:44px;top:60px;color:#ddd">VOETBAL · WIT 2.0</div>
<img class="logo" src="src/wordmark-wit.png" style="left:44px;top:50px">""")
P['03_hud_voetbal_4x5']=(1080,1350,"""
<img class="abs" src="src/q3.jpg" style="left:0;top:0">
<div class="abs" style="left:0;top:0;width:1080px;height:900px;background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:54px 54px"></div>
<div class="abs" style="left:235px;top:470px;width:140px;height:210px;border:3px solid #CCFF00"></div>
<div class="abs mic v" style="left:235px;top:432px;font-size:17px">[ STANDBEEN ] GRIP</div>
<div class="abs" style="left:375px;top:600px;width:230px;height:2px;background:#CCFF00"></div>
<div class="abs mic" style="left:615px;top:585px;font-size:17px">μ 0,60 → 1,17</div>
<div class="abs big" style="left:40px;top:830px;font-size:210px">+95%</div>
<div class="abs big" style="left:44px;top:1010px;font-size:74px">MEER GRIP.</div>
<div class="abs" style="left:44px;top:1110px;width:760px;font-size:17px;line-height:1.45;color:#909194">Wetenschappelijk aangetoond: gripsokken verhogen de statische wrijvingscoëfficiënt van 0,60 naar 1,17 — 95% meer grip (Apps et al. 2022)</div>
<div class="cta" style="right:44px;bottom:50px">SHOP NU</div>
<img class="logo" src="src/wordmark-wit.png" style="left:44px;bottom:60px">""")
P['04_rugby_eemland_9x16']=(1080,1920,"""
<img class="abs" src="src/r4.jpg" style="left:0;top:520px">
<div class="abs" style="left:0;top:520px;width:1080px;height:1080px;background:linear-gradient(#0A0A0A,transparent 18%,transparent 78%,#0A0A0A)"></div>
<div class="abs big" style="left:40px;top:250px;font-size:230px">GA DOOR</div>
<div class="abs big" style="left:40px;top:1470px;font-size:104px">WAAR ANDEREN<br>STOPPEN<span style="color:#E10600">.</span></div>
<div class="abs mic" style="left:44px;top:1720px;color:#bbb">RUGBY · RC EEMLAND · WIT 2.0</div>
<img class="logo" src="src/wordmark-wit.png" style="left:44px;top:150px;width:170px">""")
P['05_x2_ad_4x5']=(1080,1350,"""
<img class="abs" src="src/q5.jpg" style="left:0;top:0">
<div class="abs" style="left:0;top:760px;width:1080px;height:320px;background:linear-gradient(transparent,#0A0A0A)"></div>
<div class="abs big v" style="left:40px;top:820px;font-size:330px;text-transform:none">x2</div>
<div class="abs big" style="left:520px;top:900px;font-size:76px">VERDUBBEL<br>JE ORDER.</div>
<div class="abs" style="left:520px;top:1080px;font-size:26px;line-height:1.35">3-pack <b>€44,95</b> = 6 paar.</div>
<div class="cta" style="right:44px;bottom:50px">CLAIM JE x2</div>
<img class="logo" src="src/wordmark-wit.png" style="left:44px;top:50px">""")
for k,(w,h,body) in P.items():
    f=f'{k}.html'; open(f,'w',encoding='utf-8').write(BASE%(w,h,body))
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--window-size={w},{h}',f'--screenshot=C:/tmp/hg/out/{k}.png','file:///C:/tmp/hg/'+f],capture_output=True)
from PIL import Image
ims=[Image.open(f'out/{k}.png') for k in P]
sh=Image.new('RGB',(sum(int(i.width*960/i.height) for i in ims)+40*len(ims),960),'#222');x=0
for i in ims: t=i.resize((int(i.width*960/i.height),960));sh.paste(t,(x,0));x+=t.width+40
sh.save('out/_overzicht.jpg',quality=88)
