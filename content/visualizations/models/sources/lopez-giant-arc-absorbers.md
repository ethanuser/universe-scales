# Candidate absorbers in the Putative Giant Arc

The model depicts the 44 primary and 11 secondary Mg II detections in Figure 5 of
Lopez, Clowes and Williger (2022), using their JHU-SDSS absorber measurements. The
University of Lancashire lists the accepted manuscript under CC BY 4.0. Its data
availability statement identifies the underlying absorber data as public domain.
The CSV records the inferred Figure 5 membership, the survey release and spectrum
IDs, and the catalog RA, declination and absorber redshift. Credit both author teams
and the Sloan Digital Sky Survey when reusing the adaptation.
[Paper](https://doi.org/10.1093/mnras/stac2204)
[Accepted manuscript and license](https://knowledge.lancashire.ac.uk/id/eprint/43480/)
[Zhu and Ménard catalog](https://www.guangtunbenzhu.com/jhu-sdss-metal-absorber-catalog)
[SDSS data policy](https://www.sdss.org/collaboration/image-use-policy/)

## Inputs

| Input | SHA-256 |
| --- | --- |
| [Accepted manuscript PDF, Figure 5 on page 7](https://clok.uclan.ac.uk/43480/1/2201.06875v2.pdf) | `6cebc1cf6cc7a373119dbe5cdd5ab3df3be0409c4500d60ca21ab498a2b13a49` |
| [Trimmed SDSS DR7 Mg II/Fe II FITS](https://s3.us-east-2.amazonaws.com/jhu-sdss-qsoabs/Absorber/Trimmed_SDSS_DR7_107.fits) | `1377466ecd60e6a2af4dd55c168a51d5f1df71b27ca0f2b03cb003614f448325` |
| [Trimmed BOSS DR12 Mg II/Fe II FITS](https://s3.us-east-2.amazonaws.com/jhu-sdss-qsoabs/Absorber/Trimmed_BOSS_DR12_107.fits) | `929f22dd3ad99726e2dfdd6ff56c17dfc20f886f9699fc8e66a9c38948c8cc36` |
| [Prepared catalog subset](lopez-giant-arc-absorbers.csv) | `5ad4361310b673fd98e9fbb2e77318476defd0f5dbb9a8f5c671d883717a89fa` |

## Reconstruction and scale

1. Read the vector marker centers and calibrate both axes using the RA and
   declination ticks. Figure 5 supplies the group and approximate sky position
   for each point. Match within 0.001 degrees in the RA-declination plot to
   catalog absorbers within the paper's redshift cut, 0.742–0.862, and background
   quasar redshift above 0.862. The largest residual is 0.000470 degrees. Follow
   the paper's DR12 preference for repeated detections within 0.001 in redshift.
2. One DR7 sightline (plate 1464, MJD 53091, fiber 600) has two distinct absorbers.
   Its z = 0.809288 detection links to the secondary group at 75.53 Mpc. The
   z = 0.845513 detection has its nearest selected neighbor at 102.06 Mpc and
   fails the paper's 95 Mpc linkage criterion. The first choice uniquely recovers
   the two published connected groups among the matched positions. This recovers
   the plotted selection using the public measurements. It does not repeat the
   paper's full survey cleaning, search or significance calculations.
3. Convert the catalog absorber redshifts to comoving radial distances with the
   paper's flat cosmology (H0 = 70 km/s/Mpc, Omega matter = 0.27, Omega Lambda = 0.73).
   Project each distance along its measured sightline and apply a rigid translation
   and local rotation centered on the sampled points. The frame at RA 213 degrees,
   Dec 39 degrees sets east and north in the rest view. One GLB unit is 1 Mpc on
   every axis. The sky-frame bounds are about 867 by 313 by 350 Mpc and the maximum
   pair separation is 886 Mpc. Redshift distances depend on the adopted cosmology
   and include any contribution from the absorbers' peculiar motions.
4. The ruler uses the reported rounded sky span of 3.3 billion light-years
   (about 1,012 comoving Mpc). The discrete point positions retain their catalog
   scale. Point sizes are visibility aids and colors indicate group membership.
   The data support individual absorbers and the team's selection. The physical
   association is disputed, so the display contains only point markers.
   [Reported size](https://aas.org/sites/default/files/2024-01/AAS243_Thu2_AlexiaLopez.pdf)
   [Comparison with chance alignments](https://doi.org/10.1093/mnrasl/slaf021)

## Rebuild

From the repository root with the usual Python requirements installed:

```sh
python scripts/build_giant_arc_model.py --register
python scripts/build_giant_arc_model.py --check
```

To reproduce the bundled CSV from the pinned originals, add `astropy` and
`pymupdf` to the Python environment. The source preparation was tested with
Astropy 8.0.3 and PyMuPDF 2.1.

```sh
python scripts/build_giant_arc_model.py --prepare-source /tmp/universe-giant-arc-inputs
```
