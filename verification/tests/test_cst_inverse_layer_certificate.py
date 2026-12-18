import json
import unittest


class InverseLayerCertificateTests(unittest.TestCase):
    def test_certificate_components_align(self):
        cert = json.load(open("data/cst-inverse-floor-layer-certificate.json"))
        scan = json.load(open("data/cst-inverse-layer-scan-190537.json"))
        inverse = json.load(open("data/cst-positive-prefix-inverse-floor.json"))
        row = next(r for r in inverse["rows"] if int(r["seed_bound"]) == 10**11)
        self.assertEqual(row["max_positive_prefix_length"], 546)
        self.assertEqual(cert["positive_prefix_max_length"], 546)
        self.assertEqual(cert["inverse_floor_length"], 548)
        self.assertEqual(scan["first_weight"], 190537)
        self.assertEqual(scan["length"], 301994)
        first = cert["first_q0_over_D_at_or_above_radius"]
        self.assertEqual(first["weight"], scan["first_weight"])
        self.assertEqual(first["length"], scan["length"])
        self.assertEqual(cert["high_layer_stop_inclusive"], first["n"] - 1)
        low1 = json.load(open("data/cst-small-seed-verification-1-1000.json"))
        low2 = json.load(open("data/cst-small-seed-verification-1001-10000.json"))
        self.assertEqual(low1["bad_total"], 0)
        self.assertEqual(low2["bad_total"], 0)


if __name__ == "__main__":
    unittest.main()
