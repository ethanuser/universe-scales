# Golf ball volume (innerscene-golf-ball)

[Innerscene's Golf ball](https://www.innerscene.com/tools/library/3d-parts/golf-ball-4346797c), CC0 1.0. The dimples are authored shading, not measured depressions. The mesh has a 42.67 mm diameter on all three axes; the explorer displays it at that scale. The listed 40.68 mL is the smooth outer sphere from the [USGA and R&A minimum 1.680-inch diameter](https://www.randa.org/roe/the-rules-of-equipment/part-4-conformance-of-balls), not a measured displacement of a specific ball.

The 799,596-byte GLB is unchanged, with 9,408 triangles and no decoder requirement. Source SHA-256: `8e80c2ace8a1d92b0e4637a061b2f94ed3365ef9a734f025c18b9ec539eb2d83`.

```sh
curl -fL 'https://files.innerscene.com/library/golf-ball-4346797c/f7f037600b920ab7efd6/golf-ball.glb' -o /tmp/golf-ball.glb
shasum -a 256 /tmp/golf-ball.glb
./venv/bin/python scripts/register_model.py handoff/area-volume-1126/golf-ball.entry.json /tmp/golf-ball.glb --dimension volume
```
