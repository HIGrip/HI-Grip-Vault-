from PIL import Image, ImageOps
import sys
S='G:/Gedeelde drives/HÏ GRIP WORKSPACE/Content - HÏ Grip/Sporten/'
J={ # name:(path,x0,y0,w,ratio h/w)
 'a':('RUGBY/RC EEMLAND/IMG_2249.JPG',0,1050,4000,1100/1080),
 'b':('RUGBY/RC EEMLAND/IMG_2199.JPG',0,1000,4000,1.25),
 'c':('VOETBAL/IMG_3756.JPG',0,1000,4000,1.25),
 'd':('TENNIS/Zwart 2.0/IMG_1442.JPG',0,500,4000,1.25),
 'e':('RUGBY/RC EEMLAND/IMG_2402.JPG',0,700,4000,1.25),
 'f':('RUGBY/RC EEMLAND/IMG_2312.JPG',0,800,4000,1.25),
}
for k,(p,x,y,w,r) in J.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]: continue
    im=ImageOps.exif_transpose(Image.open(S+p)).convert('RGB')
    im=im.crop((x,y,x+w,y+int(w*r))).resize((2160,int(2160*r)),Image.LANCZOS)
    im.save(f'n/{k}_raw.jpg',quality=93); print(k,im.size)
