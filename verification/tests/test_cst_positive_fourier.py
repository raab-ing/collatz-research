import json
import unittest

from cst_positive_fourier import positive_residue_fourier
from cst_positive_fourier_highprecision import positive_residue_fourier_mp
from cst_positive_paths import positive_prefix_counts


class PositiveFourierTests(unittest.TestCase):
    def test_frequency_zero_matches_exact_counts(self):
        for L in (8, 12, 20):
            self.assertAlmostEqual(
                positive_residue_fourier(L, 0).real,
                positive_prefix_counts(L)[-1],
            )

    def test_highprecision_mode_one_zeros(self):
        self.assertLess(abs(positive_residue_fourier_mp(11, 1, precision=60)), 1e-40)
        self.assertLess(abs(positive_residue_fourier_mp(25, 1, precision=60)), 1e-40)
        self.assertGreater(abs(positive_residue_fourier_mp(20, 1, precision=60)), 1)

    def test_zero_length_artifact(self):
        data = json.load(open("data/cst-positive-fourier-mode1-highprecision-10-80.json"))
        zeros = [r["length"] for r in data["rows"] if r["apparent_exact_zero"]]
        self.assertEqual(
            zeros,
            [11, 14, 17, 19, 22, 25, 28, 30, 33, 36, 38, 41, 44, 47, 49, 52, 55, 57, 60, 63, 66, 68, 71, 74, 76, 79],
        )

    def test_zero_criterion_artifact(self):
        data = json.load(open("data/cst-positive-fourier-zero-theorem-check.json"))
        self.assertEqual(data["exceptions"], [])
        self.assertAlmostEqual(data["critical_fraction_threshold"], 0.6309297535714574)

    def test_mode_one_square_root_scaling(self):
        data = json.load(open("data/cst-positive-fourier-mode1-scaling-10-80.json"))
        self.assertLess(data["nonzero_scaled_max"], 1.13)
        self.assertAlmostEqual(data["nonzero_scaled_mean"], 0.14619564323894013)

    def test_critical_terminal_one_counts_are_first_crossing_counts(self):
        data = json.load(open("data/cst-positive-fourier-critical-counts-1-80.json"))
        rows = {r["length"]: r for r in data["rows"]}
        self.assertEqual(rows[40]["minimum_weight_end1"], 820236724)
        self.assertEqual(rows[27]["minimum_weight_end1"], 312455)
        self.assertEqual(rows[30]["minimum_weight_end1"], 0)

    def test_first_crossing_corrected_scaling(self):
        data = json.load(open("data/cst-positive-fourier-mode1-firstcrossing-scaling-10-80.json"))
        self.assertAlmostEqual(data["nonzero_scaled_max"], 3.257497055475343)
        small = json.load(open("data/cst-positive-fourier-small-odd-frequencies-10-80.json"))
        self.assertLess(small["summary"]["9"]["max_scaled"], 5.0)

    def test_extended_fourier_scaling_81_150(self):
        data = json.load(open("data/cst-positive-fourier-modes-81-150.json"))
        self.assertAlmostEqual(data["summary"]["1"]["max_scaled"], 0.8792265707639555)
        self.assertAlmostEqual(data["summary"]["3"]["mean_scaled"], 0.09243817296701427)


if __name__ == "__main__":
    unittest.main()
