import json
import unittest


class InverseLayerCertificate10781273Tests(unittest.TestCase):
    def test_inverse_floor_roof_components_align(self):
        cert = json.load(open("data/cst-inverse-floor-layer-certificate-10781273.json"))
        positive = json.load(open("data/cst-positive-prefix-extremum-q0max400k.json"))
        roof = json.load(open("data/cst-roof-interval-certificate-10781273.json"))
        cross = json.load(open("data/cst-roof-first-crossing-certificate-10781274.json"))
        self.assertEqual(cert["schema"], "cst-inverse-floor-layer-certificate/v2")
        self.assertEqual(cert["radius"], positive["seed_bound"])
        self.assertEqual(positive["max_positive_prefix_length"], 546)
        self.assertEqual(cert["inverse_floor_length"], 548)
        self.assertLess(cert["inverse_floor_length"], cert["minimum_high_layer_length"])
        self.assertEqual(cert["high_layer_stop_inclusive"], 10781272)
        self.assertEqual(roof["theorem"]["weight_end"], 10781273)
        self.assertEqual(roof["fixed_point_interval_tail_scan"]["result"]["first_upper_crossing"], 0)
        self.assertEqual(cross["theorem"]["first_crossing_weight"], 10781274)
        self.assertEqual(cross["theorem"]["first_crossing_layer_if_weight_minus_one"], 10781273)

    def test_low_layer_direct_verification_is_included(self):
        cert = json.load(open("data/cst-inverse-floor-layer-certificate-10781273.json"))
        low = cert["low_layers_directly_verified"]
        self.assertEqual(low["layer_stop"], 10000)
        self.assertEqual(low["bad_total"], 0)


if __name__ == "__main__":
    unittest.main()
