import json
import unittest


class DyckComparisonArtifactTests(unittest.TestCase):
    def test_extended_scan_artifact(self):
        data = json.load(open("data/cst-positive-fourier-weight-state-extended.json"))
        self.assertEqual(data["schema"], "cst-positive-fourier-weight-state/v1")
        self.assertEqual(data["state_count"], 295)
        self.assertEqual(len(data["rows"]), 1770)
        self.assertIn("mass_weighted_summary", data)

    def test_dyck_comparison_artifact(self):
        data = json.load(open("data/cst-positive-fourier-weight-state-dyck-compare.json"))
        self.assertEqual(data["schema"], "cst-positive-fourier-weight-state/v1")
        self.assertEqual(data["state_count"], 306)
        self.assertEqual(len(data["rows"]), 1770 + 66)
        rows = data["rows"]
        top = max((r for r in rows if r["sqrt_scaled"] is not None), key=lambda r: r["sqrt_scaled"])
        self.assertEqual(top["length"], 64)
        self.assertEqual(top["label"], "density_odd")
        self.assertAlmostEqual(top["sqrt_scaled"], 3.925143861153831, places=12)
        summary = {(x["label"], x["length"]): x for x in data["mass_weighted_summary"]}
        self.assertLess(summary[("density_odd", 233)]["mass_mean"], 0.04)


if __name__ == "__main__":
    unittest.main()
