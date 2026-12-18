import json
import unittest


class InverseLayerCertificate1mTests(unittest.TestCase):
    def test_radius_inverse_floor_and_roof_scan_align(self):
        cert = json.load(open("data/cst-inverse-floor-layer-certificate-1m.json"))
        scan = json.load(open("data/cst-positive-prefix-extremum-q0max400k.json"))
        roof = json.load(open("data/cst-inverse-layer-scan-1000000.json"))
        self.assertEqual(cert["radius"], scan["seed_bound"])
        self.assertEqual(scan["max_positive_prefix_length"], 546)
        self.assertEqual(cert["inverse_floor_length"], 548)
        self.assertLess(cert["inverse_floor_length"], cert["minimum_high_layer_length"])
        self.assertEqual(roof["weight_stop"], 1000000)
        self.assertEqual(roof["first_weight"], -1)
        self.assertEqual(cert["high_layer_stop_inclusive"], 999999)


if __name__ == "__main__":
    unittest.main()
