import json
import unittest
from pathlib import Path


class AdditiveMemoryScanTests(unittest.TestCase):
    def test_additive_memory_scan_validation(self):
        data = json.loads(Path("data/cst-additive-memory-scan.json").read_text())
        self.assertEqual(data["failures"], [])
        self.assertEqual(data["critical_ratio_validation_failures"], [])
        rows = {row["length"]: row for row in data["rows"]}
        self.assertAlmostEqual(rows[27]["memory_characteristic_abs"], 0.9361960983169804, places=12)
        self.assertAlmostEqual(rows[485]["memory_characteristic_abs"], 0.5110596256684662, places=12)
        self.assertAlmostEqual(rows[2593]["memory_characteristic_abs"], 0.4611009993684448, places=12)


if __name__ == "__main__":
    unittest.main()
