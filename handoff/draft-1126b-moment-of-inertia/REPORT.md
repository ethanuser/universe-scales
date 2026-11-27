# Moment of Inertia description pass

Promoted seven distinct displayed stubs using explicit body identity, axis, and source conditions. The two bare-name entries, Earth and Sun, duplicate their explicit spin-axis records; both are now `display_eligible: false`. Their records and subject keys remain intact, so observation IDs are preserved. No duplicate plaques were added.

## Value ledger

| Item | Old (kg m²) | New (kg m²) | Source and numeric basis |
| --- | ---: | ---: | --- |
| Moon about its spin axis | 8.7e34 | 8.7e34 | Williams et al. combine GRAIL degree-2 gravity with lunar laser ranging. The solid polar factor is derived from C_s/(MR²)=0.392863 at 1738 km, rescaled to mean radius 1737.151 km; M=7.34630e22 kg. Fluid outer core excluded (under 0.1% of C). [Paper](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2013je004559) |
| Earth about its spin axis | 8.04e37 | 8.04e37 | NASA Goddard gives M=5.9722e24 kg, model radius 6378 km, and polar factor C/(MR²)=0.3308; product 8.0365e37 rounds to the existing value. [Earth Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html) |
| Neutron star | 1.0e38 | 1.29e38 | DD2+CSS equation-of-state model for PSR J0737-3039A at 1.338 solar masses: 1.29 (+0.26/-0.15)e45 g cm², converted by 1 g cm² = 1e-7 kg m². It is a model prediction, not a direct measurement. [Paper](https://arxiv.org/abs/2107.07979) |
| Jupiter | 2.5e42 | 2.56e42 | Militzer & Hubbard's five-layer models constrained by Juno give C/(MR_e²)=0.26393±0.00001. With NASA mass 1.89813e27 kg and equatorial radius 71492 km, C=2.56053e42 kg m². The uncertainty is conditional on the model family. [Interior-model paper](https://doi.org/10.3847/PSJ/acd2cd), [NASA Jupiter Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html) |
| Sun about its spin axis | 6.9e46 | 6.74e46 | NASA Goddard gives M=1.9884e30 kg, volumetric mean radius 695700 km, and modeled factor I/(MR²)=0.070; product 6.73668e46 kg m². [Sun Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html) |

| Helicopter rotor | 3.0e4 | 926.8 | BO105 zero-offset model: four times the 231.7 kg m² blade flap inertia, approximating slender blades in a flat plane and excluding the hub. [Paper](https://repository.tudelft.nl/record/uuid:d8eace18-6207-4775-bb38-18013d6390d3) |
| International Space Station | 4.0e8 | 1.64e8 | NASA's 400,000 kg orbital simulation uses this z-axis inertia about the center of gravity. [NASA NESC](https://nescacademy.nasa.gov/flightsim/2015/bodies#international-space-station) |
