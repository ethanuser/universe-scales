# Charge description and value audit

All 29 requested stubs now have concise descriptions, web sources and numeric source traces. Three additions cover gaps between nuclei and static electricity. Charge has 32 selectable items at Draft, with all 29 existing display IDs and names preserved. The dimension introduction explains why the same axis can show the magnitude of a net charge, a separated charge, a transfer or a battery's discharge capacity.

## Existing value changes

All values are in coulombs. The raw source traces give the specimen, product, measurement or assumptions used for each point.

| Item | Old value | New value | Numeric basis |
| --- | ---: | ---: | --- |
| Planck charge | 1.8755460372050785e−18 | 1.8755460384e−18 | Exact elementary charge divided by the square root of the 2022 fine-structure constant. [CODATA, Table XXXIII](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf#page=45) |
| Static cling from synthetic laundry | 5e−8 | 3.6e−7 | Example of a washed garment tumbled against acrylic at 20 °C and 40% relative humidity in a standard test. [KAKEN, JIS T 8118 garment result](https://www.kaken.or.jp/test/search/detail/104) |
| Static charge on a rubbed balloon | 1e−7 | 5e−7 | Initial winter reading for two small fur-rubbed balloons. Their mutual repulsion gives the geometric mean of their charge magnitudes. [Pantaleone preprint, Figure 2](https://arxiv.org/abs/2611.08521v1) |
| Van de Graaff generator dome charge | 1e−5 | 5.6e−6 | Isolated conducting sphere with a 12.5 cm radius at the manufacturer's approximate 400 kV maximum. [PASCO SE-8691](https://www.pasco.com/products/lab-apparatus/electricity-and-magnetism/electrostatics-and-electric-fields/van-de-graaff-generator-high-voltage) |
| Electric eel discharge packet charge | 0.002 | 3e−5 | Approximate integral of one strong current pulse through the arm in a juvenile eel's defensive volley. [Catania, Figure 2D](https://cdn.vanderbilt.edu/vu-wordpress-0/wp-content/uploads/sites/182/2018/04/19174939/2017-Power-Transfer-to-a-Human-during-an-Electric-Eel%E2%80%99s-Shocking-Leap.pdf#page=4) |
| Camera flash capacitor charge | 0.033 | 0.1155 | Magnitude per plate, 330 μF at 350 V, using a specified photoflash component. [FTCAP, axial case table](https://www.mersen.com/sites/default/files/files_imported_ep/Data%20Sheet_Axial%20photo%20flash%20capacitors.pdf) |
| Lightning bolt charge transfer | 5 | 5.2 | Median total charge of 93 first negative strokes from the Monte San Salvatore towers. [Berger et al., Table I](https://fkh.ch/wp-content/uploads/2014/07/1975_Berger_Coups-de-foudre-lightning-flashes_s.23-37.pdf#page=5) |
| Cloud-to-ground lightning charge | 10 | 7.5 | Median total charge of 94 complete negative flashes in the same survey. [Berger et al., Table I](https://fkh.ch/wp-content/uploads/2014/07/1975_Berger_Coups-de-foudre-lightning-flashes_s.23-37.pdf#page=5) |
| Transferred charge in a lightning stroke | 15 | 16 | Median impulse charge in 25 positive single-stroke flashes in the survey. The full-flash statistic uses 26 flashes and includes continuing current. [Berger et al., Table I](https://fkh.ch/wp-content/uploads/2014/07/1975_Berger_Coups-de-foudre-lightning-flashes_s.23-37.pdf#page=5) |
| Storm cloud charge separation | 100 | 30 | Midpoint of the estimated 10–50 C range for one polarity in an illustrative storm dipole. [Fuks, section 6.1](https://repository.library.noaa.gov/view/noaa/18888/noaa_18888_DS1.pdf#page=49) |
| Net charge in a thundercloud center | 30 | 100 | Magnitude of the main negative region inferred from field observations. [Christian, NASA CP-2145](https://ntrs.nasa.gov/api/citations/19800020464/downloads/19800020464.pdf#page=134) |
| Laptop battery total charge | 21600 | 14900 | Nominal estimate from 63 Wh divided by the 15.20 V pack voltage for the four-cell Latitude 5420 option. [Dell, Battery specifications](https://www.dell.com/support/manuals/en-us/latitude-5420-laptop/5420_sp14_setupspecs/battery?guid=guid-415979ac-ae81-4b5b-9137-4a1c6e51299a&lang=en-us) |
| Electric vehicle battery pack total charge | 675000 | 464400 | 129 Ah for the 2021 Taycan Performance Battery Plus. [Porsche, Taycan technical data](https://newsroom.porsche.com/dam/jcr:f0326d9f-b493-4d76-9a74-636daddc97a5/TaycanTechnicalSpecSheet20210304.pdf) |
| Utility-scale battery container total charge | 3600000 | 11016000 | Inferred from 10 parallel racks at 306 Ah each. The result agrees with 4,073 kWh at 1,331.2 V. [RCT Power CESS+ 4000 datasheet](https://www.rct-power.com/de/gewerbespeicher/downloads.html?cid=1798&file=files%2FDownload-Bereich%2FDownload+Bereich+DE%2F11_Gewerbespeicher%2FDatasheet.pdf) |

The Planck-charge display conversion moved from 5.331089733701478e17 to 5.3317806096249434e17 Planck charges per coulomb, the reciprocal of the corrected reference. [CODATA, Table XXXIII](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf#page=45)

The eel estimate uses the native 1,340 × 1,680 embedded figure from PDF page 4, extractable with `pdfimages -f 4 -l 4 -png eel.pdf eel-fig2`. The selected pulse peaks near x = 978. For each column from x = 969 to 986, the trace position is the red-weighted mean row, counting pixels at y ≥ 1400 where red exceeds green and blue by more than 55 and weighting by red minus green. The integral is the trapezoidal sum of 1650 minus that row, multiplied by 0.050 s per 140 pixels and 0.050 A per 268 pixels. The result is about 34 μC. Shifting the zero line by a pixel or varying the color threshold moves the estimate by only a few microcoulombs, so the scale shows one significant figure. [Catania, Figure 2D](https://doi.org/10.1016/j.cub.2017.08.034)

## Retained values and additions

- The elementary and alpha charges follow the SI value of e and the alpha's two protons. One mole of electrons retains the rounded magnitude of the exact Faraday constant. [BIPM](https://www.bipm.org/en/measurement-units/si-defining-constants), [EPA](https://www.epa.gov/radtown/radtown-radioactive-atom-teacher-information), [CODATA](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf#page=50)
- The doorknob shock uses an adult body model of 100 pF at 10 kV. The Tesla terminal uses 25 pF and a 2 MV peak within the published ranges. The defibrillator example represents 200 μF charged to its approximate 2 kV rating. The two Eaton cells are nominally 1 F and 10 F at 2.7 V. [NBS Technical Note 1314](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote1314.pdf#page=13), [Denicolai, section 2.1](https://www.eltem.fi/lthesis.pdf#page=22), [Philips patent](https://patents.google.com/patent/US20080319495A1/en), [Eaton, Technical Data 4376](https://www.eaton.com/content/dam/eaton/products/electronic-components/resources/data-sheet/eaton-hv-supercapacitors-cylindrical-cells-data-sheet.pdf)
- The coin, AA, tool, drone, phone, e-bike and starter battery ratings are 220 mAh, 2,000 mAh, 3 Ah, 5 Ah, 5 Ah, 15 Ah and 60 Ah respectively. The AA source specifies 400 mA to a 1.0 V cutoff, and the coin cell's standard discharge current is 0.2 mA with a 2.0 V cutoff. [Murata](https://www.murata.com/products/productdata/8801541062686/CR2032.pdf), [Energizer](https://energizer.com/wp-content/uploads/2024/09/nh15-2000.pdf), [Makita](https://makitatools.com/products/details/BL1830B/), [DJI](https://app-store.dji.com/product/dji-mavic-3-intelligent-flight-battery), [Samsung](https://www.samsung.com/levant/smartphones/galaxy-a/galaxy-a55-5g-awesome-lemon-256gb-sm-a556ezywmea/), [Ride1Up](https://ride1up.com/product/vorsa-battery/), [Varta](https://www.varta-automotive.com/apac/products/product/5604080543132)
- Added Uranium nucleus charge at 1.47400250328e−17 C for 92 protons, Laser printer toner grain charge at 2.22e−15 C for the negative Sample A mean, and Thunderstorm raindrop charge at 1e−11 C for a typical value near the sensitivity limit in a New Mexico storm-flight sample. [DOE training manual](https://www.energy.gov/documents/doe-hdbk-1122-99studyguidemodule103pdf), [Nakamura et al., Table 1](https://www.imaging.org/common/uploaded%20files/pdfs/Papers/1997/RP-0-68/2308.pdf), [Christian, NASA CP-2145](https://ntrs.nasa.gov/api/citations/19800020464/downloads/19800020464.pdf#page=135)

## Rebuild and checks

The changes cover Charge data, descriptions and generated exports.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python -m scripts.dataset.rebuild_dimension charge
node scripts/build_status.cjs
```

- Node passed all 285 tests. Python ran 189 tests with one skip and emitted resource warnings from the existing neuron builder.
- The dataset verifier passed with `--skip-determinism`. The scoped comparison checked all 32 values, source traces and Draft descriptions, all 29 prior display IDs, frontend and SQLite export parity, database integrity and foreign keys, and unchanged unrelated JSON and SQLite records.
- `build_status.cjs --check`, `bump_versions.py --check` and `git diff --check` passed. The description audit reported zero issues across all 32 Charge observations.

## Open questions

- The RCT datasheet labels 50.92 kWh as capacity per rack. The cell and pack specs give 50.92 kWh per 52-cell pack, and eight such packs per rack times ten racks agree with the stated 4,073 kWh system rating. A manufacturer clarification would resolve the label. [RCT Power datasheet](https://www.rct-power.com/de/gewerbespeicher/downloads.html?cid=1798&file=files%2FDownload-Bereich%2FDownload+Bereich+DE%2F11_Gewerbespeicher%2FDatasheet.pdf)
- The rubbed-balloon value comes from a preprint, and the garment example uses an acrylic-lined laboratory tumbler. The present figures describe those observations and conditions.
- The eel estimate uses the published figure. The original sampled current would allow more precise integration.
