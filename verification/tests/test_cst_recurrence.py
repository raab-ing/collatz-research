import unittest
from fractions import Fraction

from cst import canonical_classes, iter_admissible_positions, kappa, power3, sigma, solution_for_positions
from cst_recurrence import (
    child_transition,
    deficit_increments,
    deficit_memory_approximation,
    normalized_memory,
    parity_word,
    positional_deficits,
    reciprocal_product_identity,
    valuation_run_check,
)


class TestCoefficientStoppingRecurrences(unittest.TestCase):
    def test_child_transition_matches_direct_canonical_solution_through_layer_seven(self):
        for n in range(1, 8):
            modulus = 1 << sigma(n)
            inverse = pow(power3(n + 1) % modulus, -1, modulus)
            child_modulus = 1 << sigma(n + 1)
            child_inverse = pow(power3(n + 2) % child_modulus, -1, child_modulus)
            direct = {
                positions: solution_for_positions(n + 1, positions, additive_sum, child_inverse)
                for positions, additive_sum in iter_admissible_positions(n + 1)
            }
            seen = 0
            for positions, additive_sum in iter_admissible_positions(n):
                parent = solution_for_positions(n, positions, additive_sum, inverse)
                for j in range(positions[-1] + 1, kappa(n + 2) + 1):
                    child_positions = positions + (j,)
                    if child_positions not in direct:
                        continue
                    transition = child_transition(n, parent.x, parent.y, j)
                    expected = direct[child_positions]
                    self.assertEqual((transition.x, transition.y), (expected.x, expected.y))
                    self.assertIn(transition.carry, (0, 1))
                    seen += 1
            self.assertEqual(seen, len(direct))

    def test_positional_deficits_are_nonnegative_and_memory_series_matches(self):
        for n in range(1, 8):
            for positions, additive_sum in iter_admissible_positions(n):
                deficits = positional_deficits(positions)
                self.assertTrue(all(s >= 0 for s in deficits))
                exact = float(normalized_memory(additive_sum, n + 1))
                approximate = deficit_memory_approximation(positions)
                self.assertAlmostEqual(exact, approximate, places=12)


    def test_deficit_increments_are_ballot_like(self):
        for n in range(1, 8):
            for positions, additive_sum in iter_admissible_positions(n):
                increments = deficit_increments(positions)
                self.assertTrue(all(step <= 1 for step in increments))
                gaps = tuple(b - a for a, b in zip(positions, positions[1:]))
                expected = tuple(
                    kappa(i) - kappa(i - 1) - gap
                    for i, gap in enumerate(gaps, start=1)
                )
                self.assertEqual(increments, expected)

    def test_reciprocal_product_memory_identity(self):
        for n in range(1, 8):
            for x, positions, y, additive_sum in canonical_classes(n):
                bits = parity_word(positions, sigma(n))
                result = reciprocal_product_identity(x, bits, additive_sum)
                self.assertTrue(result.affine_consistent)
                self.assertTrue(result.memory_consistent)
                self.assertEqual(result.endpoint, y)
                self.assertEqual(result.coefficient, Fraction(power3(n + 1), 1 << sigma(n)))

    def test_valuation_run_check_for_sample_classes(self):
        for n in range(1, 7):
            for x, positions, y, additive_sum in canonical_classes(n):
                check = valuation_run_check(x, positions, sigma(n))
                self.assertTrue(check.matches, (n, x, positions, check))


if __name__ == "__main__":
    unittest.main()
