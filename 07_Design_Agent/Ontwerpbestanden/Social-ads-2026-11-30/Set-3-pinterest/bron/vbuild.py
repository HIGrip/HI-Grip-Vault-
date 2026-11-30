"""Set 3: Pinterest-niveau. HTML/CSS + headless Chrome, 1080x1350."""
import subprocess,os,sys
from PIL import Image
CH=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
if not os.path.exists(CH): CH=os.path.expandvars(r'%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe')
W,H=1080,1350
BASE='''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:P;src:url(f/Poppins-BlackItalic.ttf);font-weight:900;font-style:italic}
@font-face{font-family:P;src:url(f/Poppins-Black.ttf);font-weight:900}
@font-face{font-family:P;src:url(f/Poppins-ExtraBold.ttf);font-weight:800}
@font-face{font-family:P;src:url(f/Poppins-SemiBold.ttf);font-weight:600}
@font-face{font-family:P;src:url(f/Poppins-Medium.ttf);font-weight:500}
@font-face{font-family:P;src:url(f/Poppins-Regular.ttf);font-weight:400}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;background:#0A0A0A;position:relative;color:#fff;font-family:P;font-weight:500}
.abs{position:absolute}
.k{font-weight:900;font-style:italic;text-transform:uppercase;line-height:.84;letter-spacing:-.04em;white-space:nowrap}
.logo{position:absolute;width:132px}
.blk{filter:brightness(0)}
.mic{position:absolute;font-size:16px;letter-spacing:.2em;text-transform:uppercase;font-weight:600;line-height:1.5}
.ph{position:absolute;left:0;top:0;width:1080px;height:1350px}
.grain{position:absolute;inset:0;background:url(grain.png);mix-blend-mode:overlay;opacity:.12}
</style></head><body>%s<div class="grain"></div></body></html>'''
CHK='<svg width="34" height="34" viewBox="0 0 34 34"><rect x="2" y="2" width="30" height="30" rx="6" fill="none" stroke="#fff" stroke-width="3"/><path d="M9 17l6 6 11-12" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BOX='<svg width="34" height="34" viewBox="0 0 34 34"><rect x="2" y="2" width="30" height="30" rx="6" fill="#fff" stroke="#fff" stroke-width="3"/></svg>'
def li(ic,t,b=False):
    return f'<div style="display:flex;gap:16px;align-items:flex-start;margin-top:14px;font-size:30px;line-height:1.15;font-weight:{800 if b else 500}"><span style="flex:none;margin-top:1px">{ic}</span><span>{t}</span></div>'
