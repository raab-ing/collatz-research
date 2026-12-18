import json
import unittest


class InverseLayerCertificate400kTests(unittest.TestCase):
    def test_components_align_for_weight400000_certificate(self):
        cert = json.load(open("data/cst-inverse-floor-layer-certificate-400k.json"))
        scan = json.load(open("data/cst-positive-prefix-extremum-q0max400k.json"))
        roof = json.load(open("data/cst-inverse-layer-scan-400000.json"))
        floorcheck = json.load(open("data/cst-inverse-layer-scan-400000-floorcheck.json"))
        self.assertEqual(scan["max_positive_prefix_length"], 546)
        self.assertEqual(scan["argmax_seed"], 12235060455)
        self.assertEqual(cert["inverse_floor_length"], 548)
        self.assertLess(cert["inverse_floor_length"], cert["minimum_high_layer_length"])
        self.assertEqual(roof["weight_stop"], 400000)
        self.assertEqual(roof["first_weight"], -1)
        self.assertEqual(floorcheck["first_weight"], 190537)
        self.assertEqual(cert["high_layer_stop_inclusive"], 399999)
        low1 = json.load(open("data/cst-small-seed-verification-1-1000.json"))
        low2 = json.load(open("data/cst-small-seed-verification-1001-10000.json"))
        self.assertEqual(low1["bad_total"], 0)
        self.assertEqual(low2["bad_total"], 0)


if __name__ == "__main__":
    unittest.main()
