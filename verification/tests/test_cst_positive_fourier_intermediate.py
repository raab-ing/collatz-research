import json
import unittest


class IntermediateFourierTests(unittest.TestCase):
    def test_primary_artifact(self):
        data = json.load(open("data/cst-positive-fourier-intermediate.json"))
        self.assertEqual(data["schema"], "cst-positive-fourier-intermediate/v1")
        self.assertEqual(len(data["rows"]), 6)
        for row in data["rows"]:
            self.assertGreater(row["first_crossing_count"], 0)

    def test_extended_unselected_lengths_are_small(self):
        data = json.load(open("data/cst-positive-fourier-intermediate-extended.json"))
        self.assertEqual(data["schema"], "cst-positive-fourier-intermediate-extended/v1")
        scales = []
        for row in data["rows"]:
            for c in row["coefficients"]:
                scale = c["scaled_by_sqrt_first_crossing"] if c["valuation2"] == 0 else c["scaled_by_sqrt_positive"]
                if scale is not None:
                    scales.append(scale)
        self.assertLess(max(scales), 0.27)
        self.assertLess(sorted(scales)[-2], 0.07)

    def test_extended_completion_ratio(self):
        data = json.load(open("data/cst-positive-completion-ratio-extended.json"))
        self.assertEqual(data["schema"], "cst-positive-completion-ratio-extended/v1")
        rows = data["rows"]
        self.assertEqual(rows[-1]["length"], 20000)
        self.assertAlmostEqual(rows[-1]["ratio"], 5.259915524565, places=9)
        self.assertLess(rows[0]["ratio"], rows[-1]["ratio"])


if __name__ == "__main__":
    unittest.main()
