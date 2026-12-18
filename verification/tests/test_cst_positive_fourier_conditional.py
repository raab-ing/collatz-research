import json
import unittest

from cst_positive_fourier_conditional import (
    brute_conditional_fourier,
    conditional_positive_residue_fourier_mp,
)


class ConditionalPositiveFourierTests(unittest.TestCase):
    def test_artifact_validation_and_shape(self):
        data = json.load(open("data/cst-positive-fourier-conditional.json"))
        self.assertEqual(data["schema"], "cst-positive-fourier-conditional/v1")
        self.assertEqual(len(data["rows"]), 60)
        self.assertLess(data["max_validation_abs_difference"], 1e-12)

    def test_low_frequency_sqrt_cancellation_inside_cylinders(self):
        data = json.load(open("data/cst-positive-fourier-conditional.json"))
        scaled = [float(row["sqrt_completion_scaled"]) for row in data["rows"]]
        self.assertLess(max(scaled), 0.063)
        length300 = [float(row["sqrt_completion_scaled"]) for row in data["rows"] if row["length"] == 300]
        self.assertLess(max(length300), 1.5e-4)

    def test_independent_small_case(self):
        exact = brute_conditional_fourier(9, (1, 1, 0), 2)
        approx = conditional_positive_residue_fourier_mp(9, (1, 1, 0), 2, precision=50)
        self.assertLess(abs(approx - exact), 1e-12)


if __name__ == "__main__":
    unittest.main()
