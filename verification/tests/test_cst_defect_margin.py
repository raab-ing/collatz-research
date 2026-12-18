import unittest
from math import gcd

from cst import iter_admissible_positions, sigma
from cst_christoffel_margin import christoffel_margin_data
from cst_defect_margin import defect_margin_congruence


class TestDefectMargin(unittest.TestCase):
    def test_defect_expanded_margin_identities(self):
        checked = 0
        for n in range(2, 8):
            weight = n + 1
            length = sigma(n)
            if gcd(weight, length) != 1:
                continue
            data = christoffel_margin_data(weight, length)
            for positions, _ in iter_admissible_positions(n):
                self.assertTrue(defect_margin_congruence(positions, data).matches)
                checked += 1
        self.assertGreater(checked, 20)


if __name__ == "__main__":
    unittest.main()
