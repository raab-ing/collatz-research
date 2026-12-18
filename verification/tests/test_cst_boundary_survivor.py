import json
import math
import unittest

from cst_boundary_survivor import boundary_bits, boundary_weight, positive


class BoundarySurvivorTests(unittest.TestCase):
    def test_artifact(self):
        data = json.load(open("data/cst-boundary-survivor.json"))
        self.assertEqual(data["schema"], "cst-boundary-survivor/v1")
        self.assertEqual(data["row"]["failure_count"], 0)
        self.assertEqual(data["row"]["length"], 20000)
        self.assertEqual(data["row"]["final_weight"], data["row"]["expected_final_weight"])

    def test_independent_small_prefixes(self):
        bits = boundary_bits(1000)
        self.assertTrue(positive(bits))
        self.assertEqual(sum(bits), boundary_weight(1000))
        self.assertTrue(all(bit in (0, 1) for bit in bits))
        # At every prefix, the mechanical word is exactly at the least positive weight.
        w = 0
        for pos, bit in enumerate(bits, 1):
            w += bit
            self.assertEqual(w, math.ceil(pos / math.log2(3)))
            self.assertGreater(3 ** w, 2 ** pos)


if __name__ == "__main__":
    unittest.main()
