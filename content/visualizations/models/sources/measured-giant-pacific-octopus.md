# Giant Pacific octopus arm span

This is a CC0 dimensioned illustration of a large *Enteroctopus dofleini*.
The pose spreads opposite second arms exactly 4.3 m tip to tip. The eyes,
crown, and mantle occupy the center, and the suckers face the underside.
The illustration represents a relaxed adult arm span, with no individual
specimen identity.

- Seattle Aquarium reports 12–14 ft for adults measured tip to tip in a
  relaxed pose. The upper end is 4.2672 m, or 4.3 m at catalog precision.
  The aquarium also reports approximately 200 suckers per arm. The build
  uses 200 in two staggered rows, spaced more closely toward the tips.
  [Seattle Aquarium species account](https://www.seattleaquarium.org/animal/giant-pacific-octopus/).
- Norman, Finn and Hochberg (2016), FAO Species Catalogue for Fishery
  Purposes 4(3), printed p. 124, gives arms 3–5 times dorsal mantle length,
  with pairs I and II longest, III slightly shorter, and IV shortest.
  The model uses the midpoint ratio of 4, giving a 0.5375 m dorsal
  mantle length from the 2.15 m mouth-to-tip radius of the straightest
  pair. The model places the shorter arm tips at 96% and 91% of that
  radius. The short curves, chosen angles, and changes in elevation
  describe one illustrative spread pose. FAO gives web depths of 18–28%
  of arm length and two rows of suckers. The web sectors apply depth
  targets within that band. Their fine distal margins are below the
  modeled detail. A dorsal mantle width of about 0.40 m (74% of dorsal
  mantle length) and a head width of about 0.27 m (50%) are estimated
  from Fig. 127, with no implied precision beyond approximate
  proportions. The mantle oval and skin ridges follow the account's
  description. The 0.29 m vertical mantle thickness, arm cross-sections,
  eye contours, sucker diameters and shading are illustrative estimates.
  The FAO publication is copyrighted. The builder uses factual
  measurements and recreates the geometry in code without reproducing
  the published art or text.
  [FAO catalogue, Fig. 127 and species account](https://www.fao.org/4/i3489e/i3489e.pdf#page=144),
  SHA-256 `24c31a489d4cd2a57c4ec2067ab43fd9ba18c6bc03b41a904676d40cd0105eb4`.

The old CC0 scan depicts a preserved octopus with its arms swept to one
side. It remains archived in the earlier handoff. The current GLB is
authored from the published proportions above.

The checked-in builder lofts the surfaces and writes metres directly
to the GLB. X measures the separation of the two second-arm tips. It
runs offline with the measurements transcribed above.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_animal_span_models.py measured-giant-pacific-octopus
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_animal_span_models.py --check measured-giant-pacific-octopus
```
