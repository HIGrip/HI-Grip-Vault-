import cv2,numpy as np
from PIL import Image,ImageOps
G='G:/Gedeelde drives/HÏ GRIP WORKSPACE/Content - HÏ Grip/Sporten/RUGBY/RC EEMLAND/IMG_2357.JPG'
im=np.array(ImageOps.exif_transpose(Image.open(G)).convert('RGB'))
im=im[0:5000,0:4000]  # 4:5
im=cv2.resize(im,(1080,1350),interpolation=cv2.INTER_AREA)
# grade: cooler shadows, deeper sky, crushed blacks
f=im.astype(np.float32)/255
f=np.clip((f-0.04)/0.96,0,1)**1.15
lum=f.mean(2,keepdims=True)
f=f*np.array([0.92,0.98,1.06])*(1-lum*0.15)+lum*0.15*np.array([1.05,1.0,0.95])
f=np.clip(f,0,1)
# vignette
h,w=f.shape[:2];yy,xx=np.mgrid[0:h,0:w];v=1-0.45*(((xx-w*.4)/w)**2+((yy-h*.45)/h)**2)*2
f*=np.clip(v,0,1)[...,None]
# grain
f+=np.random.normal(0,0.025,f.shape)
out=(np.clip(f,0,1)*255).astype(np.uint8)
Image.fromarray(out).save('src/a_bg.jpg',quality=93)
# mask player via grabcut on original resized
m=np.zeros((h,w),np.uint8)
rect=(int(.2*w),int(.13*h),int(.33*w),int(.6*h))
bg=np.zeros((1,65),np.float64);fg=np.zeros((1,65),np.float64)
cv2.grabCut(cv2.cvtColor(im,cv2.COLOR_RGB2BGR),m,rect,bg,fg,8,cv2.GC_INIT_WITH_RECT)
mask=np.where((m==1)|(m==3),255,0).astype(np.uint8)
mask=cv2.GaussianBlur(mask,(3,3),0)
rgba=np.dstack([out,mask]);Image.fromarray(rgba).save('src/a_fg.png')
print(rect)
