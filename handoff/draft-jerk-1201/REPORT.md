# Jerk source and description pass

Jerk went from 33 of 35 displayed drafts to 36 of 36. The two revised entries keep
their observation IDs. The skateboard entry now describes a documented landing after
an ollie. The whip entry uses a lower-bound estimate near one recorded crack. A new
geostationary-orbit example fills part of the gap between Earth’s equatorial rotation
and a hospital bed’s rising backrest. The status manifest still records zero owner
reviews.

## Value ledger

Values are in m/s³.

| Previous item and value | Updated item and value | Source and calculation |
| --- | --- | --- |
| Skateboard Hitting a Curb, 50 | Skateboard landing after an ollie, about 1,000 | Seven experienced skaters landed on a force plate after an ollie off a 45.7 cm platform. The detailed Ollie Down results give a mean initial impact peak of 4.519 times skater body weight and a typical rise time of 40 to 50 ms. Using the 45 ms midpoint, the change in upward force divided by skater mass and elapsed time gives about 985 m/s³. This uses skater mass as an approximation for the combined mass since the board masses are unreported. [Frederick et al., Figure 1b, Figure 3 and results after Figure 5](https://www.researchgate.net/publication/7021835_Biomechanics_of_Skateboarding_Kinetics_of_the_Ollie) |
| Whip Crack Tip Motion, 1,000,000 | Whip-tip jerk near the crack, approximate lower bound of 50,000,000 | Three blue markers in Figure 13 give about 90, 235 and 170 m/s at 210, 212 and 214 ms. The centered second difference is about −52.5 million m/s³. This is the weighted mean of the second derivative of speed across the four-millisecond window. For a smooth positive-speed trace, that derivative equals jerk projected along the motion plus a nonnegative term from turning. A negative value therefore gives a lower bound on jerk magnitude somewhere in the window. The bound inherits the resolution of the plotted inputs. [Taft, Figure 13, PDF page 8](https://archive.math.arizona.edu/ura-reports/031/Taft.Jefferson/Report.pdf#page=8) |
| New | Geostationary satellite orbit, 0.0000163 | The 42,164 km orbital radius and 86,164 s period give a jerk of about 1.63495 × 10⁻⁵ m/s³ from the changing direction of gravity in a circular Earth-centered orbit. The value uses axes that stay fixed relative to the stars. [NASA Earth Observatory orbital radius](https://science.nasa.gov/earth/earth-observatory/catalog-of-earth-satellite-orbits/) and [ESA orbital period](https://www.esa.int/media/geostationary-orbit) |

## Open source questions

- A calibrated wheel or deck trace from an actual curb strike would support a
  curb-specific example. The one-inch bump tests publish deceleration by trial
  without a rise time, and the MIT deck trace covers irregular asphalt.
  [Cappello et al., Example 2 and Table 3](https://patents.google.com/patent/US20210402283A1/en)
  and [Winter Fox, Sections 4.2 and 5](https://dspace.mit.edu/entities/publication/cc2590cc-e82e-4197-8871-b2f979efd591)
- A time history of the whip tip’s position or acceleration with finer sampling
  would allow a vector estimate through the supersonic peak. Taft’s graph samples
  the speed too slowly to resolve that peak. Krehl et al. report the supersonic
  duration and peak acceleration in the accessible abstract.
  [Krehl et al., high-speed photography experiment](https://link.springer.com/article/10.1007/s001930050093)

## Rebuild and verification

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension jerk
node scripts/build_status.cjs
```

No image or model work was part of this pass.

- All 326 Node tests passed. Python ran 195 tests with one skip and emitted the
  existing neuron-builder resource warnings.
- The dataset verifier with `--skip-determinism`, status and version checks, and
  `git diff --check` passed.
- Compared the scoped outputs with HEAD. All previous Jerk display IDs and all 33
  other Jerk item records were preserved. The values, plaques and statuses agree
  in SQLite, the JSON bundle and both YAML copies. The unrelated rows in the
  shared JSON and JSONL exports match HEAD.
- The prose audit flagged 13 short legacy descriptions. All three new plaques
  passed its checks. Source triage counted 22 documented traces.
