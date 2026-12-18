import unittest

from cst import iter_admissible_positions, solution_for_positions, sigma, power3
from cst_necklace import bits_from_positions
from cst_uplift import uplift_rows, uplift_summary


class TestUplift(unittest.TestCase):
    def test_uplift_identity_and_summary(self):
        for n in [5, 8]:
            k = sigma(n)
            d = n + 1
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            for positions, q in list(iter_admissible_positions(n))[:8]:
                sol = solution_for_positions(n, positions, q, inv)
                bits = bits_from_positions(tuple(positions), k)
                rows = uplift_rows(bits, sol.x)
                self.assertTrue(rows)
                for row in rows:
                    self.assertEqual(
                        row.rotated_x - row.forward_iterate,
                        row.uplift_coefficient * (1 << (k - row.cut)),
                    )
                summary = uplift_summary(bits, sol.x)
                self.assertEqual(summary["split_count"], len(rows))

    def test_low_layer_minimum_realizers_forward_dominate(self):
        # Documented extremal signature, proved here only as a finite computation.
        for n in [8, 10, 12]:
            k = sigma(n)
            d = n + 1
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            best = None
            for positions, q in iter_admissible_positions(n):
                sol = solution_for_positions(n, positions, q, inv)
                if best is None or sol.x < best[0]:
                    best = (sol.x, tuple(positions))
            x, positions = best
            summary = uplift_summary(bits_from_positions(positions, k), x)
            self.assertTrue(summary["forward_dominates_all"])

    def test_exact_margin_decomposition(self):
        from cst_rotation import correction_from_positions
        for n in [5, 8]:
            k = sigma(n)
            d = n + 1
            gap = (1 << k) - power3(d)
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            from fractions import Fraction
            for positions, q in list(iter_admissible_positions(n))[:8]:
                sol = solution_for_positions(n, positions, q, inv)
                bits = bits_from_positions(tuple(positions), k)
                z0 = gap * sol.x - q
                for row in uplift_rows(bits, sol.x):
                    rb = bits[row.cut :] + bits[: row.cut]
                    rp = tuple(i for i, bit in enumerate(rb) if bit)
                    qrot = correction_from_positions(rp, d)
                    zrot = gap * row.rotated_x - qrot
                    coefficient = Fraction(power3(sum(bits[: row.cut])), 1 << row.cut)
                    self.assertEqual(
                        zrot,
                        coefficient * z0
                        + gap * row.uplift_coefficient * (1 << (k - row.cut)),
                    )

    def test_integer_margin_uplift_identity(self):
        from cst_necklace import necklace_realizers
        for n in [5, 8]:
            k = sigma(n)
            d = n + 1
            gap = (1 << k) - power3(d)
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            for positions, q in list(iter_admissible_positions(n))[:8]:
                sol = solution_for_positions(n, positions, q, inv)
                bits = bits_from_positions(tuple(positions), k)
                z0 = sol.x - sol.y
                rotations = necklace_realizers(bits)
                for row in uplift_rows(bits, sol.x):
                    zrot = rotations[row.cut].x - rotations[row.cut].y
                    weight_prefix = sum(bits[: row.cut])
                    self.assertEqual(
                        (1 << row.cut) * zrot,
                        power3(weight_prefix) * z0 + gap * row.uplift_coefficient,
                    )

    def test_cyclic_inverse_uplift_identity(self):
        from cst_uplift import inverse_uplift_coefficient
        for n in [5, 8]:
            k = sigma(n)
            d = n + 1
            modulus = 1 << k
            inv = pow(power3(d) % modulus, -1, modulus)
            for positions, q in list(iter_admissible_positions(n))[:8]:
                sol = solution_for_positions(n, positions, q, inv)
                bits = bits_from_positions(tuple(positions), k)
                z0 = sol.x - sol.y
                rows = {row.cut: row for row in uplift_rows(bits, sol.x)}
                for cut, row in rows.items():
                    up = inverse_uplift_coefficient(bits, sol.x, cut)
                    remaining_weight = d - sum(bits[:cut])
                    self.assertEqual(
                        (1 << cut) * up + power3(remaining_weight) * row.uplift_coefficient,
                        z0,
                    )


if __name__ == "__main__":
    unittest.main()
