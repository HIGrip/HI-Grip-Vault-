from PIL import Image, ImageFilter, ImageEnhance, ImageOps, ImageDraw
import numpy as np
R='C:/Users/lars/HiGripMedia/Content - HÏ Grip/Sporten/'
O='C:/tmp/hg/src/'
def bw(im,c=1.5):
    g=ImageOps.grayscale(im); g=ImageEnhance.Contrast(g).enhance(c); return g.convert('RGB')
def zoomblur(im,cx,cy,n=14,s=0.10):
    w,h=im.size; acc=np.zeros((h,w,3),float)
    for i in range(n):
        k=1+s*i/n; W,H=int(w*k),int(h*k); z=im.resize((W,H),Image.BILINEAR)
        l=int(cx*W-cx*w); t=int(cy*H-cy*h); acc+=np.asarray(z.crop((l,t,l+w,t+h)),float)
    return Image.fromarray((acc/n).astype('uint8'))
def sharp_mask(size,box,feather=120):
    m=Image.new('L',size,0); ImageDraw.Draw(m).ellipse(box,fill=255); return m.filter(ImageFilter.GaussianBlur(feather))
# 1 GRIP
im=Image.open(R+'VOETBAL/IMG_1483.JPG').convert('RGB').crop((1500,0,4700,4000)).resize((1080,1350),Image.LANCZOS)
im=bw(im,1.6); im=ImageEnhance.Brightness(im).enhance(0.85)
bl=zoomblur(im,0.55,0.45)
im=Image.composite(im,bl,sharp_mask(im.size,(250,150,950,1050)))
im.save(O+'p1.jpg',quality=92)
# 2 tennis
im=Image.open(R+'TENNIS/Zwart 2.0/IMG_1409.JPG').convert('RGB').crop((1400,0,4600,4000)).resize((1080,1350),Image.LANCZOS)
im=ImageEnhance.Contrast(im).enhance(1.2); im.save(O+'p2.jpg',quality=92)
# 3 kick
im=Image.open(R+'VOETBAL/IMG_1974.JPG').convert('RGB').crop((300,0,5100,4000)).resize((1080,900),Image.LANCZOS)
bw(im,1.7).save(O+'p3.jpg',quality=92)
# 4 tunnel
Image.open(R+'RUGBY/HG2_I05_rugby_tunnel_silhouet_ready.png').convert('RGB').save(O+'p4.jpg',quality=92)
# 5 top-down
im=Image.open(R+'VOETBAL/IMG_1493.JPG').convert('RGB').crop((1000,0,4200,4000)).resize((1080,1350),Image.LANCZOS)
bw(im,1.5).save(O+'p5.jpg',quality=92)
