import hashlib
import json
import unittest


class RoofFirstCrossingCertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.load(open("data/cst-roof-first-crossing-certificate-10781274.json"))

    def test_first_crossing_theorem_metadata(self):
        data = self.data
        self.assertEqual(data["schema"], "cst-roof-first-crossing-certificate/v1")
        self.assertEqual(data["result"], "certified_first_roof_crossing_at_weight_10781274")
        theorem = data["theorem"]
        self.assertEqual(theorem["first_crossing_weight"], 10781274)
        self.assertEqual(theorem["first_crossing_layer_if_weight_minus_one"], 10781273)
        self.assertEqual(theorem["crossing_length"], 17087915)
        self.assertEqual(theorem["radius_X"], 710220447738)

    def test_exact_lower_integer_comparison(self):
        row = self.data["crossing_point_interval"]
        self.assertEqual(row["weight"], 10781274)
        self.assertEqual(row["lower_exceeds_radius_exact_integer"], 1)
        memlo = int(row["memory_lo"])
        delta_hi = row["delta_hi"]
        radius = row["radius"]
        self.assertGreater(memlo, radius * delta_hi)
        self.assertEqual(int(row["exact_lower_margin_fixed63_numerator_units"]), memlo - radius * delta_hi)
        self.assertGreater(row["lower_real_approx"], radius)

    def test_selected_exact_enclosure_validation(self):
        rows = self.data["implementation_validation"]["selected_exact_enclosures"]
        self.assertGreaterEqual(len(rows), 10)
        self.assertTrue(all(row["valid"] for row in rows))
        self.assertIn(5000, [row["weight"] for row in rows])

    def test_implementation_hashes_match_certificate(self):
        for path, meta in self.data["files"].items():
            digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
            self.assertEqual(digest, meta["sha256"], path)


if __name__ == "__main__":
    unittest.main()
