# Area items drawn with existing models

`scripts/register_area_reuse.mjs` (and `proceduralModels.area` in `js/experiences/procedural-models.js`)
let the Area explorer show the Length model of the same object. No geometry is copied or changed: each
entry points at the same GLB and rescales it through `measure_fraction`. The Area slot is the side of
a square of the listed area, sqrt(A).

- **cross_section** (DNA helix, SARS-CoV-2 virion, Local Group, Virgo Supercluster; the proton, hydrogen
  atom and water molecule scenes): the listed area is the object's cross-section, pi D^2 / 4. The model's
  measured span is drawn at D = 2 sqrt(A / pi), so the disk it presents head-on has exactly the listed
  area. Spikes, spiral arms or outlying galaxies extend past that circle.
- **square** (grain of salt): a cube seen face-on with its face drawn at sqrt(A).
- **true_size** (red blood cell, sand grain, human skin): the listed value is a surface area wrapped
  around the object, so the object is drawn at its real size from the Length entry. Its outline is
  smaller than the area square.

Licenses and credits are those of the source models (see each source entry and its own files).
