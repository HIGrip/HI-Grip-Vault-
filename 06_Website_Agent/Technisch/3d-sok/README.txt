Conversie 3D-scan (OBJ + MTL + textuur) naar webklare GLB voor de 3D-sectie (stand 02-12-2026, "glad + productfoto-houding").
1. python studio.py Sockhighres_1.jpg schoon/Sockhighres_1.jpg   (kopieer .obj en .mtl ook naar schoon/)
   Stof egaal wit (geen breistructuur), zwarte print alleen rond een echt zwarte kern, vloeiende printranden.
2. npx obj2gltf -i schoon/Sockhighres.obj -o raw.glb --binary
3. npm i @gltf-transform/core @gltf-transform/extensions @gltf-transform/functions meshoptimizer draco3dgltf sharp
4. SMOOTH=60 CAP_MM=14 node build.mjs raw.glb glad.glb 0.5 4096
   SMOOTH = Taubin-rondes (60 = helemaal glad, sok krimpt niet), CAP_MM = dichtgescande beenopening weg.
5. node align.mjs glad.glb higrip-sok-2-0.glb 5 '<hotspots-json>'
   Zet de as van het been verticaal (scan stond 20,6 graden scheef), 5 graden naar voren zoals op de productfoto,
   sok op de grond. Draait de hotspot-posities mee en print ze. (snap.mjs: hotspots op dichtstbijzijnde oppervlak.)
Resultaat ~1,1 MB. Viewer: tone-mapping commerce, environment neutral, exposure 0.92, startbeeld 242deg 82deg (zijaanzicht, teen rechts).

Stand 02-12-2026 avond: volledig gegenereerde textuur (scan alleen als maat/plek-referentie).
6. node dump.mjs higrip-sok-2-0.glb gen/m      (mesh + UV's naar binaire bestanden)
7. python raster.py 4096                        (per textuurpixel de 3D-plek en normaal)
8. python paint.py tex.jpg                       (tekent stof, ribbels, mesh-zone, driehoekengrip, embleem been + wreef,
   "HÏ GRIP" bovenaan, R op de teen; embleem: Drive > LOGO SYSTEM > ALLEEN EMBLEEM > EMBLEEM (WITTE ACHTERGROND).png)
9. node settex.mjs higrip-sok-2-0.glb tex.jpg uit.glb
