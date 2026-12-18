import json
import unittest
from pathlib import Path


class JointResonanceScanTests(unittest.TestCase):
    def test_joint_scan_validation_and_large_rows(self):
        data = json.loads(Path("data/cst-joint-resonance-scan.json").read_text())
        self.assertEqual(data["failures"], [])
        rows = {row["length"]: row for row in data["rows"]}
        self.assertAlmostEqual(rows[27]["resonance_population_normalized"], 0.30493317148905796, places=12)
        self.assertAlmostEqual(rows[485]["resonance_population_normalized"], 0.1359841674455286, places=12)
        self.assertAlmostEqual(rows[1539]["resonance_population_normalized"], 0.12382277769409754, places=12)
        self.assertAlmostEqual(rows[2593]["resonance_population_normalized"], 0.12162002168282486, places=12)


if __name__ == "__main__":
    unittest.main()
