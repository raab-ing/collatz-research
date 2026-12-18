import json
import unittest


class PositivePrefixCompletionTests(unittest.TestCase):
    def test_coarse_factorization_validation(self):
        data = json.load(open("data/cst-positive-prefix-completion.json"))
        self.assertEqual(data["schema"], "cst-positive-prefix-completion/v1")
        self.assertLess(data["max_validation_abs_difference"], 1e-8)
        self.assertGreaterEqual(len(data["validation_rows"]), 18)

    def test_prefix_bias_and_mod8_mode_prediction(self):
        data = json.load(open("data/cst-positive-prefix-completion.json"))
        row = next(r for r in data["prefix_bias_rows"] if r["length"] == 300)
        self.assertAlmostEqual(row["prefixes"]["110"]["fraction"], 0.16164879967533616)
        self.assertAlmostEqual(row["prefixes"]["111"]["fraction"], 0.8383512003246638)
        self.assertAlmostEqual(row["ratio_111_to_110"], 5.186250699098614)
        self.assertAlmostEqual(row["mod8_mode_fraction_prediction"], 0.6767024006493277)

    def test_prediction_matches_spectrum_sample(self):
        completion = json.load(open("data/cst-positive-prefix-completion.json"))
        spectrum = json.load(open("data/cst-positive-fourier-spectrum-sample.json"))
        for length in (40, 80, 149, 186, 262, 300):
            crow = next(r for r in completion["prefix_bias_rows"] if r["length"] == length)
            srow = next(r for r in spectrum["rows"] if r["length"] == length)
            coef = next(c for c in srow["coefficients"] if c["label"] == "coarse_high_power")
            self.assertAlmostEqual(coef["normalized_by_positive_count"], crow["mod8_mode_fraction_prediction"], places=12)


if __name__ == "__main__":
    unittest.main()
