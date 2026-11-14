# Angel Falls (sketchfab-terrain-angel-falls)

Angel Falls (Kerepakupai Merú) on the wall of Auyán-tepui, Venezuela, as real terrain: a 2.4 by 2.0 km window of CMPLab's Sketchfab model of the ALOS AW3D30 surface draped with satellite imagery, seen from the east. The white streak down the wall is the falls in the imagery. The listed 979 m is the total drop surveyed in 1949, an 807 m free plunge and the cascades below it. The model is at true scale with no vertical exaggeration, its scale recovered by matching its heights to public elevation tiles. A 30 m elevation grid softens the sheer wall, and the imagery, shot from above, smears on the steepest rock. CMPLab built it in QGIS with Qgis2threejs from the ALOS Global Digital Surface Model (AW3D30, JAXA) and satellite imagery from Esri's ArcGIS World Imagery.

## Source

- "Salto Ángel, Bolívar, Venezuela" by CMPLab (secad), https://sketchfab.com/3d-models/35335ce7bb8f40b1b8ec5bc2b83989f2, CC BY 4.0. Modified: cropped to a 2,400 by 2,000 m window, resampled, rescaled to true size and given side walls.
- CMPLab built it in QGIS with Qgis2threejs from the ALOS Global Digital Surface Model (AW3D30, JAXA) and satellite imagery from Esri's ArcGIS World Imagery.

## Scale

The upload does not state its scale or vertical exaggeration. Fitting its heights to Mapzen terrarium tiles gives 42.269 m per model unit (correlation 0.9922, median height difference 11.6 m), centred at 5.96584, -62.52943. The model is rebuilt in metres with heights unexaggerated.

Built by `scripts/build_sketchfab_terrain.py`.
