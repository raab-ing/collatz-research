import unittest

from cst import iter_admissible_positions
from cst_two_adic_series import (
    appended_defect,
    canonical_solution,
    positional_expansion,
    two_adic_series_residue,
)


class TestTwoAdicSeries(unittest.TestCase):
    def test_series_residue_matches_realizers_through_layer_seven(self):
        checked = 0
        for n in range(1, 8):
            for positions, _ in iter_admissible_positions(n):
                self.assertEqual(
                    two_adic_series_residue(positions),
                    canonical_solution(positions).x,
                )
                checked += 1
        self.assertGreater(checked, 100)

    def test_signed_positional_expansion_reconstructs_realizers(self):
        checked = 0
        for n in range(2, 7):
            for positions, _ in iter_admissible_positions(n):
                expansion = positional_expansion(positions)
                self.assertEqual(expansion.reconstructed_realizer(), expansion.realizer)
                self.assertTrue(all(coefficient % 2 for coefficient in expansion.coefficients))
                checked += 1
        self.assertGreater(checked, 20)

    def test_coefficient_defect_bound(self):
        checked = 0
        for n in range(2, 7):
            for positions, _ in iter_admissible_positions(n):
                expansion = positional_expansion(positions)
                for index, coefficient in enumerate(expansion.coefficients, start=3):
                    deficit = appended_defect(positions, index)
                    self.assertLess(abs(coefficient), 1 << (deficit + 3))
                checked += 1
        self.assertGreater(checked, 20)


if __name__ == "__main__":
    unittest.main()
