# Titan Beetle

The model depicts the male *Titanus giganteus* collected on 12 January 2019 at Montagne de Kaw,
French Guiana. Kodrík and colleagues report a body length of 155 mm in sections 2.1 and 3.1.
The rendered reference runs along the body from the mandibles to the rear of the paired wing covers.
Antennae and legs are outside that measurement. [Kodrík et al., 2020](https://doi.org/10.3390/insects11020120)

## Source and license

The textures and projected geometry are adapted from Kodrík et al., Figure S1, © 2020 the authors,
licensed CC BY 4.0. Input `titan-s1.pdf` SHA-256 is
`6f2eab4f5a8113090bc03ec6e0b4e4965defd75997ac94edad28324ca75a24bc`.
[Original supplement](https://mdpi-res.com/d_attachment/insects/insects-11-00120/article_deploy/insects-11-00120-s001.pdf)
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Geometry

- The dorsal body spans rows 82 through 413 in the first embedded image of Figure S1. The projected
  conversion is 155/331 mm per pixel. Transverse body widths, the lateral points of the pronotum and
  the two antenna and six leg centerlines come from panel A. The widest body section is about 57 mm
  in this projection. The paper's head measurements of 35 mm long including mandibles and 23 mm
  wide provide a check on scale. The head is foreshortened in panel A, so the model uses the visible
  outline as photographed. The projected antenna curves are consistent with the reported length of
  roughly half the body length.
- The front view in panel C constrains the broad body cross-section, with its 10 mm bar as a guide.
  There is no calibrated lateral series. The elliptical sections reach an illustrative 26 mm overall
  depth across the fullest part of the body. The feet sit about 14 mm below the midplane of the body
  in the illustrated pose. Depth, curvature between the views and the fine shapes of the joints are
  approximate. The wing covers stay in the closed position shown in panel A.
- The builder extracts the original JPEG with Poppler, traces anatomical stations in the dorsal
  and ventral views, and interpolates the section widths and appendage paths. It projects the two
  photo crops onto opposite sides and samples dorsal colors for the appendages. The 155 mm body
  and projected widths use a single scale factor. The GLB embeds a cropped JPEG and plain glTF meshes.

## Rebuild

Use the project Python environment with NumPy, Pillow and SciPy, and Poppler `pdfimages` on `PATH`.
The builder downloads its pinned originals into the supplied directory and also builds the birdwing.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_specimen_insect_models.py --source-dir /tmp/universe-scales-insect-inputs --register
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_specimen_insect_models.py --source-dir /tmp/universe-scales-insect-inputs --check
```
