# Queen Alexandra's Birdwing

The model uses the outlines and markings of the spread female *Ornithoptera alexandrae*
NHMUK013602433 (BMNH 102820). The displayed forewing tip-to-tip width is 260 mm, a span
reported for large females by Phillip R. Ackery in *The Biology Curator* 8, p. 11.
The photographed individual provides proportions. The source images' ruler gives a projected
span near 21 cm, so the model uses a uniformly enlarged copy of those proportions.
[Specimen record](https://data.nhm.ac.uk/object/02298469-d8ea-4599-90ea-3c02fb66ece2/1570665600000)
[Ackery, 1997](https://natsca.org/files/publications/The_Biology_Curator_Issue_08.pdf#page=11)

## Sources and licenses

Peter Wing, © The Trustees of the Natural History Museum, London, CC BY 4.0 for both photographs.
The edited textures retain that attribution. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

| Input | SHA-256 |
| --- | --- |
| [Dorsal original](https://upload.wikimedia.org/wikipedia/commons/7/78/013602433_Ornithoptera_alexandrae_dorsal_female.jpg) | `088ae4923b9ccd9b91407b65be2332b36c2fd890ed4ee2683d18197b8111c6bf` |
| [Ventral original](https://upload.wikimedia.org/wikipedia/commons/1/17/013602433_Ornithoptera_alexandrae_ventral_female.jpg) | `ae20d44fc920ef682ec8310279fbb823195b5999673f099990f87139c26d8004` |

[Full dorsal attribution](https://commons.wikimedia.org/wiki/File:013602433_Ornithoptera_alexandrae_dorsal_female.jpg)
[Full ventral attribution](https://commons.wikimedia.org/wiki/File:013602433_Ornithoptera_alexandrae_ventral_female.jpg)

## Geometry

- The four wing outlines and the body/antenna landmarks come from the dorsal photograph, sampled
  at 1,448 px wide. The traced forewing tips are 1,218 px apart across the main axis, giving the
  display conversion of 260/1,218 mm per pixel. The resulting projected head-to-abdomen length is
  about 83 mm. Other in-plane dimensions use the same factor.
- The builder triangulates each wing, fits the underside UVs from corresponding landmarks in both
  photographs and projects the cropped textures onto the wing surfaces. The ventral texture extends
  image colors past the photographed edges to cover small registration differences. The 0.6 mm
  separation between forewing and hindwing planes is an illustrative layer offset at the overlap.
  The wing surfaces have zero geometric thickness.
- The curved body uses the dorsal width profile and both photographs. Half-depth reaches an
  illustrative 6.4 mm at the thorax and 6 mm at the abdomen. The thin tubular antennae follow
  the dorsal traces. The legs folded against the specimen are visible in the ventral photograph
  and are represented by texture. The photos establish the mounted pose, along with the specimen's
  wear and small wing defects. The GLB embeds both textures as JPEGs.

## Rebuild

Use the project Python environment with NumPy, Pillow and SciPy, and Poppler `pdfimages` on `PATH`
for the beetle built by the same script. The builder downloads the pinned originals into the
supplied directory.

```sh
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_specimen_insect_models.py --source-dir /tmp/universe-scales-insect-inputs --register
/Users/ethan/Documents/GitHub/universe-scales/venv/bin/python scripts/build_specimen_insect_models.py --source-dir /tmp/universe-scales-insect-inputs --check
```
