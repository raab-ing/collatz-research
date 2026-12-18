import json
import unittest
from pathlib import Path

from cst_critical_fourier import critical_record_fourier, brute_critical_fourier


class CriticalFourierTests(unittest.TestCase):
    def test_artifact_zero_validation_failures(self):
        data = json.loads(Path("data/cst-critical-fourier.json").read_text())
        self.assertEqual(data["schema"], "cst-critical-fourier/v2")
        self.assertEqual(data["validation_failures"], [])
        rows = {row["length"]: row for row in data["rows"]}
        self.assertAlmostEqual(rows[149]["critical_normalized"], 0.0280746, places=6)
        self.assertLess(rows[485]["critical_normalized"], 1e-4)

    def test_small_bruteforce_agreement(self):
        for length, weight in [(2, 1), (5, 3), (8, 5)]:
            exact = critical_record_fourier(length, weight, 1)
            brute, count, _ = brute_critical_fourier(length, weight, 1)
            self.assertLess(abs(exact - brute), 1e-10)
            self.assertGreater(count, 0)

    def test_spectrum_sample_summary(self):
        data = json.loads(Path("data/cst-critical-spectrum-sample.json").read_text())
        rows = {row["length"]: row for row in data["rows"]}
        self.assertAlmostEqual(rows[149]["median_normalized"], 0.023546007706099478)
        self.assertEqual(len(rows[149]["samples"]), 30)


if __name__ == "__main__":
    unittest.main()
