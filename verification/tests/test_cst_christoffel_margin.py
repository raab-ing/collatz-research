import unittest
from math import gcd

from cst import sigma
from cst_christoffel_margin import (
    christoffel_margin_data,
    expected_margin_monomial_residue,
    margin_closed_form_residue,
    mechanical_positions,
    correction,
    validate_closed_form,
)


class TestChristoffelMargin(unittest.TestCase):
    def test_exponent_sum_and_closed_form_small_layers(self):
        checked = 0
        for n in range(3, 25):
            weight = n + 1
            length = sigma(n)
            if gcd(weight, length) != 1:
                continue
            data = christoffel_margin_data(weight, length)
            self.assertTrue(data.exponent_sum_identity)
            self.assertTrue(validate_closed_form(data))
            checked += 1
        self.assertGreaterEqual(checked, 10)

    def test_margin_closed_form_for_mechanical_word(self):
        checked = 0
        for n in range(3, 20):
            weight = n + 1
            length = sigma(n)
            if gcd(weight, length) != 1:
                continue
            data = christoffel_margin_data(weight, length)
            q = correction(mechanical_positions(weight, length))
            residue = (-q * pow(pow(3, weight), -1, data.denominator)) % data.denominator
            self.assertEqual(
                margin_closed_form_residue(data, residue),
                expected_margin_monomial_residue(data),
            )
            checked += 1
        self.assertGreaterEqual(checked, 7)


if __name__ == "__main__":
    unittest.main()
