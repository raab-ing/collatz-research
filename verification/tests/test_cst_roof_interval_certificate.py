import hashlib
import json
import unittest


class RoofIntervalCertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.load(open("data/cst-roof-interval-certificate-10781273.json"))

    def test_certified_range_and_margin(self):
        data = self.data
        self.assertEqual(data["schema"], "cst-roof-interval-certificate/v1")
        self.assertEqual(data["result"], "certified_no_roof_crossing_through_weight_10781273")
        theorem = data["theorem"]
        self.assertEqual(theorem["radius_X"], 710220447738)
        self.assertEqual(theorem["weight_end"], 10781273)
        scan = data["fixed_point_interval_tail_scan"]["result"]
        self.assertEqual(scan["start"], 2000001)
        self.assertEqual(scan["stop"], 10781273)
        self.assertEqual(scan["first_upper_crossing"], 0)
        self.assertEqual(scan["tail_best_upper_integer"], 710218098945)
        self.assertEqual(scan["tail_best_weight"], 2095907)
        self.assertEqual(scan["radius_margin"], 2348793)
        self.assertLess(scan["tail_best_upper_integer"], theorem["radius_X"])

    def test_exact_base_scan_covers_lower_weights(self):
        base = self.data["exact_integer_base_scan"]
        self.assertEqual(base["weight_range_inclusive"], [1, 2000000])
        self.assertEqual(base["result"]["first_weight"], -1)
        self.assertEqual(base["result"]["radius"], 710220447738)

    def test_validation_metadata(self):
        validation = self.data["implementation_validation"]["exact_integer_comparison"]
        self.assertEqual(validation["weight_range_inclusive"], [1, 5000])
        self.assertEqual(validation["block_sizes"], [1, 7, 16, 4096])
        self.assertEqual(validation["underestimates"], 0)
        self.assertEqual(validation["missing_weights"], 0)
        self.assertTrue(self.data["arithmetic_specification"]["alpha_constant_verified_against_mpmath"])

    def test_implementation_hashes_match_certificate(self):
        for path, meta in self.data["files"].items():
            digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
            self.assertEqual(digest, meta["sha256"], path)

    def test_source_uses_conservative_failure_modes(self):
        source = open("cst_roof_interval_scan.cpp", encoding="utf-8", newline="").read()
        self.assertIn("return qq>(u128)maxu?maxu:(u64)qq;", source)
        self.assertIn("if(uhi>=SCALE64) return ~u64(0);", source)
        self.assertIn("if(delta_lo==0)return ~u64(0);", source)
        self.assertIn("// Accumulate whole blocks independently.  This pass is race-free", source)


if __name__ == "__main__":
    unittest.main()
