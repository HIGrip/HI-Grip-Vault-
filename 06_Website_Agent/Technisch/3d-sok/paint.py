# Tekent de complete sok-textuur opnieuw (volledig gegenereerd), op 3D-plekken gemeten uit de scan.
import numpy as np, cv2, sys
from PIL import Image, ImageDraw, ImageFont
z = np.load('gen/texels.npz'); ys, xs, P, N, R = z['ys'], z['xs'], z['pos'], z['nrm'], int(z['R'])
x, y, zz = P[:,0], P[:,1], P[:,2]; ny = N[:,1]
LEG = np.array([0.0605, 0.0, 0.0005])                    # as van het been (x,z)
ang = np.degrees(np.arctan2(x-LEG[0], zz-LEG[2]))        # hoek rond het been
col = np.full(len(y), 238.0, np.float32)                 # stof: schoon wit

# --- 1. ribbels op het been (verticaal), manchet bovenaan zonder ribbels
legm = (y > 0.115)
rib = 0.5 + 0.5*np.cos(np.radians(ang)*64)               # 64 ribbels rondom
fade = np.clip((y-0.115)/0.02, 0, 1) * np.clip((0.268-y)/0.006, 0, 1)
col -= legm * fade * rib**3 * 9.0
cuff = (y > 0.268)
col[cuff] = 241 - 3*(0.5+0.5*np.cos(np.radians(ang[cuff])*90))**4

# --- 2. ademende mesh-zone op de wreef (fijn gaasje)
ex = 0.0; front = np.abs(((ang + 90 + 180) % 360) - 180) < 38
mesh = front & (y > 0.085) & (y < 0.15) & (x < LEG[0])
g = (np.sin(x*2600)*np.sin(y*2600) > 0.55)
col[mesh] -= 10 + 10*g[mesh]

# --- 3. gripzone: zool + hielkom, patroon van zwarte driehoeken met witte lijnen
sole = (ny < -0.30) & (y < 0.062)
heel = (x > 0.055) & (y < 0.105) & (np.abs(((ang - 90 + 180) % 360) - 180) < 75) & (ny < 0.6)
heel &= (y < 0.105 - 0.03*np.clip(np.abs(((ang-90+180)%360)-180)/75, 0, 1))
grip = sole | heel
# 2D-coördinaten: zool vlak (x,z); hiel gewikkeld (boog, hoogte)
u = np.where(heel & ~sole, np.radians(ang)*0.07, zz)
v = np.where(heel & ~sole, -y, x)
s = 0.0078                                               # zijde driehoek (7,8 mm)
h = s*np.sqrt(3)/2
# gelijkzijdig driehoeksrooster: voor elk punt -> afstand tot rand van zijn driehoek
a = u/s; b = v/h
rowi = np.floor(b); fb = b-rowi
shift = (rowi % 2)*0.5
fa = a - shift; coli = np.floor(fa); fx = fa-coli
up = fb < 1 - 2*np.abs(fx-0.5)                           # omhoog- of omlaagwijzende driehoek
# afstand tot driehoekrand (in eenheden van h)
d_up = np.minimum(fb, (1-fb) - 2*np.abs(fx-0.5))
d_dn = np.minimum(1-fb, fb - (1-2*np.abs(fx-0.5)))
dist = np.where(up, d_up, np.abs(d_dn)) * h              # meters tot rand
line = 0.0011                                            # witte lijn 2,2 mm
aa = 0.00018
inkg = np.clip((dist - line)/aa + 0.5, 0, 1)
# zachte, nette rand van de gripzone: alleen hele driehoeken, geen halve snippers
edge_ok = np.ones_like(inkg)
col = np.where(grip, col*(1-inkg) + 20*inkg, col)

