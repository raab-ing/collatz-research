import unittest

from cst import iter_admissible_positions
from cst_semigroup import memory_semigroup_balance, normalized_endpoint_data, semigroup_data, shadow_gcd
from cst_two_adic_series import correction_sum


class TestSemigroup(unittest.TestCase):
    def test_certificate_and_integral_gap_through_layer_seven(self):
        checked = 0
        for n in range(1, 8):
            for positions, _ in iter_admissible_positions(n):
                data = semigroup_data(positions, correction_sum(positions))
                self.assertTrue(data.certificate_holds)
                self.assertGreater(data.normalized_gap, 1)
                checked += 1
        self.assertGreater(checked, 100)

    def test_shadow_gcd_divides_margin(self):
        from cst_two_adic_series import canonical_solution, correction_sum

        checked = 0
        for n in range(1, 8):
            for positions, _ in iter_admissible_positions(n):
                q = correction_sum(positions)
                data = semigroup_data(positions, q)
                sol = canonical_solution(positions)
                gap = sol.y - sol.x
                g = shadow_gcd(q, data.denominator)
                self.assertEqual(gap % g, 0)
                checked += 1
        self.assertGreater(checked, 100)

    def test_normalized_memory_balance(self):
        from cst_two_adic_series import canonical_solution, correction_sum

        checked = 0
        for n in range(1, 8):
            for positions, _ in iter_admissible_positions(n):
                q = correction_sum(positions)
                data = semigroup_data(positions, q)
                balance = memory_semigroup_balance(positions, q)
                self.assertEqual(
                    balance["memory"] - balance["signed_coefficient"],
                    balance["residue_product"],
                )
                self.assertEqual(balance["certificate_holds"], data.certificate_holds)
                sol = canonical_solution(positions)
                if sol.y == data.endpoint_residue:
                    self.assertEqual(balance["signed_coefficient"], sol.y - sol.x)
                checked += 1
        self.assertGreater(checked, 100)

    def test_normalized_endpoint_margin_quotient_identity(self):
        from cst_necklace import necklace_realizers

        rows = []
        for text in ("111111001111000101010", "110111111001111000101010", "110110111111001111000101010"):
            bits = tuple(map(int, text))
            r = necklace_realizers(bits)[0]
            z = normalized_endpoint_data(len(bits), sum(bits), r.x, r.y, r.q)
            rows.append(z)
            self.assertEqual(z["memory"], z["relative_gap"] * r.y - (r.x - r.y))
            self.assertEqual(z["quotient"], r.y - z["endpoint_excess"])
            self.assertEqual(z["endpoint_excess"] * z["relative_gap"], r.x - r.y)
        self.assertEqual([int(z["margin"]) for z in rows], [75, 39, 7])
        self.assertEqual(rows[2]["endpoint_excess"], __import__("fractions").Fraction(7 * 129140163, 5077565))


if __name__ == "__main__":
    unittest.main()
