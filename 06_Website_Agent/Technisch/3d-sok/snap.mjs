import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import draco3d from 'draco3dgltf';
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'draco3d.decoder': await draco3d.createDecoderModule()});
const doc = await io.read(process.argv[2]);
const prim = doc.getRoot().listMeshes()[0].listPrimitives()[0];
const P = prim.getAttribute('POSITION'), N = prim.getAttribute('NORMAL');
const pts = JSON.parse(process.argv[3]); const out = {};
const v=[0,0,0], n=[0,0,0];
for (const [k, p] of Object.entries(pts)) {
  let best=-1, bd=1e9;
  for (let i=0;i<P.getCount();i++){ P.getElement(i,v); const d=(v[0]-p[0])**2+(v[1]-p[1])**2+(v[2]-p[2])**2; if(d<bd){bd=d;best=i;} }
  P.getElement(best,v); N.getElement(best,n);
  const q=[v[0]+n[0]*0.0015, v[1]+n[1]*0.0015, v[2]+n[2]*0.0015];
  out[k]={p:q.map(x=>x.toFixed(4)+'m').join(' '), n:n.map(x=>x.toFixed(3)+'m').join(' '), moved_mm:(Math.sqrt(bd)*1000).toFixed(1)};
}
console.log(JSON.stringify(out));
