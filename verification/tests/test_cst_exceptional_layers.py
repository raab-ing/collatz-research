import json
import math
import unittest

from cst_exceptional_layers import upper_records_through_weight


class ExceptionalLayerTests(unittest.TestCase):
    def test_artifact(self):
        data = json.load(open("data/cst-exceptional-upper-record-layers.json"))
        self.assertEqual(data["schema"], "cst-exceptional-upper-record-layers/v1")
        self.assertEqual(data["failures"], [])
        pairs = [(row["length"], row["weight"]) for row in data["rows"]]
        self.assertIn((149, 94), pairs)
        self.assertIn((233, 147), pairs)
        self.assertIn((317, 200), pairs)
        eps = [row["epsilon_bits"] for row in data["rows"]]
        self.assertEqual(eps, sorted(eps, reverse=True))

    def test_independent_record_recomputation(self):
        rows = upper_records_through_weight(100)
        pairs = [(row["length"], row["weight"]) for row in rows]
        self.assertEqual(pairs[-4:], [(27, 17), (46, 29), (65, 41), (149, 94)])
        for row in rows:
            self.assertLess(3 ** row["weight"], 2 ** row["length"])
            self.assertEqual(math.gcd(row["length"], row["weight"]), 1)


if __name__ == "__main__":
    unittest.main()
