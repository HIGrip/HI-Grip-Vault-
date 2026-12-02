Conversie 3D-scan (OBJ + MTL + textuur) naar webklare GLB voor de 3D-sectie (stand 02-12-2026).
1. python textuur.py Sockhighres_1.jpg schoon/Sockhighres_1.jpg   (kopieer .obj en .mtl ook naar schoon/)
2. npx obj2gltf -i schoon/Sockhighres.obj -o raw.glb --binary
3. npm i @gltf-transform/core @gltf-transform/extensions @gltf-transform/functions meshoptimizer draco3dgltf sharp
4. CAP_MM=14 node build.mjs raw.glb higrip-sok-2-0.glb 0.5 4096
   0.5 = helft van de vlakken (135k), 4096 = textuur, CAP_MM = dichtgescande beenopening weghalen.
   Draait het model rechtop, mm -> m, Draco. Resultaat ~2,8 MB.
Bij een nieuw model kloppen de hotspot-posities niet meer: opnieuw meten met model-viewer positionAndNormalFromPoint.
