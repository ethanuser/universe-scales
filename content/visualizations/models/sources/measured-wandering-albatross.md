# Wandering albatross wingspan

The explorer shows a representative adult male *Diomedea exulans* with wings
spread 3.63 m from tip to tip. The wingspan comes from the male measured by the
USNS *Eltanin* party in the Tasman Sea on 18 September 1965. The rest of the
geometry combines species measurements and an aerodynamic plan view. The
1965 bird's individual shape is unknown.

- The 3.63 m wingspan is listed in the [Guinness record for the largest living bird wingspan](https://www.guinnessworldrecords.com/world-records/69469-largest-wingspan-of-any-living-species-of-bird).
- Shaffer, Weimerskirch and Costa (2001), Table 2, report adult-male means of
  3.11 m span, 0.626 m² wing area, 0.266 m shoulder width, 0.88 m maximum
  girth and 0.1696 m culmen (upper bill length). The model uses the width and
  bill length directly and takes torso radius as girth divided by 2π under
  the authors' circular cross-section assumption. The planform area, counting
  the rectangle between the wings, is 0.853 m², computed as
  `0.626 × (3.63 / 3.11)²` to retain the observed aspect ratio. The paper
  is copyrighted by the British Ecological Society. Only measurements are
  used. [Article](https://doi.org/10.1046/j.1365-2435.2001.00514.x) and
  [consulted PDF](https://www.cebc.cnrs.fr/wp-content/uploads/publipdf/2001/SFE15.pdf),
  SHA-256 `7f98c78c8676faaaf178715b79b6e7ca20be8d0744fca0ecb7d7e51fac9a7f31`.
- The roughly 1.283 m bill-tip-to-tail length and 0.254 m tail feather
  length come from the 50.50 and 10.00 inch field measurements for male
  specimen USNM 68949 (the feathers overlap the torso). The historical
  Smithsonian report is in the U.S. public domain.
  [Specimen table](https://repository.si.edu/server/api/core/bitstreams/c535e7ad-4de2-419a-a77a-ca294d9c001f/content).
- The wing stations are digitized from Witton and Habib (2010), Fig. 7A.
  Average corresponding left and right edge rows about image column 239,
  interpolate between stations, map the shoulder and tip stations to 0.133
  and 1.815 m, and scale the chord rows to the target integrated area. Loft
  those sections as one continuous wing. The figure is CC BY and the
  resulting model is distributed under CC BY 4.0 with credit to both authors.
  [Fig. 7](https://doi.org/10.1371/journal.pone.0013982.g007) and
  [consulted 996 × 667 PNG](https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0013982.g007),
  SHA-256 `2238061c485ee520bdf947dfcab8a180f221359d326113b41f80e8512e0e4282`.
- The wing loft uses 12% thickness at mid-chord as an illustrative value
  consistent with the 7–16% section-height-to-chord range in the scanned
  bird-wing study of Rader et al. (2020), Fig. 1. The symmetric shallow
  dihedral, curved section profile, torso and head contours and eye
  placement are illustrative. Adult plumage and bill colors follow the
  Australian Antarctic Program and Australian Museum accounts. The flight
  pose omits the tucked feet and individual feathers.
  [Wing study](https://doi.org/10.1093/icb/icaa126),
  [Australian Antarctic Program](https://www.antarctica.gov.au/about-antarctica/animals/flying-birds/wandering-albatross/),
  [Australian Museum](https://australian.museum/learn/animals/birds/wandering-albatross/).

The checked-in builder transcribes the numerical inputs, writes metres
directly to the GLB and uses X for the tip-to-tip measurement. It runs offline.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_animal_span_models.py measured-wandering-albatross
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_animal_span_models.py --check measured-wandering-albatross
```
