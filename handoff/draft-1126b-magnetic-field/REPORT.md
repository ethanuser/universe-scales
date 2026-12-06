# Magnetic Field stub pass

Drafted the seven displayed stubs identified through `itemLevel` in the previous frontend export. Their IDs/subject keys are unchanged; four broad star labels were made specific to the named measurement anchors. No other catalog rows were changed.

| Item | Value and interpretation | Primary source |
| --- | --- | --- |
| NMR spectrometer field | 23.5 T persistent field, Bruker Avance 1000, a named 1 GHz research instrument | [Bruker announcement](https://ir.bruker.com/press-releases/press-release-details/2009/Bruker-Announces-Avance-1000-the-Worlds-First-1-Gigahertz-NMR-Spectrometer/default.aspx) |
| Pulsed laboratory magnet field | 20–45 T repeated pulse peaks at Wuhan; not a continuous-field rating | [Wuhan National High Magnetic Field Center](https://en-whmfc.hust.edu.cn/info/1026/1032.htm) |
| World-class pulsed laboratory magnet | 100 T-class multi-shot peak; the same brochure gives 95 T routine field with 10 ms rise time | [National MagLab brochure](https://maglabweb.magnet.fsu.edu/media/yfmjup4n/maglab_elevate_brochure_2021.pdf) |
| RE J0317-853 white dwarf surface field | 170–660 MG reported range; catalog uses upper end, 66 kT, converted at 100 T/MG | [Külebi et al. (2010)](https://doi.org/10.1051/0004-6361/201015237) |
| Crab pulsar spin-down dipole field | 3.78 × 10^12 G = 378 MT, equatorial dipole derived with B_eq = 3.2 × 10^19 sqrt(P Pdot) G from P = 0.0331 s and Pdot = 4.22 × 10^-13 s/s | [Crab pulsar study](https://academic.oup.com/mnras/article/451/1/695/1368153) |
| 1E 2259+586 spin-down dipole field | 0.59 × 10^14 G = 5.9 GT, inferred from NuSTAR timing parameters | [NuSTAR timing paper](https://doi.org/10.1088/0004-637X/789/1/75) |
| SGR 1806-20 spin-down dipole field | About 7.7 × 10^14 G = 77 GT, timing-derived equatorial dipole estimate | [NuSTAR timing study](https://arxiv.org/abs/1711.00034) |

The Wuhan 45 T case is explicitly pulsed and distinct from MagLab's [45 T DC hybrid](https://maglabweb.magnet.fsu.edu/user-facilities/dc-field/magnets-instruments/hybrid-magnets/45-tesla-cell-15/). Magnetar values are not generic duplicates: they identify 1E 2259+586 and SGR 1806-20 separately and state the equatorial timing/model convention. The Crab entry uses the same standard equatorial convention; the paper's quoted B_P polar estimate is not substituted for it. These spin-down estimates describe external dipole fields, not direct interior-field measurements. RE J0317-853's spectroscopic field is also an indirect, model-derived estimate. The original Bruker published instrument specification and original measurement/model papers are classified `official_dataset` so the browser source ranking keeps their primary links above repository manifests.
