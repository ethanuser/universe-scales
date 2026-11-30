# Beckman Coulter TLA-100.3 Spin model

The manufacturer's fixed-angle catalog and k-factor note document 100,000 rpm, six positions, and 13 × 51 mm tube envelopes. The part page and user manual give a 30° angle to the drive axis and sample radii of 27.5 mm and 48.3 mm. The product store currently lists 110,000 rpm alongside 541,000 × g, which is the acceleration at 48.3 mm and 100,000 rpm. The Spin observation uses the documented 100,000 rpm operating point. [Beckman Coulter catalog](https://www.beckman.com/centrifuges/rotors/fixed-angle), [k-factor note](https://www.beckman.com/resources/reading-material/application-notes/using-k-factor-to-compare-rotor-efficiency), [part 349481](https://www.mybeckman.cn/centrifuges/rotors/fixed-angle/349481), [manufacturer manual mirror](https://manualzz.com/doc/7086663/tla-100.3-rotor)

The six cylindrical tube envelopes are drawn at their published inclination. The endpoints of the gold sample centerlines are at the two stated radial distances. Their axial separation is 20.8 / tan(30°) mm. The 51 mm envelope extends equally past the two chosen centerline endpoints. This centers a dimensional guide inside the envelope, with no claim about a particular meniscus or fill level. The 112 mm section disc, 19 mm shaft, bearing and base are illustrative. The upper bulk of the titanium rotor and all upper containment are omitted to show the tube positions.

Built in millimetres. The tube axes stay at 30° to the vertical +Y spindle and orbit with the rotor. The 51° off-axis view is for inspection and its clockwise projection is a display convention.

Original mesh and materials are CC0-1.0. The manufacturer material remains under its publisher's rights. The builder uses transcribed facts and no downloaded media.

Rebuild with the project Python environment via `python scripts/build_spin_models.py --register`. Run `python scripts/build_spin_models.py --check` to verify the GLB and registry.
