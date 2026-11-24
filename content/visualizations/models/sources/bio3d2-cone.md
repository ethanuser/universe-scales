# Human Cone Cell — original explanatory diagram

## Basis and calibration

- [Anderson and Fisher (1979), human photoreceptor fine structure](https://labs.mcdb.ucsb.edu/fisher/steven/pubs/Anderson%26Fisher-1979.pdf): 40–45 µm length for the outer segments of the central foveal cones in their human specimens. The catalog uses 45 µm as a representative long outer segment.
- [OpenStax, The Retina](https://openstax.org/books/introduction-behavioral-neuroscience/pages/6-2-the-retina): outer segment, connecting cilium, mitochondria-rich inner segment, nucleus and synaptic terminal.
- [Mustafi et al., Structure of Cone Photoreceptors (2009)](https://doi.org/10.1016/j.preteyeres.2009.05.003): cone outer-segment folds remain connected to the membrane; this differs from isolated rod discs.

The 15 model-unit span from Y=30 to Y=45 covers the gold outer segment. The Length value assigns 45 µm to that span at uniform scale. The illustration retains the tapered outer segment, sampled membrane folds, rear membrane, cilium and inner cell body. Fold count, regional proportions below the outer segment and internal geometry are illustrative.

## Reuse and build

Universe Scales contributors dedicated the original illustration to CC0. The colours, visible folds and geometry outside the calibrated span are illustrative. The explorer labels the measured feature “Human Cone Cell (outer segment)”.

Offline rebuild: `./venv/bin/python scripts/build_bio3d2_cells.py --output /tmp/bio3d2/cells`. The entry's `reference_size` is 15 model units. Register the generated JSON and GLB with `scripts/register_model.py`.

Review limitations and integration: [bio3d2 report](../../../../handoff/bio3d2/REPORT.md). CPU previews verify geometry only; production WebGL, perspective and UI review remain pending.
