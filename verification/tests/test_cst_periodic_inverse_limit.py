import json
import unittest
from pathlib import Path

from cst_periodic_inverse_limit import inverse_residue, validate_block


class PeriodicInverseLimitTests(unittest.TestCase):
    def test_artifact_zero_failures(self):
        data = json.loads(Path("data/cst-periodic-inverse-limit.json").read_text())
        self.assertEqual(data["failures"], [])
        self.assertEqual(data["positive_supercritical_fixed_points"], [])
        self.assertEqual(data["row_count"], 120)

    def test_repeated_110_converges_to_minus_five(self):
        bits = [1, 1, 0] * 8
        modulus = 1 << len(bits)
        x = inverse_residue(bits)
        self.assertEqual(x, (-5) % modulus)

    def test_fixed_congruence_examples(self):
        for bits in ([1, 1, 0], [1, 0, 1], [1, 1, 0, 1]):
            row = validate_block(bits, repetitions=5)
            self.assertEqual(row["fixed_congruence_residue"], 0)


if __name__ == "__main__":
    unittest.main()
