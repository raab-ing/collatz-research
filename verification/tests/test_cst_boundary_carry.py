import json
import math
import unittest
from fractions import Fraction
from pathlib import Path

from cst_boundary_carry import carry_trace, memory_terms
from cst_boundary_survivor import boundary_bits, boundary_weight


class BoundaryCarryTests(unittest.TestCase):
    def test_artifact_zero_failures(self):
        data = json.loads(Path("data/cst-boundary-carry.json").read_text())
        self.assertEqual(data["trace_failures"], [])
        self.assertEqual(data["term_count"], sum(boundary_bits(512)))

    def test_small_trace_matches_direct(self):
        trace = carry_trace(80)
        self.assertEqual(trace["direct_failures"], [])

    def test_memory_term_sharp_bounds(self):
        for term in memory_terms(128):
            value = Fraction(1 << term["position"], 3 ** term["weight_after_bit"])
            self.assertGreater(value, Fraction(1, 6))
            self.assertLessEqual(value, Fraction(1, 3))

    def test_limit_constant_close_at_512(self):
        data = json.loads(Path("data/cst-boundary-carry.json").read_text())
        row = data["memory_checks"][-1]
        self.assertLess(abs(row["memory_over_weight"] - 1 / (6 * math.log(2))), 0.001)


if __name__ == "__main__":
    unittest.main()