P={}
P['A_rugby_checklist']=f"""
<img class="ph" src="a_bg.jpg">
<div class="abs" style="left:0;right:0;bottom:0;height:520px;background:linear-gradient(0deg,rgba(10,10,10,.96) 38%,rgba(10,10,10,0))"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:64px;top:64px">
<div class="abs" style="left:640px;top:250px;width:440px;padding:34px 34px 38px;background:#E10600;transform:rotate(3deg);box-shadow:0 30px 60px rgba(0,0,0,.6),0 4px 10px rgba(0,0,0,.4)">
 <div style="font-size:31px;font-weight:800;line-height:1.1;margin-bottom:22px">Checklist voor de wedstrijd</div>
 {li(CHK,'Bitje')}{li(CHK,'Tape')}{li(CHK,'Noppen')}{li(BOX,'HÏ Grip Performance Grip Socks 2.0',True)}
</div>
<div class="abs k" style="left:56px;bottom:112px;font-size:138px">VINK<br>HEM AF.</div>
<div class="mic" style="left:64px;bottom:60px;color:#bdbdbd">PERFORMANCE GRIP SOCKS 2.0</div>
<div class="mic" style="right:64px;bottom:60px;color:#bdbdbd">HIGRIP.NL</div>
"""
P['B_rugby_kleedkamer']="""
<img class="ph" src="b_bg.jpg">
<div class="abs" style="left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,rgba(10,10,10,.6),rgba(10,10,10,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:360px;background:linear-gradient(0deg,rgba(10,10,10,.94) 25%,rgba(10,10,10,0))"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:64px;top:64px">
<div class="abs" style="left:64px;top:150px;width:952px;background:#0A0A0A;border-radius:14px;padding:12px;box-shadow:0 34px 70px rgba(0,0,0,.65);transform:rotate(-1.2deg)">
 <div style="border:4px solid #fff;border-radius:8px;padding:40px 44px 34px">
  <div style="font-size:60px;font-weight:900;letter-spacing:-.01em;line-height:1;padding-bottom:26px;border-bottom:3px solid #fff">KLEEDKAMERREGELS</div>
  <div style="font-size:35px;font-weight:500;padding:26px 0 0 4px"><b style="font-weight:800;margin-right:22px">1.</b>Wees respectvol.</div>
  <div style="font-size:35px;font-weight:500;padding:18px 0 22px 4px"><b style="font-weight:800;margin-right:18px">2.</b>Geef alles.</div>
  <div style="font-size:35px;font-weight:800;background:#E10600;margin:0 -22px;padding:16px 26px;border-radius:6px"><b style="margin-right:18px">3.</b>Gripsokken van HÏ Grip.</div>
  <div style="text-align:right;font-size:18px;font-weight:800;letter-spacing:.12em;padding-top:26px">HET BESTUUR</div>
 </div>
</div>
<div class="abs k" style="left:60px;bottom:112px;font-size:76px;line-height:.9">3500+ SPORTERS<br>GINGEN JE VOOR.</div>
<div class="mic" style="left:64px;bottom:60px;color:#bdbdbd">PERFORMANCE GRIP SOCKS 2.0</div>
<div class="mic" style="right:64px;bottom:60px;color:#bdbdbd">HIGRIP.NL</div>
"""
P['C_voetbal_draai']="""
<img class="ph" src="c_bg.jpg">
<div class="abs k" style="left:0;right:0;top:92px;text-align:center;font-size:330px;line-height:.8;letter-spacing:-.05em">ELKE<br>DRAAI</div>
<img class="ph" src="c_fg.png">
<div class="abs" style="left:0;right:0;bottom:0;height:420px;background:linear-gradient(0deg,rgba(10,10,10,.97) 42%,rgba(10,10,10,0))"></div>
<div class="abs k" style="left:60px;bottom:118px;font-size:92px;color:#CCFF00">BEGINT IN<br>JE SCHOEN.</div>
<div class="mic" style="left:64px;bottom:60px;color:#bdbdbd">PERFORMANCE GRIP SOCKS 2.0</div>
<img class="logo" src="f/wordmark-wit.png" style="right:64px;bottom:60px">
"""
P['D_tennis_grip']="""
<img class="ph" src="d_bg.jpg">
<div class="abs k" style="left:-18px;top:610px;font-size:470px;letter-spacing:-.055em;color:#fff">GRIP</div>
<img class="ph" src="d_fg.png">
<div class="abs k" style="left:64px;top:1010px;font-size:58px;line-height:.92;color:#fff">BEGINT IN<br>JE SCHOEN.</div>
<img class="logo" src="f/wordmark-wit.png" style="left:64px;top:64px">
<div class="mic" style="left:64px;bottom:60px;color:#fff">PERFORMANCE GRIP SOCKS 2.0</div>
"""
P['E_rugby_schuiven']="""
<img class="ph" src="e_bg.jpg">
<div class="abs" style="left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(10,10,10,.9) 40%,rgba(10,10,10,0))"></div>
<div class="mic" style="left:64px;top:66px;color:#bdbdbd">RUGBY · AVONDTRAINING</div>
<img class="logo" src="f/wordmark-wit.png" style="right:64px;top:60px">
<div class="abs k" style="left:54px;top:132px;font-size:178px;letter-spacing:-.05em">STOP HET<br>SCHUIVEN</div>
<div class="abs k" style="left:60px;top:452px;font-size:66px;color:#fff">IN JE SCHOEN.</div>
<div class="mic" style="right:64px;bottom:60px;color:#bdbdbd;text-align:right">PERFORMANCE GRIP SOCKS 2.0</div>
"""
P['F_rugby_scrum']="""
<img class="ph" src="f_bg.jpg">
<div class="abs k" style="left:0;right:0;top:70px;text-align:center;font-size:300px;line-height:.8;letter-spacing:-.05em">ELKE<br>SCRUM</div>
<img class="ph" src="f_fg.png">
<div class="abs" style="left:0;width:760px;bottom:0;height:420px;background:radial-gradient(ellipse at 0% 100%,rgba(10,10,10,.8),rgba(10,10,10,0) 70%)"></div>
<div class="abs k" style="left:60px;bottom:118px;font-size:80px">BEGINT IN<br>JE SCHOEN<span style="color:#E10600">.</span></div>
<div class="mic" style="left:64px;bottom:60px;color:#d6d6d6">PERFORMANCE GRIP SOCKS 2.0</div>
"""
P['G_voetbal_draai_nacht']="""
<img class="ph" src="g_bg.jpg">
<div class="abs k" style="left:0;right:0;top:150px;text-align:center;font-size:318px;line-height:.8;letter-spacing:-.05em">ELKE<br>DRAAI</div>
<img class="ph" src="g_fg.png">
<div class="abs" style="left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,rgba(10,10,10,.9) 25%,rgba(10,10,10,0))"></div>
<div class="abs k" style="left:60px;bottom:58px;font-size:62px;color:#CCFF00">BEGINT IN JE SCHOEN.</div>
<img class="logo" src="f/wordmark-wit.png" style="right:64px;bottom:62px">
<div class="mic" style="left:64px;top:64px;color:#cfd3e0">PERFORMANCE GRIP SOCKS 2.0</div>
"""
P['H_voetbal_grip_nacht']="""
<img class="ph" src="h_bg.jpg">
<div class="abs" style="left:0;top:0;width:800px;height:900px;background:radial-gradient(ellipse at 0% 20%,rgba(6,8,20,.75),rgba(6,8,20,0) 70%)"></div>
<div class="mic" style="left:64px;top:64px;color:#cfd3e0">PERFORMANCE GRIP SOCKS 2.0</div>
<div class="abs k" style="left:56px;top:118px;font-size:150px;line-height:.82">GRIP<br>BEGINT<br>IN JE<br>SCHOEN<span style="color:#CCFF00">.</span></div>
<div class="abs" style="left:0;right:0;bottom:0;height:260px;background:linear-gradient(0deg,rgba(10,10,10,.85) 20%,rgba(10,10,10,0))"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:64px;bottom:62px">
<div class="mic" style="right:64px;bottom:60px;color:#cfd3e0">HIGRIP.NL</div>
"""
P['I_voetbal_schuiven_nacht']="""
<img class="ph" src="i_bg.jpg">
<div class="abs" style="left:0;right:0;bottom:0;height:520px;background:linear-gradient(0deg,rgba(10,10,10,.92) 35%,rgba(10,10,10,0))"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:64px;top:64px;filter:drop-shadow(0 2px 12px rgba(0,0,0,.6))">
<div class="abs k" style="left:56px;bottom:176px;font-size:112px">STOP HET<br>SCHUIVEN</div>
<div class="abs k" style="left:60px;bottom:108px;font-size:56px;color:#CCFF00">IN JE SCHOEN.</div>
<div class="mic" style="left:64px;bottom:56px;color:#cfd3e0">PERFORMANCE GRIP SOCKS 2.0</div>
<div class="mic" style="right:64px;bottom:56px;color:#cfd3e0">HIGRIP.NL</div>
"""
P['J_voetbal_3500_nacht']="""
<img class="ph" src="j_bg.jpg">
<div class="abs k" style="left:36px;top:170px;font-size:330px;letter-spacing:-.06em">3500+</div>
<img class="ph" src="j_fg.png">
<div class="abs k" style="left:60px;top:470px;font-size:70px;line-height:.9">SPORTERS<br>GINGEN<br>JE VOOR<span style="color:#CCFF00">.</span></div>
<div class="mic" style="left:64px;top:64px;color:#cfd3e0">PERFORMANCE GRIP SOCKS 2.0</div>
<div class="abs" style="left:0;right:0;bottom:0;height:240px;background:linear-gradient(0deg,rgba(10,10,10,.8) 15%,rgba(10,10,10,0))"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:64px;bottom:62px">
<div class="mic" style="right:64px;bottom:60px;color:#cfd3e0">HIGRIP.NL</div>
"""
# --- ronde 2: leesbaarheid (geen verborgen letters die de boodschap breken) ---
P['G_voetbal_draai_nacht']=P['G_voetbal_draai_nacht'].replace('left:0;right:0;top:150px;text-align:center;font-size:318px','left:52px;top:176px;font-size:170px')
P['J_voetbal_3500_nacht']="""
<img class="ph" src="j_bg.jpg">
<div class="abs" style="left:0;top:0;width:760px;height:900px;background:radial-gradient(ellipse at 0% 25%,rgba(6,8,20,.7),rgba(6,8,20,0) 70%)"></div>
<div class="mic" style="left:64px;top:64px;color:#cfd3e0">PERFORMANCE GRIP SOCKS 2.0</div>
<div class="abs k" style="left:56px;top:128px;font-size:126px;color:#CCFF00">3500+</div>
<div class="abs k" style="left:58px;top:250px;font-size:84px;line-height:.9">SPORTERS<br>GINGEN<br>JE VOOR.</div>
<img class="ph" src="j_fg.png">
<div class="abs" style="left:0;right:0;bottom:0;height:240px;background:linear-gradient(0deg,rgba(10,10,10,.8) 15%,rgba(10,10,10,0))"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:64px;bottom:62px">
<div class="mic" style="right:64px;bottom:60px;color:#cfd3e0">HIGRIP.NL</div>
"""
P['C_voetbal_draai']="""
<img class="ph" src="c_bg.jpg">
<div class="abs" style="left:0;right:0;bottom:0;height:560px;background:linear-gradient(0deg,rgba(10,10,10,.97) 45%,rgba(10,10,10,0))"></div>
<div class="mic" style="left:64px;top:64px;color:#bdbdbd">PERFORMANCE GRIP SOCKS 2.0</div>
<div class="abs k" style="left:56px;bottom:112px;font-size:118px">ELKE DRAAI<br>BEGINT IN<br>JE <span style="color:#CCFF00">SCHOEN.</span></div>
<img class="logo" src="f/wordmark-wit.png" style="left:64px;bottom:50px">
<div class="mic" style="right:64px;bottom:56px;color:#bdbdbd">HIGRIP.NL</div>
"""
P['D_tennis_grip']="""
<img class="ph" src="d_bg.jpg">
<div class="abs k" style="left:34px;top:770px;font-size:300px;letter-spacing:-.055em;color:#fff">GRIP</div>
<img class="ph" src="d_fg.png">
<div class="abs k" style="left:58px;top:1040px;font-size:76px;line-height:.9;color:#fff">BEGINT IN<br>JE SCHOEN.</div>
<img class="logo" src="f/wordmark-wit.png" style="right:64px;top:64px">
<div class="mic" style="left:64px;bottom:60px;color:#fff">PERFORMANCE GRIP SOCKS 2.0</div>
"""
P['F_rugby_scrum']="""
<img class="ph" src="f_bg.jpg">
<div class="abs" style="left:0;width:820px;bottom:0;height:520px;background:radial-gradient(ellipse at 0% 100%,rgba(10,10,10,.85),rgba(10,10,10,0) 70%)"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:64px;top:64px;filter:drop-shadow(0 2px 10px rgba(0,0,0,.6))">
<div class="abs k" style="left:56px;bottom:112px;font-size:96px">ELKE SCRUM<br>BEGINT IN<br>JE SCHOEN<span style="color:#E10600">.</span></div>
<div class="mic" style="left:64px;bottom:60px;color:#d6d6d6">PERFORMANCE GRIP SOCKS 2.0</div>
"""
os.makedirs('v/out',exist_ok=True)
args=[a.lower() for a in sys.argv[1:]]
sel=[k for k in P if not args or k[0].lower() in args]
for k in sel:
    open(f'v/{k}.html','w',encoding='utf-8').write(BASE%P[k])
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--virtual-time-budget=8000','--user-data-dir=C:/tmp/hg/v/_chrome',f'--window-size={W},{H}',f'--screenshot=C:/tmp/hg/v/out/{k}.png','file:///C:/tmp/hg/v/'+k+'.html'],capture_output=True)
ks=sorted(P)
ims=[Image.open(f'v/out/{k}.png').convert('RGB').resize((540,675),Image.LANCZOS) for k in ks if os.path.exists(f'v/out/{k}.png')]
C=5;R=(len(ims)+C-1)//C
sh=Image.new('RGB',(C*560+20,R*695+20),'#2a2a2a')
for i,im in enumerate(ims): sh.paste(im,(20+(i%C)*560,20+(i//C)*695))
sh.save('v/out/_overzicht.jpg',quality=90)
