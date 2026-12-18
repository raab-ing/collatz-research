import unittest

from cst import iter_admissible_positions, power3, sigma, solution_for_positions
from cst_bezout_edges import bezout_edge
from cst_christoffel_margin import christoffel_margin_data
from cst_critical_congruence import (
    critical_equation,
    least_critical_gap,
    negative_recursive_pair,
    validate_negative_critical_equation,
    validate_positive_critical_equation,
)


class TestCriticalStructures(unittest.TestCase):
    def test_bezout_edges_through_layer_six(self):
        checked = 0
        for n in range(1, 6):
            parent_modulus = 1 << sigma(n)
            parent_inverse = pow(power3(n + 1) % parent_modulus, -1, parent_modulus)
            parents = {
                pos: solution_for_positions(n, pos, corr, parent_inverse)
                for pos, corr in iter_admissible_positions(n)
            }
            child_modulus = 1 << sigma(n + 1)
            child_inverse = pow(power3(n + 2) % child_modulus, -1, child_modulus)
            for pos, corr in iter_admissible_positions(n + 1):
                parent = parents[pos[:-1]]
                child = solution_for_positions(n + 1, pos, corr, child_inverse)
                edge = bezout_edge(n, parent.x, parent.y, child.y, pos[-1])
                self.assertTrue(edge.validates_bezout())
                checked += 1
        self.assertGreater(checked, 20)

    def test_known_small_critical_solutions(self):
        # Negative-cofactor examples computed directly from the linear congruence.
        for n, G, L in [(3, 32, 32), (6, 190, 122), (7, 436, 284), (10, 11334, 17618)]:
            weight = n + 1
            length = sigma(n)
            data = christoffel_margin_data(weight, length)
            equation = critical_equation(data)
            self.assertEqual(equation.sign, "negative")
            self.assertTrue(validate_negative_critical_equation(equation, L, G))

        # Layer n=4 is the simplest positive-cofactor example.
        data = christoffel_margin_data(5, sigma(4))
        equation = critical_equation(data)
        self.assertEqual(equation.sign, "positive")
        # A0*G-2^(k-1)=ell D with A0=81,G=8,ell=-40,L=40.
        self.assertTrue(validate_positive_critical_equation(equation, 40, 8))



    def test_negative_recursive_reduction(self):
        for n, gap in [(3, 32), (6, 190), (7, 436), (10, 11334)]:
            data = christoffel_margin_data(n + 1, sigma(n))
            self.assertEqual(least_critical_gap(data), gap)
            L0, g0 = negative_recursive_pair(data)
            self.assertEqual(g0 % data.denominator, gap)


if __name__ == "__main__":
    unittest.main()
