# Passenger-car wheel Spin model

205/60R16 is an available Michelin CrossClimate2 size. Using the label dimensions gives 205 mm nominal section width, a 16-inch (406.4 mm) bead-seat diameter and an unloaded nominal envelope of 406.4 + 2 × 205 × 0.60 = 652.4 mm. This calculation sets the envelope, independent of inflation, load, tread wear and normal product tolerances. The profile between those dimensions, tread guides, five spokes, valve, disc and fixed caliper are illustrative. [Michelin size list](https://www.michelinman.com/auto/tires/michelin-crossclimate-2), [Michelin markings guide](https://www.michelinman.com/auto/auto-tips-and-advice/tires-101/tire-markings-explained), [Brembo disc illustration](https://www.brembo.com/en/solutions/for-your-car/sport-disc)

The angular-velocity observation assumes a 0.32 m **effective rolling radius**. With ideal rolling, 60 mph = 26.8224 m/s, so dividing by 0.32 m gives 83.82 rad/s. Effective rolling radius controls the distance covered per turn and varies with load and inflation. The model uses the nominal tire shape. [NIST exact distance conversion](https://www.nist.gov/pml/us-surveyfoot/revised-unit-conversion-factors), [Michelin tire FAQs](https://www.michelinman.com/auto/assistance/michelin-faqs)

Built in metres. The wheel, tire and brake disc turn about their common horizontal local Z axle, viewed from the car's right with travel to the right. This gives clockwise motion. The hub carrier and caliper stay fixed in the frame. The 19° off-axis view exposes the section width and brake. Road translation is omitted.

Original mesh and materials are CC0-1.0. Manufacturer and NIST references are used for transcribed facts. The builder uses no downloaded media.

Rebuild with the project Python environment via `python scripts/build_spin_models.py --register`. Run `python scripts/build_spin_models.py --check` to verify the GLB and registry.
