import json
import unittest
from pathlib import Path


class MemoryFamilyScanTests(unittest.TestCase):
    def test_scan_is_validated(self):
        data = json.loads(Path("data/cst-memory-family-scan.json").read_text())
        self.assertEqual(data["failures"], [])
        self.assertGreaterEqual(data["valid_rows"], 500)
        errors = [row["complex_error"] for row in data["validation_rows"]]
        self.assertTrue(errors)
        self.assertLess(max(errors), 2e-11)
        summary3 = next(row for row in data["summaries"] if row["gap_sum"] == 3)
        last = next(row for row in summary3["selected"] if row["length"] == 15241)
        self.assertAlmostEqual(last["char_abs"], 0.451025948, places=7)


if __name__ == "__main__":
    unittest.main()
