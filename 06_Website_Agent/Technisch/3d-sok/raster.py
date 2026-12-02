# Rasteriseer het model in UV-ruimte: per texel de 3D-positie en normaal (bouwtekening voor de nieuwe textuur).
import numpy as np, cv2, sys
R = int(sys.argv[1]) if len(sys.argv) > 1 else 4096
d = 'gen/m'
P = np.fromfile(d+'_pos.bin', np.float32).reshape(-1,3); N = np.fromfile(d+'_nrm.bin', np.float32).reshape(-1,3)
UV = np.fromfile(d+'_uv.bin', np.float32).reshape(-1,2); I = np.fromfile(d+'_idx.bin', np.uint32).reshape(-1,3)
# glTF: v=0 bovenaan de afbeelding
px = np.stack([UV[:,0]*R, UV[:,1]*R], 1)
idmap = np.zeros((R,R,3), np.uint8)
for t,(a,b,c) in enumerate(I):
    tid = t+1; col = (tid & 255, (tid>>8)&255, (tid>>16)&255)
    cv2.fillConvexPoly(idmap, np.round(px[[a,b,c]]*16).astype(np.int32), col, lineType=cv2.LINE_8, shift=4)
tid = idmap[...,0].astype(np.int64) | (idmap[...,1].astype(np.int64)<<8) | (idmap[...,2].astype(np.int64)<<16)
ys, xs = np.nonzero(tid); t = tid[ys,xs]-1
A,B,C = I[t,0],I[t,1],I[t,2]
q = np.stack([xs+.5, ys+.5],1)
a,b,c = px[A],px[B],px[C]
v0=b-a; v1=c-a; v2=q-a
d00=(v0*v0).sum(1); d01=(v0*v1).sum(1); d11=(v1*v1).sum(1); d20=(v2*v0).sum(1); d21=(v2*v1).sum(1)
den=d00*d11-d01*d01; den[den==0]=1e-12
w1=(d11*d20-d01*d21)/den; w2=(d00*d21-d01*d20)/den; w0=1-w1-w2
w=np.clip(np.stack([w0,w1,w2],1),0,1); w/=w.sum(1,keepdims=True)
pos = P[A]*w[:,:1]+P[B]*w[:,1:2]+P[C]*w[:,2:]
nrm = N[A]*w[:,:1]+N[B]*w[:,1:2]+N[C]*w[:,2:]; nrm/=np.linalg.norm(nrm,axis=1,keepdims=True)+1e-9
np.savez_compressed('gen/texels.npz', ys=ys.astype(np.int16), xs=xs.astype(np.int16), pos=pos.astype(np.float32), nrm=nrm.astype(np.float32), R=R)
print('texels', len(ys), 'coverage %.1f%%'%(100*len(ys)/R/R))
