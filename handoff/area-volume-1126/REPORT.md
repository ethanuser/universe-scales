# Area and Volume continuation, 2026-11-26

Rewrote the 13 Area and 14 Volume drafts that were still short except for the unresolved Everest
envelope. The 47 Area and 57 Volume observations retain the same IDs, names, and numeric values.
Only Area and Volume exports were rebuilt. The pool and Great Pyramid values are now labeled
derived; the pool depth is an example, not a current Olympic venue rule. NYC's 784 km2 is the
rounded 2010 Census land figure (302.64 mi2), not the 2020 figure. Source replacements also cover
ISO 216, ITF, FIBA, NASA Moon and Earth values, Petrie's original casing survey, EIA capacity
context, and the Davis and Lineweaver particle-horizon distinction.

## Models and images

- [Golf ball](../../content/visualizations/models/sources/innerscene-golf-ball.md): unchanged CC0
  source mesh, 9,408 triangles. Scale check uses the dimensions of the actual GLB.
- [Mediterranean Sea](../../content/visualizations/models/sources/noaa-mediterranean-volume.md):
  35,020 triangles from connected ETOPO1 depths, 4,762 m maximum sampled depth before scaling.
  The closed shell integrates to 3.8271 million km3 versus the published 3.708 million km3.
  No vertical exaggeration. The earlier Marine Regions polygon option uses NC-SA terms and was
  dropped. The Natural Earth named polygons also left artificial breaks, so neither is shipped.
- The two chart images are single-view renders of their GLBs, from `preview_glb.cjs --views 1`
  (Mediterranean: `--pitch 89`). JPEG conversion at maximum 1200 px and thumbnails at maximum 300 px.
- The Mount St. Helens Volume image depicts the modified North Fork Toutle valley, not a photograph
  of the slide in motion. [Adam Mosbrucker, USGS, November 27, 2012, public domain](https://www.usgs.gov/media/images/north-fork-toutle-river-sediment-retention-struct-mount-st-helens).
  The 1952 terrain release is not itself a thickness grid for the 1980 deposit; no new deposit
  mesh is asserted. For further work, the [USGS deposit report](https://pubs.usgs.gov/of/1996/0677/)
  has mapped units, but coverage and thickness reconstruction should be treated separately.
- Dinkinesh: the reduced [TEMPEST STL](https://github.com/duncanLyster/TEMPEST/blob/7df4c88063ebe811cbdd25b97c19f85559607459/data/shape_models/dinkinesh.stl)
  is a useful source lead. The toolkit is MIT; no separate CC BY/CC0 declaration for the upstream
  derived shape was established. No model was registered. Everest remains undefined as a volume.

## Verification

- Node tests: 287 passed. Python tests: 189 run, one existing skip.
- `verify_dataset --skip-determinism`, registry verification (285 GLBs), status, and version hashes pass.
- `model_lab.cjs spatial-models` loaded, rotated and verified both models at desktop and phone
  widths, with m3 and km3 rulers respectively and no page or asset errors. The mesh test verifies
  triangle winding, connected topology and calibrated volume independently of the browser.
