#!/usr/bin/env python3
"""Build and register the measurement-based Length models (scripts/build_measured_models.py).

    ./venv/bin/python scripts/register_measured_models.py [name ...]

Writes each GLB to content/visualizations/models/, its provenance note to
content/visualizations/models/sources/<id>.md and its registry entry (via register_model.py).
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_measured_models as builder  # noqa: E402

CC0 = {"author": "Universe Scales", "license": "CC0-1.0",
       "license_url": "https://creativecommons.org/publicdomain/zero/1.0/"}

MODELS = {
    "great-pyramid": dict(item="Great Pyramid of Giza", representation="measured_reconstruction",
        source="https://www.ronaldbirdsall.com/gizeh/petrie/c7.html",
        basis_label="Petrie (1883), The Pyramids and Temples of Gizeh, ch. 7",
        presentation={"layout_width_factor": 2.2, "yaw": 30, "color_gain": 0.85},
        note="The Great Pyramid as built, from survey measurements: a square base 230.33 m on a side "
             "(Petrie's mean of the four casing-base sides) and an original height of 146.6 m, giving the "
             "measured face slope of about 51.8 degrees. Faces show the smooth Tura-limestone casing that "
             "has since been stripped; the capstone, the slight concavity of the faces (under 1 m) and the "
             "present-day stepped core are not modeled.",
        sources=["W. M. Flinders Petrie (1883), The Pyramids and Temples of Gizeh, chapter 7: casing base sides 230.25-230.45 m (mean 230.33 m), slope 51 deg 52 min.",
                 "M. Lehner and Z. Hawass (2017), Giza and the Pyramids: original height 146.6 m (280 royal cubits)."]),
    "inner-core": dict(item="Earth's Inner Core", representation="measured_reconstruction",
        source="https://doi.org/10.1016/0031-9201(81)90046-7",
        basis_label="PREM: Dziewonski & Anderson (1981)",
        presentation={"yaw": -45, "pitch": 12},
        note="Earth's solid inner core at the radius of the Preliminary Reference Earth Model, 1,221.5 km "
             "(2,443 km across), cut open by a quarter to show the innermost inner core, a central region about "
             "650 km in radius where seismic waves travel with a different directional dependence. Colors are "
             "illustrative of an iron-nickel solid near 5,000-6,000 K; the innermost-core boundary is a "
             "seismological estimate, not a sharp surface.",
        sources=["A. M. Dziewonski and D. L. Anderson (1981), Preliminary Reference Earth Model, Phys. Earth Planet. Inter. 25, 297: inner-core radius 1221.5 km.",
                 "J. Stephenson, H. Tkalcic and M. Sambridge (2021), Evidence for the innermost inner core, JGR Solid Earth 126, e2020JB020545: radius about 650 km."]),
    "kola-borehole": dict(item="Kola Superdeep Borehole", representation="measured_reconstruction",
        source="https://en.wikipedia.org/wiki/Kola_Superdeep_Borehole",
        basis_label="Kozlovsky (ed., 1984), The Superdeep Well of the Kola Peninsula",
        presentation={"layout_width_factor": 0.4, "yaw": 25},
        note="A slice of the rock column drilled by borehole SG-3, to its final depth of 12,262 m (1989). "
             "The upper 6,842 m are Proterozoic volcanic and sedimentary rocks of the Pechenga complex; below "
             "lie Archean gneisses, granites and amphibolites. The bottom-hole temperature was about 180 C. "
             "The hole itself is about 0.2 m wide and is drawn 40 m wide to be visible; the slab's width is "
             "arbitrary context.",
        sources=["Ye. A. Kozlovsky (ed., 1984/1987), The Superdeep Well of the Kola Peninsula, Springer: Proterozoic/Archean contact at 6,842 m.",
                 "Final depth 12,262 m (1989) and ~180 C bottom-hole temperature: summarized by the Kola SG-3 project reports and Wikipedia's cited sources."]),
    "dvd-tracks": dict(item="DVD Track Pitch", representation="specification_diagram",
        source="https://ecma-international.org/publications-and-standards/standards/ecma-267/",
        basis_label="ECMA-267 (DVD read-only disk)",
        presentation={"display_extent_factor": 4.6, "layout_width_factor": 4.4, "pitch": 62, "yaw": -20},
        note="Three tracks of a DVD data layer seen from above, at the standard 0.74 um track pitch. Pit and "
             "land lengths are whole multiples of the 0.133 um channel bit within the EFMPlus run-length "
             "limits (3T-11T and 14T), so the shortest pit is 0.40 um; the sequence is a deterministic "
             "random example, not real data. Pit width (~0.32 um) and depth (~105 nm, a quarter wavelength of "
             "650 nm light in polycarbonate) are typical values; pits are drawn as boxes.",
        sources=["ECMA-267 (2001), 120 mm DVD Read-Only Disk: track pitch 0.74 um, channel bit length 0.133 um (4.7 GB), run lengths 3T-11T and 14T."]),
    "bluray-tracks": dict(item="Blu-ray Track Pitch", representation="specification_diagram",
        source="https://en.wikipedia.org/wiki/Blu-ray",
        basis_label="Blu-ray Disc Association BD-ROM white paper",
        presentation={"display_extent_factor": 4.7, "layout_width_factor": 4.4, "pitch": 62, "yaw": -20},
        note="Three tracks of a Blu-ray data layer seen from above, at the standard 0.32 um track pitch. Pit "
             "and land lengths are whole multiples of the 74.5 nm channel bit (25 GB layer) within the 1-7PP "
             "run-length limits (2T-8T), so the shortest pit is 0.149 um; the sequence is a deterministic "
             "random example, not real data. Pit width (~0.14 um) and depth (~65 nm) are typical values; pits "
             "are drawn as boxes.",
        sources=["Blu-ray Disc Association, BD-ROM format white paper: track pitch 0.32 um, channel bit length 74.5 nm (25 GB), 1-7PP modulation (run lengths 2T-8T)."]),
    "ton618-horizon": dict(item="TON 618 Event Horizon", representation="derived_quantity",
        source="https://en.wikipedia.org/wiki/TON_618",
        basis_label="Ge et al. (2019): TON 618 mass 4.07e10 solar masses",
        presentation={},
        note="The event horizon of the quasar TON 618's black hole for a mass of 4.07e10 suns: a Schwarzschild "
             "radius r = 2GM/c^2 of 1.2e14 m, so 2.4e14 m (1,600 au) across. Drawn to the same scale in front of "
             "it are Neptune's orbit (30 au) and the heliopause where Voyager 1 crossed it (121.6 au). The "
             "horizon is not a surface one could see; the mass estimate is uncertain by a factor of a few.",
        sources=["X. Ge et al. (2019), AJ 157, 148: virial mass of TON 618, 4.07e10 solar masses.",
                 "Neptune's mean orbital radius 30.07 au (NASA); Voyager 1 crossed the heliopause at 121.6 au (Stone et al. 2013, Science 341, 150)."]),
    "lhc-ring": dict(item="Large Hadron Collider Ring", representation="measured_reconstruction",
        source="https://doi.org/10.1088/1748-0221/3/08/S08001",
        basis_label="Evans & Bryant (2008), LHC Machine, JINST 3 S08001",
        presentation={"pitch": 58, "yaw": 0, "layout_width_factor": 1.0},
        note="The Large Hadron Collider's ring at its design circumference of 26,659 m, rounded to the nearest meter, "
             "8.49 km across, with the four large experiments at their interaction points: ATLAS at Point 1, "
             "ALICE at 2, CMS at 5 and LHCb at 8. In front, the same length is laid out straight so it can be "
             "compared with the other items. The ring is drawn as a perfect circle; the real machine alternates "
             "eight curved arcs with eight straight sections. The tunnel, 3.8 m wide and 50 to 175 m underground, "
             "is drawn far wider so it can be seen.",
        sources=["L. Evans and P. Bryant (eds.) (2008), LHC Machine, JINST 3 S08001: circumference 26,658.883 m; eight arcs and eight straight sections; experiments ATLAS (IP1), ALICE (IP2), CMS (IP5), LHCb (IP8).",
                 "CERN, The Large Hadron Collider: tunnel 3.8 m in diameter, 50-175 m below ground."]),
    "spider-silk": dict(item="Spider Silk Fiber", representation="dimensioned_illustration",
        source="https://doi.org/10.1371/journal.pone.0000998",
        basis_label="Sponner et al. (2007): hierarchical organisation of spider dragline silk",
        presentation={"pitch": 12, "yaw": -30},
        note="A 3-micrometer dragline silk thread, cut across to show its structure: a core of protein "
             "fibrils aligned along the thread, wrapped in thin skin layers of glycoprotein and lipid. The "
             "diameter is the listed value; the fibril count, width and packing are illustrative. Real "
             "dragline threads range from about 1 to 5 micrometers depending on the spider and silk type.",
        sources=["A. Sponner et al. (2007), Composition and hierarchical organisation of a spider silk, PLoS ONE 2(10): e998: a fibrillar core of spidroins within skin layers of glycoproteins and lipids."]),
    "vivian-hailstone": dict(item="Vivian Hailstone", representation="dimensioned_illustration",
        source="https://www.weather.gov/abr/vivianhailstone",
        basis_label="NWS Aberdeen: diameter, circumference and weight as first measured",
        presentation={"pitch": 32, "yaw": -24},
        note="The United States record hailstone that fell at Vivian, South Dakota, on 23 July 2010, built from "
             "its three measurements: 8.0 inches (20.3 cm) across, 18.625 inches around and 1.9375 pounds. A ball "
             "8 inches across would measure 25 inches around, so the stone was a flattened, knobbly disc: the "
             "weight gives about 980 cubic centimeters of ice, which fits a body about 17 by 12 by 8 cm (the model holds 940) whose knobs "
             "reach the measured 8 inches. The knob layout and the ice layers are illustrative, not a scan.",
        sources=["NWS Aberdeen, SD: Vivian hailstone, 23 July 2010: diameter 8.0 in, circumference 18.625 in, weight 1.9375 lb, measured before further melting.",
                 "Hail ice density about 0.9 g/cm^3 gives 0.879 kg / 0.9 g/cm^3 = about 977 cm^3; the model encloses about 940 cm^3, within 5%."]),
    "nanotube-gate": dict(item="One-Nanometer Transistor Gate", representation="measured_reconstruction",
        source="https://doi.org/10.1126/science.aah4698",
        basis_label="Desai et al. (2016), Science 354, 99: MoS2 transistors with 1-nanometer gate lengths",
        presentation={"pitch": 10, "yaw": 12, "layout_width_factor": 1.25},
        note="The gate of the 2016 one-nanometer transistor was a single-walled carbon nanotube about 1 nm "
             "across: its diameter set how long a stretch of the molybdenum disulfide channel it controlled. "
             "Drawn here atom by atom as a (13,0) nanotube, 1.02 nm across, with carbon-carbon bonds of 0.142 nm. "
             "The paper's tube chirality is not specified; this one is chosen for its diameter. The channel, "
             "dielectric and contacts are not shown.",
        sources=["S. B. Desai et al. (2016), Science 354(6308), 99-102: MoS2 transistors with a single-walled carbon nanotube gate of about 1 nm diameter.",
                 "Zigzag (n,0) nanotube diameter d = n x 0.246 nm / pi; n = 13 gives 1.018 nm."]),
    # Angel Falls and Victoria Falls now use real terrain: scripts/build_sketchfab_terrain.py.
    "virgo-distance": dict(item="Distance to the Virgo Cluster", representation="measurement_diagram",
        source="https://doi.org/10.1086/509598",
        basis_label="Mei et al. (2007): ACS Virgo Cluster Survey distance, 16.5 Mpc",
        presentation={"yaw": 12, "layout_width_factor": 1.1},
        note="A ruler from the Milky Way to the center of the Virgo Cluster, 16.5 megaparsecs or about 54 million "
             "light-years, the distance the Hubble Space Telescope's ACS Virgo Cluster Survey measured from "
             "surface-brightness fluctuations of 84 of its galaxies. The giant elliptical M87 sits near the "
             "cluster's center. The cluster is itself about 2 Mpc deep, so its members range from roughly 15 to "
             "21 Mpc away. The endpoints are markers, not the galaxies' sizes, and the direction is not a sky direction.",
        sources=["S. Mei et al. (2007), ApJ 655, 144: mean Virgo Cluster distance 16.5 +/- 0.1 (random) +/- 1.1 (systematic) Mpc."]),
    "hubble-radius": dict(item="Hubble Radius", representation="derived_quantity",
        source="https://doi.org/10.1051/0004-6361/201833910",
        basis_label="c / H0; Planck 2018 gives H0 = 67.4 km/s/Mpc",
        presentation={"yaw": 0, "layout_width_factor": 1.1},
        note="The Hubble radius is the speed of light divided by the Hubble constant: the distance at which "
             "galaxies recede, through cosmic expansion, at the speed of light today. The listed 1.36e26 m (14.4 "
             "billion light-years) corresponds to H0 = 68 km/s per megaparsec. Planck's 2018 value of 67.4 gives "
             "14.5 billion light-years, while the local distance-ladder value of about 73 gives 13.4, the 'Hubble "
             "tension'. A quarter of the Hubble sphere is drawn; it is not an edge of the universe, and light from "
             "beyond it still reaches us.",
        sources=["Planck Collaboration (2020), A&A 641, A6: H0 = 67.4 +/- 0.5 km/s/Mpc.",
                 "A. G. Riess et al. (2022), ApJL 934, L7: H0 = 73.0 +/- 1.0 km/s/Mpc.",
                 "c / H0 = 299,792.458 km/s / 68 km/s/Mpc = 4,409 Mpc = 14.4 billion light-years = 1.36e26 m."]),
    "lituya-runup": dict(item="Lituya Bay Megatsunami", representation="dimensioned_illustration",
        source="https://doi.org/10.3133/pp354C",
        basis_label="Miller (1960), USGS Professional Paper 354-C: run-up to 1,720 ft",
        presentation={"pitch": 0, "yaw": 0, "layout_width_factor": 1.2},
        note="On 9 July 1958 an earthquake shook about 30 million cubic meters of rock into Gilbert Inlet at the "
             "head of Lituya Bay, Alaska. The water it threw out ran up the spur on the opposite shore to 524 m "
             "(1,720 ft), the highest wave run-up on record, stripping the forest and soil and leaving a sharp "
             "trimline between bare ground and the trees above. The trimline's height is to scale. The slope's "
             "angle, gullies and crest are illustrative, and the trimline is drawn level at its maximum; around "
             "the bay it was lower, falling to tens of meters near the entrance.",
        sources=["D. J. Miller (1960), Giant waves in Lituya Bay, Alaska, USGS Professional Paper 354-C: maximum run-up altitude 1,720 ft on the spur southwest of Gilbert Inlet; rockslide about 40 million cubic yards (30.6 million m^3)."]),
    "fermi-bubbles": dict(item="Fermi Bubbles", representation="dimensioned_illustration",
        source="https://doi.org/10.1088/0004-637X/724/2/1044",
        basis_label="Su, Slatyer & Finkbeiner (2010); NASA Fermi: 25,000 ly north and south",
        presentation={"pitch": 8, "yaw": 0},
        note="The Fermi bubbles: two lobes of gamma-ray light found in 2010 in Fermi Gamma-ray Space Telescope "
             "data, reaching about 25,000 light-years above and below the center of the Milky Way, 50,000 in "
             "all. Each is about 20,000 light-years wide, about 40 degrees of sky at the center's distance. They "
             "were probably blown out by an outburst from the central black hole or a burst of star formation "
             "a few million years ago. We see them from inside the disk, so only their outline on the sky is "
             "measured; their depth is drawn equal to their width. The galactic disk is cut at 25,000 light-years, "
             "half its true radius.",
        sources=["M. Su, T. R. Slatyer and D. P. Finkbeiner (2010), ApJ 724, 1044: bubbles extend about 50 degrees above and below the Galactic center, about 40 degrees wide in longitude.",
                 "NASA (9 November 2010), NASA's Fermi Telescope Finds Giant Structure in our Galaxy: the bubbles extend 25,000 light-years north and south of the galactic center."]),
    "jades-distance": dict(item="JADES-GS-z14-0", representation="derived_quantity",
        source="https://doi.org/10.1038/s41586-024-07860-9",
        basis_label="Carniani et al. (2024): spectroscopic redshift 14.32",
        presentation={"yaw": 12, "layout_width_factor": 1.1},
        note="A ruler to JADES-GS-z14-0, one of the most distant galaxies known, found by the James Webb Space "
             "Telescope at redshift 14.32. Its light left about 290 million years after the Big Bang and traveled "
             "13.5 billion years, but space expanded meanwhile, so the galaxy is now about 33.8 billion "
             "light-years away (its comoving distance, for the Planck 2018 cosmology). When the light set out, "
             "the galaxy was only about 2.2 billion light-years from where the Milky Way would form. The "
             "endpoints are markers, not the galaxy's size; the direction is not a sky direction.",
        sources=["S. Carniani et al. (2024), Nature 633, 318: JADES-GS-z14-0 at spectroscopic redshift 14.32.",
                 "Comoving distance for H0 = 67.66, Omega_m = 0.311 (Planck 2018): 10,365 Mpc = 3.20e26 m (integrated numerically)."]),
    "porphyrion": dict(item="Porphyrion", representation="dimensioned_illustration",
        source="https://doi.org/10.1038/s41586-024-07879-y",
        basis_label="Oei et al. (2024): a 7-megaparsec black-hole jet system",
        presentation={"pitch": 12, "yaw": 0},
        note="Porphyrion, the largest known pair of black-hole jets: radio jets launched from a galaxy about "
             "7.5 billion light-years away that stretch about 7 megaparsecs (23 million light-years) end to end, "
             "found in LOFAR radio images. Their measured span on the sky is 6.43 Mpc; 7 Mpc allows for their "
             "tilt. The Milky Way, 0.03 Mpc across, would be smaller than the host galaxy dot. The length is to "
             "scale; the bends, widths and lobe shapes are illustrative.",
        sources=["M. S. S. L. Oei et al. (2024), Nature 633, 537: projected length 6.43 Mpc, estimated total about 7 Mpc, host at redshift 0.896."]),
    "andromeda-halo": dict(item="Andromeda Gas Halo", representation="dimensioned_illustration",
        source="https://doi.org/10.3847/1538-4357/aba49c",
        basis_label="Lehner et al. (2020), Project AMIGA: halo to 1.3 million light-years",
        presentation={"pitch": 30, "yaw": 0},
        note="Andromeda's halo of thin, ionized gas, which Hubble traced in the ultraviolet absorption it leaves "
             "in the light of 43 background quasars: it reaches about 1.3 million light-years from the galaxy, "
             "and 2 million in some directions, about halfway to the Milky Way. Andromeda's starry disk is drawn "
             "to the same scale inside it. The halo is drawn as a sphere thinning outward; its real shape and "
             "density between the sightlines are not measured, and the gas is far too faint to see by eye.",
        sources=["N. Lehner et al. (2020), ApJ 900, 9 (Project AMIGA): circumgalactic gas detected to about 1.3 million light-years (400 kpc), 2 million in places.",
                 "Andromeda disk diameter: the catalog's Andromeda Galaxy Diameter, 151,858 light-years."]),
    "milky-way-bar": dict(item="Milky Way Central Bar", representation="dimensioned_illustration",
        source="https://doi.org/10.1093/mnras/stv745",
        basis_label="Wegg, Gerhard & Portail (2015): long bar half-length 5.0 kpc, angle 28-33 degrees",
        presentation={"pitch": 62, "yaw": 0},
        note="The bar of old stars through the middle of the Milky Way, seen from above: about 10 kiloparsecs "
             "(32,000 light-years) end to end, its half-length of 5.0 kpc measured from counts of red clump "
             "giants, and angled about 28 degrees from the line toward the Sun, which lies 8.2 kpc from the "
             "center. In the middle it thickens into the boxy, peanut-shaped bulge. Other methods give shorter "
             "bars. The stars are a smooth model drawn to those dimensions, not a catalog; the surrounding disk "
             "is cut at the bar's ends.",
        sources=["C. Wegg, O. Gerhard and M. Portail (2015), MNRAS 450, 4050: long bar half-length 5.0 +/- 0.2 kpc, bar angle 28-33 degrees.",
                 "GRAVITY Collaboration (2019): Sun-Galactic center distance 8.18 kpc."]),
    "ic1101": dict(item="IC 1101", representation="dimensioned_illustration",
        source="https://en.wikipedia.org/wiki/IC_1101",
        basis_label="Outer stellar edge about 260 kpc from the center (deep imaging)",
        presentation={"pitch": 10, "yaw": 0},
        note="IC 1101, the giant elliptical galaxy at the center of the galaxy cluster Abell 2029, about a billion "
             "light-years away. Deep imaging traces its faint stellar outskirts to about 260 kiloparsecs from its "
             "center, 520 kpc (1.7 million light-years) across, though its light fades smoothly into the "
             "cluster's and there is no sharp edge. The Milky Way's disk is drawn to the same scale. The stars are "
             "a smooth model, concentrated to the center and elongated like the galaxy's projected shape, not a catalog.",
        sources=["Catalog definition: a characteristic outer stellar edge about 260 kpc from the center from deep imaging (as summarized by Wikipedia, IC 1101).",
                 "Milky Way disk: the catalog's Galaxy Diameter, 100,000 light-years (30.7 kpc)."]),
    "typhoon-tip": dict(item="Typhoon Tip", representation="dimensioned_illustration",
        source="https://www.metoc.navy.mil/jtwc/products/atcr/1979atcr.pdf",
        basis_label="JTWC 1979 Annual Typhoon Report: gale-force winds 2,220 km across",
        presentation={"pitch": 55, "yaw": 0},
        note="Typhoon Tip at its peak on 12 October 1979, the largest tropical cyclone on record: its gale-force "
             "winds spanned 2,220 km (1,380 miles), and its central pressure fell to 870 hPa, also a record. To "
             "scale, the storm is a thin film: its clouds rise only about 15 km, under 1% of its width. The "
             "diameter is to scale; the spiral bands, the eye and the cloud edge are illustrative, not a "
             "satellite image.",
        sources=["Joint Typhoon Warning Center, 1979 Annual Tropical Cyclone Report: Tip's circulation of gale-force winds about 2,220 km in diameter; minimum sea-level pressure 870 hPa on 12 October 1979."]),
}


def main(names):
    for name in names or MODELS:
        meta = MODELS[name]
        model_id = f"measured-{name}"
        with tempfile.TemporaryDirectory() as tmp:
            glb = Path(tmp) / f"{model_id}.glb"
            _, info = builder.BUILDERS[name](glb)
            notes = ROOT / "content/visualizations/models/sources" / f"{model_id}.md"
            notes.write_text(f"# {meta['item']} ({model_id})\n\n{meta['note']}\n\n## Sources\n\n" +
                             "".join(f"- {line}\n" for line in meta["sources"]) +
                             f"\nBuilt by `scripts/build_measured_models.py {name}` (CC0). Geometry is set by the "
                             "numbers above; nothing is scaled by eye.\n")
            presentation = {"reference_size": info["reference_size"], "measure_axis": info["measure_axis"],
                            **meta["presentation"]}
            entry = {"id": model_id, **CC0, "source": meta["source"], "basis_url": meta["source"],
                     "basis_label": meta["basis_label"], "link_label": "Model basis",
                     "license_files": ["licenses/CC0-1.0.txt", f"sources/{model_id}.md"],
                     "matches": {"length": [meta["item"]]}, "geometry": "mesh",
                     "representation": meta["representation"], "presentation": presentation,
                     "note": meta["note"], "processing": {"script": "scripts/build_measured_models.py", "model": name}}
            if meta.get("replaces"):
                entry["replaces"] = meta["replaces"]
            entry_path = Path(tmp) / "entry.json"
            entry_path.write_text(json.dumps(entry))
            out = subprocess.run([sys.executable, str(ROOT / "scripts/register_model.py"), str(entry_path), str(glb)],
                                 cwd=ROOT, capture_output=True, text=True)
            print((out.stdout or out.stderr).strip().splitlines()[-1])


if __name__ == "__main__":
    main(sys.argv[1:])
