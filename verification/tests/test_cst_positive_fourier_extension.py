import json
import unittest


class PositiveFourierExtensionTests(unittest.TestCase):
    def test_extension_summary(self):
        data = json.load(open("data/cst-positive-fourier-modes-151-300.json"))
        self.assertEqual(data["schema"], "cst-positive-fourier-modes-151-300/v1")
        self.assertEqual(data["precision_digits"], 160)
        self.assertEqual(data["frequencies"], [1, 3])
        self.assertEqual(len(data["rows"]), 150)
        summary = data["summary"]
        self.assertEqual(summary["nonzero_coefficient_count"], 190)
        self.assertLess(summary["nonzero_scaled_max"], 0.2)
        self.assertLess(summary["nonzero_scaled_mean"], 0.02)
        self.assertEqual(summary["nonzero_scaled_max_row"][1:], [186, 1])

    def test_length_300_count_and_small_coefficients(self):
        data = json.load(open("data/cst-positive-fourier-modes-151-300.json"))
        row = next(r for r in data["rows"] if r["length"] == 300)
        self.assertEqual(row["critical_weight"], 190)
        self.assertEqual(
            row["first_crossing_count"],
            6206542678025330760041752690001599487835420188604033597109748906463205053156170491,
        )
        for coef in row["coefficients"]:
            self.assertLess(coef["scaled"], 0.0001)

    def test_power_law_analysis_below_random_exponent(self):
        analysis = json.load(open("data/cst-positive-fourier-scaling-analysis-81-300.json"))
        for freq in ["1", "3"]:
            fit = analysis["fits"][freq]["81-300"]
            self.assertLess(fit["beta_exponent"], 0.5)
            self.assertGreater(fit["beta_exponent"], 0.4)


if __name__ == "__main__":
    unittest.main()
