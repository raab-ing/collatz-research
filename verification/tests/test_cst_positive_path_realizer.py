import json
import unittest

from cst_boundary_survivor import boundary_bits
from cst_positive_path_realizer import inverse_realizer, simulate_bits, validate_positive_prefix


class PositivePathRealizerTests(unittest.TestCase):
    def test_artifact(self):
        data = json.load(open("data/cst-positive-path-realizer.json"))
        self.assertEqual(data["schema"], "cst-positive-path-realizer/v1")
        self.assertEqual(data["failures"], [])
        self.assertEqual(len(data["rows"]), 5)
        self.assertTrue(all(row["endpoint_minus_seed"] > 0 for row in data["rows"]))

    def test_independent_length20(self):
        bits = boundary_bits(20)
        row = validate_positive_prefix(bits)
        self.assertEqual(row["failures"], [])
        self.assertTrue(row["bits_match"])
        x, y, q = inverse_realizer(bits)
        actual, values = simulate_bits(x, len(bits))
        self.assertEqual(actual, tuple(bits))
        self.assertEqual(values[-1], y)
        self.assertGreater(y, x)


if __name__ == "__main__":
    unittest.main()
