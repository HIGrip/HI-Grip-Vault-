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
P['T5_tennis_gadoor_4x5']=(1080,1350,"""
<img class="abs" src="src/t5_bg.jpg" style="inset:0">
<div class="abs" style="inset:0;background-image:radial-gradient(rgba(255,255,255,.13) 1.2px,transparent 1.6px);background-size:14px 14px;-webkit-mask-image:linear-gradient(transparent 55%,#000 85%)"></div>
<div class="abs big" style="right:44px;top:110px;text-align:right;font-size:170px;line-height:.82;letter-spacing:-.03em">GA<br>DOOR</div>
<div class="abs big" style="right:46px;top:410px;text-align:right;font-size:42px;line-height:.95">WAAR ANDEREN<br>STOPPEN<span style="color:#FF6A00">.</span></div>
<div class="abs" style="left:345px;top:925px;width:175px;height:180px;border:2px solid #FF6A00"></div>
<div class="abs mic" style="left:532px;top:930px;font-size:14px;color:#FF6A00">GRIP SOCKS 2.0</div>
<div class="abs mic" style="left:44px;bottom:70px;font-size:15px;color:#909194">TENNIS · PERFORMANCE GRIP SOCKS 2.0</div>
<img class="logo" src="src/wordmark-wit.png" style="right:44px;bottom:66px;width:130px">""")
for k,(w,h,body) in P.items():
    f=f'{k}.html'; open(f,'w',encoding='utf-8').write(BASE%(w,h,body))
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',f'--window-size={w},{h}',f'--screenshot=C:/tmp/hg/out/{k}.png','file:///C:/tmp/hg/'+f],capture_output=True)
from PIL import Image
import sys
ims=[Image.open(f'out/{k}.png') for k in P]
sh=Image.new('RGB',(sum(int(i.width*960/i.height) for i in ims)+40*len(ims),960),'#222');x=0
for i in ims: t=i.resize((int(i.width*960/i.height),960));sh.paste(t,(x,0));x+=t.width+40
sh.save('out/_overzicht.jpg',quality=88)
