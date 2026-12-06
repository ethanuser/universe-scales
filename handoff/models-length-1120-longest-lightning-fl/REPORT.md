# Length model review

## Longest Lightning Flash

Added `goes16-2017-megaflash`, a curved Earth map of the October 22, 2017
GOES-16 optical footprint. The amber great-circle arc measures 829 km.
The cyan dots are 1,237 occupied cells digitized from the published GLM
figure. The reported distance is the maximum horizontal separation of
detection-group centroids. The plaque and model note explain the measurement.
The GLB is 227,504 bytes and shows no inferred channel altitudes.
[WMO certification](https://public.wmo.int/news/media-centre/wmo-certifies-megaflash-lightning-record-usa)
[Peterson et al. 2025](https://doi.org/10.1175/BAMS-D-25-0037.1)
[Digitization, input hashes and calibration](../../content/visualizations/models/sources/goes16-2017-megaflash.md)

## Baryon Acoustic Oscillation Scale

Added `planck-bao-sound-horizon`, a 49,504-byte diagram of one octant of an
idealized acoustic wavefront. Its marked radius is the 147.09 Mpc comoving
sound horizon inferred from Planck data. The plaque explains the statistical
excess of galaxy pairs near this separation. The previously unregistered
BOSS slice contained too few galaxy pairs to demonstrate the effect.
[Planck 2018 results VI, Table 2](https://doi.org/10.1051/0004-6361/201833910)
[Eisenstein et al. 2005](https://arxiv.org/abs/astro-ph/0501171)
[Model derivation](../../content/visualizations/models/sources/planck-bao-sound-horizon.md)

## Magellanic Stream

Kept the photo. The radio survey constrains directions and line-of-sight
velocities, and recent absorption work places lower distance bounds on just
two regions. The stellar counterpart provides distances to 13 stars over
part of the stream. Applying them across the hydrogen structure would
assign unmeasured depths. The research simulations represent competing
distance scenarios. The plaque now explains that roughly 180 kpc describes
the scale of the 200° stream-plus-Leading-Arm arc if placed at a roughly
50–51 kpc cloud distance. Determining the gas distance along the system
remains the open question for a measured physical-length model.
[Nidever et al. 2010](https://arxiv.org/abs/1009.0001)
[Large Magellanic Cloud distance](https://arxiv.org/abs/2512.04200)
[Absorption bounds](https://arxiv.org/abs/2503.14368)
[Stellar counterpart](https://arxiv.org/abs/2306.15719)
[One proposed 3D gas simulation](https://arxiv.org/abs/2110.11355)

## Values and scope

| Length item | Old | New | Basis |
| --- | --- | --- | --- |
| Longest Lightning Flash | 829,000 m | 829,000 m | WMO maximum horizontal separation of 829 ± 8 km |
| Magellanic Stream | 5.554219646684461 × 10²¹ m | 5.554219646684461 × 10²¹ m | Rounded arc-length scale of 180 kpc, conditional on cloud-like distance |
| Baryon Acoustic Oscillation Scale | 4.6285163722370506 × 10²⁴ m, 150 Mpc | 4.538723154615652 × 10²⁴ m, 147.09 Mpc | Planck baseline flat ΛCDM result, 147.09 ± 0.26 Mpc |

Rebuilt Length only. All 258 display IDs were preserved and only the three
requested display items changed. The streaming lab now checks the photo
fallback using Mammoth Cave and its existing thumbnail.

## Rebuild

Run from the worktree root. The lightning builder uses Poppler's `pdfimages`.
It downloads the two SHA-256-pinned inputs automatically. Add `--inputs DIR`
for a reusable local cache.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_measurement_models.py --register
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_measurement_models.py --check
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension length
node scripts/build_status.cjs
python3 scripts/bump_versions.py
```

## Verification

- Node tests passed 283/283. Python unittest ran 178 tests with one existing skip.
- Dataset verification with `--skip-determinism` and the Length-scoped `--dry-run` passed. A baseline comparison confirmed the display IDs, unrelated observation and content rows, and matching SQLite copies.
- Both models rebuilt byte-for-byte after a fresh download of the pinned lightning inputs. Asset verification passed for 274 GLBs and 284 exact-name matches. Status, asset versions and diff whitespace checks passed.
- Both files parsed with the vendored GLTFLoader and passed Khronos glTF validation with zero errors or warnings. Orthographic resting extents were 1.086× and 1.094× their respective catalog lengths. The encoded lightning arc and BAO radius were checked independently from the GLB vertices. Reviewed CPU previews at rest and from the side.
- `model_lab.cjs shot` and `audit` were blocked at Chromium launch by the macOS sandbox, which denied Mach port rendezvous. Chrome and the computer-use browser were unavailable as fallbacks. Production WebGL appearance, mobile rendering and the streaming fallback remain unverified.

The raw CIERRA granule for the record event requires Earthdata authentication.
The NOAA public AWS archive had no 2017 GLM granules. Access to the authors'
reprocessed group positions would improve the model's horizontal footprint.
A vertically resolved channel reconstruction would require additional data.
