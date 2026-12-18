import json
import unittest


class PositiveResidueOrderTests(unittest.TestCase):
    def test_census_counts_and_minima(self):
        data = json.load(open("data/cst-positive-residue-order-census-21-40.json"))
        self.assertTrue(data["all_counts_match"])
        rows = {r["length"]: r for r in data["rows"]}
        self.assertEqual(rows[21]["count"], 46611)
        self.assertEqual(rows[32]["count"], 41347483)
        self.assertEqual(rows[40]["count"], 6402835000)
        self.assertTrue(all(r["minimum"] == 27 for r in rows.values()))
        self.assertEqual(rows[40]["first10"][:7], [27, 31, 47, 63, 71, 91, 103])
        self.assertEqual(rows[40]["first10"][7:], [703, 1055, 1407])

    def test_odd_spacing_convention(self):
        data = json.load(open("data/cst-positive-residue-order-census-21-40.json"))
        row = next(r for r in data["rows"] if r["length"] == 40)
        self.assertAlmostEqual(row["mean_spacing"], 2**40 / 6402835000)
        self.assertAlmostEqual(row["minimum_over_mean"], 27 / row["mean_spacing"])

    def test_corrected_plateau_expectations(self):
        data = json.load(open("data/cst-positive-order-statistic-plateau.json"))
        sharp = next(r for r in data if r["X"] == 710220447738)
        row547 = next(r for r in sharp["rows"] if r["length"] == 547)
        self.assertAlmostEqual(row547["expected_positive_survivors"], 3.1450255296194847)
        self.assertEqual(sharp["lambda1_reference_length"], 578)

    def test_survival_tail_sampling_scale(self):
        data = json.load(open("data/cst-positive-survival-tail-crossover-analysis.json"))
        rows = {r["length"]: r for r in data["binomial_scale_analysis"]}
        self.assertAlmostEqual(rows[200]["ratio"], 1.002802337005687)
        self.assertLess(abs(rows[200]["z_binomial_scale"]), 0.2)
        self.assertAlmostEqual(rows[394]["observed"], 1)


if __name__ == "__main__":
    unittest.main()
