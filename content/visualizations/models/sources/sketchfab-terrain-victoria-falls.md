# Victoria Falls (sketchfab-terrain-victoria-falls)

Victoria Falls on the Zambezi, between Zambia and Zimbabwe, as real terrain: a 2.9 by 2.2 km window of CMPLab's Sketchfab model of the ALOS AW3D30 surface draped with satellite imagery, seen from the south. The white band is the spray of the falls along the listed 1,708 m lip, with the river above and the zigzag gorges it has cut below. At true scale, with no vertical exaggeration, the roughly 100 m drop is small beside the width, as it is in reality. The scale was recovered by matching the model's heights to public elevation tiles; a 30 m elevation grid rounds off the gorge walls. CMPLab built it in QGIS with Qgis2threejs from the ALOS Global Digital Surface Model (AW3D30, JAXA) and satellite imagery from Esri's ArcGIS World Imagery.

## Source

- "Cataratas Victoria, río Zambeze, Zambia/Zimbabue" by CMPLab (secad), https://sketchfab.com/3d-models/e735131ffef44d3596077ccbba54d46c, CC BY 4.0. Modified: cropped to a 2,900 by 2,200 m window, resampled, rescaled to true size and given side walls.
- CMPLab built it in QGIS with Qgis2threejs from the ALOS Global Digital Surface Model (AW3D30, JAXA) and satellite imagery from Esri's ArcGIS World Imagery.

## Scale

The upload does not state its scale or vertical exaggeration. Fitting its heights to Mapzen terrarium tiles gives 82.541 m per model unit (correlation 0.9843, median height difference 1.6 m), centred at -17.92379, 25.85515. The model is rebuilt in metres with heights unexaggerated.

Built by `scripts/build_sketchfab_terrain.py`.
