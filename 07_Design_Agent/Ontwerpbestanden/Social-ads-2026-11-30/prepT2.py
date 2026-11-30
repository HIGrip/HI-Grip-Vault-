import cv2,numpy as np
from PIL import Image,ImageOps
G='G:/Gedeelde drives/HÏ GRIP WORKSPACE/Content - HÏ Grip/Sporten/TENNIS/Wit 2.0/IMG_4250.JPG'
im=np.array(ImageOps.exif_transpose(Image.open(G)).convert('RGB'))
im=im[100:4350,0:3400]
im=cv2.resize(im,(1080,1350),interpolation=cv2.INTER_AREA)
f=im.astype(np.float32)/255
# gentle filmic curve, lifted blacks (matte)
f=0.06+0.9*(f*f*(3-2*f)*0.45+f*0.55)
lum=f.mean(2,keepdims=True)
# split tone: teal shadows, warm highlights
sh=np.clip(1-lum*2,0,1);hi=np.clip(lum*2-1,0,1)
f=f+sh*np.array([-0.03,0.015,0.035])+hi*np.array([0.03,0.01,-0.02])
# clay: reduce red mud, push toward orange
hsv=cv2.cvtColor((np.clip(f,0,1)*255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32)
H,S,V=hsv[...,0],hsv[...,1],hsv[...,2]
clay=(H<15)|(H>170)
H[clay&(H<15)]=np.clip(H[clay&(H<15)]+3,0,179); S[clay]*=0.92
sky=(H>95)&(H<130); S[sky]*=1.05; V[sky]=np.clip(V[sky]*1.03,0,255)
f=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)/255
h,w=f.shape[:2];yy,xx=np.mgrid[0:h,0:w]
hl=np.clip(f-0.8,0,1);hl=cv2.GaussianBlur(hl,(0,0),10);f=np.clip(f+hl*np.array([1,.6,.4])*0.4,0,1)
v=1-0.3*(((xx-w*.4)/w)**2+((yy-h*.45)/h)**2)*2;f*=np.clip(v,0.75,1)[...,None]
f+=np.random.normal(0,0.022,(h,w,1))
out=(np.clip(f,0,1)*255).astype(np.uint8)
Image.fromarray(out).save('src/t2_bg.jpg',quality=94)
