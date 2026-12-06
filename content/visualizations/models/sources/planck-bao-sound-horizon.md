# Baryon Acoustic Oscillation Scale

The model shows one octant of an idealized spherical wavefront originating
from a single initial density perturbation. The amber line runs from the
origin to the wavefront, a radius of 147.09 comoving Mpc. One model unit is
one comoving Mpc. Comoving coordinates express the separation on the
present-day scale.

- [Planck 2018 results VI, Table 2](https://doi.org/10.1051/0004-6361/201833910) reports a sound horizon at the end of baryon drag of 147.09 ± 0.26 Mpc for the baseline flat ΛCDM fit using TT, TE, EE, lowE and lensing. This is the one physical dimension used. The catalog converts the central value using 1 Mpc = 3.085677581491367 × 10²² m.
- [Eisenstein, Seo and White 2007](https://arxiv.org/abs/astro-ph/0604361) describes the spherical acoustic response to an initial perturbation. A real radial profile is broad. The section arcs, colors, center and endpoint symbols are display marks, and there is no encoded shell thickness or density.
- [Eisenstein et al. 2005](https://arxiv.org/abs/astro-ph/0501171) detected BAO as a statistical excess in galaxy pair separations. The single-perturbation geometry explains the scale behind that excess.

The builder uses the published numerical radius. It includes no downloaded
assets or graphics, and the finished diagram is CC0 1.0.

## Rebuild

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_measurement_models.py --register planck-bao-sound-horizon
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_length_measurement_models.py --check planck-bao-sound-horizon
```
