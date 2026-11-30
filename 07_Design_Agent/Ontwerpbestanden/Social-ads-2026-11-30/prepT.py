import cv2,numpy as np
from PIL import Image,ImageOps
G='G:/Gedeelde drives/HÏ GRIP WORKSPACE/Content - HÏ Grip/Sporten/TENNIS/Wit 2.0/IMG_4250.JPG'
im=np.array(ImageOps.exif_transpose(Image.open(G)).convert('RGB'))
print(im.shape)
im=im[0:5000,0:4000]
im=cv2.resize(im,(1080,1350),interpolation=cv2.INTER_AREA)
f=im.astype(np.float32)/255
# S-curve contrast
f=np.clip(f,0,1); f=f*f*(3-2*f)*0.6+f*0.4
hsv=cv2.cvtColor((f*255).astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32)
hsv[...,1]=np.clip(hsv[...,1]*1.18,0,255)
f=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)/255
# deepen sky top
h,w=f.shape[:2];yy,xx=np.mgrid[0:h,0:w]
f*= (0.78+0.22*np.clip(yy/(h*0.35),0,1))[...,None]
# halation on highlights
hl=np.clip(f-0.75,0,1);hl=cv2.GaussianBlur(hl,(0,0),12);f=np.clip(f+hl*np.array([0.9,0.5,0.3])*0.6,0,1)
# vignette + grain
v=1-0.55*(((xx-w*.45)/w)**2+((yy-h*.45)/h)**2)*2;f*=np.clip(v,0,1)[...,None]
f+=np.random.normal(0,0.03,(h,w,1))
out=(np.clip(f,0,1)*255).astype(np.uint8)
Image.fromarray(out).save('src/t_bg.jpg',quality=94)
Image.fromarray(im).save('src/t_raw.jpg',quality=90)
