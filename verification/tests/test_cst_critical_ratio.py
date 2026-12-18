import json
import unittest
from pathlib import Path


class CriticalRatioTests(unittest.TestCase):
    def test_artifact_zero_failures(self):
        data = json.loads(Path("data/cst-critical-ratio-upper-records.json").read_text())
        self.assertEqual(data["failures"], [])
        rows = data["rows"]
        self.assertGreaterEqual(len(rows), 9)
        by_length = {row["length"]: row for row in rows}
        self.assertTrue(by_length[149]["critical_equals_chord_count"])
        self.assertAlmostEqual(by_length[149]["critical_over_completion"], 0.18345357095344042)
        self.assertGreater(by_length[317]["critical_over_completion"], 0)


if __name__ == "__main__":
    unittest.main()
