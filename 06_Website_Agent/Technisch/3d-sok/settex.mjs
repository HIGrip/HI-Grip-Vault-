import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS, KHRDracoMeshCompression } from '@gltf-transform/extensions';
import draco3d from 'draco3dgltf'; import fs from 'fs';
const [,, input, tex, output] = process.argv;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'draco3d.decoder': await draco3d.createDecoderModule(),'draco3d.encoder': await draco3d.createEncoderModule()});
const doc = await io.read(input);
const t = doc.getRoot().listTextures()[0]; t.setImage(new Uint8Array(fs.readFileSync(tex))).setMimeType('image/jpeg');
for (const m of doc.getRoot().listMaterials()) { m.setRoughnessFactor(0.9); m.setMetallicFactor(0); }
doc.createExtension(KHRDracoMeshCompression).setRequired(true).setEncoderOptions({ method: KHRDracoMeshCompression.EncoderMethod.EDGEBREAKER });
await io.write(output, doc);
