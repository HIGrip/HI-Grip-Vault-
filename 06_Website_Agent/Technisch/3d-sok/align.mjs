// Zet de sok rechtop zoals op een productfoto: as van het been verticaal, sok op de grond.
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS, KHRDracoMeshCompression } from '@gltf-transform/extensions';
import { transformMesh } from '@gltf-transform/functions';
import draco3d from 'draco3dgltf';
const [,, input, output, tiltDeg = '0', hsJson = '{}'] = process.argv;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({
  'draco3d.decoder': await draco3d.createDecoderModule(), 'draco3d.encoder': await draco3d.createEncoderModule() });
const doc = await io.read(input);
const mesh = doc.getRoot().listMeshes()[0], prim = mesh.listPrimitives()[0], P = prim.getAttribute('POSITION');
const v = [0,0,0]; let ymax = -1e9; for (let i=0;i<P.getCount();i++){ P.getElement(i,v); if(v[1]>ymax) ymax=v[1]; }
const cent = (a,b) => { let s=[0,0,0],n=0; for (let i=0;i<P.getCount();i++){ P.getElement(i,v); if(v[1]>a*ymax&&v[1]<b*ymax){s[0]+=v[0];s[1]+=v[1];s[2]+=v[2];n++;} } return s.map(x=>x/n); };
const T = cent(0.86, 0.96), M = cent(0.58, 0.68);
let ax = [T[0]-M[0], T[1]-M[1], T[2]-M[2]]; const L = Math.hypot(...ax); ax = ax.map(x=>x/L);
// rotatie die 'ax' op +y zet (Rodrigues), daarna extra kanteling om de as loodrecht op de voetrichting
const rotTo = (a, b) => { const c=[a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]; const s=Math.hypot(...c), d=a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
  if (s < 1e-9) return [1,0,0,0,1,0,0,0,1]; const k=c.map(x=>x/s), K=[0,-k[2],k[1], k[2],0,-k[0], -k[1],k[0],0];
  const KK=[]; for(let r=0;r<3;r++)for(let q=0;q<3;q++){let x=0;for(let m=0;m<3;m++)x+=K[3*r+m]*K[3*m+q];KK.push(x);}
  return [0,1,2,3,4,5,6,7,8].map(i=>(i%4===0?1:0)+s*K[i]+(1-d)*KK[i]); };
let R = rotTo(ax, [0,1,0]);
const mul = (A,B)=>{const C=[];for(let r=0;r<3;r++)for(let q=0;q<3;q++){let x=0;for(let m=0;m<3;m++)x+=A[3*r+m]*B[3*m+q];C.push(x);}return C;};
const ap = (R,p)=>[R[0]*p[0]+R[1]*p[1]+R[2]*p[2], R[3]*p[0]+R[4]*p[1]+R[5]*p[2], R[6]*p[0]+R[7]*p[1]+R[8]*p[2]];
// voetrichting (teen) na rotatie: punt met laagste y-gemiddelde ver van as -> gebruik centroid onderste 15%
{ let s=[0,0,0],n=0; for(let i=0;i<P.getCount();i++){P.getElement(i,v); if(v[1]<0.15*ymax){const q=ap(R,v); s[0]+=q[0]; s[2]+=q[2]; n++;}}
  const fx=s[0]/n, fz=s[2]/n, fl=Math.hypot(fx,fz)||1; const side=[-fz/fl,0,fx/fl]; // as loodrecht op voet, horizontaal
  const t=Number(tiltDeg)*Math.PI/180, c=Math.cos(t), sn=Math.sin(t), [x,y,z]=side;
  const Rt=[c+x*x*(1-c), x*y*(1-c)-z*sn, x*z*(1-c)+y*sn, y*x*(1-c)+z*sn, c+y*y*(1-c), y*z*(1-c)-x*sn, z*x*(1-c)-y*sn, z*y*(1-c)+x*sn, c+z*z*(1-c)];
  R = mul(Rt, R); }
// nieuwe bbox -> centreren op x/z, onderkant op y=0
let mn=[1e9,1e9,1e9], mx=[-1e9,-1e9,-1e9];
for(let i=0;i<P.getCount();i++){P.getElement(i,v); const q=ap(R,v); for(let k=0;k<3;k++){mn[k]=Math.min(mn[k],q[k]); mx[k]=Math.max(mx[k],q[k]);}}
const off=[-(mn[0]+mx[0])/2, -mn[1], -(mn[2]+mx[2])/2];
const M4=[R[0],R[3],R[6],0, R[1],R[4],R[7],0, R[2],R[5],R[8],0, off[0],off[1],off[2],1]; // column-major
transformMesh(mesh, M4);
doc.createExtension(KHRDracoMeshCompression).setRequired(true).setEncoderOptions({ method: KHRDracoMeshCompression.EncoderMethod.EDGEBREAKER });
await io.write(output, doc);
const hs = JSON.parse(hsJson), out = {};
for (const [k,h] of Object.entries(hs)) { const p=ap(R,h.p).map((x,i)=>x+off[i]); const n=ap(R,h.n);
  out[k]={p:p.map(x=>x.toFixed(4)+'m').join(' '), n:n.map(x=>x.toFixed(3)+'m').join(' ')}; }
console.log(JSON.stringify({axisTiltDeg:(Math.acos(ax[1])*180/Math.PI).toFixed(1), size:[mx[0]-mn[0],mx[1]-mn[1],mx[2]-mn[2]].map(x=>x.toFixed(3)), hs:out}));
