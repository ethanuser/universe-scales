import gzip
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_tahoe_bathymetry as tahoe  # noqa: E402


class TahoeGridTests(unittest.TestCase):
    def test_reader_discards_padding_at_each_row_and_retains_valid_depths(self):
        nodata = -3.402823e38
        rows = [(1800, nodata, 1600, nodata, nodata), (1400, 1750, 1850, nodata, nodata)]
        text = "EXP  0 sample\nGRD  2\n         3         2 2\n10 10\n0 0\n30 20\n"
        text += "".join("".join(f"{v:14.7E}" for v in row) + "\n" for row in rows) + "EOG\nEOS\n"
        compressed = gzip.compress(text.encode("ascii"))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "sample.e00.gz")
            path.write_bytes(compressed)
            with patch.multiple(tahoe, SOURCE_SHA256=hashlib.sha256(compressed).hexdigest(), ROWS=2, COLS=3):
                np.testing.assert_array_equal(tahoe.read_depths(path), [[99, 0, 299], [499, 149, 49]])

    def test_unknown_source_fails_before_parsing(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "wrong.e00.gz")
            path.write_bytes(b"not the survey")
            with self.assertRaisesRegex(ValueError, "checksum"):
                tahoe.read_depths(path)
