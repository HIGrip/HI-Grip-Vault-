Conversie 3D-scan (OBJ + MTL + textuur) naar webklare GLB voor de 3D-sectie (stand 02-12-2026, "studio-look").
1. python studio.py Sockhighres_1.jpg schoon/Sockhighres_1.jpg   (kopieer .obj en .mtl ook naar schoon/)
   Stof egaal wit met subtiel breiwerk; zwarte print alleen rond een echt zwarte kern (scanschaduw wordt stof);
   vloeiende printranden; glansvlekjes in de grip dicht.
2. npx obj2gltf -i schoon/Sockhighres.obj -o raw.glb --binary
3. npm i @gltf-transform/core @gltf-transform/extensions @gltf-transform/functions meshoptimizer draco3dgltf sharp
4. SMOOTH=3 CAP_MM=14 node build.mjs raw.glb higrip-sok-2-0.glb 0.5 4096
   SMOOTH = Taubin-rondes tegen scanruis (meer = gladder maar ribbels weg), CAP_MM = dichtgescande beenopening weg.
   Resultaat ~1,7 MB. Viewer: tone-mapping commerce, environment neutral, exposure 0.92.
Grens: logo/tekst op het been blijft wat rafelig; de scan heeft die te laag in resolutie.
Bij een nieuw model kloppen de hotspot-posities niet meer: opnieuw meten met model-viewer positionAndNormalFromPoint.