# --- 4. decals: embleem op been en wreef, tekst bovenaan, R op teen
emb = np.array(Image.open('gen/emblem.png').convert('LA'))
emb_a = ((255-emb[...,0]).astype(np.float32)/255) * (emb[...,1].astype(np.float32)/255)
def decal(img_a, center_ang, center_y, width, radial_from, normal_dot=0.25, max_depth=0.03):
    # cilindrische projectie rond een as door radial_from (x,z), verticaal
    cx, cz = radial_from
    a = np.degrees(np.arctan2(x-cx, zz-cz))
    r = np.hypot(x-cx, zz-cz)
    da = ((a - center_ang + 180) % 360) - 180
    arc = np.radians(da) * np.median(r[(np.abs(da)<10)&(np.abs(y-center_y)<0.01)]) if np.any((np.abs(da)<10)&(np.abs(y-center_y)<0.01)) else np.radians(da)*0.05
    hgt = width * img_a.shape[0] / img_a.shape[1]
    U = arc/width + 0.5; V = (center_y + hgt/2 - y)/hgt
    m = (U>0)&(U<1)&(V>0)&(V<1)&(np.abs(da)<90)
    out = np.zeros(len(y), np.float32)
    iy = np.clip((V[m]*img_a.shape[0]).astype(int),0,img_a.shape[0]-1); ix = np.clip((U[m]*img_a.shape[1]).astype(int),0,img_a.shape[1]-1)
    out[m] = img_a[iy, ix]
    return out
def planar(img_a, C, nrm0, up0, width):
    C=np.array(C); n0=np.array(nrm0,float); n0/=np.linalg.norm(n0); up0=np.array(up0,float); up0-=n0*np.dot(up0,n0); up0/=np.linalg.norm(up0)
    rt=np.cross(up0,n0)
    d=P-C; U=d@rt/width+0.5; hgt=width*img_a.shape[0]/img_a.shape[1]; V=0.5-(d@up0)/hgt
    m=(U>0)&(U<1)&(V>0)&(V<1)&(np.abs(d@n0)<0.025)&(N@n0>0.2)
    out=np.zeros(len(y),np.float32)
    iy=np.clip((V[m]*img_a.shape[0]).astype(int),0,img_a.shape[0]-1); ix=np.clip((U[m]*img_a.shape[1]).astype(int),0,img_a.shape[1]-1)
    out[m]=img_a[iy,ix]; return out
leg_logo = decal(emb_a, 62, 0.192, 0.042, (LEG[0], LEG[2]))
# wreef-embleem: positie uit de scan (voor, y 0.04-0.09), recht op de wreef
foot_mask = (x < -0.017) & (x > -0.095) & (y > 0.04) & (y < 0.095) & (ny > 0.2) & front
fc = P[foot_mask].mean(0); fn = N[foot_mask].mean(0)
foot_logo = planar(emb_a, fc, fn, (1, 0.6, 0), 0.032)
# tekst "HÏ GRIP" rond de manchet
font = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', 220)
txt = 'HÏ GRIP'; bb = font.getbbox(txt)
timg = Image.new('L', (bb[2]-bb[0]+40, bb[3]-bb[1]+40), 0); ImageDraw.Draw(timg).text((20-bb[0], 20-bb[1]), txt, font=font, fill=255)
t_a = np.array(timg).astype(np.float32)/255
text = decal(t_a, 70, 0.281, 0.068, (LEG[0], LEG[2]))
rimg = Image.new('L', (200, 240), 0); ImageDraw.Draw(rimg).text((30, -20), 'R', font=ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', 230), fill=255)
toe_m = (x < -0.095) & (y > 0.015) & (y < 0.06) & front
tc = P[toe_m].mean(0) if toe_m.any() else np.array([-0.105,0.035,0]); tn = N[toe_m].mean(0) if toe_m.any() else np.array([-1,0.3,0])
rmark = planar(np.array(rimg).astype(np.float32)/255, tc, tn, (0,1,0), 0.008)
for dec in (leg_logo, foot_logo, text, rmark):
    col = col*(1-dec) + 20*dec

# --- 5. naar afbeelding, gaten (buiten UV-eilanden) opvullen met dichtstbijzijnde kleur
img = np.zeros((R,R), np.float32); cov = np.zeros((R,R), np.uint8)
img[ys,xs] = col; cov[ys,xs] = 1
dist, lab = cv2.distanceTransformWithLabels(1-cov, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
pys, pxs = np.nonzero(cov); lut = np.zeros(lab.max()+1, np.int64)
lut[lab[pys,pxs]] = pys*R+pxs
img = img.reshape(-1)[lut[lab]].reshape(R,R)
cv2.imwrite(sys.argv[1], np.clip(img,0,255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 94])
print('grip texels', int(grip.sum()), 'foot logo at', fc.round(3), 'toe R at', np.round(tc,3))
