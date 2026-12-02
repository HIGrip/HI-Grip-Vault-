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
  textureCompress({ encoder: sharp, targetFormat: 'jpeg', resize: [Number(texSize), Number(texSize)], quality: 85 }),
);
for (const node of root.listNodes()) { const mesh=node.getMesh(); if(!mesh) continue; transformMesh(mesh, node.getWorldMatrix()); node.setTranslation([0,0,0]).setRotation([0,0,0,1]).setScale([1,1,1]); }
for (const p of root.listNodes()) { if(!p.getMesh()) { p.setTranslation([0,0,0]).setRotation([0,0,0,1]).setScale([1,1,1]); } }
for (const m of root.listMaterials()) { m.setMetallicFactor(0); m.setRoughnessFactor(0.92); m.setDoubleSided(true); m.setName('HiGrip_Sock'); }
doc.createExtension(KHRDracoMeshCompression).setRequired(true).setEncoderOptions({ method: KHRDracoMeshCompression.EncoderMethod.EDGEBREAKER });
await io.write(output, doc);
const tris = root.listMeshes().reduce((a,m)=>a+m.listPrimitives().reduce((b,p)=>b+p.getIndices().getCount()/3,0),0);
console.log('triangles', tris);
