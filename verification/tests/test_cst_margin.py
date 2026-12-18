import unittest

from cst import iter_admissible_positions
from cst_margin import margin_data, validate_margin_window
from cst_two_adic_series import canonical_solution, correction_sum


class TestMarginCongruence(unittest.TestCase):
    def test_margin_window_and_residue_through_layer_seven(self):
        checked = 0
        for n in range(1, 8):
            for positions, _ in iter_admissible_positions(n):
                solution = canonical_solution(positions)
                data = margin_data(
                    positions,
                    correction_sum(positions),
                    solution.x,
                    solution.y,
                )
                self.assertTrue(validate_margin_window(data))
                self.assertEqual(data.residue, solution.x - solution.y)
                checked += 1
        self.assertGreater(checked, 100)


if __name__ == "__main__":
    unittest.main()
