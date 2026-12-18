import json
import unittest
from pathlib import Path


class PowerThreeResonanceTests(unittest.TestCase):
    def test_identity_artifact(self):
        data = json.loads(Path("data/cst-power-three-resonance.json").read_text())
        self.assertEqual(data["failures"], [])
        row = data["rows"][0]
        self.assertLess(row["termwise_max_error"], 1e-6)
        self.assertGreater(row["direct_population_normalized"], 0.25)
        self.assertLess(row["memory_width_over_3_shift"], 0.5)

    def test_extended_scan_and_endpoint_gap_artifacts(self):
        scan = json.loads(Path("data/cst-power-three-scan.json").read_text())
        rows = {row["length"]: row for row in scan["rows"]}
        self.assertAlmostEqual(rows[485]["r3_population_normalized"], 0.13598416744552042)
        gaps = json.loads(Path("data/cst-endpoint-gap-distribution.json").read_text())
        self.assertEqual(gaps["validation_failures"], [])
        grows = {row["length"]: row for row in gaps["rows"]}
        self.assertGreater(grows[149]["endpoint_first_factor_population_normalized"], 0.28)


if __name__ == "__main__":
    unittest.main()
