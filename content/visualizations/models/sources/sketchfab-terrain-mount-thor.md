# Mount Thor Cliff (sketchfab-terrain-mount-thor)

Mount Thor in Auyuittuq National Park, Baffin Island, as real terrain: a 2.8 by 2.6 km window of CMPLab's Sketchfab model of the ALOS AW3D30 surface draped with satellite imagery, seen from the west, the side of its famous face. The listed 1,250 m is the climbing expedition's approximate height for the west face. The model is at true scale with no vertical exaggeration, its scale recovered by matching its heights to public elevation tiles. A 30 m elevation grid cannot hold the face's slight overhang, so it reads as a very steep slope, and the imagery, shot from above, smears down the wall. CMPLab built it in QGIS with Qgis2threejs from the ALOS Global Digital Surface Model (AW3D30, JAXA) and satellite imagery from Esri's ArcGIS World Imagery.

## Source

- "Monte Thor, Isla de Baffin, Canada" by CMPLab (secad), https://sketchfab.com/3d-models/8c007fe69c0c4187bbccbbe0daacc5be, CC BY 4.0. Modified: cropped to a 2,800 by 2,600 m window, resampled, rescaled to true size and given side walls.
- CMPLab built it in QGIS with Qgis2threejs from the ALOS Global Digital Surface Model (AW3D30, JAXA) and satellite imagery from Esri's ArcGIS World Imagery.

## Scale

The upload does not state its scale or vertical exaggeration. Fitting its heights to Mapzen terrarium tiles gives 85.96 m per model unit (correlation 0.9963, median height difference 14.9 m), centred at 66.53447, -65.31449. The model is rebuilt in metres with heights unexaggerated.

Built by `scripts/build_sketchfab_terrain.py`.

The [Absolute End expedition account](https://publications.americanalpineclub.org/articles/12200325300/North-America-Canada-Baffin-Island-Mt-Thor-Absolute-End) supplies the approximate height of the main west face. The terrain mesh uses the source elevations at their original scale.
