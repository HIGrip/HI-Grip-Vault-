exec(open('prep.py',encoding='utf-8').read().split('# 1 GRIP')[0])
G='G:/Gedeelde drives/HÏ GRIP WORKSPACE/Content - HÏ Grip/Sporten/'
im=Image.open(R+'VOETBAL/IMG_1990.JPG').convert('RGB').crop((500,0,3700,4000)).resize((1080,1350),Image.LANCZOS)
bw(im,1.6).save(O+'s1.jpg',quality=92)
im=ImageOps.exif_transpose(Image.open(G+'RUGBY/RC EEMLAND/IMG_2365.JPG')).convert('RGB').crop((0,600,4000,5600)).resize((1080,1350),Image.LANCZOS)
im=ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(1.2)).enhance(0.85); im.save(O+'s2.jpg',quality=92)
im=Image.open(G+'RUGBY/RC EEMLAND/IMG_2391.JPG').convert('RGB').crop((1200,0,6000,4000)).resize((1080,900),Image.LANCZOS)
bw(im,1.5).save(O+'s3.jpg',quality=92)
