import json
import unittest

from cst_weight_state_exact import (
    exact_completion_coefficient,
    inverse_residue_mod,
    shift_cyclotomic,
)


class WeightStateExactTests(unittest.TestCase):
    def test_artifact_v2(self):
        data = json.load(open("data/cst-weight-state-exact-cyclotomic-v2.json"))
        self.assertEqual(data["schema"], "cst-weight-state-exact-cyclotomic/v2")
        self.assertEqual(data["comparisons"], 6468)
        self.assertEqual(len(data["pair_rows"]), 132)
        self.assertEqual(data["failures"], [])
        self.assertEqual(data["exhaustive_frequency_through_length"], 8)

    def test_independent_complex_phase_comparison(self):
        L = 9
        modulus = 1 << L
        p = (1, 1, 0, 1)
        q = (1, 1, 1, 0)
        a = 5
        sp = exact_completion_coefficient(L, p, a)
        sq = exact_completion_coefficient(L, q, a)
        xp, _ = inverse_residue_mod(p, modulus)
        xq, _ = inverse_residue_mod(q, modulus)
        cp = shift_cyclotomic(sp, -a * xp, modulus)
        cq = shift_cyclotomic(sq, -a * xq, modulus)
        self.assertEqual(cp, cq)

    def test_frequency_zero_counts_completions(self):
        poly = exact_completion_coefficient(8, (1, 1, 0), 0)
        self.assertEqual(len(poly), 1)
        self.assertIn(0, poly)
        self.assertGreater(poly[0], 0)


if __name__ == "__main__":
    unittest.main()
