# Angular Velocity draft and source audit

Wrote 30 museum plaques and verified the figures against orbital tables, timing papers, operating specifications, or explicitly stated scenarios. Added two benchmarks. The catalog now has 34 display items, with 32 at Draft or higher. All 32 existing display IDs and names were retained. The ten alternate raw observations and the two remaining display stubs were left as they were.

The orbital entries use the mean angular speed over one circuit. Saturn uses a model-based deep-interior rate, Jupiter uses the System III reference rate, and the ISS value represents a 92-minute circuit within NASA's published 90–93 minute range. Clock hands are averaged over one turn. Equipment descriptions identify the specific model and setting or test condition in their source traces.

## Value changes

All values are in radians per second. The extra digits document the catalog calculation from the source figures.

| Item | Old | New | Basis and source |
| --- | ---: | ---: | --- |
| Earth orbit around the Sun | 1.99e-7 | 1.9909885714794665e-7 | 365.256-day sidereal period. [NASA Earth Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html) |
| Mercury orbit around the Sun | 8.266772328741615e-7 | 8.266781726111516e-7 | 87.969-day sidereal period at the source's precision. [NASA Mercury Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/mercuryfact.html) |
| Moon orbit around Earth | 2.66e-6 | 2.6616957278072153e-6 | 27.3217-day revolution period relative to the stars. [NASA Moon Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html) |
| Saturn rotation | 0.00016378840578024865 | 0.00016526869659581214 | 10 h 33 min 38 s for the deep interior, with asymmetric period bounds of +79 s and −112 s carried into the raw angular-speed bounds. [Mankovich et al. Cassini ring-seismology analysis](https://arxiv.org/abs/1805.10286) |
| Jupiter rotation | 0.00017585181380295513 | 0.00017585324110326074 | 9 h 55 min 29.71 s for System III (1965). [Voyager magnetometer experiment](https://cdaweb.gsfc.nasa.gov/sp_phys/data/voyager/documents/vgrmag_website/planetary.html) |
| Bicycle wheel at 20 km/h | 16.33986928104575 | 16.349688543272407 | Replaced the assumed 0.34 m radius with the approximate 2,135 mm rolling circumference for a 25-622 tire. [Schwalbe technical information](https://www.schwalbe.com/media/32/85/58/1694006374/Schwalbe-TechInfo-2015_GB.pdf) |
| Car engine | 314.0 | 314.1592653589793 | Direct conversion of 3,000 rpm, the rated peak-torque speed for the 2009 Mazdaspeed3. [Mazda release](https://news.mazdausa.com/download/2009-MAZDASPEED3-Release.pdf) |
| Pulsar | 1000.0 | 41.88790204786391 | Adopted the approximately 150 ms spin period of PSR B1509-58, the object in the existing Chandra and WISE image. [NuSTAR timing study](https://arxiv.org/abs/1507.08977), [Chandra image archive](https://chandra.harvard.edu/photo/2014/archives/more.html#B1509) |
| Fastest known pulsar | 4498.760679940584 | 4500.994729308404 | Used the discovery paper's tabulated 716.35556 Hz at MJD 53500 in place of the rounded 716 Hz. [Hessels et al., Table 1](https://arxiv.org/abs/astro-ph/0601337) |

## Additional benchmarks

| Item | Value (rad/s) | Basis and source |
| --- | ---: | --- |
| Earth axial precession | 7.657774144835508e-12 | An approximately 26,000-year sweep of the spin axis around Earth's orbital pole, roughly two orders of magnitude slower than Pluto's circuit. [NASA Basics of Space Flight](https://science.nasa.gov/learn/basics-of-space-flight/chapter2-1/) |
| Offshore wind turbine rotor | 1.2671090369478832 | Rated 12.1 rpm main rotor in the NREL 5-MW reference design, between the microwave turntable and LP. [Jonkman et al., Table 1-1](https://digital.library.unt.edu/ark:/67531/metadc894033/m2/1/high_res_d/947422.pdf) |

## Sources for the retained values

| Items | Basis and source |
| --- | --- |
| Pluto, Mars and Venus orbits | NASA sidereal periods of 247.94 Earth years, 686.980 days and 224.701 days. [Pluto](https://nssdc.gsfc.nasa.gov/planetary/factsheet/plutofact.html), [Mars](https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html), [Venus](https://nssdc.gsfc.nasa.gov/planetary/factsheet/venusfact.html) |
| Earth rotation | Mean sidereal day of 86,164.09054 s, which supports the existing rounded value. [JPL Astrodynamic Parameters](https://ssd.jpl.nasa.gov/astro_par.html) |
| Hour, minute and second hands | Conventional periods of 12 hours, one hour and one minute. [UC San Diego physics, problem 2](https://courses.physics.ucsd.edu/2015/Fall/physics2a/homework/chapter10_sol.pdf) |
| ISS orbit | 92 minutes within the published 90–93 minute interval. [NASA Johnson Space Center orbit tutorial](https://eol.jsc.nasa.gov/Tools/orbitTutorial.htm) |
| London Eye | About 30 minutes per full circuit. [London Eye operator](https://www.londoneye.com/about-us/history/) |
| Microwave turntable | 6 rpm for the cited oven design. [Microwave defrosting patent](https://patents.google.com/patent/EP1021068B1/en) |
| 33⅓, 45 and 78 rpm records | Nominal playback speeds, with a caveat about setting the speed of early discs. [Audio-Technica manual](https://docs.audio-technica.com/eu/AT-LP120XUSB_UM_162501380_V1_EN_web_190312.pdf), [Library of Congress preservation report](https://www.loc.gov/static/programs/national-recording-preservation-plan/publications-and-reports/documents/pub148.pdf) |
| Ceiling fan | 150 rpm, medium setting of the DEKA Ingram 52-inch AC fan. [DEKA catalog](https://www.dekafans.com.au/publications/catalogues/DEKA-Ceiling-Fans-Catalogue/index.html) |
| Car wheel at 60 mph | Rolling without slipping, with an illustrative 0.32 m effective rolling radius. [OpenStax](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion), [Michelin rolling-circumference definition](https://www.michelinman.com/auto/assistance/glossary) |
| Washing machine spin cycle | 1,200 rpm maximum for the Bosch WGA1220PIN. [Bosch specifications](https://media3.bosch-home.com/Documents/specsheet/en-IN/WGA1220PIN.pdf) |
| Hard drive platters | 5,400 rpm for the BarraCuda ST2000LM015 and 7,200 rpm for the Barracuda 7200.12. [5,400 rpm product manual](https://www.seagate.com/files/www-content/product-content/seagate-laptop-fam/barracuda_25/en-us/docs/100807728h.pdf), [7,200 rpm data sheet](https://www.seagate.com/files/docs/pdf/en-GB/datasheet/disc/barracuda-7200-12-ds1668-6-1101gb.pdf) |
| Drone propeller | 6,000 rpm test point for the DJI Mavic Air 2 propeller. [Anantha et al., Figure 16 discussion](https://ordantsker.com/files/papers/anantha-et-al-2025-comparison-of-isolated-and-installed-thrust-of-propellers-used-on-small-quadrotors.pdf) |
| Fast gas turbine | Up to 10,000 rpm at the SGT-400 mechanical-drive power turbine output, depending on configuration. [Siemens Energy SGT-400](https://www.siemens-energy.com/global/en/home/products-services/product/sgt-400.html) |
| Blender blade | 20,000 rpm high setting of Hamilton Beach models HBB250 and HBB250S. [Hamilton Beach manual](https://useandcares.hamiltonbeach.com/files/840138200.pdf) |

## Rebuild and checks

Human inputs are the dimension's curated JSON and its Markdown directory. Rebuild the frontend and shared exports from the worktree root.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension angular-velocity
node scripts/build_status.cjs
```

- Node suite passed all 285 tests. Python ran 185 tests with one existing skip.
- Dataset verification with `--skip-determinism`, status and version checks, asset verification, and `git diff --check` passed. The two generated SQLite files matched byte for byte.
- Compared the worktree with HEAD to verify the old display IDs and names, the raw alternate records, the two outside-scope display stubs, and the unrelated rows in the shared JSONL exports.
- All 52 distinct source and plaque URLs returned HTTP 200.
- The Angular Velocity description audit flagged only the two pre-existing stubs, Ultracentrifuge rotor and Dentist drill turbine.
- An optional targeted Angular model-lab run stopped before page load. The sandbox denied Chromium's Mach port registration.

## Models and open questions

The two new entries use the explorer's generic spin visualization. For axial precession, that shows the cycle rate while the plaque identifies the Earth's spin axis as the moving direction. Existing model, image, and registry files were retained. The 0.32 m car wheel is a specified scenario, so its plaque and metadata give the assumed effective radius. Dedicated diagrams for the new benchmarks and a specific measured car tire remain possible follow-ups.
