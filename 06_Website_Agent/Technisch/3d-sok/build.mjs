import { NodeIO } from '@gltf-transform/core';
import { KHRDracoMeshCompression, ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { weld, simplify, normals, center, textureCompress, prune, dedup, transformMesh } from '@gltf-transform/functions';
import { MeshoptSimplifier } from 'meshoptimizer';
import draco3d from 'draco3dgltf';
import sharp from 'sharp';
const [,, input, output, ratio='0.25', texSize='2048'] = process.argv;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({
  'draco3d.decoder': await draco3d.createDecoderModule(),
  'draco3d.encoder': await draco3d.createEncoderModule(),
});
const doc = await io.read(input);
const root = doc.getRoot();
// mm -> m, centered
const scene = root.listScenes()[0];
for (const node of root.listNodes()) { if (node.getMesh()) node.setScale([0.001,0.001,0.001]); node.setRotation([0,0,Math.SQRT1_2,Math.SQRT1_2]); }
await doc.transform(
  weld(),
  simplify({ simplifier: MeshoptSimplifier, ratio: Number(ratio), error: 0.0005 }),
  normals({ overwrite: true }),
  weld(),
  center({ pivot: 'below' }),
  dedup(), prune(),
  textureCompress({ encoder: sharp, targetFormat: 'jpeg', resize: [Number(texSize), Number(texSize)], quality: 88 }),
);

// Scanner heeft de beenopening dichtgemaakt: dop (bovenste mm's, normaal naar +x in scanruimte) verwijderen.
const CAP_MM = Number(process.env.CAP_MM || 0);
if (CAP_MM > 0) {
  for (const mesh of root.listMeshes()) for (const prim of mesh.listPrimitives()) {
    const pos = prim.getAttribute('POSITION'), idx = prim.getIndices();
    let xmax = -Infinity; const v=[0,0,0];
    for (let i=0;i<pos.getCount();i++){ pos.getElement(i,v); if(v[0]>xmax) xmax=v[0]; }
    const keep=[]; let removed=0; const a=[0,0,0],b=[0,0,0],c=[0,0,0];
    for (let t=0;t<idx.getCount();t+=3){
      const i0=idx.getScalar(t),i1=idx.getScalar(t+1),i2=idx.getScalar(t+2);
      pos.getElement(i0,a);pos.getElement(i1,b);pos.getElement(i2,c);
      const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2];
      const nx=uy*vz-uz*vy, ny=uz*vx-ux*vz, nz=ux*vy-uy*vx; const nl=Math.hypot(nx,ny,nz)||1;
      const top = a[0]>xmax-CAP_MM && b[0]>xmax-CAP_MM && c[0]>xmax-CAP_MM;
      if (top && Math.abs(nx/nl) > 0.55) { removed++; continue; }
      keep.push(i0,i1,i2);
    }
    idx.setArray(new Uint32Array(keep));
    console.log('cap removed', removed, 'xmax', xmax.toFixed(1));
  }
}

for (const node of root.listNodes()) { const mesh=node.getMesh(); if(!mesh) continue; transformMesh(mesh, node.getWorldMatrix()); node.setTranslation([0,0,0]).setRotation([0,0,0,1]).setScale([1,1,1]); }
for (const p of root.listNodes()) { if(!p.getMesh()) { p.setTranslation([0,0,0]).setRotation([0,0,0,1]).setScale([1,1,1]); } }
for (const m of root.listMaterials()) { m.setMetallicFactor(0); m.setRoughnessFactor(0.92); m.setDoubleSided(true); m.setName('HiGrip_Sock'); }
doc.createExtension(KHRDracoMeshCompression).setRequired(true).setEncoderOptions({ method: KHRDracoMeshCompression.EncoderMethod.EDGEBREAKER });
await io.write(output, doc);
const tris = root.listMeshes().reduce((a,m)=>a+m.listPrimitives().reduce((b,p)=>b+p.getIndices().getCount()/3,0),0);
console.log('triangles', tris);
