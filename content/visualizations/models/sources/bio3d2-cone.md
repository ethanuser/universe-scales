# Human Cone Cell — original explanatory diagram

## Basis and calibration

- Domdei et al. measured the outer segments of foveolar cones in living eyes. The maxima in the ten dominant eyes averaged 35 µm and ranged from 31 to 40 µm. [Domdei et al. (2023)](https://ao.ukbonn.de/pdfs/Domdei%20et%20al._2023_OuterSegmentLength-ConeDesnity.pdf)
- [OpenStax, The Retina](https://openstax.org/books/introduction-behavioral-neuroscience/pages/6-2-the-retina): outer segment, connecting cilium, mitochondria-rich inner segment, nucleus and synaptic terminal.
- [Mustafi et al., Structure of Cone Photoreceptors (2009)](https://doi.org/10.1016/j.preteyeres.2009.05.003): cone outer-segment folds remain connected to the membrane; this differs from isolated rod discs.

The outer segment goes from Y = 30 to Y = 45 in the existing mesh. The viewer uses those 15 model units as the reference for the 35 µm measurement. The whole mesh extends 45 model units. The cell body, terminal, taper and membrane folds are illustrative.

## Reuse and build

Universe Scales contributors dedicated the original geometrical illustration to CC0. The model uses authored colors, counts and proportions. The explorer identifies it as a diagram.

Rebuild the mesh and entry with `./venv/bin/python scripts/build_bio3d2_cells.py --output /tmp/bio3d2/cells`. The entry uses `reference_size: 15`. Register the generated JSON and GLB with `scripts/register_model.py`.

Review limitations and integration: [bio3d2 report](../../../../handoff/bio3d2/REPORT.md). CPU previews verify geometry only; production WebGL, perspective and UI review remain pending.
