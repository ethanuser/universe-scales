# Length rigor audit

Audited all 11 displayed Length items at the Draft completeness level, following the scope of the November 19 Length audit, and extended the pass to 100 Developed entries. The resulting changes revise 83 plaques and change 90 measurement-source links. The Length catalog still has 258 displayed items with the same names and IDs. The Length introduction now describes the Planck length as a calculation and gives the correct approximate span of the scale.

## Draft entries

| Item | Verified measurement and disposition |
| --- | --- |
| Dust Mite | 0.30 mm is representative of the microscopist's approximate 0.25–0.50 mm adult range. The credited female micrograph remains. [CSIRO caption by Matt Colloff](https://commons.wikimedia.org/wiki/File:CSIRO_ScienceImage_11085_A_scanning_electron_micrograph_of_a_female_dust_mite.jpg) |
| Cat Flea | The adult body length is about 1/16 in, or 1.6 mm. Updated the repository link to the extension publication. [University of Tennessee Extension PB1596](https://trace.tennessee.edu/entities/publication/7086d920-34c8-430e-b851-b0f70a8ba590) |
| Paedophryne Amauensis | Seven males in the type series averaged 7.7 mm from snout to vent. A later study documents a smaller average for a Brazilian flea-toad. [Rittmeyer et al.](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0029797), [Toledo et al.](https://doi.org/10.1111/zsc.12654) |
| Bumblebee Bat | 31 mm is the midpoint of the reported 28–34 mm adult head-and-body range. The trace now records the measured interval. [Hill's original description](https://doi.org/10.5962/bhl.part.22980), [Wilson and Mittermeier species account](https://zenodo.org/records/6556911) |
| Bee Hummingbird | 55 mm is the midpoint of the reported 5–6 cm overall species range. The image shows an adult male, and the plaque links to a field study of size differences and displays. [Clark et al., 2021](https://ornneo.ornitologianeotropical.org/index.php/ornneo/article/view/947), [2026 field study](https://doi.org/10.1080/15594491.2026.2723669) |
| Meganeura | About 70 cm is the reconstructed wingspan of the Commentry fossil MNHN-F-R51142. [Muséum national d’Histoire naturelle](https://www.mnhn.fr/fr/meganeura-monyi-libellule-geante) |
| Giant Siphonophore | The approximately 150 ft estimate converts to 45.7 m, and the record account identifies the outer turn as the measured portion. The plaque now agrees with the existing diagram at about 46 m. [Ningaloo expedition](https://schmidtocean.org/new-species-discovered-during-exploration-of-abyssal-deep-sea-canyons-off-ningaloo/), [Guinness record](https://www.guinnessworldrecords.com/world-records/500063-longest-siphonophore) |
| Dinkinesh | The revised Lucy shape has a 738 m volume-equivalent diameter and a maximum dimension of 910 m. The retained flyby image shows Dinkinesh and Selam. [Bierhaus et al.](https://doi.org/10.3847/PSJ/ae1968), [NASA image](https://science.nasa.gov/solar-system/asteroids/dinkinesh/) |
| Mammoth Cave | The NPS lists 426 mi and gives 685 km as its metric approximation for the sum of surveyed passages. [NPS statistics](https://www.nps.gov/maca/learn/management/statistics.htm) |
| Magellanic Stream | The catalog uses the trailing H I stream's roughly 140° arc at an illustrative 55 kpc, for about 440,000 light-years. An overriding Markdown plaque had reverted to the 200° combined system. The new plaque and diagram follow the catalog convention. [Nidever et al.](https://arxiv.org/abs/1009.0001), [Fox et al.](https://doi.org/10.1088/0004-637X/787/2/147), [Mishra et al.](https://arxiv.org/abs/2503.14368) |
| Putative Giant Arc | The discovery team reported about 1 Gpc in present-epoch coordinates. The existing figure and updated plaque identify a proposed pattern, with the clustering result disputed by simulation work. [Lopez et al.](https://arxiv.org/abs/2201.06875), [Sawala et al.](https://arxiv.org/abs/2502.03515) |

## Numeric changes

All values in this table are in meters. The remaining 252 item values were preserved.

| Item | Previous | Revised | Basis |
| --- | ---: | ---: | --- |
| Mount Everest | 8,848 | 8,848.86 | Nepal and China's joint 2020 snow-covered summit elevation. The existing terrain model calibrates with the Length datum. [Survey method paper](https://doi.org/10.1016/j.geog.2021.04.002) |
| Io | 3,648,400 | 3,642,980 | Twice the JPL mean radius of 1,821.49 km. [JPL satellite physical parameters](https://ssd.jpl.nasa.gov/sats/phys_par/sep.html) |
| Ganymede | 5,268,000 | 5,262,400 | Twice the JPL mean radius of 2,631.20 km. [JPL satellite physical parameters](https://ssd.jpl.nasa.gov/sats/phys_par/sep.html) |
| Astronomical Unit | 150,000,000,000 | 149,597,870,700 | Exact conventional value. The existing Sun–Earth ruler was already authored using this definition. [IAU 2012 Resolution B2](https://www.iau.org/static/resolutions/IAU2012_English.pdf) |
| Halley's Comet Orbit | 5.3068348652118 × 10¹² | 5.364171255646696 × 10¹² | Twice the 17.92863504856923 au semimajor axis of the pinned 1968 JPL fit. [Source and calibration](../../content/visualizations/models/sources/jpl-halley-orbit.md) |
| Sedna Aphelion | 1.4 × 10¹⁴ | 1.5128150709650712 × 10¹⁴ | Sun-to-aphelion distance of 1,011.254414174674 au from the pinned June 2026 JPL fit. [Source and calibration](../../content/visualizations/models/sources/jpl-sedna-orbit.md) |

Length's display-unit conversion factors now use reciprocals of the defined SI equivalents. Feet changed from `3.28084` to `3.280839895013123`, inches from `39.3701` to `39.37007874015748`, miles from `0.000621371` to `0.000621371192237334`, and light-years from `1.057e-16` to `1.0570008340246154e-16`. The light-year definition uses a Julian year of 365.25 days and the exact vacuum speed of light. [NIST conversion factors](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b9), [JPL astrodynamic parameters](https://ssd.jpl.nasa.gov/astro_par.html)

## Developed entries, models and images

- Measurement traces now distinguish nuclear charge radii, atomic size conventions, individual spectral wavelengths, and standard track pitches. Examples include the iron-56 charge-equivalent nucleus, visible light at 500 nm, and the two optical disc formats. [Nuclear charge radii](https://doi.org/10.1016/j.adt.2011.12.006), [NIST visible spectroscopy](https://www.nist.gov/pml/atomic-spectroscopy-compendium-basic-ideas-notation-data-and-formulas/atomic-spectroscopy-5), [ECMA-267](https://ecma-international.org/publications-and-standards/standards/ecma-267/)
- Engineering measurements identify their endpoints and select the relevant standard or operator. The football field measures goal line to goal line, the dam runs from foundation rock to its crest roadway, and the Eiffel Tower height includes the 2022 antenna. [NFL rulebook](https://operations.nfl.com/the-rules/nfl-rulebook/), [Bureau of Reclamation](https://www.usbr.gov/lc/hooverdam/faqs/damfaqs.html), [Eiffel Tower operator](https://www.toureiffel.paris/en/news/history-and-culture/300-330-meters-story-towers-height)
- Astronomy observations distinguish mean diameters, photospheric and ring diameters, orbital spans, and present-epoch distances. The Solar System ruler is the approximate width of Pluto's orbit. Andromeda's plaque reflects uncertainty about a future merger. M87* describes the emission ring surrounding the shadow. [JPL orbital elements](https://ssd.jpl.nasa.gov/planets/approx_pos.html), [Andromeda orbit simulations](https://doi.org/10.1038/s41550-025-02563-1), [Event Horizon Telescope](https://doi.org/10.3847/2041-8213/AB0EC7)
- Rebuilt two orbit GLBs, each under 105 kB, from the existing SHA-pinned JPL inputs. Both ruler segments now span exactly one model unit, with the catalog value setting the uniform physical scale. The builder retains the relative orbit geometry. Added a regression comparing the pinned elements, the Length values and the ruler vertices.
- Inspected the 11 Draft image pairs and their existing source credits. Retained ten and redrew the Magellanic Stream as an explicitly illustrative angular arc. Replaced eight wavelength images with diagrams marking one spatial period and replaced the astronomical unit and Solar System images with distance diagrams. All 11 new image pairs have CC0 credits. [Image credits](../../images/credits/length.json)

## Rebuild

Run from the worktree root.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension length
node scripts/build_status.cjs
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_space3d2_models.py --only orbits
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python handoff/audit-length-1121/rebuild_images.py
python3 scripts/bump_versions.py
```

The image builder uses Pillow 12.3.0 and its bundled font. Append `--check` to compare the full and thumbnail JPEGs byte for byte. The orbit registration script may serialize unrelated Unicode and floats differently when it rewrites the registry. This change preserves the original formatting outside the two orbit entries.

## Checks

- Node suite passed all 285 tests. Python ran 186 tests with one existing skip.
- Dataset verification with `--skip-determinism` and the Length rebuild dry run passed. The two frontend YAML copies match, all 258 names and IDs are preserved, and each of the three shared JSONL exports preserves 2,261 non-Length rows byte for byte. SQLite copies match and pass integrity and foreign-key checks.
- The Length description audit found zero issues in 258 entries. Completeness, version, whitespace and asset checks passed, including 282 self-contained GLBs and 292 exact-name matches.
- The orbit builder reproduced both GLBs byte for byte. The production GLTFLoader parsed both offline, with orthographic resting extents of 1.12 and 1.08 times their listed lengths. CPU previews showed both ruler endpoints and annotations. The model lab could not start Chromium because macOS denied its Mach port registration, leaving production-browser rendering unverified.
- The 11 JPEG pairs regenerated byte for byte. Inspected contact sheets at thumbnail scale and corrected two unsupported glyphs.

## Open questions

- The remaining source and image review is concentrated in Developed entries. The main measurement link still goes to Wikipedia for 87 entries. Some older image files lack a per-image rights record.
- The Magellanic Stream arc depends on the assumed distance. Enough distance measurements along the trailing stream would support a physical three-dimensional length.
- More precise ALMA redshift data are linked from JADES-GS-z14-0. Its existing ruler remains a model of the original JWST redshift. A later change can recalculate the ruler and its provenance together for the ALMA value.
- The M87* display ID and name are preserved. A future naming review could distinguish the bright ring and black-hole shadow in the picker itself.
