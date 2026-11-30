---
id: new-item-images-1130
kind: audit
effort: xhigh
claims: images:new-items
---
# Images for items added without one

These displayed items have no image (`images/<dimension>_<name>.<ext>` plus
`images/thumbs/`, names sanitized as in `getCatalogImagePath` in `js/script.js`). Give each one
an accurate image:

- Prefer a real photograph or scientific figure under CC0, CC BY or public domain (NASA, NOAA,
  USGS, Wikimedia Commons with a verified license). Record source URL, author and license the
  same way existing images record theirs (find the image credit data the site uses and follow it).
- Where no honest photo exists (abstract quantities, correlations, rates), build a clean CC0
  diagram with a saved, deterministic script in `scripts/` (pattern:
  `scripts/build_energy_images.py`) that shows what the number means.
- Match the size and thumbnail format of existing images; keep files small.
- Do not change values or text. Run `python3 scripts/bump_versions.py` and the Checks.

Items (dimension, name):
- absorbed-dose: REFLECT research flight silicon dose
- absorbed-dose: Rice-seed irradiation experiment
- agricultural-density: Ecuador
- agricultural-density: Greece
- agricultural-density: Singapore
- agricultural-density: South Korea
- agricultural-density: Thailand
- angle: Annual aberration of starlight
- angle: Due west bearing
- angle: Golden angle
- angle: M87* emission ring diameter
- angle: Moon horizontal parallax
- angle: Proxima Centauri annual parallax
- charge: Laser printer toner grain charge
- charge: Thunderstorm raindrop charge
- charge: Uranium nucleus charge
- correlation: Anscombe’s quartet
- correlation: Celsius and Fahrenheit readings
- disease-rarity: Idiopathic pulmonary arterial hypertension, Scotland (2005)
- disease-rarity: Sickle cell disease at birth, 11 U.S. states (2016–2020)
- event-rate: 800-gigabit Ethernet bits
- event-rate: Broadcast audio samples
- event-rate: Cape Lookout Lighthouse flashes
- event-rate: Full moons
- event-rate: International Space Station orbits
- event-rate: Photons from a red helium-neon laser
- event-rate: Principal lunar tide
- flops: ASCI Red
- flops: Cray-2
- flops: IBM 704
- flops: Roadrunner
- historical-time: Antarctic ice sheet expansion
- historical-time: Early writing in Mesopotamia
- historical-time: Fire at Wonderwerk Cave
- historical-time: Great Oxidation Event
- historical-time: Messinian salinity crisis begins
- historical-time: One year ago
- historical-time: Sturtian Snowball Earth
- historical-time: Vesuvius buries Pompeii
- jerk: Apollo 11 first-stage cutoff
- jerk: AtmosFear drop-tower release
- jerk: Balder roller coaster crest
- jerk: Car crossing a pothole
- jerk: Car lane change on a test track
- jerk: Drone climb jerk limit
- jerk: Earth rotation at the equator
- jerk: Hospital bed backrest lifting
- jerk: Manual wheelchair braking test
- jerk: N700 Shinkansen departure from Nagoya
- jerk: Rutford Ice Stream tidal jerk
- jerk: Shadowboxing wrist jerk
- odor-concentration: Ethanol
- odor-concentration: Propane
- population-density: Falkland Islands
- population-density: Gibraltar
- population-density: Indonesia
- population-density: Malé (main island)
- population-density: New York City
- population-density: Nunavut
- population-density: Saudi Arabia
- population-density: World (land area)
- specific-heat: Deuterium
- specific-heat: Xenon
