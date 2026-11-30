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
.k{font-weight:900;font-style:italic;text-transform:uppercase;line-height:.9;letter-spacing:-.03em}
.logo{position:absolute;width:150px}
.blk{filter:brightness(0)}
.mic{font-size:17px;letter-spacing:.16em;text-transform:uppercase;font-weight:600}
.ph{position:absolute;left:0;top:0;width:1080px}
</style></head><body>%s</body></html>'''
CHK='<svg width="34" height="34" viewBox="0 0 34 34"><rect x="2" y="2" width="30" height="30" rx="6" fill="none" stroke="#fff" stroke-width="3"/><path d="M9 17l6 6 11-12" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BOX='<svg width="34" height="34" viewBox="0 0 34 34"><rect x="2" y="2" width="30" height="30" rx="6" fill="#fff" stroke="#fff" stroke-width="3"/></svg>'
def li(ic,t,b=False):
    return f'<div style="display:flex;gap:16px;align-items:flex-start;margin-top:14px;font-size:30px;line-height:1.15;font-weight:{800 if b else 500}"><span style="flex:none;margin-top:1px">{ic}</span><span>{t}</span></div>'
P={}
P['A_rugby_checklist']=f"""
<img class="ph" src="a_raw.jpg" style="filter:contrast(1.06) saturate(1.05)">
<div class="abs" style="left:0;right:0;top:960px;height:150px;background:linear-gradient(180deg,rgba(10,10,10,0),#0A0A0A)"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:72px;top:72px">
<div class="abs" style="left:644px;top:262px;width:436px;padding:34px 34px 38px;background:#E10600;transform:rotate(3deg);box-shadow:0 26px 50px rgba(0,0,0,.5),0 4px 10px rgba(0,0,0,.35)">
 <div style="font-size:31px;font-weight:800;line-height:1.1;margin-bottom:22px">Checklist voor de wedstrijd</div>
 {li(CHK,'Bitje')}{li(CHK,'Tape')}{li(CHK,'Noppen')}{li(BOX,'HÏ Grip Performance Grip Socks 2.0',True)}
</div>
<div class="abs k" style="left:72px;top:1118px;font-size:108px">VINK HEM AF.</div>
<div class="abs" style="left:72px;top:1232px;font-size:27px;line-height:1.3;color:#e9e9e9;width:900px">Siliconen gripzones houden je voet vast in je schoen.</div>
"""
P['B_rugby_kleedkamer']="""
<img class="ph" src="b_raw.jpg" style="filter:contrast(1.08) saturate(1.04)">
<div class="abs" style="left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,rgba(10,10,10,.55),rgba(10,10,10,0))"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:330px;background:linear-gradient(0deg,rgba(10,10,10,.92),rgba(10,10,10,0))"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:72px;top:64px">
<div class="abs" style="left:72px;top:150px;width:936px;background:#0A0A0A;border-radius:14px;padding:12px;box-shadow:0 30px 60px rgba(0,0,0,.55)">
 <div style="border:4px solid #fff;border-radius:8px;padding:40px 44px 34px">
  <div style="font-size:58px;font-weight:900;letter-spacing:-.01em;line-height:1;padding-bottom:26px;border-bottom:3px solid #fff">KLEEDKAMERREGELS</div>
  <div style="font-size:34px;font-weight:500;padding:26px 0 0 4px"><b style="font-weight:800;margin-right:22px">1.</b>Wees respectvol.</div>
  <div style="font-size:34px;font-weight:500;padding:18px 0 22px 4px"><b style="font-weight:800;margin-right:18px">2.</b>Geef alles.</div>
  <div style="font-size:34px;font-weight:800;background:#E10600;margin:0 -22px;padding:16px 26px;border-radius:6px"><b style="margin-right:18px">3.</b>Gripsokken van HÏ Grip.</div>
  <div style="text-align:right;font-size:18px;font-weight:800;letter-spacing:.12em;padding-top:26px">HET BESTUUR</div>
 </div>
</div>
<div class="abs k" style="left:72px;bottom:104px;font-size:60px;line-height:.95">3500+ SPORTERS<br>GINGEN JE VOOR.</div>
<div class="abs mic" style="left:72px;bottom:66px;color:#cfcfcf">PERFORMANCE GRIP SOCKS 2.0</div>
"""
P['C_voetbal_draai']="""
<img class="ph" src="c_raw.jpg" style="filter:contrast(1.12) brightness(1.08) saturate(1.08)">
<div class="abs" style="left:0;right:0;bottom:0;height:560px;background:linear-gradient(0deg,rgba(10,10,10,.96) 45%,rgba(10,10,10,0))"></div>
<img class="logo" src="f/wordmark-wit.png" style="left:72px;top:72px">
<div class="abs k" style="left:72px;bottom:112px;font-size:104px">ELKE DRAAI<br>BEGINT IN<br>JE <span style="color:#CCFF00">SCHOEN.</span></div>
<div class="abs mic" style="left:72px;bottom:66px;color:#cfcfcf">PERFORMANCE GRIP SOCKS 2.0</div>
"""
P['D_tennis_grip']="""
<img class="ph" src="d_raw.jpg" style="filter:contrast(1.06) saturate(1.06)">
<img class="logo blk" src="f/wordmark-wit.png" style="left:72px;bottom:72px">
<div class="abs k" style="left:66px;top:640px;font-size:128px;color:#0A0A0A;line-height:.86">GRIP<br>BEGINT<br>IN JE<br>SCHOEN<span style="color:#fff">.</span></div>
"""
P['E_rugby_schuiven']="""
<img class="ph" src="e_raw.jpg" style="filter:contrast(1.1) saturate(1.05)">
<div class="abs" style="left:0;right:0;top:0;height:620px;background:linear-gradient(180deg,rgba(10,10,10,.85) 35%,rgba(10,10,10,0))"></div>
<div class="abs k" style="left:72px;top:72px;font-size:118px">STOP HET<br>SCHUIVEN<br>IN JE SCHOEN<span style="color:#E10600">.</span></div>
<img class="logo" src="f/wordmark-wit.png" style="right:72px;bottom:72px">
"""
P['F_rugby_scrum']="""
<img class="ph" src="f_raw.jpg" style="filter:contrast(1.06) saturate(1.04)">
<img class="logo" src="f/wordmark-wit.png" style="left:72px;top:72px;filter:drop-shadow(0 2px 10px rgba(0,0,0,.5))">
<div class="abs k" style="left:64px;bottom:72px;font-size:84px;color:#0A0A0A">ELKE SCRUM<br>BEGINT IN<br>JE SCHOEN<span style="color:#E10600">.</span></div>
"""
os.makedirs('n/out',exist_ok=True)
args=[a.lower() for a in sys.argv[1:]]
sel=[k for k in P if not args or k[0].lower() in args]
for k in sel:
    open(f'n/{k}.html','w',encoding='utf-8').write(BASE%P[k])
    subprocess.run([CH,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--virtual-time-budget=8000','--user-data-dir=C:/tmp/hg/n/_chrome',f'--window-size={W},{H}',f'--screenshot=C:/tmp/hg/n/out/{k}.png','file:///C:/tmp/hg/n/'+k+'.html'],capture_output=True)
ks=sorted(P)
ims=[Image.open(f'n/out/{k}.png').convert('RGB').resize((540,675),Image.LANCZOS) for k in ks if os.path.exists(f'n/out/{k}.png')]
sh=Image.new('RGB',(3*560+20,2*695+20),'#2a2a2a')
for i,im in enumerate(ims): sh.paste(im,(20+(i%3)*560,20+(i//3)*695))
sh.save('n/out/_overzicht.jpg',quality=90)
