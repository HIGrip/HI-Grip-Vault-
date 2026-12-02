Conversie 3D-scan (OBJ + MTL + textuur) naar webklare GLB voor de 3D-sectie.
1. npx obj2gltf -i Sockhighres.obj -o raw.glb --binary
2. npm i @gltf-transform/core @gltf-transform/extensions @gltf-transform/functions meshoptimizer draco3dgltf sharp
3. node build.mjs raw.glb higrip-sok-2-0.glb 0.25 2048
   (0.25 = kwart van de vlakken, 2048 = textuurgrootte; draait het model rechtop, mm -> m, Draco)
Bij een nieuw model kloppen de hotspot-posities niet meer: opnieuw meten met model-viewer positionAndNormalFromPoint.
