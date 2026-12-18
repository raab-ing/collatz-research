import unittest
from math import gcd

from cst import iter_admissible_positions, kappa, sigma
from cst_christoffel_margin import christoffel_margin_data
from cst_defect_critical import (
    defect_critical_data,
    least_defect_critical_gap,
    negative_exact_quotient,
    negative_valuation_identity,
)


class TestDefectCritical(unittest.TestCase):
    def test_zero_defect_exact_negative_equations(self):
        checked = 0
        for n in [12, 13, 18, 21, 22]:
            weight = n + 1
            length = sigma(n)
            if gcd(weight, length) != 1:
                continue
            christoffel = christoffel_margin_data(weight, length)
            if christoffel.cofactor >= 0:
                continue
            positions = tuple(kappa(i) for i in range(n + 1))
            data = defect_critical_data(positions, christoffel)
            gap = least_defect_critical_gap(data)
            self.assertTrue(data.congruence_matches(gap))
            quotient = negative_exact_quotient(data, gap)
            self.assertTrue(negative_valuation_identity(data, gap, quotient))
            checked += 1
        self.assertGreaterEqual(checked, 4)

    def test_small_layer_congruence_solver(self):
        for n in range(3, 8):
            weight = n + 1
            length = sigma(n)
            if gcd(weight, length) != 1:
                continue
            christoffel = christoffel_margin_data(weight, length)
            for positions, _ in iter_admissible_positions(n):
                data = defect_critical_data(positions, christoffel)
                self.assertTrue(data.congruence_matches(least_defect_critical_gap(data)))


if __name__ == "__main__":
    unittest.main()
