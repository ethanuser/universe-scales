# Jerk description and source pass

Eleven of the thirteen requested stubs became Draft. The new equatorial rotation example fills
part of the gap between Earth's orbital jerk and mechanically driven motion. Jerk now has 33
Drafts among 35 displayed examples, up from 21 among 34. All existing display IDs are preserved.
The revised dimension introduction describes changes in both acceleration direction and strength.

## Value ledger

Values are magnitudes in m/s³. Every revised legacy row has a Markdown plaque and a source trace
with the figure, table or setting and the inputs used. Slopes read from published plots are
approximate and apply to the named axis and interval.

| Legacy item | Old | New item and value | Basis |
| --- | ---: | --- | --- |
| Glacier Flow | 1e-13 | Rutford Ice Stream tidal jerk, 1.59e-17 | The fitted 14.77-day downstream velocity harmonic has amplitude 5.65 cm/day at the GPS receiver about 40 km upstream of the grounding line. Jerk amplitude is velocity amplitude times squared angular frequency. [Murray et al., Table 1 and Figure 1](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2007GL031207) |
| Hospital Bed Adjustment | 0.05 | Hospital bed backrest lifting, 0.0003 | Approximate linear jerk at the far end of a 776.3 mm hinged backrest. Read measured angular speeds at 16, 24 and 32 s, estimate angle changes by trapezoidal integration, then take the magnitude of the second difference of linear velocity divided by the squared sample spacing. [Pei et al., Table 1 and Figure 4](https://iopscience.iop.org/article/10.1088/1742-6596/2578/1/012028/pdf) |
| Shinkansen Departure | 0.4 | N700 Shinkansen departure from Nagoya, 0.014 | Roughly 0 to 2.5 (km/h)/s across a 48 s window spanning the second station stop and departure on the posted Hikari trace. The plot spans six horizontal pixels over this window. JR Central separately lists the N700's nominal starting acceleration of 2.6 (km/h)/s. [TrainLog field recording](https://www.gudo-soft.com/diagram/041.html), [JR Central nominal acceleration](https://jr-central.co.jp/news/release/_pdf/000011705.pdf) |
| Wheelchair Stop | 2.5 | Manual wheelchair braking test, 11 | Second difference of the horizontal chair velocity across two 0.25 s intervals at the start of one successful stop, read at 0.25, 0.50 and 0.75 s. [Manual wheelchair braking trial, Figure 2 upper left](https://opensportssciencesjournal.com/VOLUME/15/ELOCATOR/e1875399X2208150/FULLTEXT/) |
| Car lane change | 5 | Car lane change on a test track, 40 | Reported mean of the peak lateral readings across controlled maneuvers. The observed peaks span 30 to 50 m/s³. [Lane-change experiment, Section 2.1 and Table 2, proceedings pages 20–21](https://ep.liu.se/ecp/148/002/ecp18148002.pdf), [Original closed-track setup](https://www.ircobi.org/wordpress/downloads/irc14/pdf_files/70.pdf) |
| Drone Punch-Out | 10 | Drone climb jerk limit, 8 | Default ceiling on the optional jerk-limited vertical position trajectory with manual input in PX4 v1.15. [Parameter reference](https://docs.px4.io/v1.15/en/advanced_config/parameter_reference#MPC_JERK_MAX), [trajectory documentation](https://docs.px4.io/v1.15/en/config_mc/mc_jerk_limited_type_trajectory) |
| Roller coaster crest transition | 30 | Balder roller coaster crest, 21 | Slope magnitude of the rotating rider-axis trace from about 4.0 g to −0.35 g between 43.3 and 45.3 s, from the first valley toward the next crest. [Pendrill and Rödjegård, Figure 2](https://physics.gu.se/LISEBERG/eng/pe5602.pdf) |
| Amusement Ride Drop Transition | 40 | AtmosFear drop-tower release, 30 | Approximate vertical accelerometer slope magnitude from 1.0 g to 0.1 g between 117.8 and 118.1 s in the 2011 ride. [Lund University physics resource centre, detailed release trace](https://tivoli.fysik.org/liseberg/attraktioner/atmosfear/maet-och-analysera/) |
| Boxer Punch Onset | 80 | Shadowboxing wrist jerk, 700 | Approximate slope of one wrist accelerometer channel as the hand starts moving during a noncontact trial. [Kimm and Thiel, Figure 2](https://d-nb.info/1203379595/34) |
| Rocket launch | 200 | Apollo 11 first-stage cutoff, 80 | Command-module longitudinal acceleration changed from about 3.7 g to −0.2 g between 161.75 and 162.25 s during ascent. This interval precedes the marked data dropout. [NASA Marshall Space Flight Center flight evaluation, Figure 9-5, printed page 9-6](https://www.ibiblio.org/apollo/Documents/lvfea-AS506-Apollo11.pdf) |
| Pothole Impact in a Car | 500 | Car crossing a pothole, 24 | Mean slope of one phone-frame Z-axis accelerometer trace as the signal rose from about 4.5 to 9.3 m/s² between 0.95 and 1.15 s. [Smartphone road-defect experiment, Section 3.1.1 and Figure 2(c)](https://www.mdpi.com/1424-8220/24/7/2099) |
| New | — | Earth rotation at the equator, 2.47e-6 | From the equatorial radius and nominal angular speed using the magnitude of the acceleration-vector derivative for uniform rotation. The reference frame is Earth-centered and nonrotating. [IERS Conventions, Technical Note 32, Table 1.1](https://www.iers.org/SharedDocs/Publikationen/EN/IERS/Publications/tn/TechnNote32/tn32.pdf?__blob=publicationFile&v=1) |

For conversion of accelerometer traces in units of g, the standard acceleration is
9.80665 m/s². [NIST/CODATA](https://www.physics.nist.gov/cuu/pdf/adopted_1998.pdf)

## Open source questions

- **Skateboard Hitting a Curb** still needs a calibrated acceleration time series for a named
  wheel or point on the board during the impact. The landing study covers a different event.
  The 50 m/s³ legacy value remains a displayed Stub with `needs_source`.
  [Skateboard landing study](https://citeseerx.ist.psu.edu/document?doi=c59cff72924fdafa3d6bff7bdbcf1570b7cf3900&repid=rep1&type=pdf)
- **Whip Crack Tip Motion** still needs a verifiable time history of tip acceleration or a
  reported jerk with a stated interval. The available primary abstract reports tip speed and
  peak acceleration. The 1,000,000 m/s³ legacy value remains a displayed Stub with
  `needs_source`. [Krehl et al., high-speed photography](https://link.springer.com/article/10.1007/s001930050093)
- The Shinkansen was timed from a rider's plotted phone trace, and the backrest estimate uses
  approximate readings from a printed curve. Raw data would improve both estimates. An actual
  drone climb trace could provide a separate measured example alongside the controller ceiling.

## Rebuild and verification

From the worktree root, run the scoped build and refresh the status manifest.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension jerk
node scripts/build_status.cjs
```

This pass changed catalog facts and prose. No images or 3D models changed.

- Node suite passed all 316 tests. Python ran 193 tests with one skip. The Python suite emitted
  resource warnings from the existing neuron model builder.
- Status and version checks, `git diff --check`, and the dataset verifier without a full rebuild
  passed. The scoped check confirmed all 34 previous display IDs, the 12 new source traces and
  matching Jerk values in SQLite, JSON and both frontend YAML files. It also confirmed identical
  unrelated rows in the shared JSONL exports.
- A repeated scoped rebuild reproduced the text exports byte for byte. The SQLite file hashes
  varied between runs. The complete schemas and table contents matched, and the canonical and
  exported copies were identical within each run.
- The prose audit found no issues in the 12 new plaques. It flagged 15 legacy descriptions for
  length. Source triage reports 19 documented traces and 16 Wikipedia-only rows in Jerk.
