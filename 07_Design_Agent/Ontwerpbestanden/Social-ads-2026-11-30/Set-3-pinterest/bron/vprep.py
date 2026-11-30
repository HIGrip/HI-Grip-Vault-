"""Set 3: Pinterest-niveau. Uitsnede, filmische grade en vrijstaande held (rembg) per foto."""
import sys, numpy as np, cv2
from PIL import Image, ImageOps
S='G:/Gedeelde drives/HÏ GRIP WORKSPACE/Content - HÏ Grip/Sporten/'
B='../../B2B - HÏ Grip/SPORTCLUBS/CONCORDIA/'
W,H=1080,1350
J={ # naam:(pad,x0,y0,breedte,grade,vrijstaand)
 'a':('RUGBY/RC EEMLAND/IMG_2249.JPG',0,1000,4000,'mood',False),
 'b':('RUGBY/RC EEMLAND/IMG_2199.JPG',0,1000,4000,'mood',False),
 'c':('VOETBAL/IMG_3756.JPG',0,1000,4000,'bw',True),
 'd':('TENNIS/Zwart 2.0/IMG_1442.JPG',0,500,4000,'clay',True),
 'e':('RUGBY/RC EEMLAND/IMG_2402.JPG',0,700,4000,'night',False),
 'g':(B+'IMG_0254.JPG',0,0,4000,'flood',True),
 'h':(B+'IMG_0250.JPG',0,0,4000,'flood',False),
 'i':(B+'IMG_0208.JPG',0,900,4000,'flood',False),
 'j':(B+'IMG_0262.JPG',0,700,4000,'flood',True),
 'f':('RUGBY/RC EEMLAND/IMG_2312.JPG',0,800,4000,'mood',True),
}
def scurve(f,k=0.6): return f*f*(3-2*f)*k+f*(1-k)
def vign(f,s=0.5,cx=.5,cy=.5):
    h,w=f.shape[:2];yy,xx=np.mgrid[0:h,0:w]
    v=1-s*(((xx-w*cx)/w)**2+((yy-h*cy)/h)**2)*2
    return f*np.clip(v,0,1)[...,None]
def sat(f,k):
    l=(f*np.array([.299,.587,.114])).sum(2,keepdims=True); return np.clip(l+(f-l)*k,0,1)
def halation(f,th=.78,amt=.5,tint=(1,.55,.3)):
    hl=np.clip(f.max(2)-th,0,1); hl=cv2.GaussianBlur(hl,(0,0),14)
    return np.clip(f+hl[...,None]*np.array(tint)*amt,0,1)
def grade(im,kind):
    f=im.astype(np.float32)/255
    if kind=='bw':
        l=(f*np.array([.25,.6,.15])).sum(2,keepdims=True)
        l=np.clip((l-.02)/.82,0,1)**.85; l=scurve(l,.8)
        f=np.repeat(l,3,2)*np.array([.97,1.0,1.03]); f=vign(np.clip(f,0,1),.45,.5,.4)
    elif kind=='clay':
        f=scurve(np.clip((f-.02)/.98,0,1),.7)**1.18
        f=sat(f,1.12); f=f*np.array([1.03,.97,.9]); f=halation(np.clip(f,0,1),.8,.35); f=vign(f,.55,.55,.45)
    elif kind=='night':
        hsv=cv2.cvtColor(im,cv2.COLOR_RGB2HSV).astype(np.float32)
        h=hsv[...,0]; keep=((h>18)&(h<40)&(hsv[...,1]>120)&(hsv[...,2]>110)).astype(np.float32)
        keep=cv2.GaussianBlur(keep,(0,0),3)[...,None]
        g=sat(f,.18)*np.array([.94,1.0,1.06])
        f=g*(1-keep)+sat(f,1.1)*keep
        f=scurve(np.clip((f-.02)/.9,0,1)**.85,.7); f=vign(f,.4,.5,.6)
    elif kind=='flood':
        f=scurve(np.clip((f-.015)/.97,0,1),.55)**1.06
        l=(f*np.array([.299,.587,.114])).sum(2,keepdims=True)
        f=sat(f,.9); f=f*(1-(1-l)*.08*np.array([1,0,-1]))
        f=halation(np.clip(f,0,1),.8,.45,(.8,.85,1)); f=vign(f,.4,.5,.45)
    else: # mood: donker, hoog contrast, warm hout als licht
        f=scurve(np.clip((f-.03)/.94,0,1),.7)**1.08
        l=(f*np.array([.299,.587,.114])).sum(2,keepdims=True)
        f=sat(f,.9); f=f*(1-(1-l)*.10*np.array([1,0,-1]))  # koele schaduw
        f=halation(np.clip(f,0,1),.82,.3); f=vign(f,.45,.5,.5)
    return (np.clip(f,0,1)*255).astype(np.uint8)
for k,(p,x,y,w,kind,cut) in J.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    src=Image.open('n/f_raw.jpg') if k=='f' else ImageOps.exif_transpose(Image.open(S+p)).convert('RGB')
    if k!='f':
        sc=src.width/4000; src=src.crop((int(x*sc),int(y*sc),int((x+w)*sc),int((y+w*1.25)*sc)))
    print(src.size)
    im=np.array(src.resize((W,H),Image.LANCZOS))
    g=grade(im,kind)
    Image.fromarray(g).save(f'v/{k}_bg.jpg',quality=95)
    if cut:
        from rembg import remove
        m=np.array(remove(Image.fromarray(im),only_mask=True))
        m=cv2.GaussianBlur(m,(0,0),1.2)
        Image.fromarray(np.dstack([g,m])).save(f'v/{k}_fg.png')
        Image.fromarray(m).save(f'v/{k}_mask.jpg')
    print(k,kind,cut)
# korrel-laag
n=np.random.normal(128,26,(H,W)).clip(0,255).astype(np.uint8)
Image.fromarray(n).save('v/grain.png')
